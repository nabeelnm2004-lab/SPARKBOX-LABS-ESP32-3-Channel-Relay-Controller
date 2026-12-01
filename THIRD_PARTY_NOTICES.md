# Third-party notices

This file identifies third-party material found in the repository. Third-party material is not relicensed under CERN-OHL-S-2.0; its own license terms continue to apply.

## KiCad standard 3D models

The following standard KiCad 3D library models appear in the generated PCB STEP export:

- `Button_Switch_THT/SW_CW_GPTS203211B.step`
- `Capacitor_THT/C_Disc_D5.0mm_W2.5mm_P5.00mm.step`
- `Capacitor_THT/CP_Radial_D6.3mm_P2.50mm.step`
- `Connector_PinHeader_2.54mm/PinHeader_2x04_P2.54mm_Vertical.step`
- `Connector_PinSocket_2.54mm/PinSocket_1x19_P2.54mm_Vertical.step`
- `Converter_ACDC/Converter_ACDC_Hi-Link_HLK-5Mxx.step`
- `Diode_THT/D_DO-15_P12.70mm_Horizontal.step`
- `Diode_THT/D_DO-41_SOD81_P10.16mm_Horizontal.step`
- `Fuse/Fuseholder_TR5_Littelfuse_No560_No460.step`
- `LED_THT/LED_D3.0mm.step`
- `Package_DIP/DIP-4_W7.62mm.step`
- `Package_TO_SOT_THT/TO-92_Inline_Wide.step`
- `Relay_THT/Relay_SPDT_SANYOU_SRD_Series_Form_C.step`
- `Resistor_THT/R_Axial_DIN0207_L6.3mm_D2.5mm_P7.62mm_Horizontal.step`
- `TerminalBlock_Phoenix/TerminalBlock_Phoenix_MKDS-1,5-2-5.08_1x02_P5.08mm_Horizontal.step`
- `TerminalBlock_Phoenix/TerminalBlock_Phoenix_MKDS-1,5-3-5.08_1x03_P5.08mm_Horizontal.step`
- `Varistor/RV_Disc_D12mm_W6.1mm_P7.5mm.step`

**Source:** [KiCad 3D model library](https://gitlab.com/kicad/libraries/kicad-packages3D)

**License:** [CC-BY-SA 4.0 with KiCad's library exception](https://gitlab.com/kicad/libraries/kicad-packages3D/-/raw/master/LICENSE.md). The exception permits use of library data in designs and generated files without requiring those designs or generated files to be licensed under CC-BY-SA 4.0. The KiCad model files themselves are not included as a library collection in this repository.

The models are referenced from the installed KiCad library through `${KICAD10_3DMODEL_DIR}` in `PCB/KiCad_Project/SPARKBOX_LABS_ESP32_Relay3.kicad_pcb`. The KiCad STEP export embeds model geometry. That export is also incorporated into the enclosure Fusion source and the enclosure STEP assembly.

### Affected repository files

- `PCB/STEP_Model/Relay3_V0.0.3.step`
- `Enclosure/Fusion_Source/SPARKBOX_LABS_REL3_Enclosure_V0.0.1.f3d`
- `Enclosure/STEP/SPARKBOX_LABS_REL3_Enclosure_Assembly_V0.0.1.step`

The enclosure build scripts construct reference envelopes from simple parametric shapes and nominal dimensions; no vendor-supplied CAD files were identified in those scripts. No vendor datasheet PDFs or KiCad 3D library files are bundled in the repository. The individual enclosure part exports contain the enclosure design geometry.

Other product names and part numbers in the schematics, BOMs, and documentation identify compatible components or sources. Those names remain with their respective owners; their inclusion does not imply endorsement or grant rights in third-party branding.
