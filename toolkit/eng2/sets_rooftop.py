# Song 41: MOONLIT ROOFTOP for the kitty band (origin x=6800). A night-sky box (deep blue, emissive stars and a big glowing MOON),
# a city skyline of block buildings with warm lit windows, a tiled rooftop floor, chimneys (a little MOUSE can peek out of one), a
# water tower, fairy lights strung across, and a mini stage with THREE CATS: ORANGE CAT on a keyboard, BLACK CAT on drums, WHITE CAT
# singing into a mic. A BALL OF YARN can roll, and a cozy CUSHION basket sits front right.
import bpy, math, random
from mathutils import Vector
import sets2
from sets2 import SETS, M, box, cyl, sph, area, col

def _grp(name, c, loc, parent=None):
    g = bpy.data.objects.new(name, None); c.objects.link(g); g.location = loc
    if parent: g.parent = parent
    return g
def _p(o, parent): o.parent = parent; return o
def _cone(name, r1, r2, d, loc, mat, c, rot=(0, 0, 0), v=16):
    bpy.ops.mesh.primitive_cone_add(vertices=v, radius1=r1, radius2=r2, depth=d, location=loc)
    o = bpy.context.active_object; o.name = name
    for cc in list(o.users_collection): cc.objects.unlink(o)
    c.objects.link(o); o.data.materials.append(mat); o.rotation_euler = rot; return o
def _eyes(name, g, z, y, r, sep, c, eye, wht, x0=0.0):
    for sx in (-1, 1):
        _p(sph(name + f"_ew{sx}", r, (x0 + sx * sep, y, z), wht, c, seg=10), g)
        _p(sph(name + f"_ep{sx}", r * 0.55, (x0 + sx * sep, y - r * 0.7, z), eye, c, seg=8), g)

def _cat(name, c, loc, fur, inner, eye, wht, s=1.0):
    g = _grp(name, c, loc)
    _p(sph(name + "_b", 0.26 * s, (0, 0.05 * s, 0.3 * s), fur, c, scale=(0.9, 1.0, 1.15), seg=18), g)
    hd = _grp(name + "_head", c, (0, -0.05 * s, 0.72 * s), g)
    _p(sph(name + "_h", 0.22 * s, (0, 0, 0), fur, c, scale=(1.1, 1.0, 0.95), seg=18), hd)
    for sx in (-1, 1):
        _p(_cone(name + f"_ear{sx}", 0.08 * s, 0.0, 0.16 * s, (sx * 0.13 * s, 0.02 * s, 0.2 * s), fur, c, rot=(0, math.radians(sx * 18), 0), v=4), hd)
        _p(_cone(name + f"_eari{sx}", 0.05 * s, 0.0, 0.1 * s, (sx * 0.13 * s, -0.01 * s, 0.19 * s), inner, c, rot=(0, math.radians(sx * 18), 0), v=4), hd)
        for k in range(2):
            _p(cyl(name + f"_wh{sx}{k}", 0.004 * s, 0.22 * s, (sx * 0.17 * s, -0.18 * s, -0.04 * s + k * 0.03 * s), wht, c, 4, rot=(0, math.radians(90 + sx * (8 - k * 12)), 0)), hd)
    _eyes(name + "_e", hd, 0.04 * s, -0.19 * s, 0.05 * s, 0.08 * s, c, eye, wht)
    _p(sph(name + "_nose", 0.025 * s, (0, -0.22 * s, -0.03 * s), inner, c, seg=8), hd)
    tail = _grp(name + "_tail", c, (0, 0.28 * s, 0.15 * s), g)
    for k in range(5):
        _p(sph(name + f"_t{k}", 0.05 * s, (0, 0.06 * s * k, 0.1 * s * k), fur, c, seg=8), tail)
    for sx in (-1, 1):
        _p(sph(name + f"_paw{sx}", 0.07 * s, (sx * 0.12 * s, -0.18 * s, 0.05 * s), fur, c, seg=10), g)
    return g, hd, tail

