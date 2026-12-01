# SPARKBOX LABS SB-REL3-ENC V0.0.1 — Mechanical validation report

Date: 2026-12-01. Enclosure for PCB `SPARKBOX_LABS_ESP32_Relay3` V0.0.3 (PCB files were read only, not changed).

Status words used here:

- **PASS** — checked in the Fusion model, with the measured value shown.
- **UNVERIFIED** — depends on a part I could not measure. A published nominal size was used.
- **N/A** — not needed.

**Nothing in this report is a physical test. No part has been printed or assembled.**

## Decision

**NOT READY — REQUIRED CORRECTIONS LISTED**

The CAD model is complete, has no interference and is printable. The body and lid should not be printed yet because the LCD, RTC and PZEM sizes are published nominal values, not measurements of your modules. The corrections are in section 6. The three test gauges are ready to print now.

## 1. Final size

| Item | Value |
|---|---|
| External size | 134.8 × 148.8 × 49.5 mm (52.5 mm over the power button) |
| Internal cavity | 130.0 × 144.0 × 43.5 mm |
| Walls / base / lid | 2.4 / 3.0 / 3.0 mm, corner radius 5.0 mm |
| Material and process | PETG, FDM, 0.4 mm nozzle, 0.2 mm layers |
| Printed mass | 252.5 g if solid (Fusion, 1.27 g/cm³); body 166.6 g, lid 79.4 g |

## 2. PCB data checked against the native KiCad board

| Item | KiCad V0.0.3 | Used in the model | Status |
|---|---|---|---|
| Board outline | 100.00 × 100.00 mm, 1.6 mm thick | same | PASS |
| Mounting holes | 4 × Ø3.2 at (4, 4), (96, 4), (4, 92), (96, 92) | same; pitch 92 × 88 mm | PASS |
| Hole axes in STEP vs standoff axes | (16.4, 13.4), (16.4, 101.4), (108.4, 13.4), (108.4, 101.4) | identical | PASS, 0.00 mm offset |
| CH1–CH3 LED lens axes | (52.63, 42.40 / 60.18 / 77.96) | light-pipe axes identical | PASS, 0.000 mm offset |
| PWR LED lens axis | (5.00, 35.73) | identical | PASS, 0.000 mm offset |
| SW1 actuator centre | (9.60, 19.35) from the footprint | plunger axis identical | PASS in CAD; switch body is not in the STEP |
| Terminal centres J1, J4, J5, J6 | y = 19.04, 36.00, 53.78, 71.56 | cable entries at the same heights | PASS |
| Copper near mounting holes | nearest track 4.2 mm from a hole centre (H3) | standoff Ø7.0 (radius 3.5) | PASS |

KiCad coordinates are from the board's upper-left corner. In the model the board's lower-left corner is at X 12.4, Y 5.4 and its underside is at Z 8.0.

Parts missing from the PCB STEP were added as reference blocks: ESP32 DevKitC (48.26 × 27.94 mm, 6.04 mm antenna overhang, top 16 mm above the PCB), SW1 (12 × 12 × 6.5 mm body, Ø5.3 cap at 9.1 mm, from the CW drawing) and the TR5 fuse (13 mm above the PCB, **assumed**).

## 3. Interference check (Fusion Interference, 89 bodies)

| Result | Value |
|---|---|
| Interference between any enclosure part, module block or PCB part | **0** — PASS |
| Interference inside the imported PCB STEP itself | 2 (0.49 and 0.015 mm³, component leads in board holes at Z 8.0–9.5). Not related to the enclosure |

## 4. Clearances measured in Fusion (minimum distance)

