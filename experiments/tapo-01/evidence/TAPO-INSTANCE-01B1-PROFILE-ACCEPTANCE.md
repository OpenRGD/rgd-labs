# TAPO-INSTANCE-01B.1 — Raspberry Pi static profile acceptance

Date: 2026-12-08. Evidence class: OPERATOR_REPORTED (terminal output supplied).
**Disposition: PASS for partial Foundation staging with the actual pinned Core
toolchain on Raspberry Pi ARM64.** This is not full-domain or physical admission.

## Exact source and installation receipt

- Labs source: 0d326ad38d77ff7b2987b45922eb0853c43b8d95; fast-forward from c4cb47a.
- Offline suite: 17/17 methods ok, final OK, 0.017 s.
- Core checkout: afe1a831b950a4e6560f0285a0103fc4eaa343b7, detached.
- RGD package: 0.1.1; wheel built successfully, reported wheel SHA-256
  8816bb1e9a4b8de9200a9315b18e56fcf0e46c8058d4639d7cca876c95250a3f.
- pip check: No broken requirements found.
- Installed versions as reported: annotated-doc 0.0.7, annotated-types 0.8.0,
  markdown-it-py 4.3.0, mdurl 0.1.2, pydantic 2.14.4, pydantic-core 2.50.5,
  pygments 2.21.0, rich 15.0.0, shellingham 1.5.4, typer 0.29.3,
  typing-extensions 4.16.0, typing-inspection 0.4.5.
  This is an observed installation receipt, not a fully locked or attested
  dependency supply chain.

## Canonical staging result

- status: partial_foundation_staged.
- integrity profile: OPENRGD_SOURCE_TREE_SHA256_V1.
- computed and declared root (match true):
  sha256:fd10cb3687cd206ddccff7a2686f90fc86ba894717d1f093bef9b882cb755219.
- files_count: 6.
- joints: pan_joint, tilt_joint.
- physical_execution: assessed false; authorized false; NOT_AUTHORIZED_BY_BOOT.
- full_domain_conformance: not_assessed.
- console_import: not_tested.
- generated source archive: tapo-c220-v0.1.0.rgd.

The success output follows the actual owner hash/inspection/grounding/compiler
calls and ZIP creation in the exact tested staging script. No separate archive
byte digest or archive bytes were supplied; the canonical source root is not the
SHA-256 of the ZIP. No host paths, identifiers, private endpoints or credentials
are included in this receipt.

## 01B.2 — Existing Console nominal model import (next, OPEN)

Use the existing isolated Console acceptance environment, not production
or the live Paky-01 workspace. Copy only the generated .rgd through the
existing authenticated SSH connection. Record SHA-256 on both ends and compare
before import. Keep the staged archive immutable; do not rebuild or reseal
merely to transfer it.

Use existing Onboarding / model import and inspect the new model in the
shared UI. Expected: Tapo C220; TP-Link; two logical revolute joints
(pan_joint, tilt_joint), three logical links, one declared camera;
absent geometry and limits remain absent. The existing importer can report
structurally_inspected, but canonical_not_verified is still a valid
Console-side disposition until its separate canonical verification.
No automatic physical association, calibration, hardware access or motion
authorization. An incomplete/empty geometry viewport is expected where
required transforms are unknown; no guessed fallback. Retain the actual
Console version/source and browser results in the subsequent receipt.
Do not create a second Console, new registry, or robot-specific calibration UI.

Owner reference: existing Console #24 candidate f33d5f195487ee1e9fcf3c9460b364bd4e72ea1d;
model_import.rs, CONSOLE-023D universal body and native Calibration Studio.
Actual isolated host/browser availability has not been verified in this step.
Physical instance binding (01B.3), runtime admission (01C), guided calibration
(01D), GetStatus recovery and motion remain separate gates. Wi-Fi reboot/DHCP
resilience, ARM64 ONVIF qualification, and Chronon integration remain open.

See [profile staging instructions](../TAPO-INSTANCE-01B1-PARTIAL-PROFILE.md)
and [commissioning plan](../TAPO-INSTANCE-01-COMMISSIONING.md).
