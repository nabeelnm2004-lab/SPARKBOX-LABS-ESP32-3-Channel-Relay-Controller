# SPARKBOX LABS SB-REL3-ENC V0.0.1 — Recommended print settings

These are starting values for PETG on a 0.4 mm nozzle. They are not tested on your printer.

| Setting | Value |
|---|---|
| Material | PETG. Light pipes: clear (natural) PETG |
| Nozzle / layer height | 0.4 mm / 0.2 mm (light pipes 0.12–0.16 mm) |
| Perimeters | 4 |
| Top / bottom layers | 5 / 5 |
| Infill | 25 % gyroid (light pipes, plunger, clamps: 100 %) |
| Supports | None for any part |
| Nozzle / bed temperature | 235–245 °C / 75–85 °C |
| Part cooling | 30–50 % |
| Elephant-foot compensation | 0.15 mm |
| Brim | 5 mm on light pipes and plunger only |

## Orientation (the STL files are already turned this way)

| File | Orientation on the bed | Size on bed (mm) | Solid volume |
|---|---|---|---|
| `SPARKBOX_LABS_REL3_Enclosure_Body_V0.0.1.stl` | Rear face down, open side up | 134.8 × 148.8 × 46.5 | 131.2 cm³ |
| `SPARKBOX_LABS_REL3_Enclosure_Lid_V0.0.1.stl` | Front face down (flipped), posts pointing up | 134.8 × 148.8 × 28.9 | 62.5 cm³ |
| `SPARKBOX_LABS_REL3_Light_Pipe_x4_CLEAR_V0.0.1.stl` | Flange down. Print 4 | 6 × 6 × 30.6 | 0.41 cm³ each |
| `SPARKBOX_LABS_REL3_Switch_Plunger_V0.0.1.stl` | Thick end down | 9 × 9 × 33 | 1.53 cm³ |
| `SPARKBOX_LABS_REL3_RTC_Bracket_V0.0.1.stl` | Flat | 38.6 × 39.0 × 2.0 | 1.42 cm³ |
| `SPARKBOX_LABS_REL3_PZEM_Clamp_x2_V0.0.1.stl` | Flat. Print 2 | 10 × 10.3 × 3 | 0.28 cm³ each |

Solid PETG mass of all printed parts is 252.5 g at 1.27 g/cm³. With 25 % infill expect roughly 170–200 g.

## Why no supports are needed

- Body: every feature rises from the floor. The two PZEM hooks have a 45° underside. The cable holes (9.5 mm and 7 mm) and the 4.5 mm cable-tie tunnel bridge on their own. The keyhole head pockets have a 9.5 mm bridge.
- Lid: printed face down. The window edge, the screw countersinks and the outer edge are 45° chamfers. Lettering is engraved 0.6 mm deep.
- Thinnest printed walls: light-pipe chimneys 1.3 mm, button collar 1.5 mm, seat guide walls 1.5 mm, lid lip 1.6 mm, keyhole cap 0.8 mm.

## Print the test gauges first

Print the three gauges in the `Test_Fit_Gauges` folder before the body and lid. See the validation report for what each one checks.