def build_rooftop(O=Vector((6800, 0, 0))):
    sn = "rooftop"; c = col(sn); rnd = random.Random(41)
    W, H = 10.0, 5.0
    night = M("rt_night", (0.05, 0.07, 0.22), 0.9, emit=(0.06, 0.08, 0.25), emit_str=0.6)
    for nm, sz, loc in (("_sky", (W + 2, 0.1, H + 2), (O.x, O.y + 5.4, H / 2 + 0.5)), ("_skyl", (0.1, 15, H + 2), (O.x - W / 2 - 0.5, O.y - 1.5, H / 2 + 0.5)),
                        ("_skyr", (0.1, 15, H + 2), (O.x + W / 2 + 0.5, O.y - 1.5, H / 2 + 0.5)), ("_skyf", (W + 2, 0.1, H + 2), (O.x, O.y - 8.6, H / 2 + 0.5)),
                        ("_skyt", (W + 2, 15, 0.1), (O.x, O.y - 1.5, H + 1.45))):
        box(sn + nm, sz, loc, night, c, 0)
    # stars + moon
    star = M("rt_star", (1, 1, 0.9), 0.3, emit=(1, 0.97, 0.85), emit_str=6.0)
    for k in range(60):
        x = rnd.uniform(-5.5, 5.5); z = rnd.uniform(2.4, 5.6)
        sph(sn + f"_st{k}", rnd.uniform(0.02, 0.05), (O.x + x, O.y + 5.3, z), star, c, seg=6)
    moon = M("rt_moon", (1.0, 0.96, 0.8), 0.4, emit=(1.0, 0.95, 0.75), emit_str=3.0)
    sph(sn + "_moon", 0.8, (O.x + 3.2, O.y + 5.2, 4.2), moon, c, scale=(1, 0.2, 1), seg=24)
    # skyline
    bm = [M(f"rt_bld{i}", cc, 0.8) for i, cc in enumerate([(0.12, 0.12, 0.25), (0.16, 0.13, 0.3), (0.1, 0.15, 0.28)])]
    win = M("rt_win", (1.0, 0.8, 0.4), 0.4, emit=(1.0, 0.75, 0.35), emit_str=2.5)
    for k in range(9):
        x = -5.2 + k * 1.3; h = rnd.uniform(1.8, 3.6); w = rnd.uniform(0.9, 1.2)
        box(sn + f"_bld{k}", (w, 0.6, h), (O.x + x, O.y + 4.6, h / 2 - 0.3), bm[k % 3], c, 0)
        for j in range(int(h / 0.5)):
            for i in range(2):
                if rnd.random() < 0.55:
                    box(sn + f"_w{k}{j}{i}", (0.16, 0.03, 0.2), (O.x + x + (i - 0.5) * 0.4, O.y + 4.28, 0.2 + j * 0.5), win, c, 0)
    # rooftop floor + parapet
    roof = sets2.M_tiles("rt_roof", (0.55, 0.3, 0.25), (0.48, 0.26, 0.22), scale=2.5, rough=0.8)
    box(sn + "_floor", (W, 12, 0.1), (O.x, O.y - 2, -0.05), roof, c, 0)
    box(sn + "_parapet", (W, 0.3, 0.6), (O.x, O.y + 3.9, 0.3), M("rt_brick", (0.6, 0.32, 0.25), 0.8, bump=0.4), c, 0.02)
    # chimneys (mouse in the right one)
    chim = M("rt_chim", (0.55, 0.28, 0.22), 0.8, bump=0.5)
    for k, x in enumerate((-4.2, 4.2)):
        box(sn + f"_chim{k}", (0.6, 0.6, 1.6), (O.x + x, O.y + 2.6, 0.8), chim, c, 0.02)
        box(sn + f"_chimt{k}", (0.7, 0.7, 0.12), (O.x + x, O.y + 2.6, 1.62), M("rt_chimt", (0.3, 0.3, 0.32), 0.6), c, 0.02)
    mouse = _grp(sn + "_mouse", c, (O.x + 4.2, O.y + 2.5, 1.35))
    mm = M("rt_mouse", (0.65, 0.65, 0.7), 0.6); pink = M("rt_pink", (1.0, 0.6, 0.7), 0.5)
    eye = M("rt_eye", (0.03, 0.03, 0.03), 0.3); wht = M("rt_white", (1, 1, 1), 0.3)
    _p(sph(sn + "_mh", 0.12, (0, 0, 0), mm, c, seg=12), mouse)
    for sx in (-1, 1):
        _p(sph(sn + f"_mear{sx}", 0.07, (sx * 0.1, 0.02, 0.1), pink, c, scale=(1, 0.3, 1), seg=10), mouse)
    _eyes(sn + "_me", mouse, 0.03, -0.1, 0.025, 0.05, c, eye, wht)
    _p(sph(sn + "_mnose", 0.02, (0, -0.13, -0.02), pink, c, seg=6), mouse)
    # water tower (left back)
    tw = M("rt_tower", (0.45, 0.3, 0.2), 0.8)
    cyl(sn + "_tank", 0.6, 1.0, (O.x - 3.0, O.y + 3.3, 2.3), tw, c, 20)
    _cone(sn + "_tankr", 0.68, 0.0, 0.5, (O.x - 3.0, O.y + 3.3, 3.05), M("rt_tankr", (0.25, 0.25, 0.3), 0.6), c, v=20)
    for sx in (-1, 1):
        for sy in (-1, 1):
            cyl(sn + f"_leg{sx}{sy}", 0.04, 1.8, (O.x - 3.0 + sx * 0.4, O.y + 3.3 + sy * 0.4, 0.9), M("rt_leg", (0.2, 0.2, 0.22), 0.5, metal=0.6), c, 8)
    # fairy lights
    bulbs = [M(f"rt_bulb{i}", cc, 0.3, emit=cc, emit_str=4.0) for i, cc in enumerate([(1, 0.85, 0.4), (1, 0.4, 0.6), (0.5, 0.8, 1.0)])]
    for k in range(21):
        x = -5.0 + k * 0.5; z = 3.4 - 0.4 * math.sin(math.pi * (k % 10) / 10)
        sph(sn + f"_fl{k}", 0.05, (O.x + x, O.y + 2.2, z), bulbs[k % 3], c, seg=8)
    # ---- mini stage + cat band ----
    stage = M("rt_stage", (0.75, 0.2, 0.35), 0.5, coat=0.4)
    box(sn + "_stage", (4.6, 1.3, 0.35), (O.x, O.y + 2.4, 0.175), stage, c, 0.03)
    orng = M("rt_orange", (1.0, 0.55, 0.15), 0.8, bump=0.3); blk = M("rt_black", (0.08, 0.08, 0.1), 0.7, bump=0.3); whtf = M("rt_whitefur", (0.97, 0.97, 0.97), 0.8, bump=0.3)
    cats = []
    for k, (x, fur) in enumerate([(-1.5, orng), (0.0, blk), (1.5, whtf)]):
        g, hd, tl = _cat(sn + f"_cat{k}", c, (O.x + x, O.y + 2.4, 0.35), fur, pink, eye if k != 1 else M("rt_eyeg", (0.2, 0.8, 0.2), 0.3), wht, s=1.2)
        cats.append((g, hd, tl))
    # keyboard (orange cat)
    kb = _grp(sn + "_keyboard", c, (O.x - 1.5, O.y + 1.95, 0.35))
    _p(box(sn + "_kbb", (0.8, 0.28, 0.06), (0, 0, 0.55), M("rt_kb", (0.15, 0.15, 0.18), 0.4), c, 0.02), kb)
    keys = M("rt_keys", (1, 1, 1), 0.4, emit=(1, 1, 1), emit_str=0.2)
    _p(box(sn + "_kbk", (0.72, 0.12, 0.02), (0, -0.06, 0.59), keys, c, 0.005), kb)
    for sx in (-1, 1):
        _p(cyl(sn + f"_kbl{sx}", 0.02, 0.55, (sx * 0.3, 0, 0.27), M("rt_leg", (0.2, 0.2, 0.22), 0.5, metal=0.6), c, 6), kb)
    # drums (black cat)
    dr = _grp(sn + "_drums", c, (O.x, O.y + 1.95, 0.35))
    drm = M("rt_drum", (0.2, 0.5, 1.0), 0.3, coat=0.6); drh = M("rt_drumh", (0.98, 0.96, 0.92), 0.5, emit=(1, 0.95, 0.8), emit_str=0.1)
    for k, (dx, r, z) in enumerate([(-0.28, 0.14, 0.45), (0.28, 0.14, 0.45), (0.0, 0.2, 0.25)]):
        _p(cyl(sn + f"_drb{k}", r, 0.18, (dx, 0, z), drm, c, 20), dr)
        _p(cyl(sn + f"_drh{k}", r * 0.97, 0.01, (dx, 0, z + 0.095), drh, c, 20), dr)
    _p(cyl(sn + "_cym", 0.16, 0.01, (0.45, 0.1, 0.75), M("rt_cym", (1.0, 0.8, 0.3), 0.2, metal=0.9), c, 20), dr)
    # mic (white cat)
    mic = _grp(sn + "_mic", c, (O.x + 1.5, O.y + 1.95, 0.35))
    _p(cyl(sn + "_micst", 0.015, 0.95, (0, 0, 0.47), M("rt_leg", (0.2, 0.2, 0.22), 0.5, metal=0.6), c, 6), mic)
    _p(sph(sn + "_mich", 0.05, (0, 0, 0.98), M("rt_mich", (0.7, 0.7, 0.75), 0.3, metal=0.8), c, seg=10), mic)
    # ball of yarn (front left) + cushion basket (front right)
    yarn = _grp(sn + "_yarn", c, (O.x - 3.6, O.y - 1.6, 0.0))
    yr = _grp(sn + "_yarnroll", c, (0, 0, 0.22), yarn)
    _p(sph(sn + "_yb", 0.22, (0, 0, 0), M("rt_yarn", (0.95, 0.25, 0.45), 0.9, bump=0.9, bump_scale=40), c, seg=16), yr)
    for k in range(3):
        _p(cyl(sn + f"_ys{k}", 0.225, 0.02, (0, 0, 0), M("rt_yarn2", (1.0, 0.45, 0.6), 0.9), c, 24, rot=(math.radians(60 * k), math.radians(30), 0)), yr)
    bas = M("rt_basket", (0.75, 0.5, 0.3), 0.9, bump=0.6); cush = M("rt_cush", (0.55, 0.35, 0.85), 0.8)
    cyl(sn + "_basket", 0.6, 0.3, (O.x + 3.6, O.y - 1.8, 0.15), bas, c, 24)
    sph(sn + "_cushion", 0.55, (O.x + 3.6, O.y - 1.8, 0.3), cush, c, scale=(1, 1, 0.3), seg=20)
    # ---- lights (night: cool key, warm fill, moon rim) ----
    area(sn + "_key", (O.x + 1.5, O.y - 5.0, 3.2), (O.x, O.y - 0.4, 1.0), 360, 4.0, c, (0.85, 0.9, 1.0))
    area(sn + "_fill", (O.x - 3.5, O.y - 3.2, 2.6), (O.x, O.y - 0.4, 1.0), 220, 3.0, c, (1.0, 0.85, 0.65))
    area(sn + "_top", (O.x, O.y - 0.4, H), (O.x, O.y - 0.4, 0), 220, 6.0, c, (0.9, 0.9, 1.0))
    area(sn + "_band", (O.x, O.y - 0.5, 3.0), (O.x, O.y + 2.4, 0.8), 200, 6.0, c, (1.0, 0.85, 0.7))
    area(sn + "_moonrim", (O.x + 3.0, O.y + 4.5, 4.0), (O.x, O.y - 0.8, 1.0), 180, 2.0, c, (0.7, 0.8, 1.0))
    SETS[sn] = dict(origin=O, coll=c, cats=cats, keys=keys, drums=dr, drumhead=drh, mic=mic, mouse=mouse, yarn=yarn, yarnroll=yr,
                    moon=moon, star=star, bulbs=bulbs, cushion=(O.x + 3.6, O.y - 1.8),
                    cams={"roof_wide": ((O.x, O.y - 6.6, 1.6), (O.x, O.y + 1.0, 1.45), 20),
                          "low_wide": ((O.x - 0.8, O.y - 5.6, 0.45), (O.x + 0.1, O.y + 1.0, 1.6), 18),
                          "high_wide": ((O.x + 0.3, O.y - 6.4, 3.6), (O.x, O.y + 0.4, 0.6), 20),
                          "insert:band": ((O.x + 0.2, O.y - 0.1, 1.9), (O.x, O.y + 2.4, 1.0), 22),
                          "insert:keys": ((O.x - 1.0, O.y + 0.6, 1.7), (O.x - 1.5, O.y + 2.2, 1.0), 30),
                          "insert:drums": ((O.x + 0.4, O.y + 0.6, 1.7), (O.x, O.y + 2.2, 1.0), 30),
                          "insert:mouse": ((O.x + 3.4, O.y + 1.2, 1.8), (O.x + 4.2, O.y + 2.5, 1.4), 32),
                          "insert:moon": ((O.x + 0.5, O.y + 0.0, 1.6), (O.x + 3.2, O.y + 5.2, 4.0), 30)})
    return SETS[sn]

sets2.build_rooftop = build_rooftop
