# SPARKBOX LABS SB-REL3-ENC V0.0.1 — Assembly instructions

**Safety.** This enclosure holds 230 V AC parts. Disconnect all power before opening. Mains wiring must be done or checked by a qualified person. PETG is a prototype material. This enclosure has no safety approval and no IP rating.

## 1. Before printing the body and lid

1. Print Gauge A, B and C.
2. Gauge A: press one M3 and one M2.5 insert with a soldering iron (about 220 °C). Check that a light pipe slides in the 4.4 mm hole and the plunger slides in the 6.5 mm hole.
3. Gauge B: put the LCD on the four posts. All four holes must line up, the display must sit in the window, and the metal frame must not hold the PCB off the posts.
4. Gauge C: the RTC must drop into the small pocket and the PZEM into the large pocket.
5. If something does not fit, change the matching parameter in Fusion (Modify → Change Parameters) and export again. The parameter names are in the validation report.

## 2. Inserts

- Body: 4 × M3 in the corner bosses (from the top), 4 × M3 in the PCB standoffs, 2 × M3 in the two round bosses next to the PZEM bay.
- Lid: 4 × M2.5 in the LCD posts, 2 × M3 in the two round bosses next to the RTC seat.

Press each insert flush. Let it cool before fitting screws.

## 3. Lid

1. Lay the lid face down on a soft cloth.
2. Drop the four light pipes into the four chimneys, thin end first. The flange stops them.
3. Drop the switch plunger into the collar, thin end first.
4. Fit the LCD on its posts with 4 × M2.5 × 6. The 16-pin header is at the top edge of the enclosure. Do not overtighten.
5. Put the RTC into its corner seats with the battery facing you and the 6-pin header pointing to the top of the enclosure. Fit the RTC bracket with 2 × M3 × 6.
6. Plug the LCD jumper wires and the RTC jumper wires.

To change the RTC battery later: remove the lid, undo the two bracket screws, lift the bracket.

## 4. Body

1. Hook the PZEM under the two wedges on the top wall, lay it down on the four corner seats with the screw terminals to the right, and fit the two clamps with nylon M3 × 6 screws.
2. Fit the main PCB on its four standoffs with nylon M3 × 6 screws. The screw terminals face the right wall.
3. Plug in the ESP32 module. It can be pulled out any time the lid is off.

## 5. Wall mounting

Use the 1:1 template `SPARKBOX_LABS_REL3_Wall_Drilling_Template_1to1_SUPPLEMENTARY_V0.0.1.pdf`.

1. Fit two 4 mm pan-head screws 120.0 mm apart and level. Leave the heads 2.0 mm proud of the wall.
2. Hang the body on the two keyholes and slide it down 8 mm.
3. Fit the third screw through the shrouded hole at the lower left inside the body.

The wall screws sit in closed pockets and cannot touch the PCB.

## 6. Wiring

| Entry in the right wall | Hole | Goes to |
|---|---|---|
| CT (top) | 7.0 mm | PZEM current-transformer terminals |
| AC IN | 9.5 mm | J1 (L, N) and the PZEM voltage terminals |
| CH1, CH2, CH3 | 9.5 mm | J4, J5, J6 |

- Feed each cable through its hole and tie the cable jacket to the pedestal behind the hole with a cable tie.
- The right-hand 20 mm strip and the top-right corner are the mains zone. Keep the LCD, RTC and PZEM TTL wires on the left side and along the lid.
- The PZEM voltage input needs L and N. Take them from the AC input with twin ferrules or a lever connector. **This tap is not part of PCB V0.0.3 and must be planned by the installer.**
- The CT and the contactors stay outside the enclosure.

## 7. Closing

1. Connect the LCD wires to J7, the RTC wires to J8 and the PZEM TTL cable to J9. Follow the pin order in the PCB README.
2. Offer the lid up. The four light pipes and the plunger line up with the LEDs and the switch.
3. Fit 4 × M3 × 10 countersunk screws.
4. Press the button. It should click and latch with about 1.5 mm of travel, and the button should still stand above the lid when latched.
