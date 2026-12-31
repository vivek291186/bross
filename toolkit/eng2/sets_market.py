# Ep 15 + Song 10: BRO MART SUPERMARKET (origin x=3300). Bright supermarket: chequered floor, two long shelf aisles packed with
# colourful boxes/jars (left + right), a FRUIT STAND in the centre-back with an ORANGE PYRAMID (individual oranges so props can roll them),
# a banana + apple + watermelon display, a freezer with glowing glass, hanging aisle signs, a checkout counter with a conveyor (front-right),
# a shopping trolley, a "BRO MART" sign and a tall stack of toilet rolls (for Zoomy to crash into). Returns handles for props.
import bpy, math, random
from mathutils import Vector
import sets2
from sets2 import SETS, M, M_wood, M_tiles, box, cyl, sph, plane, area, col, point

def _text(name, s, loc, size, mat, coll, rot=(math.radians(90), 0, 0)):
    cu = bpy.data.curves.new(name, "FONT"); cu.body = s; cu.size = size; cu.align_x = "CENTER"; cu.align_y = "CENTER"; cu.extrude = 0.012
    o = bpy.data.objects.new(name, cu); coll.objects.link(o); o.location = loc; o.rotation_euler = rot; o.data.materials.append(mat); return o

def _group(name, c, loc):
    g = bpy.data.objects.new(name, None); c.objects.link(g); g.location = loc; return g

PCOL = [(0.95, 0.15, 0.15), (1.0, 0.75, 0.05), (0.1, 0.45, 1.0), (0.15, 0.75, 0.25), (0.85, 0.25, 0.85), (1.0, 0.5, 0.05), (0.95, 0.95, 0.95), (0.3, 0.85, 0.9)]

def shelf(sn, name, x0, y, length, facing, c, rnd):
    """a shelf unit running along X at y; facing -1 => fronts face -y (towards camera)"""
    metal = M("mk_shelf", (0.85, 0.87, 0.9), 0.35, metal=0.4)
    back = box(f"{sn}_{name}_back", (length, 0.05, 1.9), (x0, y + 0.22, 0.95), metal, c, 0.005)
    for z in (0.08, 0.55, 1.02, 1.49):
        box(f"{sn}_{name}_sh{z}", (length, 0.45, 0.03), (x0, y, z), metal, c, 0.004)
        box(f"{sn}_{name}_lip{z}", (length, 0.02, 0.06), (x0, y - 0.23, z + 0.03), M("mk_lip", (0.95, 0.25, 0.2), 0.4), c, 0)
        x = x0 - length / 2 + 0.08
        while x < x0 + length / 2 - 0.08:
            kind = rnd.random(); cc = rnd.choice(PCOL)
            m_ = M(f"mk_prod{PCOL.index(cc)}", cc, 0.35, coat=0.3)
            if kind < 0.55:
                w, h = rnd.uniform(0.12, 0.2), rnd.uniform(0.18, 0.34)
                box(f"{sn}_{name}_p{z}_{x:.2f}", (w, 0.16, h), (x + w / 2, y - 0.04, z + 0.015 + h / 2), m_, c, 0.006); x += w + 0.015
            elif kind < 0.85:
                r = rnd.uniform(0.04, 0.06); h = rnd.uniform(0.12, 0.22)
                for j in range(2): cyl(f"{sn}_{name}_c{z}_{x:.2f}_{j}", r, h, (x + r, y - 0.1 + j * 0.12, z + 0.015 + h / 2), m_, c, 14)
                x += 2 * r + 0.015
            else:
                r = 0.07; cyl(f"{sn}_{name}_j{z}_{x:.2f}", r, 0.16, (x + r, y - 0.05, z + 0.095), M("mk_jar", (0.9, 0.95, 1.0), 0.05, coat=1.0, alpha=0.5), c, 16)
                cyl(f"{sn}_{name}_jl{z}_{x:.2f}", r * 1.02, 0.03, (x + r, y - 0.05, z + 0.19), m_, c, 16); x += 2 * r + 0.015

