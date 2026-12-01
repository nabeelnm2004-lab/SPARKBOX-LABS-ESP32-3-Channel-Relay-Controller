
"""Stage 3: lid, light pipes, switch plunger, RTC bracket, PZEM clamps, branding."""
import adsk.core
import adsk.fusion

PARAMETERS = [
    ("z_lp_bot", "z_pcb_top + led_top_h + lp_gap", "Z of light pipe lower face"),
    ("z_chim", "z_lp_bot + lp_flange_t + 0.2 mm", "Z of chimney lower end"),
    ("sw_x", "pcb_x0 + sw_x_k", "X of switch actuator"),
    ("sw_y", "pcb_ytop - sw_y_k", "Y of switch actuator"),
    ("led_x", "pcb_x0 + led_x_k", "X of CH LED column"),
    ("pwr_x", "pcb_x0 + pwr_x_k", "X of PWR LED"),
    ("pwr_y", "pcb_ytop - pwr_y_k", "Y of PWR LED"),
    ("z_rtc_back", "body_h - rtc_seat_h - rtc_t", "Z of RTC PCB battery-side face"),
    ("rtc_brk_t", "2 mm", "RTC bracket thickness"),
    ("rtc_boss_y", "rtc_y0 + rtc_l / 2", "Y of RTC bracket bosses"),
    ("rtc_boss_xl", "rtc_x0 - rtc_clr - boss_d / 2", "X of left RTC bracket boss"),
    ("rtc_boss_xr", "rtc_x0 + rtc_w + rtc_clr + boss_d / 2", "X of right RTC bracket boss"),
    ("clamp_t", "3 mm", "PZEM clamp thickness"),
    ("clamp_bite", "2 mm", "PZEM clamp overlap on PCB edge"),
    ("pz_boss_y", "pz_y0 - pzem_clr - boss_d / 2", "Y of PZEM clamp bosses"),
    ("text_depth", "0.6 mm", "Engraving depth"),
]


def text_cut(ctx, sbx, comp, body, sketch_name, entries, start_expr, depth_expr, feature_name, flip=False):
    """entries: (text, height_mm, x_mm, y_mm, align) with align in {'center', 'left'}."""
    sketch = sbx.new_sketch(comp, sketch_name)
    collection = adsk.core.ObjectCollection.create()
    for text, height, x, y, align in entries:
        text_input = sketch.sketchTexts.createInput2(text, height / 10.0)
        half = height / 10.0
        if align == "center":
            corner, diagonal = sbx.P(x / 10.0 - 6.0, y / 10.0 - half, 0), sbx.P(x / 10.0 + 6.0, y / 10.0 + half, 0)
            horizontal = adsk.core.HorizontalAlignments.CenterHorizontalAlignment
        else:
            corner, diagonal = sbx.P(x / 10.0, y / 10.0 - half, 0), sbx.P(x / 10.0 + 4.0, y / 10.0 + half, 0)
            horizontal = adsk.core.HorizontalAlignments.LeftHorizontalAlignment
        text_input.setAsMultiLine(corner, diagonal, horizontal, adsk.core.VerticalAlignments.MiddleVerticalAlignment, 0)
        text_input.fontName = "Arial"
        text_input.textStyle = adsk.fusion.TextStyles.TextStyleBold
        if flip:
            text_input.isHorizontalFlip = True
        collection.add(sketch.sketchTexts.add(text_input))
    return sbx.extrude(comp, collection, start_expr, depth_expr, sbx.CUT, feature_name, body)


