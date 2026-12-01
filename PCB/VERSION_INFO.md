# SPARKBOX LABS — V0.0.3

- Project: `SPARKBOX_LABS_ESP32_Relay3`; board label: **SB-REL3-PCB**.
- Current owner status: **Conditionally ready for bare-board prototype fabrication, pending manufacturer acceptance of the review archive and specified tolerances.** This does not authorize assembly, mains connection, or product use; no PCB has been built or bench-tested. The validation report describes the remaining intended-system and installation holds.
- Parent: V0.0.2. Enlarged only J7/J8/J9 finished holes to 1.20 mm (fabricator to hold ±0.05 mm). Updated dry-contact, detached USB and interface documentation. No changes to copper routing, placement or GPIOs.
- Board: 100.00 × 100.00 mm, two copper layers, 1.6 mm FR-4 nominal, six isolation slots, four M3 holes. Exact SPARKBOX LABS front branding and original antenna keep-out retained.
- Validation: native KiCad 10.0.8 ERC and DRC with all severities and schematic parity: zero findings, zero unconnected, no ignored categories. CAM read-back: 211 plated and 4 unplated holes and all 10 archive members matched.
- Gerber/drill ZIP (review only): `Gerber_Manufacturing/SPARKBOX_LABS_ESP32_Relay3_V0.0.3_GERBERS_AND_DRILLS_REVIEW_ONLY.zip`. SHA-256: `b0abf39e9d7afd0883f59d8ebafc6b1dfe2895e282d807e83614a0d6e3021a5f`. Obtain manufacturer acceptance before bare-board prototype ordering.
- Power: approximately 805 mA at the characterized Wi-Fi peak, 961 mA conservative allocation; retain the 1 A HLK-5M05 pending rail and thermal measurements.
- Critical missing input: exact external contactor/relay coil part number(s), supply/duty, approved suppression and protection. PZEM V4 OEM pinout checked; test delivered TTL levels. No 230 VAC inductive contact rating inferred.
- History: the original V0.0.1 and V0.0.2 versions were backed up by their own numbers before editing. Current_Version is the working copy; Version_History/V0.0.3 is its frozen snapshot.
