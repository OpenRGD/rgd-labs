# TAPO-INSTANCE-01 — Resident robot profile and guided commissioning

**Decision recorded:** 2026-12-07; operator direction is to first recover the Raspberry Pi, keep the robot resident there, build its canonical RGD profile from the Tapo's properties, and ultimately perform calibration through the existing OpenRGD Console.
**Status:** design and commissioning plan, not implemented or authorized for physical actuation. Existing Fedora scripts remain finite diagnostic evidence, not the resident robot application. The operator prefers Wi-Fi.

## Current acceptance and unresolved evidence

- Operator-reported Pi 4 (4 GB), Raspberry Pi OS Lite ARM64 (Debian 13), 128 GB microSD; initial bootstrap and SSH passed in November. [01A host recovery audit, 2026-12-08](evidence/TAPO-INSTANCE-01A-HOST-AUDIT.md): current host, Wi-Fi, dual-workstation SSH and power checks PASS on supplied evidence. Reboot/DHCP resilience, exact updated-source tests and Pi-side camera authentication/decode remain OPEN.
- Fedora RTSP one-frame decode and ONVIF discovery passed; see [B.1](evidence/TAPO-0.1B.1.md) and [B.2](evidence/TAPO-0.1B.2.md).
- B.3: operator terminal reported 13 tests executed (final unittest OK marker absent). GetStatus on first eligible media profile raised ONVIFOperationException: 0/5 samples, 0 valid positions, 0 movement states, 0 device UTC timestamps; no retry or movement. The result is HOLD; request encoding, profile applicability, SOAP fault classification and device/firmware support remain unresolved. It is not proof that the camera lacks GetStatus. No exact operator checkout SHA supplied.
- All timestamps in existing reports are host receipt unless explicitly identified as device declarations. No Chronograf/Chronon admission, physical execution authority or calibrated limits.

## Ownership and deployment direction

| Layer | Owner / intended role |
| --- | --- |
| Canonical model and static validation | OpenRGD/openrgd; existing modular source, integrity root, check/boot/compile-spec; no competing schema |
| TAPO-01 instance | Instance-specific hardware facts, as-built binding, deployment references, evidence applicability; eventual dedicated instance repository proposed, following the Paky-01 ownership pattern |
| Resident rgd-tapo application | Thin installation/composition for the Raspberry, exact reviewed owner package pins; no second universal registry, acquisition daemon, calibration engine, Console, or memory store |
| PERIPH | Identity, peripheral capability binding, authenticated authority/access lifecycle; owner acceptance required |
| RI | Original observation and provenance, single acquisition owner; no Console or cognition duplicate reader |
| Calibration | Existing CAL typed sessions, procedure catalog, evidence and revision/validation lifecycle |
| Console | Existing model import, instance association, Boot & Recovery, Peripherals and Calibration Studio; shared UI not Tapo-specific clone |
| Operation/Somatic | Independent authority for any future motion, bounded action and stop behavior |
| Core/EVOL/Chronograf/Memory | Existing identities, historical/current applicability, time, evidence, and memory boundaries; no new authority |

Repository decision: continue evidence and commissioning plan in existing Labs draft #1, do not create or publish a new robot repository yet. A dedicated instance repository is a proposal, not an already created resource. The name rgd-tapo refers to the intended resident composition, not a new standard or a reusable adapter already implemented. Generalized ONVIF adapter placement must be agreed with owner modules; no second device reader.

## Commissioning sequence

