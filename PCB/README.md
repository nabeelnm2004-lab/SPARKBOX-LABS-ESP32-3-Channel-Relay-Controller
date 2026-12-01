# SPARKBOX LABS — Three-Channel ESP32 Relay PCB (`SB-REL3-PCB`)

> **Owner status: V0.0.3 is conditionally ready for bare-board prototype fabrication, pending manufacturer acceptance of the review archive and specified tolerances.** This does not authorize component assembly, mains connection, or product use. No PCB has been built or bench-tested. The [PCB_VALIDATION_REPORT.md](PCB_VALIDATION_REPORT.md) documents the remaining system-level and installation holds for the intended contactor controller.

---

## Preview

| Top View | Bottom View | 3D Assembly |
|---|---|---|
| ![PCB Top](Screenshots/Top_V0.0.3.png) | ![PCB Bottom](Screenshots/Bottom_V0.0.3.png) | ![PCB Assembly](Screenshots/Assembly_V0.0.3.png) |

---

## Files in V0.0.3

- **Editable KiCad project:** [KiCad_Project/SPARKBOX_LABS_ESP32_Relay3.kicad_pro](KiCad_Project/SPARKBOX_LABS_ESP32_Relay3.kicad_pro) (includes schematic, PCB, design rules, and local symbol/footprint libraries `REL3_Qualified.kicad_sym`, `SPARKBOX_REL3.pretty/`, `Connector_SPARKBOX.pretty/`).
- **Gerber & drill archive:** [Gerber_Manufacturing/SPARKBOX_LABS_ESP32_Relay3_V0.0.3_GERBERS_AND_DRILLS_REVIEW_ONLY.zip](Gerber_Manufacturing/SPARKBOX_LABS_ESP32_Relay3_V0.0.3_GERBERS_AND_DRILLS_REVIEW_ONLY.zip) (SHA-256: `b0abf39e9d7afd0883f59d8ebafc6b1dfe2895e282d807e83614a0d6e3021a5f`). Ask the manufacturer to review and accept this archive, including the finished-hole and routed-slot requirements, before ordering. The BOM, PDFs, and STEP file are not fabrication artwork.
- **Bills of Materials:** [BOM/BOM_V0.0.3.csv](BOM/BOM_V0.0.3.csv) (board parts) and [BOM/External_items_V0.0.3.csv](BOM/External_items_V0.0.3.csv) (external modules & unselected contactor items).
- **Drawings & references:** [Documentation/Schematic_V0.0.3.pdf](Documentation/Schematic_V0.0.3.pdf), [Documentation/PCB_Layout_V0.0.3.pdf](Documentation/PCB_Layout_V0.0.3.pdf), and [Documentation/References.md](Documentation/References.md). *(Third-party manufacturer datasheet PDFs are not redistributed in this repository; see `References.md` for official vendor links.)*
- **3D reference STEP:** [STEP_Model/Relay3_V0.0.3.step](STEP_Model/Relay3_V0.0.3.step) *(omits the SW1 body, plug-in DevKit, fuse insert, and external modules; do not use alone for lid clearance or connector access).*
- **Validation reports & manifest:** [PCB_VALIDATION_REPORT.md](PCB_VALIDATION_REPORT.md), [Validation_Reports/ERC_V0.0.3.rpt](Validation_Reports/ERC_V0.0.3.rpt), [Validation_Reports/DRC_V0.0.3.rpt](Validation_Reports/DRC_V0.0.3.rpt), [Validation_Reports/CAM_verification_V0.0.3.json](Validation_Reports/CAM_verification_V0.0.3.json), [Validation_Reports/Geometry_comparison_V0.0.3.json](Validation_Reports/Geometry_comparison_V0.0.3.json), [VERSION_INFO.md](VERSION_INFO.md), [FILE_INDEX.md](FILE_INDEX.md), and [REVISION_MANIFEST_SHA256.json](REVISION_MANIFEST_SHA256.json).

---

## Use, Wiring, and Safety Notes

- **Detached USB programming only:** Disconnect all external supplies (including separately powered load/contact circuits) and remove the ESP32-WROOM DevKitC V4 from sockets J2/J3 before attaching USB. Do not connect USB while the module is installed on the carrier.
- **Secondary switch only:** `SW1` switches the secondary 5 V rail, not mains isolation. When mains is applied to `J1` with `SW1` off, the input terminals, fuse/MOV, HLK primary, and raw 5 V input remain energized.
- **Dry-contact relay outputs:** `K1`–`K3` Form C contacts route exclusively to `J4`–`J6` (`NC`, `COM`, `NO` top-to-bottom / pins 3, 2, 1) to control **external, separately powered contactor/relay coils**, not direct appliances. `F1` and onboard flyback diodes `D1`–`D3` do not protect or suppress external coils. Do not connect an external coil until its make/break ratings, suppression, and external protection are verified.
- **Peripheral headers (`J7`–`J9`, dual 2×4, each signal on a pair of pins):**
  - `J7` (5 V I²C Display): `GND`, `5V`, `SDA`, `SCL`
  - `J8` (3.3 V I²C RTC): `SCL`, `SDA`, `3V3`, `GND`
  - `J9` (PZEM-004T V4 TTL): `5V`, `meter RX`, `meter TX`, `GND` *(wire by signal name; never route AC or CT wiring to `J9`)*
- **Assembly polarity:** Observe diode cathode bands (`D1`–`D5`), `C1` positive polarity, `U1`–`U3` pin 1, and `Q1`–`Q6` flat sides. Install low-profile parts beneath the DevKit before soldering `J2`/`J3` sockets. Use the specified factory-joggled `ZVN4424ASTZ` MOSFET.

---

## Bare-Board Prototype Fabricator Requirements

This is a conditional prototype release only. Obtain the manufacturer's acceptance before ordering. It does not release the assembled controller for mains connection or use.

- **Stackup & size:** 2 copper layers, 1.6 mm nominal FR-4, 1 oz copper per layer, 100.00 × 100.00 mm outline.
- **Slots & drills:** Six 1.0 × 11.0 mm routed isolation slots on `Edge.Cuts`; 211 plated + 4 unplated (3.2 mm M3 mounting) holes.
- **Module headers (`J7`, `J8`, `J9`):** 24 holes with **1.20 ± 0.05 mm finished plated diameter** — confirm tolerance in writing with the PCB fabricator and inspect all six slots and both `.drl` files in the CAM preview.
- No load, safety, or regulatory certification is claimed.
