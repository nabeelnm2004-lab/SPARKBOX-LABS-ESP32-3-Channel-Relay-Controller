
"""Stage 2: internal features of the enclosure body."""

PARAMETERS = [
    ("ct_y", "pz_y0 + pzem_w / 2", "Y of CT lead entry (PZEM centreline)"),
    ("kh_y", "enc_h - kh_from_top", "Y of keyhole screw seat"),
    ("kh_cav_w", "kh_entry_d + 0.5 mm", "Keyhole head cavity width"),
    ("kh_dome_w", "kh_cav_w + 2.5 mm", "Keyhole dome width"),
    ("kh_dome_l", "kh_dome_w + kh_travel", "Keyhole dome length"),
    ("kh_dome_z", "kh_skin + kh_cavity_h + kh_cap", "Z of keyhole dome top (must stay below PCB)"),
    ("hook_d", "1.5 mm", "PZEM wall hook depth"),
    ("hook_w", "10 mm", "PZEM wall hook width"),
    ("lock_tube_d", "11.5 mm", "Locking-screw shroud outer diameter"),
    ("lock_bore_d", "9 mm", "Locking-screw shroud bore"),
    ("lock_hole_d", "4.5 mm", "Locking-screw hole in base"),
    ("seat_wall", "1.5 mm", "Module corner guide wall"),
    ("seat_in", "2.5 mm", "Module corner seat width under PCB"),
    ("clamp_insert_depth", "4.8 mm", "Insert hole depth in PZEM clamp bosses"),
    ("pz_xa", "pz_x0 + pzem_l * 0.25", "X of first PZEM clamp/hook"),
    ("pz_xb", "pz_x0 + pzem_l * 0.75", "X of second PZEM clamp/hook"),
    ("ped_x", "enc_w - wall - ped_wall_gap - ped_len", "X of cable-tie pedestals"),
]