| Pair | Clearance | Status |
|---|---|---|
| Body floor to lowest PCB part (HLK-5M05 pins) | 1.69 mm | PASS |
| PCB underside to standoffs | 0.00 mm (seated) | PASS |
| Lid features to nearest PCB part (LED) | 3.25 mm | PASS |
| Light pipe to LED tip (LED tip 8.3 mm above PCB in the KiCad model) | 1.01 mm | PASS in CAD; real LED height UNVERIFIED |
| Light pipe in its bore | 0.20 mm radial | PASS |
| Plunger to released switch cap | 0.80 mm free play | PASS in CAD; real cap height UNVERIFIED |
| Plunger in the lid bore | 0.25 mm radial | PASS |
| Plunger to switch body | 3.40 mm | PASS |
| Lid to ESP32 DevKit block | 7.74 mm | PASS in CAD; real module height UNVERIFIED |
| Lid to ESP32 antenna | 7.05 mm | PASS |
| RTC battery holder to ESP32 DevKit | 7.80 mm | UNVERIFIED (RTC nominal) |
| RTC battery holder to ESP32 antenna | 26.59 mm | UNVERIFIED (RTC nominal) |
| LCD backpack block to PZEM block | 2.50 mm | UNVERIFIED (both nominal) |
| LCD I²C plug block to body / lid | 7.00 / 7.40 mm | UNVERIFIED |
| LCD PCB to body wall | 2.90 mm | UNVERIFIED |
| PZEM block to body | 1.30 mm; pocket 0.30 mm per side | UNVERIFIED |
| PZEM block to clamps | 0.50 mm | UNVERIFIED |
| RTC battery holder to RTC bracket | 0.50 mm | UNVERIFIED |
| TR5 fuse to lid | 23.90 mm | PASS (assumed fuse height) |
| Terminal block face to right inner wall | 20.8 mm wire space | PASS |
| Keyhole pocket top to PCB underside | 2.0 mm (pocket top Z 6.0) | PASS |

## 5. Checklist

| Check | Result | Status |
|---|---|---|
| PCB mounting-hole alignment | 4 of 4 axes identical | PASS |
| PCB to enclosure interference | none | PASS |
| LCD mounting-hole alignment | posts at 75.0 × 31.0 mm pitch, Ø6.5, 9.0 mm high | UNVERIFIED — LCD not measured |
| Component to lid clearance | minimum 3.25 mm | PASS |
| ESP32 removal | lid carries LCD and RTC, so with the lid off nothing is above the module | PASS |
| RTC installation and battery access | seat, bracket and 2 screws; battery reached by removing the bracket | UNVERIFIED — RTC not measured |
| Switch travel | free play 0.8 mm + travel 1.5 ± 0.3 mm = 2.6 mm max; button stands 3.0 mm proud, so the finger cannot bottom on the lid before the switch latches | PASS in CAD |
| LED light-pipe alignment | 0.000 mm offset, 4 of 4 | PASS |
| Cable routing and terminal access | 5 entries on the right wall, 5 cable-tie pedestals, terminal screws face the open front | PASS in CAD |
| Screw and boss interference | none; insert holes leave 2.4 mm or more of floor | PASS |
| Lid fit | lip 1.6 × 2.5 mm, 0.25 mm clearance per side, 4 × M3 | PASS in CAD; fit on your printer UNVERIFIED |
| Wall mounting | 2 keyholes 120.0 mm apart + 1 locking screw; screw heads in closed pockets | PASS in CAD |
| Printability | no supports needed; thinnest wall 1.3 mm (0.8 mm keyhole cap) | PASS (geometry review, not sliced) |
| STL mesh integrity | 9 of 9 files closed and manifold (table below) | PASS |
| Fusion timeline | 162 items, 0 errors or warnings | PASS |
| Parameter change test | 8 parameters changed, rebuilt with 0 errors, restored; volumes identical to before | PASS |
| Thermal | no vents; rough estimate about 3 W inside, about 10–15 K rise | UNVERIFIED — estimate only, not simulated or measured |
| Environmental rating, flammability, safety approval | none claimed | N/A |

### STL files

