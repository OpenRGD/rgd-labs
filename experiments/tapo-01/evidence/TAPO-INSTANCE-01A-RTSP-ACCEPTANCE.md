# TAPO-INSTANCE-01A — Pi-side RTSP and exact-source acceptance

Date: 2026-12-08. Evidence class: OPERATOR_REPORTED (terminal output supplied).
**PASS: current host, exact-source offline suite and finite authenticated
RTSP frame decode on Raspberry Pi.** This is a lab acceptance only, not a
resident production deployment.

- Source checkout: c4cb47a040478d5fa2d877246a03aa4d25262627; fast-forward from eb843c7; clean Git status.
- System interpreter: Python 3.13.5 / system PyAV 14.2.0 (previous audit).
- Offline tests: 13/13, all methods ok; final OK, elapsed 0.013 s.
- Preflight: pass; aarch64; 3796 MiB RAM; 104.5 GiB free; Debian trixie;
  ffmpeg and PyAV present; private local config present; TCP 554/2020 true.
- RTSP: frame_received, stream2, 640 x 360, host receipt UTC
  2026-12-08T13:04:37.186662+00:00; raw_frame_persisted false;
  actuation none; chronon not_integrated.
- After test: throttled=0x0, 49.6 C. No sustained-load qualification.

ONVIF discovery was previously accepted on Fedora only. An open TCP port is
not an ONVIF application/ARM64 client acceptance. GetStatus remains HOLD.
Wi-Fi reboot recovery and router DHCP reservation remain OPEN, independently
of this successful finite test. Time is host receipt, not Chronograf.
No camera secrets, addresses, identifiers or frame bytes are published.

Next: partial nominal Foundation profile candidate (01B.1), exact owner
toolchain staging and static validation, then existing Console import review.
No service installation, physical motion or canonical instance admission.
