#!/usr/bin/env python3
"""TAPO-01 operator-led ONVIF discovery; Get operations only, no raw SOAP logs."""
import argparse
import contextlib
import json
import logging
import math
import os
from collections.abc import Mapping
from datetime import datetime, timezone

from preflight import load_config


def field(obj, name):
    return obj.get(name) if isinstance(obj, Mapping) else getattr(obj, name, None)


def items(obj):
    if obj is None:
        return []
    return list(obj) if isinstance(obj, (tuple, list)) else [obj]


def bounds(obj):
    if obj is None:
        return None
    low, high = field(obj, "Min"), field(obj, "Max")
    if any(isinstance(v, bool) or not isinstance(v, (int, float)) for v in (low, high)):
        return None
    if not (math.isfinite(low) and math.isfinite(high) and low <= high):
        return None
    return {"min": low, "max": high}


def space_summary(node):
    supported = field(node, "SupportedPTZSpaces")
    result = {}
    for key in ("AbsolutePanTiltPositionSpace", "RelativePanTiltTranslationSpace",
                "ContinuousPanTiltVelocitySpace", "AbsoluteZoomPositionSpace",
                "RelativeZoomTranslationSpace", "ContinuousZoomVelocitySpace"):
        spaces = []
        for space in items(field(supported, key)):
            uri = field(space, "URI")
            spaces.append({
                "standard_space_uri": uri if isinstance(uri, str) and uri.startswith(
                    "http://www.onvif.org/ver10/tptz/") else None,
                "x_range": bounds(field(space, "XRange")),
                "y_range": bounds(field(space, "YRange")),
            })
        result[key] = spaces
    return result


def discover(client, report):
    steps = report["steps"]

    def read(name, fn, project):
        try:
            steps[name] = {"status": "received", "data": project(fn())}
        except Exception as exc:
            steps[name] = {"status": "unverified", "error_type": type(exc).__name__}

    read("device_information",
         lambda: client.devicemgmt().GetDeviceInformation(),
         lambda v: {k: field(v, k) for k in ("Manufacturer", "Model", "FirmwareVersion")})
    read("media_profiles",
         lambda: client.media().GetProfiles(),
         lambda v: [{"ptz_configuration_present": field(p, "PTZConfiguration") is not None}
                    for p in items(v)])
    read("ptz_nodes",
         lambda: client.ptz().GetNodes(),
         lambda v: [{"supported_spaces": space_summary(n),
                     "maximum_number_of_presets": field(n, "MaximumNumberOfPresets"),
                     "home_supported": field(n, "HomeSupported")} for n in items(v)])
    read("ptz_configurations",
         lambda: client.ptz().GetConfigurations(),
         lambda v: {"count": len(items(v))})


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", required=True)
    args = parser.parse_args()
    report = {
        "experiment": "TAPO-01",
        "mode": "read_only_non_actuating",
        "status": "unverified",
        "steps": {},
        "actuation_authorized": False,
        "chronon": "not_integrated",
        "receipt_clock": "host_utc_not_chronograf",
    }

    logging.disable(logging.CRITICAL)
    try:
        config = load_config(args.config)
        # Suppress library output and exceptions that could contain local endpoints,
        # authentication material, device identifiers, or raw SOAP payloads.
        with open(os.devnull, "w", encoding="utf-8") as sink:
            with contextlib.redirect_stdout(sink), contextlib.redirect_stderr(sink):
                from onvif import ONVIFClient, CacheMode
                client = ONVIFClient(host=config["host"], port=2020,
                                     username=config["username"], password=config["password"],
                                     timeout=8, cache=CacheMode.MEM, capture_xml=False)
                discover(client, report)
        steps = report["steps"]
        all_received = len(steps) == 4 and all(s["status"] == "received" for s in steps.values())
        if all_received:
            profiles = steps["media_profiles"]["data"]
            nodes = steps["ptz_nodes"]["data"]
            configs = steps["ptz_configurations"]["data"]["count"]
            info = steps["device_information"]["data"]
            pan_tilt = any(any(n["supported_spaces"][key] for key in
                                ("AbsolutePanTiltPositionSpace", "RelativePanTiltTranslationSpace",
                                 "ContinuousPanTiltVelocitySpace")) for n in nodes)
            if info["Model"] and any(p["ptz_configuration_present"] for p in profiles) and configs and pan_tilt:
                report["status"] = "discovery_received"
            else:
                report["status"] = "partial"
        else:
            report["status"] = "partial"
    except Exception as exc:
        report["error_type"] = type(exc).__name__
    report["received_at_utc"] = datetime.now(timezone.utc).isoformat()
    print(json.dumps(report, indent=2, allow_nan=False, default=lambda _: None))
    return 0 if report["status"] == "discovery_received" else 1


if __name__ == "__main__":
    raise SystemExit(main())