| File | Triangles | Closed | Open edges | Non-manifold edges | Volume mesh / CAD (cm³) |
|---|---|---|---|---|---|
| `SPARKBOX_LABS_REL3_Enclosure_Body_V0.0.1.stl` | 14992 | yes | 0 | 0 | 131.138 / 131.157 |
| `SPARKBOX_LABS_REL3_Enclosure_Lid_V0.0.1.stl` | 13224 | yes | 0 | 0 | 62.465 / 62.485 |
| `SPARKBOX_LABS_REL3_Light_Pipe_x4_CLEAR_V0.0.1.stl` | 756 | yes | 0 | 0 | 0.407 / 0.408 |
| `SPARKBOX_LABS_REL3_Switch_Plunger_V0.0.1.stl` | 780 | yes | 0 | 0 | 1.529 / 1.532 |
| `SPARKBOX_LABS_REL3_RTC_Bracket_V0.0.1.stl` | 340 | yes | 0 | 0 | 1.421 / 1.42 |
| `SPARKBOX_LABS_REL3_PZEM_Clamp_x2_V0.0.1.stl` | 260 | yes | 0 | 0 | 0.282 / 0.282 |
| `SPARKBOX_LABS_REL3_Gauge_A_Inserts_and_Bores_V0.0.1.stl` | 816 | yes | 0 | 0 | 5.926 / 5.923 |
| `SPARKBOX_LABS_REL3_Gauge_B_LCD_Mount_V0.0.1.stl` | 1184 | yes | 0 | 0 | 5.547 / 5.552 |
| `SPARKBOX_LABS_REL3_Gauge_C_PZEM_RTC_Pockets_V0.0.1.stl` | 52 | yes | 0 | 0 | 3.728 / 3.728 |

## 6. Required corrections before printing the body and lid

Print the three gauges, then measure these on your own modules. If a value differs, change the parameter in Fusion and export again.

| # | Measure | Model value | Parameter |
|---|---|---|---|
| 1 | LCD PCB width × height | 80.0 × 36.0 mm | `lcd_pcb_w`, `lcd_pcb_h` |
| 2 | LCD hole pitch and hole diameter | 75.0 × 31.0 mm, M2.5 screw | `lcd_hole_px`, `lcd_hole_py` |
| 3 | LCD metal frame height above its PCB | 8.6 mm (posts are 9.0 mm) | `lcd_post_h` |
| 4 | LCD visible area and whether it is centred on the PCB | window 65.5 × 16.0 mm, centred | `lcd_win_w`, `lcd_win_h` |
| 5 | LCD total depth with the I²C backpack, and which side the 4-pin plug leaves | 21 mm; plug leaves on the pin-1 side | `lcd_depth` |
| 6 | RTC PCB length × width × thickness, and height of the IC side | 38 × 22 × 1.6 mm; seat 4.5 mm | `rtc_l`, `rtc_w`, `rtc_t`, `rtc_seat_h` |
| 7 | PZEM PCB length × width × thickness | 74 × 31 × 1.6 mm (pocket takes up to 74.6 × 31.6) | `pzem_l`, `pzem_w`, `pzem_t` |
| 8 | PZEM height above the floor, and free strip along both long edges | 20 mm including a 3 mm seat; 2 mm free strip | `pzem_stack_h` |
| 9 | Height of a soldered LED tip and of the switch cap above the PCB | 8.3 mm and 9.1 mm | `led_top_h`, `sw_cap_h` |
| 10 | Insert hole sizes on Gauge A | Ø4.0 (M3), Ø3.2 (M2.5) | `m3_insert_d`, `m25_insert_d` |

Also needed before use, outside the enclosure model:

- A plan for the PZEM voltage tap (L, N) from the AC input. PCB V0.0.3 has only one two-way AC terminal.
- A qualified check of the mains wiring.

## 7. Known limits of this revision

- The second to fourth light pipes, the second PZEM clamp and the reference PCB are placed copies. They do not move when a parameter changes. Move them by hand after a layout change.
- The native Fusion drawing has overall sizes for every printed part plus the PCB mounting pattern, lid screw pattern, LCD window and LED positions. I could not add a rear-view sheet through the drawing API (preview API: new sheets came without a border and showed the wrong part). The wall drilling dimensions are therefore on a separate, clearly marked supplementary 1:1 template.
- On the lid drawing sheet the dimensions 29.65 and 64.77 are measured to the start of the corner radius, not to the edge. Ignore them. The API cannot delete dimensions.
- The drawing file in Fusion may still hold one empty sheet named `Sheet2`. Delete it by hand. It is not in the PDF.
- No ventilation slots. If the first prototype runs warm, add slots in the top wall away from the PZEM terminals.
