# Ep 19 Pirate Island: PIRATE SHIP "BRO PEARL" at sea (origin x=3600).
# Wooden deck (cast stands on it), side rails with posts, main mast + big cream sail with a purple star, crow's nest, purple star flag,
# captain's wheel on a raised step (back-right), barrels incl. Buddy's SNACK barrel (left), a cute cannon (right), crates + rope coils.
# Around the ship: animated sea (Wave modifier), far deep sea, gradient sky, clouds, and PIRATE ISLAND (sand + green hill + palms) ahead.
# Ship motion is sold by bobbing/rolling the whole horizon (sea, sky, island, clouds) gently instead of the deck.
import bpy, math, random
from mathutils import Vector
import sets2
from sets2 import SETS, M, M_wood, box, cyl, sph, plane, area, col
from sets_beach import palm, grid, cone

FR = 16001

def _text(name, s, loc, size, mat, coll, rot=(math.radians(90), 0, 0)):
    cu = bpy.data.curves.new(name, "FONT"); cu.body = s; cu.size = size; cu.align_x = "CENTER"; cu.align_y = "CENTER"; cu.extrude = 0.01
    o = bpy.data.objects.new(name, cu); coll.objects.link(o); o.location = loc; o.rotation_euler = rot; o.data.materials.append(mat); return o

def _torus(name, R, r, loc, mat, coll, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_torus_add(major_radius=R, minor_radius=r, major_segments=40, minor_segments=10, location=loc, rotation=rot)
    o = bpy.context.active_object; o.name = name
    for cc in list(o.users_collection): cc.objects.unlink(o)
    coll.objects.link(o); o.data.materials.append(mat)
    for p in o.data.polygons: p.use_smooth = True
    return o

def _star_mesh(name, r1, r2, depth, loc, mat, coll, rot=(math.radians(90), 0, 0)):
    import bmesh
    bm = bmesh.new(); pts = []
    for k in range(10):
        a = math.pi / 2 + k * math.pi / 5; r = r1 if k % 2 == 0 else r2
        pts.append(bm.verts.new((math.cos(a) * r, math.sin(a) * r, 0)))
    f = bm.faces.new(pts); bmesh.ops.extrude_face_region(bm, geom=[f])
    for v in bm.verts:
        if abs(v.co.z) < 1e-6 and v not in pts: pass
    for v in bm.verts[10:]: v.co.z = depth
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); me.materials.append(mat)
    o = bpy.data.objects.new(name, me); coll.objects.link(o); o.location = loc; o.rotation_euler = rot; return o

def barrel(name, loc, c, wood, band, h=0.9, r=0.34, label=None, lab_mat=None):
    g = bpy.data.objects.new(name, None); c.objects.link(g); g.location = loc
    b = sph(name + "_body", r, (0, 0, h / 2), wood, c, scale=(1, 1, h / (2 * r) * 1.05), seg=24); b.parent = g
    for z in (0.12, h / 2, h - 0.12):
        rr = r * (0.93 if z != h / 2 else 1.04)
        t = _torus(name + f"_band{z:.2f}", rr, 0.018, (0, 0, z), band, c); t.parent = g
    cyl(name + "_lid", r * 0.86, 0.02, (0, 0, h - 0.01), wood, c, 24).parent = g
    if label:
        lb = _text(name + "_lab", label, (0, -r * 1.02, h * 0.5), 0.13, lab_mat, c); lb.parent = g
    return g

