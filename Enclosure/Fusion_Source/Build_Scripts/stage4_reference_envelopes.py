
"""Stage 4: reference envelopes for parts that are missing from the PCB STEP or are separate modules.

Bodies named UNVERIFIED use published nominal sizes, not measurements of the delivered modules.
"""
import adsk.core


def box(ctx, sbx, comp, name, x, y, w, h, z, dz):
    sketch = sbx.new_sketch(comp, name + " outline")
    sbx.rect(ctx, sketch, x, y, w, h)
    body = sbx.extrude(comp, sbx.all_profiles(sketch), z, dz, sbx.NEW_BODY, name).bodies.item(0)
    body.name = name
    return body


def cylinder(ctx, sbx, comp, name, x, y, d, z, dz):
    sketch = sbx.new_sketch(comp, name + " outline")
    sbx.circle(ctx, sketch, x, y, d)
    body = sbx.extrude(comp, sbx.all_profiles(sketch), z, dz, sbx.NEW_BODY, name).bodies.item(0)
    body.name = name
    return body


def build(ctx, sbx):
    assembly = ctx.component("SPARKBOX_REL3_Enclosure_Assembly")

    # Parts fitted to the main PCB but absent from the KiCad STEP export
    comp = ctx.component("REF_PCB_Missing_Parts", assembly)
    box(ctx, sbx, comp, "ESP32_DevKitC_V4_envelope", "pcb_x0 + 9.73 mm", "pcb_ytop - 94.19 mm", "27.94 mm", "48.26 mm",
        "z_pcb_top + 8.5 mm", "7.5 mm")
    box(ctx, sbx, comp, "ESP32_antenna_overhang", "pcb_x0 + 14.7 mm", "pcb_ytop - 45.93 mm", "18 mm", "6.04 mm",
        "z_pcb_top + 12.6 mm", "0.8 mm")
    box(ctx, sbx, comp, "SW1_body_GPTS203211B", "sw_x - 6 mm", "sw_y - 6 mm", "12 mm", "12 mm", "z_pcb_top", "6.5 mm")
    cylinder(ctx, sbx, comp, "SW1_cap_released", "sw_x", "sw_y", "5.3 mm", "z_pcb_top + 6.5 mm", "sw_cap_h - 6.5 mm")
    cylinder(ctx, sbx, comp, "F1_TR5_fuse_ASSUMED_height", "pcb_x0 + 83.76 mm", "pcb_ytop - 21.58 mm", "8.5 mm",
             "z_pcb_top + 5.6 mm", "7.4 mm")

    # LCD 1602 + PCF8574 backpack on the lid
    comp = ctx.component("REF_LCD1602_I2C_UNVERIFIED", assembly)
    box(ctx, sbx, comp, "LCD_PCB", "lcd_cx - lcd_pcb_w / 2", "lcd_cy - lcd_pcb_h / 2", "lcd_pcb_w", "lcd_pcb_h",
        "body_h - lcd_post_h - 1.6 mm", "1.6 mm")
    box(ctx, sbx, comp, "LCD_bezel", "lcd_cx - 35.6 mm", "lcd_cy - 12.1 mm", "71.2 mm", "24.2 mm",
        "body_h - lcd_post_h", "lcd_post_h - 0.4 mm")
    box(ctx, sbx, comp, "LCD_backpack_envelope", "lcd_cx - lcd_pcb_w / 2 + 6.3 mm", "lcd_cy + lcd_pcb_h / 2 - 20 mm",
        "41.5 mm", "19 mm", "body_h - lcd_depth", "lcd_depth - lcd_post_h - 1.6 mm")
    box(ctx, sbx, comp, "LCD_I2C_plug_envelope", "lcd_cx - lcd_pcb_w / 2 - 10 mm", "lcd_cy + lcd_pcb_h / 2 - 15.5 mm",
        "16.3 mm", "10.2 mm", "body_h - lcd_depth + 2 mm", "2.6 mm")

    # DS3231 (ZS-042) on the lid, battery side facing into the enclosure
    comp = ctx.component("REF_RTC_DS3231_UNVERIFIED", assembly)
    box(ctx, sbx, comp, "RTC_PCB", "rtc_x0", "rtc_y0", "rtc_w", "rtc_l", "z_rtc_back", "rtc_t")
    cylinder(ctx, sbx, comp, "RTC_CR2032_holder", "rtc_x0 + rtc_w / 2", "rtc_y0 + 16 mm", "21 mm", "z_rtc_back - 7 mm", "7 mm")
    box(ctx, sbx, comp, "RTC_header_and_plug", "rtc_x0 + 3.38 mm", "rtc_y0 + rtc_l - 2.5 mm", "15.24 mm", "19 mm",
        "body_h - rtc_seat_h", "2.6 mm")

    # PZEM-004T in the module bay
    comp = ctx.component("REF_PZEM004T_UNVERIFIED", assembly)
    box(ctx, sbx, comp, "PZEM_PCB", "pz_x0", "pz_y0", "pzem_l", "pzem_w", "base_t + pzem_seat_h", "pzem_t")
    box(ctx, sbx, comp, "PZEM_component_envelope", "pz_x0 + 2.5 mm", "pz_y0 + 2.5 mm", "pzem_l - 5 mm", "pzem_w - 5 mm",
        "z_pzem_top", "base_t + pzem_stack_h - z_pzem_top")
