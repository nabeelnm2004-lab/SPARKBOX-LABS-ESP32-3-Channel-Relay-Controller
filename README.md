# SPARKBOX LABS — ESP32 3-Channel Relay Controller

[![License: CERN-OHL-S-2.0](https://img.shields.io/badge/License-CERN--OHL--S--2.0-blue)](LICENSE)
![PCB revision](https://img.shields.io/badge/PCB-V0.0.3-blue)
![Enclosure revision](https://img.shields.io/badge/Enclosure-V0.0.1-green)
[![KiCad](https://img.shields.io/badge/EDA-KiCad-blue?logo=kicad)](https://www.kicad.org/)
[![Fusion 360](https://img.shields.io/badge/CAD-Fusion%20360-orange)](https://www.autodesk.com/products/fusion-360/)
[![ESP32](https://img.shields.io/badge/MCU-ESP32-E7352C?logo=espressif)](https://www.espressif.com/en/products/socs/esp32)

> **Prototype status:** PCB V0.0.3 is conditionally ready for **bare-board prototype fabrication only**, pending the PCB manufacturer's acceptance of the review package and specified tolerances. This is not production approval and does not authorize assembly, mains connection, or operation. The enclosure has passed the reported CAD checks but still requires physical component-fit verification; no enclosure has been printed or assembled.

---

## Project Overview

The **SPARKBOX LABS ESP32 3-Channel Relay Controller** is a modular, wall-mountable 3-channel relay controller built around a removable **ESP32-WROOM DevKitC V4**. It is designed to switch **external, separately powered contactor or power-relay coils** via three isolated dry-contact SPDT relay outputs while integrating an **AC energy monitor (PZEM-004T 100 A with external CT)**, a **16×2 I²C LCD**, and a **DS3231 real-time clock (RTC)** inside a custom 3D-printable PETG enclosure.

This repository combines both hardware design packages under one unified structure:

- **PCB (`SB-REL3-PCB`):** [PCB/](PCB/) — Current revision **V0.0.3** (KiCad 10.0.8)
- **Enclosure (`SB-REL3-ENC`):** [Enclosure/](Enclosure/) — Current revision **V0.0.1** (Autodesk Fusion)

---

## Preview

| PCB Top (`V0.0.3`) | PCB 3D Assembly (`V0.0.3`) |
|---|---|
| ![PCB Top View](PCB/Screenshots/Top_V0.0.3.png) | ![PCB Assembly View](PCB/Screenshots/Assembly_V0.0.3.png) |

| Enclosure Isometric (`V0.0.1`) | Enclosure Exploded (`V0.0.1`) |
|---|---|
| ![Enclosure Isometric View](Enclosure/Screenshots/SPARKBOX_LABS_REL3_Enclosure_V0.0.1_Iso.png) | ![Enclosure Exploded View](Enclosure/Screenshots/SPARKBOX_LABS_REL3_Enclosure_V0.0.1_Exploded.png) |

---

## Current Revision Numbers & Status

| Subsystem | Label | Revision | Date | Status |
|---|---|---|---|---|
| **PCB** | `SB-REL3-PCB` | **V0.0.3** | 2026-11-29 | **CONDITIONAL BARE-BOARD PROTOTYPE ONLY** — pending manufacturer's acceptance; KiCad 10.0.8 ERC/DRC and CAM checks reported as passing. No assembled product or mains-use approval. |
| **Enclosure** | `SB-REL3-ENC` | **V0.0.1** | 2026-12-01 | **CAD CHECKS PASS; PHYSICAL FIT VERIFICATION REQUIRED** — Fusion interference and STL mesh checks pass; actual LCD, RTC, PZEM, and insert fit remains unverified. |

---

## Main Hardware Specifications

- **Controller:** Removable 38-pin ESP32-WROOM DevKitC V4 (25.40 mm row spacing, Samtec `SSW-119-01-T-S` sockets); **detached USB programming only**.
- **Power Supply & Input Protection:** Hi-Link `HLK-5M05` 5 V / 1 A AC-DC module (`PS1`), Littelfuse `560` TR5 fuse holder (`F1`, candidate `T1A 250 V` insert), TDK EPCOS `10D561K` MOV (`RV1`), Littelfuse `P6KE6.8A` TVS (`D4`), `1N5819` Schottky (`D5`), Panasonic FR `220 µF / 16 V` bulk capacitor (`C1`), and CW `GPTS203211B` latching secondary power switch (`SW1`).
- **Power Budget (Characterization / Allocation):** ~805 mA Wi-Fi TX peak operating estimate; ~961 mA conservative allocation across all three coils energized, 5 V LCD allowance (50 mA), RTC reserve (5 mA), and PZEM TTL reserve (20 mA) against the 1,000 mA HLK-5M05 rating.
- **Relay Outputs:** 3 × Songle `SRD-05VDC-SL-C` SPDT relays (`K1`–`K3`) driven by Sharp `PC817X2NSZ9F` optocouplers (`U1`–`U3`) and Diodes Inc. `ZVN4424ASTZ` logic-level NMOS (`Q1`–`Q3`) with `1N4007` coil flyback diodes (`D1`–`D3`). Outputs terminate at Phoenix Contact `1715734` 3-pin 5.08 mm screw blocks (`J4`–`J6`: `NC`, `COM`, `NO` top-to-bottom).
- **Relay Contact Reference (Published Songle Limits):** 7 A @ 240 VAC resistive, 3 A @ 120 VAC inductive, 3 A @ 28 VDC inductive *(no 230 VAC AC-15/DC-13 pilot-duty approval claimed)*.
- **Peripheral Headers (`J7`–`J9`, Würth `61300821121`, 2×4 2.54 mm, 1.20 ± 0.05 mm finished holes):**
  - `J7` — 5 V I²C Display (16×2 LCD w/ PCF8574 backpack) via `ZVN4424ASTZ` level shifters (`Q5`, `Q6`)
  - `J8` — 3.3 V I²C RTC (DS3231 breakout, address `0x68`)
  - `J9` — 5 V PZEM-004T V4 TTL UART (`GPIO17` TX via `BC337-40` `Q4`, `GPIO16` RX via `10 kΩ / 18 kΩ` divider `R24`/`R25`)
- **PCB Dimensions & Construction:** 100.00 × 100.00 mm, 2-layer 1.6 mm FR-4, 1 oz copper, six 1.0 × 11.0 mm routed isolation slots, 4 × M3 (`Ø3.2 mm` NPTH) mounting holes at 92 × 88 mm pitch; configured KiCad rules of 3.5 mm mains-to-control clearance, 6 mm creepage, and 1 mm mains-to-edge/slot spacing.
- **Enclosure Dimensions & Material:** 134.8 × 148.8 × 49.5 mm (52.5 mm over power button), 130.0 × 144.0 × 43.5 mm internal cavity, PETG (FDM, 0.4 mm nozzle, 0.2 mm layer height, support-free); solid mass 252.5 g (~170–200 g at 25% infill).

---

## Project Features

- Isolated 3-channel dry-contact relay outputs intended for external contactors/power relays.
- Onboard 5 V AC-DC supply with surge varistor, secondary TVS clamping, and latching front-panel power switch (secondary 5 V rail only).
- Hardware I²C voltage-level shifting (3.3 V ↔ 5 V) separating the 3.3 V DS3231 RTC from the 5 V PCF8574 LCD.
- Dedicated TTL UART stage for external PZEM-004T 100 A energy monitoring.
- Clear front-panel light pipes (`CH1`, `CH2`, `CH3`, `PWR`) and captive switch plunger (`ON/OFF`).
- Tool-accessible removable ESP32 DevKitC V4 when the lid is removed (lid carries the LCD and RTC, leaving unobstructed access above the DevKit).
- Support-free 3D-printable PETG enclosure with brass heat-set inserts, 5 right-side cable entries with cable-tie strain-relief pedestals, keyhole wall mounting, and 3 test-fit verification gauges.

---

## System Architecture

```mermaid
flowchart LR
    AC["AC input J1"] --> PROTECT["F1 holder + RV1 MOV"]
    PROTECT --> PSU["HLK-5M05 supply"]
    PSU --> RAIL["5 V rail: D5, C1, D4, SW1"]
    RAIL --> ESP["Removable ESP32 DevKit"]
    ESP -->|"GPIO25/26/27"| DRIVERS["PC817 + MOSFET drivers"]
    DRIVERS --> COILS["K1–K3 relay coils"]
    COILS --> CONTACTS["K1–K3 dry contacts: J4–J6"]
    CONTACTS --> EXTCOILS["External separately powered coils"]
    ESP <-->|"J9 UART, GPIO16/17"| PZEM["PZEM-004T TTL"]
    PZEM -. "external voltage tap and CT" .-> MEASURE["AC measurement circuit"]
    ESP <-->|"J7, 5 V I²C via level shifters"| LCD["16×2 LCD"]
    ESP <-->|"J8, 3.3 V I²C"| RTC["DS3231 RTC"]
```

---

## Repository Folder Structure

```text
SPARKBOX-LABS-ESP32-3-Channel-Relay-Controller/
├── .gitignore
├── COPYRIGHT.md
├── LICENSE
├── README.md
├── THIRD_PARTY_NOTICES.md
├── assets/
│   └── social-preview.png
├── PCB/                                                # PCB V0.0.3 (SB-REL3-PCB)
│   ├── README.md
│   ├── VERSION_INFO.md
│   ├── FILE_INDEX.md
│   ├── REVISION_MANIFEST_SHA256.json
│   ├── PCB_VALIDATION_REPORT.md
│   ├── KiCad_Project/
│   │   ├── SPARKBOX_LABS_ESP32_Relay3.kicad_pro
│   │   ├── SPARKBOX_LABS_ESP32_Relay3.kicad_sch
│   │   ├── SPARKBOX_LABS_ESP32_Relay3.kicad_pcb
│   │   ├── SPARKBOX_LABS_ESP32_Relay3.kicad_dru
│   │   ├── REL3_Qualified.kicad_sym
│   │   ├── sym-lib-table
│   │   ├── fp-lib-table
│   │   ├── Connector_SPARKBOX.pretty/
│   │   └── SPARKBOX_REL3.pretty/
│   ├── Gerber_Manufacturing/
│   │   ├── SPARKBOX_LABS_ESP32_Relay3_V0.0.3_GERBERS_AND_DRILLS_REVIEW_ONLY.zip
│   ├── STEP_Model/
│   │   └── Relay3_V0.0.3.step
│   ├── BOM/
│   │   ├── BOM_V0.0.3.csv
│   │   └── External_items_V0.0.3.csv
│   ├── Documentation/
│   │   ├── Schematic_V0.0.3.pdf
│   │   ├── PCB_Layout_V0.0.3.pdf
│   │   └── References.md
│   ├── Screenshots/
│   └── Validation_Reports/
└── Enclosure/                                          # Enclosure V0.0.1 (SB-REL3-ENC)
    ├── README.md
    ├── VERSION_INFO.md
    ├── FILE_INDEX.md
    ├── REVISION_MANIFEST_SHA256.json
    ├── SPARKBOX_LABS_REL3_Enclosure_Mechanical_Validation_Report_V0.0.1.md
    ├── Fusion_Source/
    │   ├── SPARKBOX_LABS_REL3_Enclosure_V0.0.1.f3d
    │   └── Build_Scripts/
    ├── STEP/
    ├── STL_Print_Files/
    ├── Test_Fit_Gauges/
    ├── Drawings/
    ├── BOM/
    ├── Documentation/
    └── Screenshots/
```

---

## Opening the Editable Design Files

### KiCad Project (`V0.0.3`)

1. Install **KiCad 10.0** (verified with KiCad `10.0.8`).
2. Open [PCB/KiCad_Project/SPARKBOX_LABS_ESP32_Relay3.kicad_pro](PCB/KiCad_Project/SPARKBOX_LABS_ESP32_Relay3.kicad_pro).
3. Keep `sym-lib-table`, `fp-lib-table`, `REL3_Qualified.kicad_sym`, `Connector_SPARKBOX.pretty/`, and `SPARKBOX_REL3.pretty/` inside `PCB/KiCad_Project/`—all custom libraries use relative `${KIPRJMOD}` paths, and standard 3D models use `${KICAD10_3DMODEL_DIR}`.

### Autodesk Fusion Design (`V0.0.1`)

1. Open **Autodesk Fusion**.
2. Go to `File → Open → Open from my computer` and select [Enclosure/Fusion_Source/SPARKBOX_LABS_REL3_Enclosure_V0.0.1.f3d](Enclosure/Fusion_Source/SPARKBOX_LABS_REL3_Enclosure_V0.0.1.f3d).
3. To adjust enclosure dimensions, use `Modify → Change Parameters` (151 named parameters; parameters marked `UNVERIFIED` correspond to third-party module dimensions pending physical measurement). The scripts in [Enclosure/Fusion_Source/Build_Scripts/](Enclosure/Fusion_Source/Build_Scripts/) are reference-only records of the original timeline generation.

---

## Manufacturing & Printing Instructions

### PCB Bare-Board Prototype Fabrication (Conditional)

> **Important:** The owner has authorized conditional bare-board prototype fabrication, subject to the PCB manufacturer's explicit acceptance of the review archive, finished-hole tolerance, and routed slots. The archive is named `REVIEW_ONLY`; this conditional status does **not** approve assembly, mains testing, production, or any safety certification. The detailed [PCB validation report](PCB/PCB_VALIDATION_REPORT.md) records remaining system-level and installation holds.

- Archive: [Download the Gerber and drill ZIP](PCB/Gerber_Manufacturing/SPARKBOX_LABS_ESP32_Relay3_V0.0.3_GERBERS_AND_DRILLS_REVIEW_ONLY.zip) (SHA-256: `b0abf39e9d7afd0883f59d8ebafc6b1dfe2895e282d807e83614a0d6e3021a5f`).
- Board specs: 2 layers, 1.6 mm FR-4, 1 oz copper, 100.00 × 100.00 mm, six 1.0 mm routed isolation slots in `Edge.Cuts`.
- Before ordering, obtain manufacturer acceptance in writing; specify **1.20 ± 0.05 mm finished plated hole diameter** for the 24 holes on `J7`, `J8`, and `J9`, and verify both plated (`-PTH.drl`) and unplated (`-NPTH.drl`) drill files in the CAM preview.

### Enclosure 3D Printing (`Test Gauges First`)

> **Important:** Do not print the main body and lid until you print and verify the three test-fit gauges against your actual modules.

1. Print the three gauges in [Enclosure/Test_Fit_Gauges/](Enclosure/Test_Fit_Gauges/) (`Gauge_A_Inserts_and_Bores`, `Gauge_B_LCD_Mount`, `Gauge_C_PZEM_RTC_Pockets`).
2. Verify the 10 module/insert measurements listed in Section 6 of the [Mechanical Validation Report](Enclosure/SPARKBOX_LABS_REL3_Enclosure_Mechanical_Validation_Report_V0.0.1.md).
3. Follow the PETG slicer profile (0.4 mm nozzle, 0.2 mm layer height, 4 perimeters, 25% gyroid infill, 100% infill on light pipes/plunger/clamps, no supports) in [Enclosure/Documentation/SPARKBOX_LABS_REL3_Print_Settings_V0.0.1.md](Enclosure/Documentation/SPARKBOX_LABS_REL3_Print_Settings_V0.0.1.md). All STLs in [Enclosure/STL_Print_Files/](Enclosure/STL_Print_Files/) are already pre-oriented for printing.

---

## Bill of Materials & Documentation Links

- **PCB README:** [PCB/README.md](PCB/README.md)
- **PCB Component BOM:** [PCB/BOM/BOM_V0.0.3.csv](PCB/BOM/BOM_V0.0.3.csv)
- **PCB External Items List:** [PCB/BOM/External_items_V0.0.3.csv](PCB/BOM/External_items_V0.0.3.csv)
- **PCB Schematic PDF:** [PCB/Documentation/Schematic_V0.0.3.pdf](PCB/Documentation/Schematic_V0.0.3.pdf)
- **PCB Layout PDF:** [PCB/Documentation/PCB_Layout_V0.0.3.pdf](PCB/Documentation/PCB_Layout_V0.0.3.pdf)
- **Component Datasheet References:** [PCB/Documentation/References.md](PCB/Documentation/References.md)
- **Enclosure README:** [Enclosure/README.md](Enclosure/README.md)
- **Enclosure Mechanical BOM:** [Enclosure/BOM/SPARKBOX_LABS_REL3_Enclosure_Mechanical_BOM_V0.0.1.csv](Enclosure/BOM/SPARKBOX_LABS_REL3_Enclosure_Mechanical_BOM_V0.0.1.csv)
- **Enclosure Assembly Instructions:** [Enclosure/Documentation/SPARKBOX_LABS_REL3_Assembly_Instructions_V0.0.1.md](Enclosure/Documentation/SPARKBOX_LABS_REL3_Assembly_Instructions_V0.0.1.md)
- **Enclosure Print Settings:** [Enclosure/Documentation/SPARKBOX_LABS_REL3_Print_Settings_V0.0.1.md](Enclosure/Documentation/SPARKBOX_LABS_REL3_Print_Settings_V0.0.1.md)
- **Enclosure Drawings (A3 PDF):** [Enclosure/Drawings/SPARKBOX_LABS_REL3_Enclosure_Drawings_V0.0.1.pdf](Enclosure/Drawings/SPARKBOX_LABS_REL3_Enclosure_Drawings_V0.0.1.pdf)
- **1:1 Wall Drilling Template (Supplementary):** [Enclosure/Drawings/SPARKBOX_LABS_REL3_Wall_Drilling_Template_1to1_SUPPLEMENTARY_V0.0.1.pdf](Enclosure/Drawings/SPARKBOX_LABS_REL3_Wall_Drilling_Template_1to1_SUPPLEMENTARY_V0.0.1.pdf)

### Direct CAD and manufacturing downloads

- **KiCad native project:** [Project file](PCB/KiCad_Project/SPARKBOX_LABS_ESP32_Relay3.kicad_pro) · [Schematic](PCB/KiCad_Project/SPARKBOX_LABS_ESP32_Relay3.kicad_sch) · [PCB layout](PCB/KiCad_Project/SPARKBOX_LABS_ESP32_Relay3.kicad_pcb)
- **Gerber/drill archive:** [PCB V0.0.3 review ZIP](PCB/Gerber_Manufacturing/SPARKBOX_LABS_ESP32_Relay3_V0.0.3_GERBERS_AND_DRILLS_REVIEW_ONLY.zip)
- **PCB outputs:** [PCB BOM](PCB/BOM/BOM_V0.0.3.csv) · [External-items BOM](PCB/BOM/External_items_V0.0.3.csv) · [PCB STEP model](PCB/STEP_Model/Relay3_V0.0.3.step)
- **Fusion native design:** [Enclosure V0.0.1 F3D](Enclosure/Fusion_Source/SPARKBOX_LABS_REL3_Enclosure_V0.0.1.f3d)
- **Enclosure print files:** [Body STL](Enclosure/STL_Print_Files/SPARKBOX_LABS_REL3_Enclosure_Body_V0.0.1.stl) · [Lid STL](Enclosure/STL_Print_Files/SPARKBOX_LABS_REL3_Enclosure_Lid_V0.0.1.stl) · [Light pipes STL](Enclosure/STL_Print_Files/SPARKBOX_LABS_REL3_Light_Pipe_x4_CLEAR_V0.0.1.stl) · [Switch plunger STL](Enclosure/STL_Print_Files/SPARKBOX_LABS_REL3_Switch_Plunger_V0.0.1.stl) · [RTC bracket STL](Enclosure/STL_Print_Files/SPARKBOX_LABS_REL3_RTC_Bracket_V0.0.1.stl) · [PZEM clamps STL](Enclosure/STL_Print_Files/SPARKBOX_LABS_REL3_PZEM_Clamp_x2_V0.0.1.stl) · [Test-fit gauges](Enclosure/Test_Fit_Gauges/)
- **Enclosure STEP files:** [Complete assembly](Enclosure/STEP/SPARKBOX_LABS_REL3_Enclosure_Assembly_V0.0.1.step) · [Body](Enclosure/STEP/SPARKBOX_LABS_REL3_Enclosure_Body_V0.0.1.step) · [Lid](Enclosure/STEP/SPARKBOX_LABS_REL3_Enclosure_Lid_V0.0.1.step)
- **Enclosure BOM:** [Mechanical BOM](Enclosure/BOM/SPARKBOX_LABS_REL3_Enclosure_Mechanical_BOM_V0.0.1.csv)

---

## Current Validation & Prototype Status

- **PCB (`V0.0.3`):** [PCB/PCB_VALIDATION_REPORT.md](PCB/PCB_VALIDATION_REPORT.md)
  - KiCad 10.0.8 ERC: **0 errors, 0 warnings**, no ignored checks ([ERC_V0.0.3.rpt](PCB/Validation_Reports/ERC_V0.0.3.rpt)).
  - KiCad 10.0.8 DRC: **0 violations, 0 unconnected pads, 0 footprint errors, 0 schematic parity issues** ([DRC_V0.0.3.rpt](PCB/Validation_Reports/DRC_V0.0.3.rpt)).
  - CAM verification: 10/10 Gerber & drill files and 211 PTH + 4 NPTH holes verified against native PCB ([CAM_verification_V0.0.3.json](PCB/Validation_Reports/CAM_verification_V0.0.3.json)).
  - Bare-board prototype fabrication is conditional on manufacturer acceptance; no PCB has been ordered, assembled, or bench-tested.
- **Enclosure (`V0.0.1`):** [Enclosure/SPARKBOX_LABS_REL3_Enclosure_Mechanical_Validation_Report_V0.0.1.md](Enclosure/SPARKBOX_LABS_REL3_Enclosure_Mechanical_Validation_Report_V0.0.1.md)
  - Fusion interference check across 89 bodies: **0 enclosure/PCB/module collisions**.
  - Parametric rebuild test: 162 timeline items, 0 errors/warnings; 8-parameter variation test passed.
  - STL mesh integrity: **9 of 9 STL files closed and manifold** (0 open edges, 0 non-manifold edges).
  - Reported CAD checks pass; no physical print, component-fit check, or test-fit assembly has been performed.

---

## Known Limitations

- **External contactor coils & suppression unselected:** `K1`–`K3` (`SRD-05VDC-SL-C`) carry no 230 VAC inductive pilot-duty (AC-15) rating; exact external coil part numbers, inrush/sealed VA, matched coil suppression, and external circuit protection must be selected and verified before build.
- **PZEM AC voltage tap:** PCB `V0.0.3` provides only a single 2-way `J1` AC input terminal; tapping L/N for the PZEM-004T voltage input must be planned externally (e.g., twin ferrules or lever connector) during installation.
- **PZEM TTL logic levels unmeasured:** The `R24`/`R25` (`10 kΩ` / `18 kΩ`) divider on `J9` requires at least 3.88 V loaded at meter TX to guarantee a valid 3.3 V ESP32 logic-high; delivered PZEM module TX voltage and tolerance must be bench-verified on an isolated setup.
- **Detached USB only & non-isolating switch:** `SW1` interrupts only the secondary 5 V rail; mains primary circuits remain live when `J1` is energized, and USB programming must only be done with the DevKit removed from the carrier.
- **Unverified third-party module envelopes:** Enclosure pockets/posts for the 16×2 LCD, DS3231 RTC, PZEM-004T, LED heights, switch cap height, and heat-set insert diameters use published nominal values (`UNVERIFIED` until checked with Gauges A–C).
- **No thermal or safety certification:** Enclosure has no ventilation slots (estimated ~3 W internal dissipation, ~10–15 K rise, unmeasured), and PETG carries no claimed flammability, IP, or regulatory safety rating.
- **CAD drawing notes:** In `Enclosure_Drawings_V0.0.1.pdf`, title blocks show `x/10` sheet numbering, two lid dimensions (`29.65` and `64.77`) measure to the corner-radius tangent rather than the edge, and the wall drilling template is a supplementary 1:1 file rather than a native Fusion sheet. Also, light pipes 2–4, PZEM clamp 2, and the reference PCB are positioned copies in Fusion that must be moved manually if board layout parameters change.

---

## Project Development Roadmap

1. **Bare-board prototype:** obtain manufacturer acceptance of the Gerber ZIP, finished-hole tolerance, and routed slots; then inspect the fabricated boards.
2. **First-article checks:** verify real component/module fit and perform qualified, isolated low-voltage electrical tests before considering an assembled prototype.
3. **Enclosure fit:** print the three gauges, measure the actual LCD/RTC/PZEM and inserts, then revise the enclosure only if measurements require it.
4. **System review:** close the external coil, suppression, protection, thermal, and qualified mains-review items before any energized system use.

Firmware source is not included in this repository; no firmware implementation or test status is claimed.

---

## License and Brand

Original SPARKBOX LABS hardware design material identified in [COPYRIGHT.md](COPYRIGHT.md) is licensed under the [CERN Open Hardware Licence Version 2 - Strongly Reciprocal (CERN-OHL-S-2.0)](LICENSE). The license permits personal and commercial use subject to its conditions. When conveying covered products or modified covered source, follow the applicable Complete Source, Source Location, notice, and licensing requirements in the license.

Third-party material is not relicensed; its existing terms remain applicable. See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) for identified embedded KiCad 3D models and their license.

The Covered Source and products are provided without warranty under the license. Licensing does not constitute manufacturing approval, electrical certification, or approval for mains use; see the prototype status and safety limitations above.

The license does not grant unrestricted rights to SPARKBOX LABS branding or permission to imply endorsement or affiliation. No claim is made that SPARKBOX LABS is a registered trademark.
