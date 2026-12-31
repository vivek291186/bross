# Ep 14 + Song 9: BIRTHDAY PARTY ROOM (origin x=3200). Bright turquoise party hall with polka-dot walls, a glowing rainbow DANCE FLOOR
# (centre), a "HAPPY BIRTHDAY BUDDY" banner + balloon arch on the back wall, a cake table (back-left) with a 3-tier cake and 5 candles,
# a tower of presents (right), a star PINATA hanging from the ceiling (front-right), a disco ball, streamers, a DJ desk for Zoomy and
# balloon clusters in the corners. Returns handles so props can animate floor tiles, candles, pinata, disco ball and party lights.
import bpy, math, random
from mathutils import Vector
import sets2
from sets2 import SETS, M, M_wood, box, cyl, sph, plane, area, col, point

def _cone(name, r1, r2, h, loc, mat, coll, rot=(0, 0, 0), verts=16):
    bpy.ops.mesh.primitive_cone_add(vertices=verts, radius1=r1, radius2=r2, depth=h, location=loc, rotation=rot)
    o = bpy.context.active_object; o.name = name
    for cc in list(o.users_collection): cc.objects.unlink(o)
    coll.objects.link(o); o.data.materials.append(mat)
    for p in o.data.polygons: p.use_smooth = True
    return o

def _text(name, s, loc, size, mat, coll, rot=(math.radians(90), 0, 0)):
    cu = bpy.data.curves.new(name, "FONT"); cu.body = s; cu.size = size; cu.align_x = "CENTER"; cu.align_y = "CENTER"; cu.extrude = 0.012
    o = bpy.data.objects.new(name, cu); coll.objects.link(o); o.location = loc; o.rotation_euler = rot; o.data.materials.append(mat); return o

def _group(name, c, loc):
    g = bpy.data.objects.new(name, None); c.objects.link(g); g.location = loc; return g

BAL = [(0.95, 0.2, 0.3), (1.0, 0.8, 0.1), (0.2, 0.55, 1.0), (0.3, 0.85, 0.35), (0.85, 0.35, 0.95), (1.0, 0.5, 0.1)]

def balloon(name, loc, colr, c, s=1.0, string=True):
    m = M(f"pt_bal_{colr}", colr, 0.15, coat=1.0)
    b = sph(name, 0.16 * s, loc, m, c, scale=(1, 1, 1.2), seg=16)
    if string: cyl(name + "_str", 0.003, 0.9, (loc[0], loc[1], loc[2] - 0.65 * s), M("pt_string", (0.95, 0.95, 0.95), 0.6), c, 4)
    return b

def present(name, loc, size, colr, ribbon, c, rot=0):
    g = _group(name, c, loc); g.rotation_euler = (0, 0, rot)
    sx, sy, sz = size
    b = box(name + "_box", size, (0, 0, sz / 2), M(f"pt_gift_{colr}", colr, 0.35, coat=0.5), c, 0.01); b.parent = g
    rm = M(f"pt_rib_{ribbon}", ribbon, 0.3, coat=0.6)
    r1 = box(name + "_r1", (sx + 0.01, 0.05, sz + 0.01), (0, 0, sz / 2), rm, c, 0.002); r1.parent = g
    r2 = box(name + "_r2", (0.05, sy + 0.01, sz + 0.01), (0, 0, sz / 2), rm, c, 0.002); r2.parent = g
    for a in (-1, 1):
        bw = sph(name + f"_bow{a}", 0.07, (a * 0.06, 0, sz + 0.03), rm, c, scale=(1, 0.5, 0.6), seg=10); bw.parent = g
    return g

