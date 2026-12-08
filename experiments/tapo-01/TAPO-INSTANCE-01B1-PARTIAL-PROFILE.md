# TAPO-INSTANCE-01B.1 — Partial nominal RGD profile

Scope: prepare and stage a Foundation-only source profile for existing OpenRGD
static inspection and existing Console model import. Not full domain compliance,
runtime commissioning, HAL binding, verified geometry or actuation. The default
BHL seed contains robot-specific parameters and is deliberately not used.

Source template: [profiles/tapo-c220/spec/MANIFESTO.md](profiles/tapo-c220/spec/MANIFESTO.md).
The two revolute joints are a **proposed nominal abstraction**. Exact evidence
and missing quantities are documented in the manifesto and existing lab records.
The template is intentionally unsealed; never present it as a valid complete
bundle. Stage in a new directory using the actual pinned Core implementation.
The canonical toolchain's hash, check, boot and compile interfaces are reused
through their underlying owner functions, not reimplemented.

Core pin: afe1a831b950a4e6560f0285a0103fc4eaa343b7 (observed main on 2026-12-08, same source pinned in earlier
Console boot foundation). Owner implementation:
[profile.py](https://github.com/OpenRGD/openrgd/blob/afe1a831b950a4e6560f0285a0103fc4eaa343b7/src/openrgd/core/profile.py),
[canonical.py](https://github.com/OpenRGD/openrgd/blob/afe1a831b950a4e6560f0285a0103fc4eaa343b7/src/openrgd/core/canonical.py).

## Pi-side commissioning (operator, no sudo)

Use a fresh dedicated Core clone and venv, outside the existing Labs checkout.
The source pin is checked by the builder. Package dependency versions are not
yet fully locked; use the local venv, record pip freeze/check, and qualify before
any deployment. No camera access or service is required for this stage.

```bash
cd ~/openrgd/repos
git clone https://github.com/OpenRGD/openrgd.git openrgd-tapo-profile-core
git -C openrgd-tapo-profile-core checkout --detach afe1a831b950a4e6560f0285a0103fc4eaa343b7
/usr/bin/python3 -m venv ~/openrgd/venvs/tapo-profile
~/openrgd/venvs/tapo-profile/bin/python -m pip install \
  ~/openrgd/repos/openrgd-tapo-profile-core
~/openrgd/venvs/tapo-profile/bin/python -m pip check
cd ~/openrgd/repos/rgd-labs/experiments/tapo-01
/usr/bin/python3 -B -m unittest discover -s tests -v
~/openrgd/venvs/tapo-profile/bin/python -B scripts/prepare_profile.py \
  --core ~/openrgd/repos/openrgd-tapo-profile-core \
  --out ~/openrgd/profiles/tapo-c220-v0.1.0
```

This is a new-output-only stage. If an output directory already exists or a
stage fails, preserve it for review; do not overwrite or automatically rehash
an existing instance profile. Expected artifacts: sealed source tree,
check/boot/compile reports and .rgd ZIP with canonical source paths. Expected
result: partial_foundation_staged, integrity matches, exactly pan_joint and
tilt_joint, physical execution not assessed/authorized. No success is
asserted until the actual owner toolchain and operator output confirm it.

## Console handoff (not yet executed)

Existing Console #24 source f33d5f195487ee1e9fcf3c9460b364bd4e72ea1d:
[model_import.rs](https://github.com/OpenRGD/rgd-console/blob/f33d5f195487ee1e9fcf3c9460b364bd4e72ea1d/services/api/src/model_import.rs)
supports the existing RGD source ZIP format. It structurally inspects profile
and selected modules; it does not claim canonical verification. Missing
geometry remains missing in the universal Body renderer. Use an isolated
Console lab and explicit model import; confirm two joints, one camera, no
invented masses/limits/transforms, and unavailable physical binding.
Model context and instance identity are separate. No fake live pose or
calibration, no direct ONVIF UI, no automatic module install or actuation.

CAL #29 / 01E.3A and #31 / 01E.3B.2A are the existing procedure/evidence
direction; their physical gates remain HOLD. No duplicate calibration
procedure registry or second writable calibration store. The next step
after static acceptance is model import and owner review of missing
geometry, actual binding and guided calibration readiness.