def build_market(O=Vector((3300, 0, 0))):
    sn = "market"; c = col(sn); rnd = random.Random(15)
    W, H = 10.0, 3.6
    floor = M_tiles("mk_floor", (0.95, 0.95, 0.93), (0.35, 0.75, 0.55), (0.6, 0.6, 0.6), 2.0, 0.2)
    box(sn + "_floor", (W, 14, 0.1), (O.x, O.y - 2.0, -0.05), floor, c, 0)
    box(sn + "_ceil", (W, 14, 0.1), (O.x, O.y - 2.0, H + 0.05), M("mk_ceil", (0.97, 0.97, 0.97), 0.9), c, 0)
    wall = M("mk_wall", (0.96, 0.95, 0.9), 0.8)
    for nm, size, loc in (("_back", (W, 0.12, H), (O.x, O.y + 3.6, H / 2)), ("_left", (0.12, 14, H), (O.x - W / 2, O.y - 2, H / 2)),
                          ("_right", (0.12, 14, H), (O.x + W / 2, O.y - 2, H / 2)), ("_front", (W, 0.12, H), (O.x, O.y - 9.0, H / 2))):
        box(sn + nm, size, loc, wall, c, 0)
    box(sn + "_stripe", (W, 0.02, 0.35), (O.x, O.y + 3.53, 2.6), M("mk_stripe", (0.1, 0.65, 0.35), 0.5), c, 0)
    _text(sn + "_logo", "BRO MART", (O.x, O.y + 3.5, 3.05), 0.42, M("mk_logo", (1.0, 0.35, 0.15), 0.3, emit=(1.0, 0.4, 0.15), emit_str=2.0), c)
    # ceiling light panels
    for i in range(3):
        for j in range(3): box(sn + f"_lp{i}{j}", (1.4, 0.3, 0.02), (O.x - 3 + i * 3, O.y - 3 + j * 2.6, H - 0.02), M("mk_lpanel", (1, 1, 1), 0.3, emit=(1, 0.98, 0.95), emit_str=6), c, 0)
    # ---- shelf aisles: left & right walls of the set, running front-back ----
    for side, sx in (("L", -1), ("R", 1)):
        g = _group(sn + f"_aisle{side}", c, (0, 0, 0))
        shelf(sn, f"sh{side}", O.x + sx * 4.1, O.y - 0.8, 5.6, -1, c, rnd)
    # rotate aisle shelves to face inwards: rebuild as rows along Y by rotating objects about each aisle centre
    for side, sx in (("L", -1), ("R", 1)):
        cx, cy = O.x + sx * 4.1, O.y - 0.8
        for o in [o for o in c.objects if o.name.startswith(f"{sn}_sh{side}_")]:
            v = o.location - Vector((cx, cy, 0)); ang = math.radians(90 * sx)
            o.location = Vector((cx + v.x * math.cos(ang) - v.y * math.sin(ang), cy + v.x * math.sin(ang) + v.y * math.cos(ang), o.location.z))
            o.rotation_euler.z += ang
    # back-wall shelf (behind the fruit stand)
    shelf(sn, "shB", O.x, O.y + 3.25, 7.0, -1, c, rnd)
    # hanging aisle signs
    for i, (x, y, txt, cc) in enumerate([(-3.0, 0.5, "SNACKS", (0.95, 0.3, 0.2)), (3.0, 0.5, "MILK", (0.2, 0.5, 1.0)), (0.0, 2.2, "FRUITS", (0.2, 0.75, 0.3))]):
        box(sn + f"_sign{i}", (1.3, 0.04, 0.38), (O.x + x, O.y + y, 2.85), M(f"mk_sign{i}", cc, 0.4), c, 0.02)
        _text(sn + f"_signt{i}", txt, (O.x + x, O.y + y - 0.03, 2.85), 0.22, M("mk_signt", (1, 1, 1), 0.4, emit=(1, 1, 1), emit_str=0.6), c)
        for dx in (-0.5, 0.5): cyl(sn + f"_signw{i}{dx}", 0.004, 0.6, (O.x + x + dx, O.y + y, 3.3), M("mk_wire", (0.3, 0.3, 0.3), 0.4), c, 4)
    # ---- FRUIT STAND (centre-back) with the ORANGE PYRAMID ----
    FX, FY = O.x, O.y + 1.7
    wood = M_wood("mk_crate", (0.75, 0.55, 0.3), (0.6, 0.42, 0.22), scale=4)
    box(sn + "_stand", (2.6, 1.0, 0.7), (FX, FY, 0.35), wood, c, 0.02)
    oranges = []; om = M("mk_orange", (1.0, 0.45, 0.02), 0.45, bump=0.4, bump_scale=300)
    r = 0.07; lvl = 0
    for n in (6, 5, 4, 3, 2, 1):
        for i in range(n):
            for j in range(max(1, n - 2) if lvl < 4 else 1):
                x = FX - 0.55 + (i - (n - 1) / 2) * 2 * r; y = FY - 0.1 + (j - (max(1, n - 2) - 1) / 2) * 2 * r
                oranges.append(sph(sn + f"_or{lvl}_{i}_{j}", r, (x + 0.55 * 0, y, 0.7 + r + lvl * r * 1.62), om, c, seg=12))
        lvl += 1
    for o in oranges: o.location.x -= 0.55
    # apples + bananas + watermelons
    for i in range(14): sph(sn + f"_apple{i}", 0.06, (FX + 0.35 + (i % 7) * 0.13, FY + 0.15 * (i // 7) - 0.1, 0.76), M("mk_apple", (0.85, 0.05, 0.08), 0.3, coat=0.6), c, seg=10)
    for i in range(3):
        b = cyl(sn + f"_ban{i}", 0.03, 0.22, (FX + 0.5 + i * 0.18, FY - 0.35, 0.74), M("mk_banana", (1.0, 0.85, 0.1), 0.5), c, 10, rot=(0, math.radians(90), 0.3))
    for i in range(2): sph(sn + f"_melon{i}", 0.18, (FX + 1.0 - i * 0.35, FY + 0.3, 0.88), M("mk_melon", (0.1, 0.5, 0.15), 0.4, coat=0.4), c, scale=(1.2, 1, 1), seg=16)
    _text(sn + "_ftag", "FRESH!", (FX, FY - 0.51, 0.45), 0.16, M("mk_ftag", (1, 1, 1), 0.4), c)
    # ---- TOILET ROLL TOWER (front-left) ----
    TX, TY = O.x - 2.3, O.y - 1.4
    rolls = []; rm = M("mk_roll", (0.98, 0.98, 0.98), 0.85)
    for lv in range(7):
        for i in range(3 - lv % 2):
            rolls.append(cyl(sn + f"_roll{lv}_{i}", 0.09, 0.2, (TX + (i - (2 - lv % 2) / 2) * 0.19, TY, 0.1 + lv * 0.2), rm, c, 16))
    # ---- freezer (right back) ----
    ZX, ZY = O.x + 2.6, O.y + 2.4
    box(sn + "_freezer", (1.8, 0.8, 0.85), (ZX, ZY, 0.42), M("mk_frz", (0.95, 0.97, 1.0), 0.3), c, 0.03)
    box(sn + "_frzglass", (1.7, 0.7, 0.02), (ZX, ZY, 0.86), M("mk_frzg", (0.6, 0.85, 1.0), 0.05, emit=(0.5, 0.8, 1.0), emit_str=1.5, alpha=0.6), c, 0)
    for i in range(10): box(sn + f"_icecr{i}", (0.15, 0.1, 0.06), (ZX - 0.7 + i * 0.15, ZY + rnd.uniform(-0.2, 0.2), 0.8), M(f"mk_prod{i % 8}", PCOL[i % 8], 0.35), c, 0.01)
    # ---- checkout (front-right) ----
    KX, KY = O.x + 2.4, O.y - 1.6
    box(sn + "_counter", (1.8, 0.7, 0.85), (KX, KY, 0.42), M("mk_counter", (0.1, 0.55, 0.32), 0.4, coat=0.5), c, 0.03)
    box(sn + "_belt", (1.5, 0.45, 0.02), (KX, KY, 0.86), M("mk_belt", (0.08, 0.08, 0.08), 0.6), c, 0)
    box(sn + "_till", (0.35, 0.3, 0.3), (KX + 0.65, KY + 0.1, 1.0), M("mk_till", (0.2, 0.2, 0.22), 0.4), c, 0.02)
    box(sn + "_screen", (0.3, 0.02, 0.2), (KX + 0.65, KY - 0.06, 1.25), M("mk_scr", (0.1, 0.9, 0.5), 0.3, emit=(0.2, 1.0, 0.5), emit_str=3), c, 0)
    # ---- shopping trolley ----
    CX, CY = O.x + 1.0, O.y - 2.8
    trolley = _group(sn + "_trolley", c, (CX, CY, 0))
    tm = M("mk_trolley", (0.8, 0.82, 0.85), 0.3, metal=0.8)
    parts = [box(sn + "_tbask", (0.5, 0.8, 0.4), (0, 0, 0.65), M("mk_tbask", (0.9, 0.2, 0.2), 0.4, coat=0.4), c, 0.02),
             cyl(sn + "_thandle", 0.015, 0.55, (0, 0.45, 0.95), tm, c, 8, rot=(0, math.radians(90), 0))]
    for dx in (-0.2, 0.2):
        for dy in (-0.3, 0.3): parts.append(cyl(sn + f"_twh{dx}{dy}", 0.05, 0.03, (dx, dy, 0.05), M("mk_twh", (0.1, 0.1, 0.1), 0.5), c, 12, rot=(0, math.radians(90), 0)))
        parts.append(cyl(sn + f"_tpost{dx}", 0.012, 0.45, (dx, 0, 0.25), tm, c, 6))
    for p_ in parts: p_.parent = trolley
    # ---- lights ----
    area(sn + "_top", (O.x, O.y - 0.5, H - 0.1), (O.x, O.y - 0.5, 0), 900, 8.0, c, (1.0, 0.98, 0.95))
    area(sn + "_key", (O.x + 1.5, O.y - 5.5, 2.8), (O.x, O.y + 0.5, 1.0), 450, 4.0, c, (1.0, 0.96, 0.9))
    area(sn + "_fill", (O.x - 3.0, O.y - 4.0, 2.4), (O.x, O.y + 0.5, 1.0), 220, 3.0, c, (0.9, 0.95, 1.0))
    area(sn + "_back", (O.x, O.y + 2.6, 3.2), (O.x, O.y + 3.5, 1.2), 160, 6.0, c, (1.0, 0.97, 0.9))
    SETS[sn] = dict(origin=O, coll=c, oranges=oranges, rolls=rolls, trolley=trolley, fruit=(FX, FY), rolls_xy=(TX, TY), freezer=(ZX, ZY), checkout=(KX, KY),
                    cams={"market_wide": ((O.x, O.y - 6.8, 1.8), (O.x, O.y + 1.0, 1.1), 20),
                          "low_wide": ((O.x - 0.8, O.y - 5.8, 0.45), (O.x + 0.1, O.y + 1.0, 1.3), 18),
                          "high_wide": ((O.x + 0.3, O.y - 6.6, 3.2), (O.x, O.y + 0.6, 0.5), 20),
                          "insert:oranges": ((FX - 1.6, FY - 2.4, 1.3), (FX - 0.55, FY - 0.1, 0.9), 28),
                          "insert:rolls": ((TX + 1.2, TY - 2.4, 1.1), (TX, TY, 0.8), 26),
                          "insert:checkout": ((KX - 1.0, KY - 2.2, 1.4), (KX, KY, 0.9), 26),
                          "insert:freezer": ((ZX - 1.2, ZY - 2.6, 1.4), (ZX, ZY, 0.7), 26),
                          "insert:trolley": ((CX - 1.0, CY - 2.0, 1.0), (CX, CY, 0.5), 26)})
    return SETS[sn]

sets2.build_market = build_market
