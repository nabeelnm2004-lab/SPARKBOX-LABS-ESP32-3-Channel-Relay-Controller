# SPARKBOX LABS — 3-Channel Relay Enclosure (`SB-REL3-ENC`)

Wall-mounted PETG enclosure for the SPARKBOX LABS ESP32 3-channel relay PCB (`V0.0.3`, in [../PCB/](../PCB/)).
It also houses a 16×2 I²C LCD, a DS3231 RTC breakout, and a PZEM-004T 100 A energy monitor inside.

- **Current version:** `V0.0.1`
- **Status:** **NOT READY — REQUIRED CORRECTIONS LISTED.** All CAD geometry, interference, and mesh integrity checks pass, but no part has been physically printed or assembled. The LCD, RTC, and PZEM dimensions still need physical verification on actual delivered modules.
- **Companion PCB:** [../PCB/](../PCB/) (`SPARKBOX_LABS_ESP32_Relay3`, V0.0.3)

---

## Previews

| Front View | Isometric View | Exploded Assembly |
|---|---|---|
| ![Front View](Screenshots/SPARKBOX_LABS_REL3_Enclosure_V0.0.1_Front.png) | ![Iso View](Screenshots/SPARKBOX_LABS_REL3_Enclosure_V0.0.1_Iso.png) | ![Exploded View](Screenshots/SPARKBOX_LABS_REL3_Enclosure_V0.0.1_Exploded.png) |

---

## Next Steps Before Printing Body & Lid

1. Print the three test-fit gauges in [Test_Fit_Gauges/](Test_Fit_Gauges/).
2. Check your actual 16×2 LCD, DS3231 RTC, PZEM-004T, heat-set inserts, LEDs, and switch against the gauges and the 10 measurements in [SPARKBOX_LABS_REL3_Enclosure_Mechanical_Validation_Report_V0.0.1.md](SPARKBOX_LABS_REL3_Enclosure_Mechanical_Validation_Report_V0.0.1.md) (Section 6).
3. If every dimension matches, print the body, lid, and small parts from [STL_Print_Files/](STL_Print_Files/).
4. If any module differs, update the corresponding user parameter in Fusion 360 (`Modify → Change Parameters`) and re-export the STL/STEP files as the next revision.

---

## Key Specifications

| Item | Value |
|---|---|
| External dimensions | 134.8 × 148.8 × 49.5 mm (52.5 mm over the power button) |
| Material & process | PETG, FDM, 0.4 mm nozzle, 0.2 mm layers, no supports |
| Printed parts | Body, lid, 4 × clear light pipes, switch plunger, RTC bracket, 2 × PZEM clamps |
| PCB mounting | 4 × M3 standoffs, 92 × 88 mm pattern, 5 mm under the PCB |
| LCD mounting | 4 posts, 75 × 31 mm pattern, M2.5 inserts, 65.5 × 16 mm window |
| Wall mounting | 2 keyholes at 120 mm spacing + 1 internal shrouded locking screw |
| Cable entries | Right side: CT (7.0 mm), AC IN, CH1, CH2, CH3 (9.5 mm) with strain-relief pedestals |
| Engraved labels | Front: `SPARKBOX LABS`, `CH1`, `CH2`, `CH3`, `PWR`, `ON/OFF`; Rear: `SB-REL3-ENC V0.0.1` |

---

## Documentation & Files

See [FILE_INDEX.md](FILE_INDEX.md) for the complete inventory:

- [SPARKBOX_LABS_REL3_Enclosure_Mechanical_Validation_Report_V0.0.1.md](SPARKBOX_LABS_REL3_Enclosure_Mechanical_Validation_Report_V0.0.1.md) — CAD checks, measured clearances, required pre-print measurements, and known limits.
- [Documentation/SPARKBOX_LABS_REL3_Assembly_Instructions_V0.0.1.md](Documentation/SPARKBOX_LABS_REL3_Assembly_Instructions_V0.0.1.md) — gauge checks, heat-set inserts, wiring zones, wall mounting, and final assembly.
- [Documentation/SPARKBOX_LABS_REL3_Print_Settings_V0.0.1.md](Documentation/SPARKBOX_LABS_REL3_Print_Settings_V0.0.1.md) — recommended PETG slicer settings and print orientations.
- [BOM/SPARKBOX_LABS_REL3_Enclosure_Mechanical_BOM_V0.0.1.csv](BOM/SPARKBOX_LABS_REL3_Enclosure_Mechanical_BOM_V0.0.1.csv) — printed parts, inserts, screws, grommets, and wiring hardware.
- [Drawings/SPARKBOX_LABS_REL3_Enclosure_Drawings_V0.0.1.pdf](Drawings/SPARKBOX_LABS_REL3_Enclosure_Drawings_V0.0.1.pdf) and [Drawings/SPARKBOX_LABS_REL3_Wall_Drilling_Template_1to1_SUPPLEMENTARY_V0.0.1.pdf](Drawings/SPARKBOX_LABS_REL3_Wall_Drilling_Template_1to1_SUPPLEMENTARY_V0.0.1.pdf) — 8-sheet A3 drawing package and 1:1 supplementary wall drilling template.

---

## Editing the CAD Design

Open [Fusion_Source/SPARKBOX_LABS_REL3_Enclosure_V0.0.1.f3d](Fusion_Source/SPARKBOX_LABS_REL3_Enclosure_V0.0.1.f3d) in Autodesk Fusion (`File → Open → Open from my computer`) and adjust parameters via `Modify → Change Parameters` (151 named parameters; parameters marked `UNVERIFIED` correspond to module dimensions awaiting physical measurement). The Python files in [Fusion_Source/Build_Scripts/](Fusion_Source/Build_Scripts/) document how the parametric timeline was constructed and are included for reference only.

---

## Safety

This enclosure houses 230 V AC mains wiring. PETG is a prototype material with no claimed UL94 flammability rating, IP ingress rating, or electrical safety approval. Have all mains wiring inspected by a qualified person before energizing.
