# VERSION_INFO — SB-REL3-ENC

| Field | Value |
|---|---|
| Version | V0.0.1 |
| Date | 2026-12-01 |
| Enclosure label | SB-REL3-ENC (engraved on the rear face with the version) |
| Brand | SPARKBOX LABS (engraved on the front) |
| For PCB | SPARKBOX_LABS_ESP32_Relay3 V0.0.3 (label SB-REL3-PCB) |
| Validation status | CAD checks PASS. Module sizes UNVERIFIED. No physical test |
| Decision | NOT READY — REQUIRED CORRECTIONS LISTED |

## Changes in V0.0.1

First release.

- Two-part enclosure: body and lid, 134.8 × 148.8 × 49.5 mm.
- PCB on four M3 standoffs. PZEM-004T in a bay above the PCB. LCD and RTC on the lid.
- Four light pipes, one switch plunger, five cable entries with cable-tie strain relief.
- Two keyholes and one locking screw for the wall.
- Three test-fit gauges.

## Open items

1. Ten measurements listed in the validation report, section 6.
2. PZEM voltage tap from the AC input is not planned on PCB V0.0.3.
3. Wall drilling sheet is a supplementary template, not a native Fusion drawing sheet.
4. Thermal behaviour not tested.

## Rules for the next revision

Before any change: copy `Current_Version` to `Backups/V0.0.1/`. Put the new revision in `Current_Version` and a full copy in `Version_History/V0.0.2/`. Never overwrite an older version.
