# TAPO-0.1B.2 — ONVIF Identity & Capability Discovery

**Disposition: PASS — operator-led Fedora read-only discovery, declared capability only.**
Evidence class: OPERATOR_REPORTED. Host receipt UTC: 2026-12-07T18:51:39.884604+00:00.
Candidate source head before receipt: `be96dd23bc258ef5b290dfcbd53a03b0c673fa9c`; exact operator checkout SHA was not supplied. Six offline tests ran; the terminal excerpt does not contain the final OK line. No failures are shown, but the explicit test-suite success marker is not independently established.

| Field | Reported value |
| --- | --- |
| Manufacturer | tp-link |
| Model | Tapo C220 |
| FirmwareVersion | 1.3.1 Build 260515 Rel.2411n |
| GetDeviceInformation | received |
| GetProfiles | 3, all with PTZ configuration |
| GetNodes | 1 |
| GetConfigurations | 1 |
| MaximumNumberOfPresets | 8 |
| HomeSupported | false |
| AbsolutePanTiltPositionSpace | PositionGenericSpace; x/y [-1,1] |
| RelativePanTiltTranslationSpace | TranslationGenericSpace; x/y [-1,1] |
| ContinuousPanTiltVelocitySpace | VelocityGenericSpace; x/y [-1,1] |
| Absolute/relative/continuous zoom spaces | empty |

All spaces above use the standard ONVIF PTZ URI prefix. They express device-declared normalized coordinates, not calibrated angles, physical joint limits, velocities in SI units, encoder truth or motion success. No serial, network endpoint, credentials, profile tokens or recordings are retained.

**Boundary:** no movement authorization, no Chronon or Chronograf integration, no canonical PERIPH enrollment or Reality Ingress admission. Temporary Fedora host; Raspberry Pi Wi-Fi recovery remains HOLD. Device identity is a reported make/model/firmware, not authenticated unique physical identity.

Next candidate: TAPO-0.1B.3, a finite GetStatus-only sampling test. Position, MoveStatus and device UTC are assessed separately; missing/unknown data is never substituted with zero, IDLE or host time. Subsequent motion experiments remain on HOLD pending review of feedback, configuration limits and bounded-stop behavior.
