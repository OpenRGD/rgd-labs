# Tapo C220 — partial nominal Foundation candidate v0.1.0

This is a non-actuating model candidate using existing OpenRGD v0.2 field
conventions, not a fully compliant seven-domain robot, issued physical identity,
HAL mapping, calibrated body, simulation model or motion authority. The model
kernel ID is a provisional local grounding identifier, not Core Life issuance.
The master meta-schema is copied from exact owner commit afe1a831b950a4e6560f0285a0103fc4eaa343b7 at staging;
the template manifest is intentionally unsealed.

## Provenance and unknowns

- 2026-12-07 operator-led Fedora ONVIF discovery: TP-Link / Tapo C220,
  firmware 1.3.1 Build 260515 Rel.2411n; one PTZ node; three profiles with PTZ;
  absolute, relative and continuous pan/tilt generic spaces, X/Y [-1,1].
  These are device-declared normalized spaces, not radians or safe limits.
  No native zoom space declared; up to eight presets, no Home support.
- 2026-12-08 operator-led Raspberry Pi RTSP smoke test: decoded stream2
  640 x 360. Stream dimensions are not an intrinsic/native sensor resolution.
- The three logical links, two REVOLUTE joints, semantic labels, generic CAMERA
  category and camera-to-head association are a proposed nominal abstraction
  of the declared pan/tilt/vision capabilities. They are not measured
  mechanical geometry, verified physical joint/actuator count or encoder truth.
- No joint origins, coordinate axes, zero/reference, sign, angular limits,
  velocity, torque, motor identity, transmission, mass, inertia, collision,
  intrinsics, extrinsics, FOV, latency bound or sensor timing is supplied.
  Omissions must stay unknown. No data copied from the BHL default seed.
- GetStatus: HOLD, no samples received in prior Fedora test. No inference
  that feedback is absent, no fabricated pose. Native PTZ limits and stop
  behavior are unqualified.
- Raspberry, firmware revision, RTSP profile, credentials and network binding
  are instance/deployment facts, not model-wide nominal values. No credentials,
  private endpoint or instance identity is embedded here.

The original lab evidence is kept at experiments/tapo-01/evidence/ in
OpenRGD/rgd-labs PR #1 (source c4cb47a040478d5fa2d877246a03aa4d25262627
for the exact tested probe code; later evidence-only records preserve results).
Physical evidence is operator-reported, not independently attested.

## Scope of verification

Only the two Foundation modules are selected. Required Operation and Agency
and other domains are intentionally not supplied; integrity and static
grounding checks must not be interpreted as full standard compliance or
runtime/physical admission. The Console may inspect a ZIP containing this
source tree, not infer physical calibration or ready state. No executable
motion, acquisition, memory or calibration policy is supplied. Continue with
owner review and independent reference measurements using existing CAL and
Console workflows.