def build_party(O=Vector((3200, 0, 0))):
    sn = "party"; c = col(sn); rnd = random.Random(14)
    W, H = 9.0, 3.2
    wall = M("pt_wall", (0.25, 0.75, 0.78), 0.75, bump=0.1, bump_scale=80)
    floor = M_wood("pt_floor", (0.78, 0.6, 0.42), (0.66, 0.48, 0.32), rough=0.35, scale=1.6, coat=0.4)
    box(sn + "_floor", (W, 14, 0.1), (O.x, O.y - 2.0, -0.05), floor, c, 0)
    box(sn + "_ceil", (W, 14, 0.1), (O.x, O.y - 2.0, H + 0.05), M("pt_ceil", (0.95, 0.95, 1.0), 0.9), c, 0)
    for nm, size, loc in (("_back", (W, 0.12, H), (O.x, O.y + 3.2, H / 2)), ("_left", (0.12, 14, H), (O.x - W / 2, O.y - 2, H / 2)),
                          ("_right", (0.12, 14, H), (O.x + W / 2, O.y - 2, H / 2)), ("_front", (W, 0.12, H), (O.x, O.y - 8.0, H / 2))):
        box(sn + nm, size, loc, wall, c, 0)
    # polka dots on back and side walls
    for i in range(70):
        cc = BAL[i % len(BAL)]; m_ = M(f"pt_dot{i % 6}", cc, 0.6)
        if i < 40: sph(sn + f"_dot{i}", rnd.uniform(0.06, 0.12), (O.x + rnd.uniform(-4.3, 4.3), O.y + 3.13, rnd.uniform(0.4, 3.0)), m_, c, scale=(1, 0.15, 1), seg=10)
        else:
            sx = rnd.choice([-1, 1]); sph(sn + f"_dot{i}", rnd.uniform(0.06, 0.12), (O.x + sx * 4.43, O.y + rnd.uniform(-4.0, 3.0), rnd.uniform(0.4, 3.0)), m_, c, scale=(0.15, 1, 1), seg=10)
    box(sn + "_skirt", (W, 0.04, 0.12), (O.x, O.y + 3.13, 0.06), M("pt_skirt", (1, 1, 1), 0.4), c, 0)
    # ---- DANCE FLOOR: 6 x 4 glowing tiles (centre) ----
    tiles = []
    DX, DY = O.x, O.y - 0.6
    for ix in range(6):
        for iy in range(4):
            m_ = M(f"pt_tile{ix}_{iy}", (0.1, 0.1, 0.12), 0.25, emit=BAL[(ix + iy) % 6], emit_str=1.5, coat=0.8)
            t = box(sn + f"_tile{ix}_{iy}", (0.58, 0.58, 0.03), (DX - 1.5 + ix * 0.6 + 0.0, DY - 0.9 + iy * 0.6, 0.016), m_, c, 0.01)
            tiles.append((t, m_, ix, iy))
    # ---- banner + balloon arch on the back wall ----
    bm = M("pt_banner", (0.98, 0.95, 0.85), 0.6)
    for i, s_ in enumerate("HAPPY BIRTHDAY BUDDY"):
        if s_ == " ": continue
        x = O.x - 2.85 + i * 0.3; z = 2.55 - 0.12 * math.sin(i / 19 * math.pi)
        _cone(sn + f"_flag{i}", 0.17, 0.0, 0.32, (x, O.y + 3.08, z - 0.05), M(f"pt_flagc{i % 6}", BAL[i % 6], 0.5), c, rot=(math.radians(90), 0, math.radians(0)), verts=3).rotation_euler = (math.radians(-90), 0, math.radians(0))
        _text(sn + f"_bt{i}", s_, (x, O.y + 3.0, z), 0.2, M("pt_btext", (1, 1, 1), 0.4, emit=(1, 1, 1), emit_str=0.4), c)
    cyl(sn + "_bstring", 0.006, 6.2, (O.x, O.y + 3.07, 2.62), bm, c, 6, rot=(0, math.radians(90), 0))
    for i in range(34):
        a = math.pi * i / 33
        balloon(sn + f"_arch{i}", (O.x + math.cos(a) * 3.4, O.y + 3.0 + rnd.uniform(-0.05, 0.05), 0.2 + math.sin(a) * 2.75), BAL[i % 6], c, 1.15, string=False)
    # ---- balloon clusters with strings (corners) ----
    floaters = []
    for k, (x, y) in enumerate([(-4.0, 2.4), (3.9, 2.5), (-4.0, -3.0), (3.9, -3.2)]):
        for j in range(5):
            b = balloon(sn + f"_cl{k}_{j}", (O.x + x + rnd.uniform(-0.3, 0.3), O.y + y + rnd.uniform(-0.3, 0.3), 1.7 + rnd.uniform(0, 0.6)), BAL[(k + j) % 6], c, 1.3)
            floaters.append(b)
    # ---- streamers from the ceiling ----
    for i in range(16):
        x = O.x + rnd.uniform(-4.0, 4.0); y = O.y + rnd.uniform(-4.0, 2.6)
        box(sn + f"_stream{i}", (0.06, 0.005, rnd.uniform(0.5, 1.1)), (x, y, H - 0.4), M(f"pt_str{i % 6}", BAL[i % 6], 0.5), c, 0, rot=(0, 0, rnd.uniform(0, 3.14)))
    # ---- cake table (back-left) ----
    TX, TY = O.x - 2.5, O.y + 1.9
    box(sn + "_table", (2.0, 0.9, 0.06), (TX, TY, 0.74), M("pt_table", (1.0, 1.0, 1.0), 0.5), c, 0.01)
    box(sn + "_cloth", (2.04, 0.94, 0.4), (TX, TY, 0.56), M("pt_cloth", (1.0, 0.55, 0.75), 0.8, bump=0.2, bump_scale=100), c, 0.02)
    for dx in (-0.9, 0.9):
        for dy in (-0.38, 0.38): cyl(sn + f"_tleg{dx}{dy}", 0.03, 0.36, (TX + dx, TY + dy, 0.18), M("pt_tlegm", (0.9, 0.9, 0.9), 0.3, metal=0.6), c, 8)
    cake = _group(sn + "_cake", c, (TX, TY, 0.77))
    for i, (r, h, cc) in enumerate([(0.32, 0.2, (0.98, 0.85, 0.95)), (0.24, 0.17, (0.55, 0.8, 1.0)), (0.16, 0.15, (1.0, 0.95, 0.6))]):
        z = [0.1, 0.285, 0.445][i]
        t = cyl(sn + f"_cake{i}", r, h, (0, 0, z), M(f"pt_cakel{i}", cc, 0.6), c, 40); t.parent = cake
        ic = cyl(sn + f"_icing{i}", r + 0.012, 0.03, (0, 0, z + h / 2), M("pt_icing", (1, 1, 1), 0.4, coat=0.4), c, 40); ic.parent = cake
        for j in range(10):
            a = j / 10 * 2 * math.pi
            sp = sph(sn + f"_spr{i}_{j}", 0.012, (math.cos(a) * r * 1.01, math.sin(a) * r * 1.01, z), M(f"pt_spr{j % 6}", BAL[j % 6], 0.4), c, seg=6); sp.parent = cake
    candles, flames = [], []
    for j in range(5):
        a = j / 5 * 2 * math.pi + 0.3
        cx, cy = math.cos(a) * 0.09, math.sin(a) * 0.09
        cd = cyl(sn + f"_candle{j}", 0.012, 0.12, (cx, cy, 0.585), M(f"pt_cand{j}", BAL[j % 6], 0.5), c, 8); cd.parent = cake
        fl = sph(sn + f"_flame{j}", 0.018, (cx, cy, 0.67), M("pt_flame", (1, 0.7, 0.2), 0.5, emit=(1.0, 0.6, 0.15), emit_str=30), c, scale=(0.7, 0.7, 1.5), seg=8); fl.parent = cake
        candles.append(cd); flames.append(fl)
    cakelight = point(sn + "_cakelight", (TX, TY - 0.1, 1.6), 30, c, (1.0, 0.7, 0.35), 0.2)
    # plates, cups, party hats on the table
    for i in range(4):
        x = TX - 0.75 + i * 0.5 if i < 2 else TX + 0.35 + (i - 2) * 0.4
        cyl(sn + f"_plate{i}", 0.1, 0.01, (x, TY - 0.25, 0.78), M("pt_plate", (1, 1, 1), 0.3), c, 20)
        cyl(sn + f"_cup{i}", 0.035, 0.1, (x + 0.12, TY + 0.2, 0.83), M(f"pt_cup{i}", BAL[i], 0.4), c, 12)
        _cone(sn + f"_hatt{i}", 0.07, 0.0, 0.2, (x - 0.08, TY + 0.25, 0.87), M(f"pt_hat{i}", BAL[(i + 2) % 6], 0.5), c, verts=16)
    # ---- presents tower (right) ----
    GX, GY = O.x + 2.7, O.y + 1.9
    gifts = []
    for i, (dx, dy, sz, cc, rb, z) in enumerate([(0, 0, (0.7, 0.6, 0.55), (0.2, 0.5, 1.0), (1, 0.85, 0.1), 0), (0.75, 0.1, (0.5, 0.5, 0.4), (1, 0.3, 0.4), (1, 1, 1), 0),
                                                 (-0.7, 0.2, (0.45, 0.45, 0.35), (0.35, 0.85, 0.4), (0.95, 0.3, 0.6), 0), (0.05, 0.0, (0.45, 0.4, 0.35), (0.9, 0.4, 0.95), (1, 0.85, 0.1), 0.55),
                                                 (0.1, 0.05, (0.3, 0.3, 0.25), (1, 0.75, 0.1), (0.2, 0.5, 1.0), 0.9)]):
        g = present(sn + f"_gift{i}", (GX + dx, GY + dy, z), sz, cc, rb, c, rot=rnd.uniform(-0.3, 0.3)); gifts.append(g)
    # the BIG special present (front-right of the tower) - Buddy opens it
    big = present(sn + "_biggift", (GX - 0.3, GY - 1.1, 0), (0.6, 0.6, 0.6), (1.0, 0.45, 0.1), (0.2, 0.5, 1.0), c, rot=0.2)
    # ---- DJ desk for Zoomy (front-left) ----
    JX, JY = O.x - 3.0, O.y - 0.6
    box(sn + "_djdesk", (1.0, 0.6, 0.7), (JX, JY, 0.35), M("pt_dj", (0.12, 0.1, 0.18), 0.4, coat=0.6), c, 0.03)
    for i, sx in enumerate((-0.25, 0.25)):
        cyl(sn + f"_deck{i}", 0.16, 0.02, (JX + sx, JY, 0.71), M("pt_deck", (0.05, 0.05, 0.06), 0.3), c, 30)
        cyl(sn + f"_rec{i}", 0.06, 0.025, (JX + sx, JY, 0.72), M(f"pt_rec{i}", BAL[i + 1], 0.3, emit=BAL[i + 1], emit_str=1.5), c, 20)
    box(sn + "_djstrip", (1.0, 0.02, 0.06), (JX, JY - 0.31, 0.55), M("pt_djstrip", (0.9, 0.3, 1.0), 0.3, emit=(0.8, 0.3, 1.0), emit_str=4), c, 0)
    for sx in (-0.75, 0.75):
        box(sn + f"_spk{sx}", (0.35, 0.35, 0.9), (JX + sx, JY + 0.15, 0.45), M("pt_spk", (0.08, 0.08, 0.09), 0.5), c, 0.03)
        cyl(sn + f"_cone{sx}", 0.11, 0.02, (JX + sx, JY - 0.03, 0.55), M("pt_cone", (0.25, 0.25, 0.27), 0.4), c, 20, rot=(math.radians(90), 0, 0))
    # ---- PINATA: a star hanging from the ceiling (front-right) ----
    PX, PY, PZ = O.x + 1.9, O.y - 1.9, 2.15
    pin = _group(sn + "_pinata", c, (PX, PY, PZ))
    pm = M("pt_pin", (1.0, 0.8, 0.15), 0.6, bump=0.6, bump_scale=120)
    core = sph(sn + "_pincore", 0.22, (0, 0, 0), pm, c, seg=16); core.parent = pin
    for k in range(5):
        a = k / 5 * 2 * math.pi
        sp = _cone(sn + f"_pinspike{k}", 0.1, 0.0, 0.3, (math.cos(a) * 0.3, 0, math.sin(a) * 0.3), M(f"pt_pinsp{k}", BAL[k], 0.6), c, verts=12)
        sp.rotation_euler = (0, -a + math.pi / 2, 0); sp.parent = pin
    for k in range(6):
        tas = box(sn + f"_tassel{k}", (0.02, 0.005, 0.35), (-0.15 + k * 0.06, 0, -0.38), M(f"pt_tas{k}", BAL[k], 0.5), c, 0); tas.parent = pin
    rope = cyl(sn + "_pinrope", 0.006, H - PZ, (PX, PY, PZ + (H - PZ) / 2), M("pt_rope", (0.9, 0.8, 0.6), 0.9), c, 6)
    # ---- disco ball ----
    disco = sph(sn + "_disco", 0.22, (O.x - 0.2, O.y - 0.6, H - 0.45), M("pt_disco", (0.9, 0.9, 0.95), 0.08, metal=1.0), c, seg=14)
    cyl(sn + "_discorod", 0.008, 0.25, (O.x - 0.2, O.y - 0.6, H - 0.12), M("pt_tlegm", (0.9, 0.9, 0.9), 0.3, metal=0.6), c, 6)
    # ---- confetti pieces (hidden; props scatter them) ----
    # ---- lights ----
    area(sn + "_key", (O.x + 1.5, O.y - 5.0, 2.8), (O.x, O.y + 0.5, 1.0), 520, 4.0, c, (1.0, 0.95, 0.9))
    area(sn + "_fill", (O.x - 3.5, O.y - 3.0, 2.6), (O.x, O.y + 0.5, 1.0), 260, 3.0, c, (0.9, 0.95, 1.0))
    area(sn + "_top", (O.x, O.y - 0.5, H - 0.1), (O.x, O.y - 0.5, 0), 420, 6.0, c, (1.0, 0.97, 0.92))
    area(sn + "_back", (O.x, O.y + 2.4, 2.9), (O.x, O.y + 3.2, 1.5), 140, 6.0, c, (1.0, 0.9, 0.95))
    party_lights = []
    for i, (x, cc) in enumerate([(-2.0, (1.0, 0.2, 0.5)), (0.0, (0.2, 0.5, 1.0)), (2.0, (0.4, 1.0, 0.3))]):
        L = bpy.data.lights.new(sn + f"_spot{i}", "SPOT"); L.energy = 0; L.color = cc; L.spot_size = math.radians(40); L.spot_blend = 0.4
        o = bpy.data.objects.new(sn + f"_spot{i}", L); c.objects.link(o); o.location = (O.x + x, O.y - 0.6, H - 0.15)
        party_lights.append(o)
    SETS[sn] = dict(origin=O, coll=c, tiles=tiles, cake=cake, flames=flames, cakelight=cakelight, gifts=gifts, biggift=big, pinata=pin, pin_xyz=(PX, PY, PZ),
                    disco=disco, party_lights=party_lights, floaters=floaters, dj=(JX, JY), table=(TX, TY), gift_xy=(GX, GY), floor_xy=(DX, DY),
                    cams={"party_wide": ((O.x, O.y - 6.6, 1.75), (O.x, O.y + 1.0, 1.1), 20),
                          "low_wide": ((O.x - 0.8, O.y - 5.6, 0.45), (O.x + 0.1, O.y + 1.0, 1.3), 18),
                          "high_wide": ((O.x + 0.3, O.y - 6.4, 3.0), (O.x, O.y + 0.6, 0.5), 20),
                          "insert:cake": ((TX + 0.5, TY - 1.5, 1.25), (TX, TY, 1.0), 30),
                          "insert:banner": ((O.x + 0.4, O.y - 2.5, 1.7), (O.x, O.y + 3.0, 2.2), 20),
                          "insert:gifts": ((GX - 1.0, GY - 2.8, 1.2), (GX - 0.1, GY - 0.6, 0.5), 26),
                          "insert:pinata": ((PX - 1.4, PY - 2.4, 1.5), (PX, PY, PZ - 0.1), 26),
                          "insert:dj": ((JX + 1.2, JY - 2.2, 1.2), (JX, JY, 0.6), 26),
                          "insert:floor": ((DX + 0.6, DY - 4.2, 2.6), (DX, DY, 0.2), 22)})
    return SETS[sn]

sets2.build_party = build_party
