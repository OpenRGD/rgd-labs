#!/usr/bin/env python3
"""Stage a new non-actuating Tapo model using the actual pinned Core toolchain."""
import argparse
import json
from pathlib import Path
import subprocess
import sys
import zipfile

CORE_PIN = "afe1a831b950a4e6560f0285a0103fc4eaa343b7"
MODEL = Path(__file__).resolve().parents[1] / "profiles" / "tapo-c220"
FILES = (
    "00_core/kernel.jsonc",
    "01_foundation/description.jsonc",
    "01_foundation/actuation_dynamics.jsonc",
    "manifest.jsonc",
    "MANIFESTO.md",
)


def git(core, *args):
    return subprocess.check_output(["git", "-C", str(core), *args])


def write_json(path, value):
    with path.open("x", encoding="utf-8") as handle:
        json.dump(value, handle, indent=2, sort_keys=True, allow_nan=False)
        handle.write("\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--core", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    core = args.core.resolve(strict=True)
    if git(core, "rev-parse", "HEAD").decode().strip() != CORE_PIN:
        raise SystemExit("HOLD: Core checkout does not match the reviewed pin")
    if git(core, "status", "--porcelain", "--untracked-files=all"):
        raise SystemExit("HOLD: Core checkout has local changes")
    out = args.out.resolve()
    if out == MODEL or out.is_relative_to(MODEL) or out == core or out.is_relative_to(core):
        raise SystemExit("HOLD: output must be outside source profile and Core checkout")
    if out.exists():
        raise SystemExit("HOLD: choose a new output directory; no overwrite")
    sys.path.insert(0, str(core / "src"))
    import openrgd.core.canonical as canonical
    import openrgd.core.profile as profile
    for module in (canonical, profile):
        if not Path(module.__file__).resolve().is_relative_to(core / "src"):
            raise SystemExit("HOLD: unexpected Core module origin")
    out.mkdir(parents=True, exist_ok=False)
    spec = out / "profile" / "spec"
    for name in FILES:
        src = MODEL / "spec" / name
        dst = spec / name
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_bytes(src.read_bytes())
    # Canonical meta-schema: exact reviewed upstream bytes, not a local variant.
    (spec / "rgd_schema.jsonc").write_bytes(
        git(core, "show", CORE_PIN + ":spec/rgd_schema.jsonc")
    )
    integrity = canonical.update_manifest_integrity(spec)
    snap = profile.inspect_profile(spec / "00_core" / "kernel.jsonc")
    checked = snap.validation_payload()
    booted = profile.build_grounding_context(snap)
    if not integrity.matches or checked["status"] != "VALID":
        raise RuntimeError("HOLD: canonical integrity/inspection failed")
    if booted["physical_execution"] != {
        "assessed": False, "authorized": False, "status": "NOT_AUTHORIZED_BY_BOOT"
    }:
        raise RuntimeError("HOLD: unexpected physical execution boundary")
    joints = booted["summary"]["described_joints"]
    if {j["joint_id"] for j in joints} != {"pan_joint", "tilt_joint"} or any(
        "ideal_limits" in j or "dynamic_limits" in j for j in joints
    ):
        raise RuntimeError("HOLD: joint set or unknown limits changed")
    write_json(out / "check.json", checked)
    write_json(out / "boot.json", booted)
    compiled = canonical.build_machine_bundle(spec, out / "compiled.json")
    write_json(out / "compile-receipt.json", compiled)
    archive = out / "tapo-c220-v0.1.0.rgd"
    with zipfile.ZipFile(archive, "x", compression=zipfile.ZIP_DEFLATED) as z:
        for path in canonical.discover_source_paths(spec):
            z.write(path, "spec/" + path.relative_to(spec).as_posix())
    print(json.dumps({
        "status": "partial_foundation_staged",
        "core_commit": CORE_PIN,
        "source_integrity": integrity.as_dict(),
        "joints": [j["joint_id"] for j in joints],
        "physical_execution": booted["physical_execution"],
        "full_domain_conformance": "not_assessed",
        "console_import": "not_tested",
        "archive": str(archive)
    }, indent=2))


if __name__ == "__main__":
    main()