def build(ctx, sbx):
    for name, expression, comment in PARAMETERS:
        ctx.param(name, expression, comment)
    assembly = ctx.component("SPARKBOX_REL3_Enclosure_Assembly")
    led_points = [("led_x", "pcb_ytop - led1_y_k"), ("led_x", "pcb_ytop - led2_y_k"),
                  ("led_x", "pcb_ytop - led3_y_k"), ("pwr_x", "pwr_y")]

    # ------------------------------------------------------------------ LID
    comp = ctx.component("Enclosure_Lid", assembly)
    sketch = sbx.new_sketch(comp, "Lid outline")
    sbx.rect(ctx, sketch, "0 mm", "0 mm", "enc_w", "enc_h")
    lid = sbx.extrude(comp, sbx.all_profiles(sketch), "body_h", "lid_t", sbx.NEW_BODY, "Lid plate").bodies.item(0)
    lid.name = "Lid"
    vertical = sbx.find_edges(lid, lambda x0, x1, y0, y1, z0, z1, e: z1 - z0 > 1.0 and x1 - x0 < 0.01 and y1 - y0 < 0.01)
    sbx.fillet(comp, vertical, "corner_r", "Lid corner radius")
    front_z = ctx.mm("enc_d")
    front = sbx.find_edges(lid, lambda x0, x1, y0, y1, z0, z1, e: abs(z0 - front_z) < 0.001 and abs(z1 - front_z) < 0.001)
    sbx.chamfer(comp, front, "1 mm", "Lid front edge chamfer")

    sketch = sbx.new_sketch(comp, "Lid locating lip")
    run_x = "inner_w - 2 * lid_boss - 1.2 mm"
    run_y = "inner_h - 2 * lid_boss - 1.2 mm"
    sbx.rect(ctx, sketch, "wall + lid_boss + 0.6 mm", "wall + lid_clr", run_x, "lip_t")
    sbx.rect(ctx, sketch, "wall + lid_boss + 0.6 mm", "enc_h - wall - lid_clr - lip_t", run_x, "lip_t")
    sbx.rect(ctx, sketch, "wall + lid_clr", "wall + lid_boss + 0.6 mm", "lip_t", run_y)
    sbx.rect(ctx, sketch, "enc_w - wall - lid_clr - lip_t", "wall + lid_boss + 0.6 mm", "lip_t", run_y)
    sbx.extrude(comp, sbx.all_profiles(sketch), "body_h - lip_h", "lip_h", sbx.JOIN, "Lid locating lip", lid)

    lcd_points = [(sx, sy) for sx in ("lcd_cx - lcd_hole_px / 2", "lcd_cx + lcd_hole_px / 2")
                  for sy in ("lcd_cy - lcd_hole_py / 2", "lcd_cy + lcd_hole_py / 2")]
    sketch = sbx.new_sketch(comp, "LCD posts")
    for x, y in lcd_points:
        sbx.circle(ctx, sketch, x, y, "lcd_post_d")
    sbx.extrude(comp, sbx.all_profiles(sketch), "body_h - lcd_post_h", "lcd_post_h", sbx.JOIN, "LCD posts", lid)

    sketch = sbx.new_sketch(comp, "Light pipe chimneys")
    for x, y in led_points:
        sbx.circle(ctx, sketch, x, y, "chimney_d")
    sbx.extrude(comp, sbx.all_profiles(sketch), "z_chim", "body_h - z_chim", sbx.JOIN, "Light pipe chimneys", lid)

    sketch = sbx.new_sketch(comp, "Switch collar")
    sbx.circle(ctx, sketch, "sw_x", "sw_y", "collar_d")
    sbx.extrude(comp, sbx.all_profiles(sketch), "body_h - collar_len", "collar_len", sbx.JOIN, "Switch collar", lid)

    sketch = sbx.new_sketch(comp, "RTC corner seats and bosses")
    seat = "seat_wall + rtc_clr + seat_in"
    for x in ("rtc_x0 - rtc_clr - seat_wall", "rtc_x0 + rtc_w - seat_in"):
        for y in ("rtc_y0 - rtc_clr - seat_wall", "rtc_y0 + rtc_l - seat_in"):
            sbx.rect(ctx, sketch, x, y, seat, seat)
    for x in ("rtc_boss_xl", "rtc_boss_xr"):
        sbx.circle(ctx, sketch, x, "rtc_boss_y", "boss_d")
    sbx.extrude(comp, sbx.all_profiles(sketch), "z_rtc_back + 0.2 mm", "rtc_seat_h + rtc_t - 0.2 mm", sbx.JOIN,
                "RTC corner seats and bosses", lid)

    sketch = sbx.new_sketch(comp, "RTC pocket")
    sbx.rect(ctx, sketch, "rtc_x0 - rtc_clr", "rtc_y0 - rtc_clr", "rtc_w + 2 * rtc_clr", "rtc_l + 2 * rtc_clr")
    sbx.extrude(comp, sbx.all_profiles(sketch), "z_rtc_back - 1 mm", "rtc_t + 1 mm", sbx.CUT, "RTC pocket", lid)

    # Lid cuts
    sketch = sbx.new_sketch(comp, "LCD window")
    sbx.rect(ctx, sketch, "lcd_cx - lcd_win_w / 2", "lcd_cy - lcd_win_h / 2", "lcd_win_w", "lcd_win_h")
    sbx.extrude(comp, sbx.all_profiles(sketch), "body_h", "lid_t", sbx.CUT, "LCD window", lid)
    wx0, wx1 = ctx.mm("lcd_cx - lcd_win_w / 2") - 0.05, ctx.mm("lcd_cx + lcd_win_w / 2") + 0.05
    wy0, wy1 = ctx.mm("lcd_cy - lcd_win_h / 2") - 0.05, ctx.mm("lcd_cy + lcd_win_h / 2") + 0.05
    window_edges = sbx.find_edges(
        lid, lambda x0, x1, y0, y1, z0, z1, e: abs(z0 - front_z) < 0.001 and abs(z1 - front_z) < 0.001
        and x0 > wx0 and x1 < wx1 and y0 > wy0 and y1 < wy1)
    sbx.chamfer(comp, window_edges, "1 mm", "LCD window chamfer")

    sketch = sbx.new_sketch(comp, "LCD insert holes")
    for x, y in lcd_points:
        sbx.circle(ctx, sketch, x, y, "m25_insert_d")
    sbx.extrude(comp, sbx.all_profiles(sketch), "body_h - lcd_post_h", "5 mm", sbx.CUT, "LCD insert holes", lid)

    sketch = sbx.new_sketch(comp, "Light pipe bores")
    for x, y in led_points:
        sbx.circle(ctx, sketch, x, y, "lp_bore_d")
    sbx.extrude(comp, sbx.all_profiles(sketch), "z_chim", "enc_d - z_chim", sbx.CUT, "Light pipe bores", lid)

    sketch = sbx.new_sketch(comp, "Switch button bore")
    sbx.circle(ctx, sketch, "sw_x", "sw_y", "plunger_bore_d")
    sbx.extrude(comp, sbx.all_profiles(sketch), "body_h - collar_len", "collar_len + lid_t", sbx.CUT, "Switch button bore", lid)

    sketch = sbx.new_sketch(comp, "RTC bracket insert holes")
    for x in ("rtc_boss_xl", "rtc_boss_xr"):
        sbx.circle(ctx, sketch, x, "rtc_boss_y", "m3_insert_d")
    sbx.extrude(comp, sbx.all_profiles(sketch), "z_rtc_back + 0.2 mm", "clamp_insert_depth", sbx.CUT, "RTC bracket insert holes", lid)

    sketch = sbx.new_sketch(comp, "Lid screw holes")
    for x in ("lid_screw_inset", "enc_w - lid_screw_inset"):
        for y in ("lid_screw_inset", "enc_h - lid_screw_inset"):
            sbx.circle(ctx, sketch, x, y, "m3_clear_d")
    sbx.extrude(comp, sbx.all_profiles(sketch), "body_h", "lid_t", sbx.CUT, "Lid screw holes", lid)
    sbx.chamfer(comp, sbx.circular_edges(lid, front_z, ctx.mm("m3_clear_d")), "1.5 mm", "Lid screw countersinks")

    # Front legends: brand, channel labels, power labels
    enc_w, led_x = ctx.mm("enc_w"), ctx.mm("led_x")
    entries = [("SPARKBOX LABS", 7.0, enc_w / 2, 13.0, "center")]
    for label, expression in (("CH1", "pcb_ytop - led1_y_k"), ("CH2", "pcb_ytop - led2_y_k"), ("CH3", "pcb_ytop - led3_y_k")):
        entries.append((label, 4.5, led_x + 5.5, ctx.mm(expression), "left"))
    entries.append(("PWR", 4.5, ctx.mm("pwr_x") + 5.5, ctx.mm("pwr_y"), "left"))
    entries.append(("ON/OFF", 4.5, ctx.mm("sw_x") + 6.5, ctx.mm("sw_y"), "left"))
    text_cut(ctx, sbx, comp, lid, "Front legends", entries, "enc_d - text_depth", "text_depth", "Front legends")

    # ------------------------------------------------------------------ BODY rear label
    body_comp = ctx.component("Enclosure_Body", assembly)
    body = ctx.body(body_comp, "Body")
    text_cut(ctx, sbx, body_comp, body, "Rear label", [("SB-REL3-ENC  V0.0.1", 5.0, enc_w / 2, 62.0, "center")],
             "0", "0.4 mm", "Rear label", flip=True)

    # ------------------------------------------------------------------ LIGHT PIPE (x4 identical)
    comp = ctx.component("Light_Pipe", assembly)
    x, y = led_points[0]
    sketch = sbx.new_sketch(comp, "Light pipe flange")
    sbx.circle(ctx, sketch, x, y, "lp_flange_d")
    pipe = sbx.extrude(comp, sbx.all_profiles(sketch), "z_lp_bot", "lp_flange_t", sbx.NEW_BODY, "Light pipe flange").bodies.item(0)
    pipe.name = "Light_Pipe"
    sketch = sbx.new_sketch(comp, "Light pipe stem")
    sbx.circle(ctx, sketch, x, y, "lp_d")
    sbx.extrude(comp, sbx.all_profiles(sketch), "z_lp_bot + lp_flange_t", "enc_d - z_lp_bot - lp_flange_t", sbx.JOIN,
                "Light pipe stem", pipe)
    base_x, base_y = ctx.ev(x), ctx.ev(y)
    for other_x, other_y in led_points[1:]:
        transform = adsk.core.Matrix3D.create()
        transform.translation = adsk.core.Vector3D.create(ctx.ev(other_x) - base_x, ctx.ev(other_y) - base_y, 0)
        assembly.occurrences.addExistingComponent(comp, transform)

    # ------------------------------------------------------------------ SWITCH PLUNGER
    comp = ctx.component("Switch_Plunger", assembly)
    sketch = sbx.new_sketch(comp, "Plunger body")
    sbx.circle(ctx, sketch, "sw_x", "sw_y", "plunger_body_d")
    z_foot = "z_pcb_top + sw_cap_h + sw_free_gap"
    plunger = sbx.extrude(comp, sbx.all_profiles(sketch), z_foot, "body_h - collar_len - (" + z_foot + ")", sbx.NEW_BODY,
                          "Plunger body").bodies.item(0)
    plunger.name = "Switch_Plunger"
    sketch = sbx.new_sketch(comp, "Plunger button")
    sbx.circle(ctx, sketch, "sw_x", "sw_y", "plunger_d")
    sbx.extrude(comp, sbx.all_profiles(sketch), "body_h - collar_len", "collar_len + lid_t + btn_proud", sbx.JOIN,
                "Plunger button", plunger)
    top_z = ctx.mm("enc_d + btn_proud")
    sbx.chamfer(comp, sbx.circular_edges(plunger, top_z, ctx.mm("plunger_d")), "0.5 mm", "Button chamfer")

    # ------------------------------------------------------------------ RTC BRACKET
    comp = ctx.component("RTC_Bracket", assembly)
    sketch = sbx.new_sketch(comp, "RTC bracket outline")
    sbx.rect(ctx, sketch, "rtc_x0 - rtc_clr - boss_d", "rtc_y0 - 0.5 mm", "rtc_w + 2 * rtc_clr + 2 * boss_d", "rtc_l + 1 mm")
    bracket = sbx.extrude(comp, sbx.all_profiles(sketch), "z_rtc_back - rtc_brk_t", "rtc_brk_t", sbx.NEW_BODY,
                          "RTC bracket plate").bodies.item(0)
    bracket.name = "RTC_Bracket"
    sketch = sbx.new_sketch(comp, "RTC bracket openings")
    sbx.rect(ctx, sketch, "rtc_x0", "rtc_y0 + 2.5 mm", "rtc_w", "rtc_l - 5 mm")
    sbx.rect(ctx, sketch, "rtc_x0 + 2.5 mm", "rtc_y0 + rtc_l - 2.5 mm", "rtc_w - 5 mm", "3.5 mm")
    for x in ("rtc_boss_xl", "rtc_boss_xr"):
        sbx.circle(ctx, sketch, x, "rtc_boss_y", "m3_clear_d")
    sbx.extrude(comp, sbx.all_profiles(sketch), "z_rtc_back - rtc_brk_t", "rtc_brk_t", sbx.CUT, "RTC bracket openings", bracket)

    # ------------------------------------------------------------------ PZEM CLAMP (x2 identical)
    comp = ctx.component("PZEM_Clamp", assembly)
    sketch = sbx.new_sketch(comp, "PZEM clamp outline")
    sbx.rect(ctx, sketch, "pz_xa - 5 mm", "pz_boss_y - boss_d / 2", "10 mm", "boss_d + pzem_clr + clamp_bite")
    clamp = sbx.extrude(comp, sbx.all_profiles(sketch), "z_pzem_top", "clamp_t", sbx.NEW_BODY, "PZEM clamp plate").bodies.item(0)
    clamp.name = "PZEM_Clamp"
    sketch = sbx.new_sketch(comp, "PZEM clamp hole")
    sbx.circle(ctx, sketch, "pz_xa", "pz_boss_y", "m3_clear_d")
    sbx.extrude(comp, sbx.all_profiles(sketch), "z_pzem_top", "clamp_t", sbx.CUT, "PZEM clamp hole", clamp)
    transform = adsk.core.Matrix3D.create()
    transform.translation = adsk.core.Vector3D.create(ctx.ev("pz_xb - pz_xa"), 0, 0)
    assembly.occurrences.addExistingComponent(comp, transform)

    if ctx.design.snapshots.hasPendingSnapshot:
        ctx.design.snapshots.add()