def build(ctx, sbx):
    for name, expression, comment in PARAMETERS:
        ctx.param(name, expression, comment)

    assembly = ctx.component("SPARKBOX_REL3_Enclosure_Assembly")
    comp = ctx.component("Enclosure_Body", assembly)
    body = ctx.body(comp, "Body")

    left_x = "pcb_x0 + hole_inset_x"
    right_x = "pcb_x0 + pcb_w - hole_inset_x"
    upper_y = "pcb_ytop - hole_inset_top"
    lower_y = "pcb_y0 + hole_inset_bottom"
    standoff_points = [(left_x, upper_y), (right_x, upper_y), (left_x, lower_y), (right_x, lower_y)]
    terminal_ys = ["pcb_ytop - j1_y_k", "pcb_ytop - j4_y_k", "pcb_ytop - j5_y_k", "pcb_ytop - j6_y_k"]
    keyhole_xs = ["kh_inset_x", "enc_w - kh_inset_x"]
    far_x = "enc_w - wall - lid_boss"
    far_y = "enc_h - wall - lid_boss"

    # Wall-mount keyhole domes: closed caps keep the wall screws out of the cavity
    sketch = sbx.new_sketch(comp, "Keyhole domes")
    for x in keyhole_xs:
        sbx.rect(ctx, sketch, x + " - kh_dome_w / 2", "kh_y - kh_travel - kh_dome_w / 2", "kh_dome_w", "kh_dome_l")
    sbx.extrude(comp, sbx.all_profiles(sketch), "base_t", "kh_dome_z - base_t", sbx.JOIN, "Keyhole domes", body)

    # PCB standoffs
    sketch = sbx.new_sketch(comp, "PCB standoffs")
    for x, y in standoff_points:
        sbx.circle(ctx, sketch, x, y, "standoff_d")
    sbx.extrude(comp, sbx.all_profiles(sketch), "base_t", "standoff_h", sbx.JOIN, "PCB standoffs", body)

    # Corner lid-screw bosses
    sketch = sbx.new_sketch(comp, "Lid bosses")
    boss_size = "lid_boss + 0.2 mm"
    sbx.rect(ctx, sketch, "wall - 0.2 mm", "wall - 0.2 mm", boss_size, boss_size)
    sbx.rect(ctx, sketch, far_x, "wall - 0.2 mm", boss_size, boss_size)
    sbx.rect(ctx, sketch, "wall - 0.2 mm", far_y, boss_size, boss_size)
    sbx.rect(ctx, sketch, far_x, far_y, boss_size, boss_size)
    sbx.extrude(comp, sbx.all_profiles(sketch), "base_t", "inner_depth", sbx.JOIN, "Lid bosses", body)

    # PZEM corner seats and clamp bosses
    sketch = sbx.new_sketch(comp, "PZEM seats and clamp bosses")
    seat = "seat_wall + pzem_clr + seat_in"
    seat_left = "pz_x0 - pzem_clr - seat_wall"
    seat_right = "pz_x1 - seat_in"
    seat_low = "pz_y0 - pzem_clr - seat_wall"
    seat_high = "pz_y1 - seat_in"
    sbx.rect(ctx, sketch, seat_left, seat_low, seat, seat)
    sbx.rect(ctx, sketch, seat_right, seat_low, seat, seat)
    sbx.rect(ctx, sketch, seat_left, seat_high, seat, "seat_in + pzem_clr + 0.2 mm")
    sbx.rect(ctx, sketch, seat_right, seat_high, seat, "seat_in + pzem_clr + 0.2 mm")
    for x in ("pz_xa", "pz_xb"):
        sbx.circle(ctx, sketch, x, "pz_y0 - pzem_clr - boss_d / 2", "boss_d")
    sbx.extrude(comp, sbx.all_profiles(sketch), "base_t", "pzem_seat_h + pzem_t - 0.2 mm", sbx.JOIN,
                "PZEM seats and clamp bosses", body)

    sketch = sbx.new_sketch(comp, "PZEM pocket")
    sbx.rect(ctx, sketch, "pz_x0 - pzem_clr", "pz_y0 - pzem_clr", "pzem_l + 2 * pzem_clr", "pzem_w + 2 * pzem_clr")
    sbx.extrude(comp, sbx.all_profiles(sketch), "base_t + pzem_seat_h", "pzem_t + 1 mm", sbx.CUT, "PZEM pocket", body)

    # Cable-tie pedestals (strain relief) for AC IN, CH1-3 and CT
    sketch = sbx.new_sketch(comp, "Cable-tie pedestals")
    for y in terminal_ys + ["ct_y"]:
        sbx.rect(ctx, sketch, "ped_x", y + " - ped_w / 2", "ped_len", "ped_w")
    sbx.extrude(comp, sbx.all_profiles(sketch), "base_t", "ped_top_z - base_t", sbx.JOIN, "Cable-tie pedestals", body)

    # Locking-screw shroud
    sketch = sbx.new_sketch(comp, "Locking screw shroud")
    sbx.circle(ctx, sketch, "kh_inset_x", "lock_y", "lock_tube_d")
    sbx.circle(ctx, sketch, "kh_inset_x", "lock_y", "lock_bore_d")
    sbx.extrude(comp, sbx.ring_profile(sketch), "base_t", "z_pcb - 0.5 mm - base_t", sbx.JOIN, "Locking screw shroud", body)

    # Stress-relief fillets at standoff and clamp-boss bases
    base_z = ctx.mm("base_t")
    edges = sbx.circular_edges(body, base_z, ctx.mm("standoff_d"))
    for edge in sbx.circular_edges(body, base_z, ctx.mm("boss_d")):
        edges.add(edge)
    print("base fillet edges:", edges.count)
    sbx.fillet(comp, edges, "1 mm", "Boss base fillets")

    boss_inner = [ctx.mm("wall + lid_boss"), ctx.mm(far_x), ctx.mm(far_y)]
    corner_edges = sbx.find_edges(
        body,
        lambda x0, x1, y0, y1, z0, z1, e: z1 - z0 > 20 and x1 - x0 < 0.01 and y1 - y0 < 0.01
        and min(abs(x0 - boss_inner[0]), abs(x0 - boss_inner[1])) < 0.01
        and min(abs(y0 - boss_inner[0]), abs(y0 - boss_inner[2])) < 0.01)
    print("lid boss corner edges:", corner_edges.count)
    sbx.fillet(comp, corner_edges, "3 mm", "Lid boss corner fillets")

    # Insert holes
    sketch = sbx.new_sketch(comp, "PCB insert holes")
    for x, y in standoff_points:
        sbx.circle(ctx, sketch, x, y, "m3_insert_d")
    sbx.extrude(comp, sbx.all_profiles(sketch), "z_pcb - m3_insert_depth", "m3_insert_depth", sbx.CUT, "PCB insert holes", body)

    sketch = sbx.new_sketch(comp, "PZEM clamp insert holes")
    for x in ("pz_xa", "pz_xb"):
        sbx.circle(ctx, sketch, x, "pz_y0 - pzem_clr - boss_d / 2", "m3_insert_d")
    sbx.extrude(comp, sbx.all_profiles(sketch), "z_pzem_top - 0.2 mm - clamp_insert_depth", "clamp_insert_depth", sbx.CUT,
                "PZEM clamp insert holes", body)

    sketch = sbx.new_sketch(comp, "Lid insert holes")
    for x in ("lid_screw_inset", "enc_w - lid_screw_inset"):
        for y in ("lid_screw_inset", "enc_h - lid_screw_inset"):
            sbx.circle(ctx, sketch, x, y, "m3_insert_d")
    sbx.extrude(comp, sbx.all_profiles(sketch), "body_h - 9 mm", "9 mm", sbx.CUT, "Lid insert holes", body)

    # Wall-mount openings
    sketch = sbx.new_sketch(comp, "Keyhole slots")
    for x in keyhole_xs:
        sbx.circle(ctx, sketch, x, "kh_y - kh_travel", "kh_entry_d")
        sbx.rect(ctx, sketch, x + " - kh_slot_w / 2", "kh_y - kh_travel", "kh_slot_w", "kh_travel")
        sbx.circle(ctx, sketch, x, "kh_y", "kh_slot_w")
    sbx.extrude(comp, sbx.all_profiles(sketch), "0", "kh_skin", sbx.CUT, "Keyhole slots", body)

    sketch = sbx.new_sketch(comp, "Keyhole head cavities")
    for x in keyhole_xs:
        sbx.rect(ctx, sketch, x + " - kh_cav_w / 2", "kh_y - kh_travel - kh_cav_w / 2", "kh_cav_w", "kh_travel + kh_cav_w")
    sbx.extrude(comp, sbx.all_profiles(sketch), "kh_skin", "kh_cavity_h", sbx.CUT, "Keyhole head cavities", body)

    sketch = sbx.new_sketch(comp, "Locking screw hole")
    sbx.circle(ctx, sketch, "kh_inset_x", "lock_y", "lock_hole_d")
    sbx.extrude(comp, sbx.all_profiles(sketch), "0", "base_t", sbx.CUT, "Locking screw hole", body)

    # Cable entries in the right wall
    sketch = sbx.new_sketch(comp, "Cable entries", comp.yZConstructionPlane)
    for y in terminal_ys:
        sbx.circle_m(ctx, sketch, {"y": y, "z": "cable_z"}, "cable_hole_d")
    sbx.circle_m(ctx, sketch, {"y": "ct_y", "z": "cable_z"}, "ct_hole_d")
    sbx.extrude_axis(comp, sbx.all_profiles(sketch), sketch, "enc_w - wall - 1 mm", "wall + 2 mm", sbx.CUT, "Cable entries", body)

    # Cable-tie tunnel through all pedestals
    sketch = sbx.new_sketch(comp, "Cable-tie tunnel", comp.xZConstructionPlane)
    x0 = "ped_x + ped_len / 2 - tunnel_w / 2"
    x1 = "ped_x + ped_len / 2 + tunnel_w / 2"
    z0 = "ped_top_z - tunnel_roof - tunnel_h"
    z1 = "ped_top_z - tunnel_roof"
    sbx.polygon_m(ctx, sketch, [{"x": x0, "z": z0}, {"x": x1, "z": z0}, {"x": x1, "z": z1}, {"x": x0, "z": z1}])
    sbx.extrude_axis(comp, sbx.all_profiles(sketch), sketch, "20 mm", "enc_h - 32 mm", sbx.CUT, "Cable-tie tunnel", body)

    # PZEM retaining hooks on the top wall (45 degree underside prints without support)
    sketch = sbx.new_sketch(comp, "PZEM hook profile", comp.yZConstructionPlane)
    wall_y = "enc_h - wall"
    za = "z_pzem_top - 0.1 mm"
    sbx.polygon_m(ctx, sketch, [
        {"y": wall_y, "z": za},
        {"y": wall_y + " - hook_d", "z": za + " + hook_d"},
        {"y": wall_y, "z": za + " + 2 * hook_d"},
        {"y": wall_y + " + 0.5 mm", "z": za + " + 2 * hook_d"},
        {"y": wall_y + " + 0.5 mm", "z": za},
    ])
    sbx.extrude_axis(comp, sbx.all_profiles(sketch), sketch, "pz_xa - hook_w / 2", "hook_w", sbx.JOIN, "PZEM hook A", body)
    sbx.extrude_axis(comp, sbx.all_profiles(sketch), sketch, "pz_xb - hook_w / 2", "hook_w", sbx.JOIN, "PZEM hook B", body)