1. **TAPO-INSTANCE-01A — Pi Host Recovery & Resident Baseline:** recover Wi-Fi and authenticated SSH, authorize Fedora using a distinct public key (retain Windows access), reserve DHCP addresses at router, confirm time and power status, Git state and existing installed packages. Use local console if SSH is unavailable. No reflash, unattended install, reboot, new network exposure, motion or continuous recording implied. Future optional private Tailscale access requires explicit enrollment. Review resource budget and software pins before installing resident services.
2. **01B — Canonical Body Profile & Instance Binding:** inspect existing canonical schemas and actual seed before generating anything. Separate model facts from physical instance and deployment secrets. Use exact owner-supported fields and existing model/import path, not a hand-authored alternate schema. Use actual body description and evidence; unknown geometry, masses, limits in radians, gear ratio, motor/encoder specs, datum and camera intrinsics remain unknown. Generic ONVIF ranges [-1,1] are normalized declared spaces, never radians, measured angles or safe joint limits. Retain the C220 model/firmware evidence and both declared axes, three profiles, one PTZ node, no declared zoom spaces, and observed low-stream 640x360 dimensions. Firmware and network bindings are instance-specific. A validated source tree is non-actuating; no default humanoid or unsupported seed facts may become hardware truth. Produce a reviewed, versioned profile bundle using existing check/boot/compile-spec and supported Console import, with explicit provenance/unknowns and a separate compatibility disposition.
3. **01C — Resident Read-only Runtime & Console Onboarding:** stage approved versioned modules on Pi, single ownership of camera acquisition and physical binding, private runtime credentials outside Git/profile/public report, least privilege and no public listening ports. Decide deployment paths and systemd service with owner review; no automatic restart of motion. Existing Console on its qualified host initially manages the instance through reviewed transport. ARM64 Pi resource/compatibility qualification required before considering full Console stack on Pi. Browser is a consumer, never direct raw ONVIF controller.
4. **01D — Guided Calibration Studio integration:** reconcile with CAL 01E.3A/B/C/D/E and existing Console 0.5 candidate. Use versioned registry and existing calibration sessions and evidence/revision boundaries. First user flow: import/select model, bind physical instance, discover/inspect capabilities, see missing data and applicable procedures, prepare session and independent reference, collect permitted evidence, estimate/validate, explicitly review/apply an authorized revision and view its applicability/history. No writable duplicate store. Resolve GetStatus in the owner adapter when needed; no live position fabricated. If native feedback is absent, external visual/metrology evidence can be proposed as independent evidence, not mislabeled encoder state. PTZ movement, stop validation, camera intrinsics, angle mapping, reference/datum, repeatability and uncertainty require distinct review and evidence. The offline catalog is not executable or a permission grant.
5. **01E — Controlled Physical Pilot:** only after owner-approved motion/stop and protection qualification, explicit operator presence, bounded test, informed privacy constraints, and no competing app automation. Demonstrate a verified observation/action/outcome loop before cognition, autonomy or memory.
6. **01F — Cognitive & Temporal Integration:** admitted observation refs, owner-pinned cognition/attention and Memory/Chronon after qualification, measured ARM64 resources and fail-closed remote compute. No autonomous movement or persistent image collection by default.

## Reuse references checked 2026-12-07

- [OpenRGD CLI guide](https://github.com/OpenRGD/openrgd/blob/main/CLI_GUIDE.md): canonical integrity, non-actuating grounding, static profile import/compile; seed compatibility is not verified by hash/check/boot.
- [Paky-01 instance boundary](https://github.com/italiarobotica/paky-01/blob/main/README.md): instance-specific facts and deployment/evidence, reusable acquisition and calibration owned upstream.
- [CAL #29](https://github.com/OpenRGD/rgd-calibration/pull/29) merged; [exact E.3A owner handoff](https://github.com/OpenRGD/rgd-calibration/blob/640616c40a7f8a1b8c93310ee6f9212feeb83e8e/docs/handoffs/CAL-SCHEMA-01E3A-TO-OWNERS.md) declares offline procedure metadata only; E.3D Studio/E physical pilot remain gated.
- [CAL #31](https://github.com/OpenRGD/rgd-calibration/pull/31) observed open at 863b840b9988523840ce7ac76beefdc3d4306dc2; actual native joint/encoder admission and positive physical reference gates HOLD.
- [Console #24](https://github.com/OpenRGD/rgd-console/pull/24) integrated draft observed at f33d5f195487ee1e9fcf3c9460b364bd4e72ea1d; existing model/instance and versioned passive CAL integration, not approval of live physical calibration or ARM64 support.
- [PERIPH #3](https://github.com/OpenRGD/rgd-periph/pull/3) observed draft at 47a27ab139922fe3dac774e8312cffa1a72a9f66; do not treat candidate authority/security tests as deployed capability.

## Immediate operator checkpoint

On the physical Pi's local console if Wi-Fi SSH remains unavailable: inspect `nmcli radio wifi`, `nmcli device status`, `nmcli -f NAME,TYPE,DEVICE,AUTOCONNECT connection show`, `ip -4 -br addr`, `systemctl is-active ssh`, `timedatectl`, `vcgencmd get_throttled`. If Wi-Fi is not associated, use NetworkManager's interactive `nmcli --ask device wifi connect` or activate the existing intended Wi-Fi connection; never paste credentials into public reports. Reserve current DHCP lease in router once identity/interface established. Retain initial Windows host-key identity and distinct Fedora public key. Report sanitized connection/health status before further deployment. Local endpoint details, serial numbers, credentials, personal imagery and exact lab location must not enter this public repository.

No new host action, service, runtime, Console change, profile generation, or merge has been performed by this document. Current physical GetStatus remains HOLD and all motor authority remains false.
