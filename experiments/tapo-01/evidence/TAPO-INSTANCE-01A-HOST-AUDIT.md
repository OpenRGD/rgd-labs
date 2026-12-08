# TAPO-INSTANCE-01A — Pi host recovery audit

**Date:** 2026-12-08. **Evidence class:** OPERATOR_REPORTED, supplied terminal output; not an independently captured host attestation.

**Disposition:** current Pi host recovery and basic health PASS. Full resident commissioning remains OPEN; Wi-Fi reboot recovery, DHCP reservation, updated exact-source tests and Pi-side camera authentication/decode remain outstanding.

## Recorded host observations

| Check | Operator-reported result |
| --- | --- |
| Platform | Raspberry Pi 4 Model B, 4 GB (reported hardware) |
| OS | Debian 13 (trixie), aarch64 |
| Kernel | 6.18.60+rpt-rpi-v8 |
| Uptime | 17 h 07 min |
| Memory | 3.7 GiB total; 3.5 GiB available |
| Swap | 2.0 GiB; 0 B used |
| Root filesystem | 115 GiB total; 105 GiB available; 5% used |
| Power / temperature | get_throttled 0x0; 47.2 C at receipt |
| Network | Wi-Fi connected; configured connection autoconnect yes |
| Pi-to-camera ICMP | 3/3 received, 0% loss in finite test |
| SSH | Windows and Fedora access reported successful; host key matched prior known host during Fedora onboarding |
| Time | Europe/Rome; NTP active; synchronized yes; RTC n/a |
| Python | 3.13.5 |
| PyAV | 14.2.0, available via system interpreter |
| Local checkout | feat/tapo01-pi4-readonly-bootstrap at eb843c709a1268786756d17d544f315fab233695 |
| Git worktree | Untracked Python bytecode-cache directories only |
| Local camera account config | Missing at audit |

The first ICMP reply was slower than the following two; three samples do not establish an operational network deadline or long-term resilience. Autoconnect configuration is not proof of reconnection across reboots. The power and temperature check is an instantaneous/boot-history check, not a loaded soak. NTP synchronization is not Chronograf qualification.

The known-good RTSP credential configuration remains on the operator's Fedora workstation. No credential, IP address, MAC address, Wi-Fi name, machine ID, host key material or personal imagery is retained here. The Fedora and Pi PyAV versions are distinct; successful Fedora RTSP decode is not Pi-side compatibility evidence.

## Next bounded acceptance

1. Preserve existing checkout and fast-forward only to the reviewed Labs candidate. Ignore generated Python caches; do not delete/reclone the repository.
2. Run the existing 13 offline tests under the Pi system interpreter, record exact checked-out commit and explicit test result.
3. Privately transfer the already working camera account configuration over authenticated SSH, without showing its contents or overwriting an existing file. Directory mode 0700, file mode 0600; credentials remain outside Git.
4. Run existing preflight with the private camera config and the finite one-frame RTSP probe, record actual port and decode results, and recheck throttling. No additional video reader, dependency upgrade, service or recording needed for this test.
5. Qualify ONVIF client on the Pi separately, retaining the existing discovery evidence and B.3 GetStatus HOLD. Review the canonical body profile and owner integration before persistent service deployment. Reboot/DHCP resilience is a separate remaining host gate; no motion.

No resident rgd-tapo application, RGD profile, calibrated parameter, canonical observation/Chronon, installed owner module or physical action has been admitted by this audit. No host configuration was changed by this record. Keep the existing Labs PR in draft. See [commissioning plan](../TAPO-INSTANCE-01-COMMISSIONING.md).
