#!/usr/bin/env python3
"""Finite, non-actuating PTZ status sampling for TAPO-01 (lab only)."""
import argparse
import contextlib
import json
import logging
import math
import os
import time
from datetime import datetime, timezone

from onvif_probe import field, items
from preflight import load_config

POSITION_SPACE = "http://www.onvif.org/ver10/tptz/PanTiltSpaces/PositionGenericSpace"


def utc_now():
    return datetime.now(timezone.utc).isoformat()


def coordinate(value):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return None
    if not math.isfinite(value):
        return None
    return float(value)


def device_utc(value):
    if isinstance(value, datetime):
        parsed = value
    elif isinstance(value, str) and len(value) <= 64:
        try:
            parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
        except ValueError:
            return None
    else:
        return None
    if parsed.tzinfo is None or parsed.utcoffset() is None:
        return None
    return parsed.astimezone(timezone.utc).isoformat()


def project_status(raw, default_space):
    wrapped = field(raw, "PTZStatus")
    status = raw if wrapped is None else wrapped
    pos = field(field(status, "Position"), "PanTilt")
    x, y = coordinate(field(pos, "x")), coordinate(field(pos, "y"))
    explicit = field(pos, "space")
    effective = explicit if explicit is not None else default_space
    space_known = effective == POSITION_SPACE
    normalized = (x is not None and y is not None and space_known
                  and -1 <= x <= 1 and -1 <= y <= 1)
    movement = field(field(status, "MoveStatus"), "PanTilt")
    movement = movement if movement in ("IDLE", "MOVING", "UNKNOWN") else None
    error = field(status, "Error")
    return {
        "pan_tilt": {
            "x": x, "y": y,
            "space": POSITION_SPACE if space_known else None,
            "space_origin": "explicit" if explicit is not None else
                            ("profile_default" if default_space else "unavailable"),
            "normalized_position_valid": normalized,
        },
        "move_status": movement,
        "device_utc": device_utc(field(status, "UtcTime")),
        "device_error_reported": bool(error),
        "calibration": "unverified",
    }


def select_profile(profiles, index):
    valid = [(i, p) for i, p in enumerate(items(profiles))
             if field(p, "PTZConfiguration") is not None
             and isinstance(field(p, "token"), str) and field(p, "token")]
    if not 0 <= index < len(valid):
        raise ValueError("ptz_profile_unavailable")
    original_index, profile = valid[index]
    config = field(profile, "PTZConfiguration")
    # ONVIF schema uses this historical misspelling.
    default = field(config, "DefaultAbsolutePantTiltPositionSpace")
    if default is None:
        default = field(config, "DefaultAbsolutePanTiltPositionSpace")
    return original_index, len(valid), field(profile, "token"), default


def collect(client, report, count=5, interval=1.0, profile_index=0):
    if type(count) is not int or not 1 <= count <= 10:
        raise ValueError("sample_count_out_of_bounds")
    if not 0.5 <= interval <= 5.0:
        raise ValueError("interval_out_of_bounds")
    profiles = client.media().GetProfiles()
    original_index, eligible, token, default = select_profile(profiles, profile_index)
    report["profile"] = {
        "selection": "operator_index_among_ptz_profiles",
        "requested_index": profile_index,
        "media_profile_index": original_index,
        "eligible_count": eligible,
        "token_emitted": False,
    }
    ptz = client.ptz()
    for i in range(count):
        before = utc_now()
        start = time.monotonic_ns()
        try:
            response = ptz.GetStatus({"ProfileToken": token})
        except Exception as exc:
            report["samples"].append({"index": i, "status": "unverified",
                                      "error_type": type(exc).__name__})
            break
        end = time.monotonic_ns()
        after = utc_now()
        projection = project_status(response, default)
        report["samples"].append({
            "index": i, "status": "received",
            "requested_at_utc": before, "received_at_utc": after,
            "round_trip_ms": round((end-start)/1e6, 3),
            **projection,
        })
        if i+1 < count:
            time.sleep(interval)
    received = [s for s in report["samples"] if s["status"] == "received"]
    valid = [s for s in received if s["pan_tilt"]["normalized_position_valid"]]
    report["summary"] = {
        "requested": count,
        "received": len(received),
        "valid_normalized_positions": len(valid),
        "idle_reports": sum(s["move_status"] == "IDLE" for s in received),
        "device_utc_reports": sum(s["device_utc"] is not None for s in received),
        "device_error_reports": sum(s["device_error_reported"] for s in received),
        "physical_stationarity_verified": False,
        "physical_motion_authority": False,
    }
    if len(received) == count and len(valid) == count:
        report["status"] = "position_samples_received"
    elif received:
        report["status"] = "partial"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", required=True)
    parser.add_argument("--samples", type=int, default=5, choices=range(1,11))
    parser.add_argument("--interval", type=float, default=1.0)
    parser.add_argument("--profile-index", type=int, default=0, choices=range(0,16))
    args = parser.parse_args()
    report = {
        "experiment": "TAPO-01",
        "mode": "read_only_non_actuating",
        "status": "unverified",
        "samples": [],
        "actuation_authorized": False,
        "chronon": "not_integrated",
        "receipt_clock": "host_utc_not_chronograf",
    }
    logging.disable(logging.CRITICAL)
    try:
        config = load_config(args.config)
        with open(os.devnull, "w", encoding="utf-8") as sink:
            with contextlib.redirect_stdout(sink), contextlib.redirect_stderr(sink):
                from onvif import ONVIFClient, CacheMode
                client = ONVIFClient(host=config["host"], port=2020,
                                     username=config["username"], password=config["password"],
                                     timeout=8, cache=CacheMode.MEM, capture_xml=False)
                collect(client, report, args.samples, args.interval, args.profile_index)
    except Exception as exc:
        report["error_type"] = type(exc).__name__
        report["status"] = "unverified"
    print(json.dumps(report, indent=2, allow_nan=False))
    return 0 if report["status"] == "position_samples_received" else 1


if __name__ == "__main__":
    raise SystemExit(main())
