
"""Stage 5: test-fit gauges (root-level component, beside the assembly, so they stay out of the assembly export)."""

PARAMETERS = [
    ("gauge_x", "enc_w + 25 mm", "X origin of the test-fit gauges"),
    ("gauge_t", "1.6 mm", "Gauge plate thickness"),
]


def build(ctx, sbx):
    for name, expression, comment in PARAMETERS:
        ctx.param(name, expression, comment)
    comp = ctx.component("Test_Fit_Gauges")

    # Gauge A: heat-set insert holes and sliding bores
    sketch = sbx.new_sketch(comp, "Gauge A block")
    sbx.rect(ctx, sketch, "gauge_x", "0 mm", "58 mm", "14 mm")
    gauge_a = sbx.extrude(comp, sbx.all_profiles(sketch), "0", "8 mm", sbx.NEW_BODY, "Gauge A block").bodies.item(0)
    gauge_a.name = "Gauge_A_Inserts_and_Bores"
    sketch = sbx.new_sketch(comp, "Gauge A blind insert holes")
    sbx.circle(ctx, sketch, "gauge_x + 7 mm", "7 mm", "m3_insert_d")
    sbx.circle(ctx, sketch, "gauge_x + 17 mm", "7 mm", "m25_insert_d")
    sbx.extrude(comp, sbx.all_profiles(sketch), "8 mm - m3_insert_depth", "m3_insert_depth", sbx.CUT,
                "Gauge A blind insert holes", gauge_a)
    sketch = sbx.new_sketch(comp, "Gauge A through bores")
    sbx.circle(ctx, sketch, "gauge_x + 26 mm", "7 mm", "m3_clear_d")
    sbx.circle(ctx, sketch, "gauge_x + 36 mm", "7 mm", "lp_bore_d")
    sbx.circle(ctx, sketch, "gauge_x + 48 mm", "7 mm", "plunger_bore_d")
    sbx.extrude(comp, sbx.all_profiles(sketch), "0", "8 mm", sbx.CUT, "Gauge A through bores", gauge_a)

    # Gauge B: LCD window, mounting pitch and post height (a slice of the real lid)
    gx = "gauge_x + 4 mm"
    gy = "24 mm"
    sketch = sbx.new_sketch(comp, "Gauge B plate")
    sbx.rect(ctx, sketch, "gauge_x", "20 mm", "lcd_pcb_w + 8 mm", "lcd_pcb_h + 8 mm")
    gauge_b = sbx.extrude(comp, sbx.all_profiles(sketch), "0", "gauge_t", sbx.NEW_BODY, "Gauge B plate").bodies.item(0)
    gauge_b.name = "Gauge_B_LCD_Mount"
    post_points = [(gx + " + (lcd_pcb_w - lcd_hole_px) / 2" + dx, gy + " + (lcd_pcb_h - lcd_hole_py) / 2" + dy)
                   for dx in ("", " + lcd_hole_px") for dy in ("", " + lcd_hole_py")]
    sketch = sbx.new_sketch(comp, "Gauge B posts")
    for x, y in post_points:
        sbx.circle(ctx, sketch, x, y, "lcd_post_d")
    sbx.extrude(comp, sbx.all_profiles(sketch), "gauge_t", "lcd_post_h", sbx.JOIN, "Gauge B posts", gauge_b)
    sketch = sbx.new_sketch(comp, "Gauge B insert holes")
    for x, y in post_points:
        sbx.circle(ctx, sketch, x, y, "m25_insert_d")
    sbx.extrude(comp, sbx.all_profiles(sketch), "gauge_t + lcd_post_h - 5 mm", "5 mm", sbx.CUT, "Gauge B insert holes", gauge_b)
    sketch = sbx.new_sketch(comp, "Gauge B window")
    sbx.rect(ctx, sketch, gx + " + (lcd_pcb_w - lcd_win_w) / 2", gy + " + (lcd_pcb_h - lcd_win_h) / 2", "lcd_win_w", "lcd_win_h")
    sbx.extrude(comp, sbx.all_profiles(sketch), "0", "gauge_t", sbx.CUT, "Gauge B window", gauge_b)

    # Gauge C: PZEM and RTC pocket outlines
    sketch = sbx.new_sketch(comp, "Gauge C plate")
    sbx.rect(ctx, sketch, "gauge_x", "72 mm", "pzem_l + 2 * pzem_clr + 6 mm", "pzem_w + rtc_w + 2 * pzem_clr + 2 * rtc_clr + 9 mm")
    gauge_c = sbx.extrude(comp, sbx.all_profiles(sketch), "0", "2 mm", sbx.NEW_BODY, "Gauge C plate").bodies.item(0)
    gauge_c.name = "Gauge_C_PZEM_RTC_Pockets"
    sketch = sbx.new_sketch(comp, "Gauge C pockets")
    sbx.rect(ctx, sketch, "gauge_x + 3 mm", "75 mm", "rtc_l + 2 * rtc_clr", "rtc_w + 2 * rtc_clr")
    sbx.rect(ctx, sketch, "gauge_x + 3 mm", "78 mm + rtc_w + 2 * rtc_clr", "pzem_l + 2 * pzem_clr", "pzem_w + 2 * pzem_clr")
    sbx.extrude(comp, sbx.all_profiles(sketch), "0", "2 mm", sbx.CUT, "Gauge C pockets", gauge_c)
