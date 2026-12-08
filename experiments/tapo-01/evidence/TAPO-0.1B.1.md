# TAPO-0.1B.1 — First Physical Observation

**Result:** PASS for the Fedora lab-host RTSP one-frame smoke test.  
**Evidence class:** OPERATOR_REPORTED (terminal output supplied by operator, not independently captured).  
**Host receipt time:** 2026-12-07T18:36:19.004475+00:00 (not camera capture time, not Chronograf).  
**Source baseline:** PR #1 head `eb843c709a1268786756d17d544f315fab233695`; operator checkout reported on the matching branch, exact local commit not independently measured.

| Check | Evidence |
| --- | --- |
| Python configuration tests | 3/3 PASS, reported on Fedora |
| PyAV | 19.0.2, operator install output |
| RTSP authentication and decode | frame_received |
| Stream | stream2 |
| Actual decoded dimensions | 640 x 360 |
| Camera model | Tapo C220, operator reported; ONVIF identity not yet verified |
| Raw frame persisted | false |
| Actuation | none |
| Chronon | not_integrated |

Initial authentication failure was resolved following local camera-account correction. No credential, endpoint, serial number, image or raw SOAP record is included here.

The Pi 4 bootstrap had previously passed on operator hardware, but its Wi-Fi/SSH recovery and equivalent physical RTSP decode remain unverified. Fedora remains a temporary experiment host; neither this test nor the new ONVIF discovery candidate admits a source into canonical Reality Ingress or PERIPH, grants motion authority, or establishes a time calibration.

## Next: TAPO-0.1B.2

An optional operator-led ONVIF lab probe (not a production adapter) uses the upstream `onvif-python==0.4.7` client in the existing isolated Python environment. Only device information, media profiles, PTZ nodes and PTZ configurations are requested by the probe. No raw SOAP, serials, endpoint URLs or profile tokens are intentionally emitted. Transitive dependency closure and firmware compatibility are not qualified yet.

```bash
python -m pip install 'onvif-python==0.4.7'
timeout 90s python scripts/onvif_probe.py --config ~/.config/openrgd/tapo-01.json
```

Discovery success means the device **declares** PTZ support, not that physical position, limits, movement or stopping have been verified. Hold actuation. Run locally on the trusted camera LAN only. If the result is partial or unverified, retain the redacted report and investigate before retrying with other libraries or commands.