def build_ship(O=Vector((3600, 0, 0))):
    sn = "ship"; c = col(sn); rnd = random.Random(19)
    deck = M_wood("sh_deck", (0.62, 0.40, 0.20), (0.48, 0.29, 0.13), rough=0.55, scale=2.2, coat=0.15)
    hullm = M_wood("sh_hull", (0.40, 0.21, 0.09), (0.28, 0.14, 0.06), rough=0.5, scale=1.8, coat=0.2)
    rail = M_wood("sh_rail", (0.55, 0.32, 0.14), (0.40, 0.22, 0.09), rough=0.45, scale=3.0, coat=0.3)
    gold = M("sh_gold", (1.0, 0.72, 0.15), 0.25, metal=0.8)
    cream = M("sh_sail", (0.98, 0.93, 0.80), 0.8)
    purple = M("sh_purple", (0.45, 0.10, 0.75), 0.4, coat=0.4)
    yel = M("sh_yel", (1.0, 0.82, 0.05), 0.35, emit=(1.0, 0.8, 0.1), emit_str=0.25)
    black = M("sh_black", (0.04, 0.04, 0.05), 0.35, metal=0.4)
    rope = M("sh_rope", (0.78, 0.66, 0.42), 0.9, bump=0.4, bump_scale=200)
    red = M("sh_red", (0.85, 0.12, 0.10), 0.4, coat=0.4)
    white = M("sh_white", (0.97, 0.97, 0.97), 0.6)
    sea = M("sh_sea", (0.03, 0.36, 0.62), 0.07, coat=1.0)
    deep = M("sh_deep", (0.02, 0.24, 0.50), 0.1, coat=0.8)
    sand = M("sh_sand", (0.93, 0.80, 0.56), 0.95)
    hill = M("sh_hill", (0.18, 0.55, 0.20), 0.85, bump=0.4, bump_scale=30)
    rock = M("sh_rock", (0.45, 0.42, 0.40), 0.9, bump=0.5, bump_scale=20)
    # ---------------- the SHIP (static; the world bobs around it) ----------------
    L0, L1 = O.y - 7.0, O.y + 4.4   # deck extent along y (camera looks +y toward the bow)
    W = 7.0
    box(sn + "_deck", (W, L1 - L0, 0.12), (O.x, (L0 + L1) / 2, -0.06), deck, c, 0)
    for i in range(int(W / 0.35) + 1):   # plank lines
        x = O.x - W / 2 + i * 0.35
        box(sn + f"_plank{i}", (0.012, L1 - L0, 0.004), (x, (L0 + L1) / 2, 0.002), M("sh_gap", (0.25, 0.14, 0.06), 0.8), c, 0)
    # hull sides (seen when camera looks over the rail) and bow
    for sx in (-1, 1):
        box(sn + f"_hull{sx}", (0.18, L1 - L0, 1.6), (O.x + sx * (W / 2 + 0.09), (L0 + L1) / 2, -0.55), hullm, c, 0.02)
        box(sn + f"_bulwark{sx}", (0.12, L1 - L0, 0.75), (O.x + sx * (W / 2 - 0.02), (L0 + L1) / 2, 0.38), hullm, c, 0.02)
        box(sn + f"_rail{sx}", (0.22, L1 - L0, 0.07), (O.x + sx * (W / 2 - 0.02), (L0 + L1) / 2, 0.80), rail, c, 0.02)
        for k in range(12):
            y = L0 + 0.4 + k * (L1 - L0 - 0.8) / 11
            box(sn + f"_post{sx}_{k}", (0.1, 0.1, 0.8), (O.x + sx * (W / 2 - 0.02), y, 0.4), rail, c, 0.01)
        # gold trim stripe on the outside
        box(sn + f"_trim{sx}", (0.02, L1 - L0, 0.06), (O.x + sx * (W / 2 + 0.19), (L0 + L1) / 2, 0.15), gold, c, 0)
    # bow: raised forecastle step + pointed rail
    box(sn + "_fore", (W, 1.4, 0.35), (O.x, L1 - 0.7, 0.17), deck, c, 0.02)
    for sx in (-1, 1):
        box(sn + f"_bowrail{sx}", (0.12, 2.6, 0.08), (O.x + sx * 1.6, L1 + 0.9, 1.15), rail, c, 0.01, rot=(0, 0, math.radians(sx * 35)))
        box(sn + f"_bowside{sx}", (0.14, 2.6, 0.9), (O.x + sx * 1.6, L1 + 0.9, 0.55), hullm, c, 0.02, rot=(0, 0, math.radians(sx * 35)))
    box(sn + "_bowsprit", (0.12, 3.6, 0.12), (O.x, L1 + 2.6, 1.3), rail, c, 0.02, rot=(math.radians(14), 0, 0))
    # ---- main mast, sail, crow's nest, flag ----
    MX, MY = O.x - 1.3, O.y + 1.6
    cyl(sn + "_mast", 0.16, 9.0, (MX, MY, 4.5), rail, c, 20)
    for z, w_ in ((6.6, 4.2), (3.0, 4.8)):
        cyl(sn + f"_yard{z}", 0.07, w_, (MX, MY - 0.2, z), rail, c, 12, rot=(0, math.radians(90), 0))
    sail = grid(sn + "_sailm", 4.4, 3.4, 16, 12, (MX, MY - 0.28, 4.8), cream, c)
    sail.rotation_euler = (math.radians(90), 0, 0)
    for v in sail.data.vertices:   # billow toward camera
        u = v.co.x / 2.2; w = v.co.y / 1.7
        v.co.z = -0.45 * (1 - u * u) * (1 - 0.6 * w * w)
    _star_mesh(sn + "_sailstar", 0.75, 0.32, 0.02, (MX, MY - 0.78, 4.85), purple, c)
    _text(sn + "_sailtxt", "BRO PEARL", (MX, MY - 0.72, 3.55), 0.32, purple, c)
    _torus(sn + "_nest", 0.55, 0.07, (MX, MY, 7.4), rail, c)
    cyl(sn + "_nestfloor", 0.55, 0.06, (MX, MY, 7.05), rail, c, 24)
    for k in range(10):
        a = k / 10 * 2 * math.pi
        box(sn + f"_nestslat{k}", (0.06, 0.12, 0.4), (MX + math.cos(a) * 0.55, MY + math.sin(a) * 0.55, 7.22), rail, c, 0, rot=(0, 0, a))
    flag = grid(sn + "_flag", 1.1, 0.7, 10, 6, (MX + 0.58, MY, 8.75), purple, c); flag.rotation_euler = (math.radians(90), 0, 0)
    _star_mesh(sn + "_flagstar", 0.2, 0.09, 0.01, (MX + 0.58, MY - 0.03, 8.75), yel, c)
    fw = flag.modifiers.new("flap", "WAVE"); fw.use_x = True; fw.use_y = False; fw.height = 0.06; fw.width = 0.5; fw.speed = 0.12
    fw.use_cyclic = True; fw.lifetime = 0
    # rope ladders (shrouds) from rail to nest
    for sx in (-1, 1):
        for k in range(5):
            x0 = O.x + sx * (W / 2 - 0.05); y0 = MY - 0.8 + k * 0.4
            p0 = Vector((x0, y0, 0.85)); p1 = Vector((MX + sx * 0.4, MY, 7.0)); d = p1 - p0
            cy_ = cyl(sn + f"_shroud{sx}{k}", 0.012, d.length, (p0 + p1) / 2, rope, c, 6)
            cy_.rotation_mode = "QUATERNION"; cy_.rotation_quaternion = d.to_track_quat("Z", "Y")
    # ---- captain's wheel on a raised step (back-right) ----
    WX, WY = O.x + 1.9, O.y + 2.4
    box(sn + "_wheelstep", (2.2, 1.6, 0.25), (WX, WY + 0.2, 0.12), deck, c, 0.02)
    box(sn + "_wheelpost", (0.22, 0.22, 1.0), (WX, WY + 0.25, 0.75), rail, c, 0.02)
    wheel = bpy.data.objects.new(sn + "_wheel", None); c.objects.link(wheel); wheel.location = (WX, WY + 0.08, 1.3)
    wheel.rotation_euler = (math.radians(90), 0, 0)
    _torus(sn + "_wheelring", 0.48, 0.035, (0, 0, 0), rail, c).parent = wheel
    cyl(sn + "_wheelhub", 0.1, 0.12, (0, 0, 0), gold, c, 16).parent = wheel
    for k in range(8):
        a = k / 8 * 2 * math.pi
        sp = box(sn + f"_spoke{k}", (0.04, 0.72 * 2, 0.04), (0, 0, 0), rail, c, 0.005, rot=(0, 0, a)); sp.parent = wheel; sp.scale = (1, 0.5, 1)
        hd = cyl(sn + f"_handle{k}", 0.03, 0.22, (math.cos(a) * 0.62, math.sin(a) * 0.62, 0), rail, c, 8, rot=(0, math.radians(90), a)); hd.parent = wheel
    # ---- barrels (left) incl. Buddy's SNACK barrel, crates, rope coils ----
    band = M("sh_band", (0.25, 0.25, 0.28), 0.4, metal=0.7)
    labm = M("sh_lab", (1.0, 0.95, 0.85), 0.5, emit=(1, 0.9, 0.7), emit_str=0.15)
    BX, BY = O.x - 2.6, O.y + 0.2
    barrels = [barrel(sn + "_barrel0", (BX, BY, 0), c, hullm, band),
               barrel(sn + "_barrel1", (BX + 0.1, BY + 0.85, 0), c, hullm, band),
               barrel(sn + "_snack", (BX + 0.55, BY - 0.9, 0), c, M_wood("sh_snackw", (0.75, 0.48, 0.22), (0.6, 0.36, 0.15), scale=2.5), band, label="SNACKS", lab_mat=red)]
    for i, (x, y, s) in enumerate([(BX - 0.1, BY + 1.8, 0.6), (BX + 0.5, BY + 1.9, 0.45)]):
        box(sn + f"_crate{i}", (s, s, s), (x, y, s / 2), hullm, c, 0.02)
    for i, (x, y) in enumerate([(O.x + 2.6, O.y - 2.4), (O.x - 2.8, O.y - 3.4)]):
        for k in range(4):
            _torus(sn + f"_coil{i}_{k}", 0.28 - k * 0.05, 0.035, (x, y, 0.04 + k * 0.06), rope, c)
    # ---- cute cannon (right side, pointing out) ----
    CX, CY = O.x + 2.75, O.y - 0.4
    box(sn + "_cannonbase", (0.6, 0.7, 0.25), (CX, CY, 0.2), hullm, c, 0.03)
    for sy in (-1, 1):
        cyl(sn + f"_cwheel{sy}", 0.18, 0.06, (CX - 0.2, CY + sy * 0.25, 0.18), hullm, c, 16, rot=(math.radians(90), 0, 0))
        cyl(sn + f"_cwheel2{sy}", 0.18, 0.06, (CX + 0.2, CY + sy * 0.25, 0.18), hullm, c, 16, rot=(math.radians(90), 0, 0))
    cannon = cyl(sn + "_cannon", 0.16, 1.0, (CX + 0.2, CY, 0.5), black, c, 20, rot=(0, math.radians(75), 0))
    _torus(sn + "_cannonlip", 0.17, 0.03, (CX + 0.68, CY, 0.63), black, c, rot=(0, math.radians(75), 0))
    # treasure-map table (front-left, for the map scenes)
    TX, TY = O.x - 0.9, O.y - 2.2
    # (left empty: the map prop is held / placed by props)
    # ---------------- the WORLD that bobs (sea, sky, island, clouds) ----------------
    world = bpy.data.objects.new(sn + "_world", None); c.objects.link(world); world.location = (O.x, O.y, 0)
    def W_(o):
        o.parent = world; o.location = (o.location.x - O.x, o.location.y - O.y, o.location.z); return o
    s1 = grid(sn + "_sea", 220, 140, 140, 90, (O.x, O.y + 20, -1.05), sea, c)
    wv = s1.modifiers.new("waves", "WAVE"); wv.use_x = True; wv.use_y = True; wv.height = 0.12; wv.width = 3.0; wv.speed = 0.05; wv.narrowness = 1.4
    wv.use_cyclic = True; wv.lifetime = 0; wv.damping_time = 0
    W_(s1)
    W_(box(sn + "_deepsea", (900, 600, 0.02), (O.x, O.y + 250, -1.1), deep, c, 0))
    skym = sets2.M_sky_window("sh_skym", top=(0.25, 0.55, 0.98), bottom=(0.85, 0.94, 1.0), strength=2.4, trees=False)
    W_(plane(sn + "_sky", (700, 200), (O.x, O.y + 160, 40), skym, c, rot=(math.radians(90), 0, 0)))
    W_(plane(sn + "_skyl", (500, 200), (O.x - 120, O.y + 40, 40), skym, c, rot=(math.radians(90), 0, math.radians(90))))
    W_(plane(sn + "_skyr", (500, 200), (O.x + 120, O.y + 40, 40), skym, c, rot=(math.radians(90), 0, math.radians(90))))
    W_(plane(sn + "_skyb", (500, 200), (O.x, O.y - 120, 40), skym, c, rot=(math.radians(90), 0, 0)))
    # Pirate Island ahead (slightly right)
    IX, IY = O.x + 9.0, O.y + 58.0
    W_(sph(sn + "_isl_sand", 9.0, (IX, IY, -6.6), sand, c, scale=(1.8, 1.0, 1.0), seg=32))
    W_(sph(sn + "_isl_hill", 6.0, (IX + 2.0, IY + 3.0, -2.2), hill, c, scale=(1.4, 1.0, 1.1), seg=32))
    W_(sph(sn + "_isl_rock", 2.5, (IX - 6.0, IY + 1.0, -0.8), rock, c, scale=(1.0, 0.8, 1.5), seg=16))
    for i, (x, y, h, lean, yaw) in enumerate([(-4, -2, 5.0, 14, 20), (-1, -3, 4.2, 8, 150), (5, -2.5, 4.6, 16, 170), (8, -1, 4.0, 10, 30)]):
        pg = palm(sn + f"_ipalm{i}", (IX + x, IY + y, 1.6), c, h, lean, yaw, seed=30 + i)
        W_(pg)
    clouds = []
    cm = M("sh_cloud", (1, 1, 1), 0.9, emit=(1, 1, 1), emit_str=0.6)
    for i in range(7):
        g = bpy.data.objects.new(sn + f"_cloud{i}", None); c.objects.link(g)
        cx, cy, cz = rnd.uniform(-60, 60), rnd.uniform(60, 120), rnd.uniform(14, 28)
        g.location = (O.x + cx, O.y + cy, cz)
        for k in range(5):
            sph(sn + f"_cl{i}_{k}", rnd.uniform(2.5, 4.5), (rnd.uniform(-5, 5), rnd.uniform(-1, 1), rnd.uniform(-1, 1.2)), cm, c, scale=(1.6, 0.8, 0.8), seg=12).parent = g
        W_(g)
        for f in range(1, FR, 40):
            g.location.x = cx + f * 0.002; g.keyframe_insert("location", frame=f, index=0)
        clouds.append(g)
    # gentle ship motion: the horizon rolls/pitches/bobs
    for f in range(1, FR, 6):
        world.rotation_euler = (0.018 * math.sin(f / 61.0) + 0.006 * math.sin(f / 23.0), 0.026 * math.sin(f / 47.0), 0)
        world.location.z = 0.10 * math.sin(f / 37.0)
        world.keyframe_insert("rotation_euler", frame=f); world.keyframe_insert("location", frame=f, index=2)
    # gulls
    gm = M("sh_gull", (0.97, 0.97, 0.97), 0.6)
    for i in range(3):
        g = bpy.data.objects.new(sn + f"_gull{i}", None); c.objects.link(g)
        sph(sn + f"_gullb{i}", 0.15, (0, 0, 0), gm, c, scale=(1.6, 0.6, 0.6), seg=10).parent = g
        for sx in (-1, 1):
            w_ = bpy.data.objects.new(sn + f"_gullwp{i}{sx}", None); c.objects.link(w_); w_.parent = g
            box(sn + f"_gullw{i}{sx}", (0.2, 0.55, 0.015), (0, sx * 0.28, 0), gm, c, 0).parent = w_
            for f in range(1, FR, 4):
                w_.rotation_euler = (sx * 0.5 * math.sin((f + i * 7) / 9.0 * 2 * math.pi), 0, 0); w_.keyframe_insert("rotation_euler", frame=f)
        R_, H_, cx, cy = 7 + 2 * i, 9 + 1.5 * i, O.x + rnd.uniform(-4, 4), O.y + 14 + 4 * i
        for f in range(1, FR, 12):
            t = (f + i * 200) / (500 + 60 * i) * 2 * math.pi
            g.location = (cx + math.cos(t) * R_, cy + math.sin(t) * R_ * 0.5, H_ + 0.4 * math.sin(t * 3)); g.rotation_euler = (0, 0, t + math.pi / 2)
            g.keyframe_insert("location", frame=f); g.keyframe_insert("rotation_euler", frame=f)
    # ---------------- lights ----------------
    sun = bpy.data.objects.new(sn + "_sunlight", bpy.data.lights.new(sn + "_sunlight", "SUN")); c.objects.link(sun)
    sun.data.energy = 4.6; sun.data.color = (1.0, 0.93, 0.80); sun.data.angle = math.radians(3); sun.location = (O.x, O.y, 12)
    sun.rotation_euler = (math.radians(50), 0, math.radians(-150))
    area(sn + "_skyfill", (O.x, O.y - 4, 7.0), (O.x, O.y + 2, 0.5), 700, 9.0, c, (0.75, 0.86, 1.0))
    area(sn + "_front", (O.x - 1.5, O.y - 5.4, 2.6), (O.x, O.y + 1.0, 0.9), 420, 4.0, c, (1.0, 0.94, 0.86))
    area(sn + "_bounce", (O.x, O.y - 1.0, 0.05), (O.x, O.y - 1.0, 2.0), 110, 6.0, c, (1.0, 0.85, 0.6))
    SETS[sn] = dict(origin=O, coll=c, wheel=wheel, barrels=barrels, snack=barrels[2], cannon=(CX, CY), mast=(MX, MY), wheel_xy=(WX, WY),
                    island=(IX, IY), world=world, clouds=clouds,
                    cams={"ship_wide": ((O.x + 0.1, O.y - 6.2, 1.7), (O.x, O.y + 1.2, 1.15), 24),
                          "low_wide": ((O.x - 1.1, O.y - 5.6, 0.5), (O.x + 0.2, O.y + 1.2, 1.4), 22),
                          "high_wide": ((O.x + 0.3, O.y - 6.6, 3.6), (O.x, O.y + 0.6, 0.5), 24),
                          "insert:wheel": ((WX - 0.9, WY - 2.2, 1.6), (WX, WY, 1.25), 34),
                          "insert:nest": ((MX + 1.6, MY - 4.5, 1.6), (MX, MY, 7.3), 28),
                          "insert:island": ((O.x - 0.4, O.y + 2.8, 1.9), (IX, IY, 2.0), 34),
                          "insert:sea": ((O.x + 2.4, O.y - 1.0, 1.6), (O.x + 30, O.y + 20, -1.0), 30),
                          "insert:snack": ((BX + 1.6, BY - 2.8, 1.0), (BX + 0.55, BY - 0.9, 0.55), 34),
                          "insert:cannon": ((CX - 1.6, CY - 1.8, 1.0), (CX + 0.3, CY, 0.55), 32)})
    return SETS[sn]

sets2.build_ship = build_ship
