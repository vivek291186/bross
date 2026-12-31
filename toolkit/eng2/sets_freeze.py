# Song 36: FREEZE DANCE ARENA (origin x=5000). A deep-violet party room with NEON TUBES (pink, cyan, lime) framing the walls, a 6x4 LED
# DANCE FLOOR whose tiles flash in 4 colours while dancing and turn ICE-BLUE on every "FREEZE!", a giant GO / STOP traffic light on the
# back wall, a big neon "FREEZE!" sign that lights only on freeze, a mirror DISCO BALL, ICE CRYSTALS that pop up on the walls at each
# freeze, speaker stacks with bouncing cones, and four statue plinths (robot, flamingo, tree, ice cube) that light up in Verse 2.
import bpy, math, random
from mathutils import Vector
import sets2
from sets2 import SETS, M, box, cyl, sph, area, col

def _grp(name, c, loc, parent=None):
    g = bpy.data.objects.new(name, None); c.objects.link(g); g.location = loc
    if parent: g.parent = parent
    return g
def _p(o, parent): o.parent = parent; return o
def _txt(name, body, loc, size, mat, c, rot=(math.radians(90), 0, 0)):
    cu = bpy.data.curves.new(name, "FONT"); cu.body = body; cu.size = size; cu.align_x = "CENTER"; cu.align_y = "CENTER"; cu.extrude = 0.02
    t = bpy.data.objects.new(name, cu); c.objects.link(t); t.location = loc; t.rotation_euler = rot; t.data.materials.append(mat); return t
def _crystal(name, loc, s, mat, c):
    g = _grp(name, c, loc)
    for k, (rx, ry, h) in enumerate([(0, 0, 1.0), (25, 0, 0.7), (-25, 0, 0.7), (0, 30, 0.6), (0, -30, 0.6)]):
        bpy.ops.mesh.primitive_cone_add(vertices=6, radius1=0.12 * s, radius2=0.0, depth=h * s, location=(0, 0, 0))
        o = bpy.context.active_object; o.name = name + f"_k{k}"
        for cc in list(o.users_collection): cc.objects.unlink(o)
        c.objects.link(o); o.data.materials.append(mat); o.rotation_euler = (math.radians(rx), math.radians(ry), 0)
        o.location = (math.sin(math.radians(ry)) * h * s * 0.45, -math.sin(math.radians(rx)) * h * s * 0.45, h * s * 0.45 * math.cos(math.radians(rx + ry))); o.parent = g
    return g

def build_freeze(O=Vector((5000, 0, 0))):
    sn = "freeze"; c = col(sn); rnd = random.Random(36)
    W, H = 10.0, 4.2
    wall = M("fz_wall", (0.12, 0.06, 0.3), 0.8)
    box(sn + "_floor", (W, 14, 0.1), (O.x, O.y - 2.0, -0.05), M("fz_floor", (0.06, 0.04, 0.12), 0.25, coat=0.7), c, 0)
    box(sn + "_ceil", (W, 14, 0.1), (O.x, O.y - 2.0, H + 0.05), M("fz_ceil", (0.04, 0.03, 0.1), 0.9), c, 0)
    box(sn + "_back", (W, 0.12, H), (O.x, O.y + 3.4, H / 2), wall, c, 0)
    for nm, x in (("_left", -W / 2), ("_right", W / 2)):
        box(sn + nm, (0.12, 14, H), (O.x + x, O.y - 2, H / 2), wall, c, 0)
    box(sn + "_front", (W, 0.12, H), (O.x, O.y - 8.4, H / 2), wall, c, 0)
    # ---- LED floor: 6 x 4 tiles, 4 cycling colour materials + one shared ice material slot per tile (keyed in props) ----
    COLS = [(1.0, 0.2, 0.6), (0.2, 0.9, 1.0), (0.6, 1.0, 0.2), (1.0, 0.75, 0.1)]
    tmats = [M(f"fz_led{i}", cc, 0.2, emit=cc, emit_str=1.5, coat=0.6) for i, cc in enumerate(COLS)]
    tiles = []
    for ix in range(6):
        for iy in range(4):
            m = tmats[(ix + iy) % 4]
            o = box(sn + f"_t{ix}{iy}", (0.92, 0.92, 0.04), (O.x - 2.5 + ix * 1.0, O.y - 2.4 + iy * 1.0, 0.02), m, c, 0.02)
            tiles.append(o)
    # ---- neon tubes framing the room ----
    neon = [M(f"fz_neon{i}", cc, 0.3, emit=cc, emit_str=6.0) for i, cc in enumerate([(1.0, 0.15, 0.6), (0.1, 0.9, 1.0), (0.55, 1.0, 0.15)])]
    for k, z in enumerate((3.9, 3.7, 0.25)):
        box(sn + f"_nb{k}", (W - 0.4, 0.06, 0.06), (O.x, O.y + 3.3, z), neon[k % 3], c, 0.03)
    for side in (-1, 1):
        for k, y in enumerate((-4.0, -1.5, 1.0)):
            box(sn + f"_nv{side}{k}", (0.06, 0.06, 3.4), (O.x + side * (W / 2 - 0.1), O.y + y, 2.0), neon[(k + (side > 0)) % 3], c, 0.03)
    # ---- GO / STOP traffic light (back wall centre-left) ----
    LX = O.x - 3.0
    box(sn + "_tlb", (0.8, 0.3, 1.9), (LX, O.y + 3.2, 2.4), M("fz_tl", (0.08, 0.08, 0.09), 0.4, coat=0.4), c, 0.08)
    go = M("fz_go", (0.1, 1.0, 0.25), 0.2, emit=(0.1, 1.0, 0.25), emit_str=6.0)
    stop = M("fz_stop", (1.0, 0.08, 0.05), 0.2, emit=(1.0, 0.08, 0.05), emit_str=0.2)
    sph(sn + "_tlstop", 0.3, (LX, O.y + 3.04, 2.85), stop, c, scale=(1, 0.4, 1), seg=18)
    sph(sn + "_tlgo", 0.3, (LX, O.y + 3.04, 1.95), go, c, scale=(1, 0.4, 1), seg=18)
    # ---- big neon FREEZE! sign (centre) ----
    sign = M("fz_sign", (0.55, 0.9, 1.0), 0.2, emit=(0.5, 0.9, 1.0), emit_str=0.1)
    box(sn + "_signb", (3.6, 0.05, 1.0), (O.x + 0.6, O.y + 3.3, 2.75), M("fz_signb", (0.05, 0.03, 0.1), 0.4), c, 0.08)
    _txt(sn + "_signtxt", "FREEZE!", (O.x + 0.6, O.y + 3.24, 2.75), 0.75, sign, c)
    box(sn + "_signf", (3.75, 0.04, 1.12), (O.x + 0.6, O.y + 3.32, 2.75), neon[0], c, 0.05)
    # ---- disco ball ----
    ballm = M("fz_ball", (0.9, 0.9, 0.95), 0.05, metal=1.0, bump=0.6, bump_scale=30)
    ball = _grp(sn + "_ball", c, (O.x, O.y - 0.6, 3.55))
    _p(sph(sn + "_ballb", 0.3, (0, 0, 0), ballm, c, seg=20), ball)
    cyl(sn + "_ballw", 0.008, 0.5, (O.x, O.y - 0.6, 3.95), M("fz_wire", (0.6, 0.6, 0.6), 0.5), c, 6)
    # ---- ice crystals on the walls (hidden; props pop them on freeze) ----
    ice = M("fz_ice", (0.7, 0.92, 1.0), 0.05, emit=(0.5, 0.85, 1.0), emit_str=1.5, coat=1.0)
    crystals = []
    for k, (x, y, z, s) in enumerate([(-4.8, 1.8, 0.0, 1.6), (4.8, 1.8, 0.0, 1.6), (-4.8, -1.0, 0.0, 1.2), (4.8, -1.0, 0.0, 1.2), (-1.8, 3.25, 0.0, 1.3), (3.2, 3.25, 0.0, 1.3)]):
        crystals.append(_crystal(sn + f"_cr{k}", (O.x + x, O.y + y, z), s, ice, c))
    # ---- speaker stacks with cones ----
    spk = M("fz_spk", (0.08, 0.08, 0.1), 0.6); cone = M("fz_cone", (0.25, 0.25, 0.3), 0.4, metal=0.3)
    cones = []
    for side in (-1, 1):
        x = O.x + side * 4.2
        box(sn + f"_spk{side}", (0.9, 0.7, 1.6), (x, O.y + 2.5, 0.8), spk, c, 0.04)
        for k, z in enumerate((0.45, 1.15)):
            o = cyl(sn + f"_cone{side}{k}", 0.28 - k * 0.08, 0.06, (x, O.y + 2.14, z), cone, c, 24, rot=(math.radians(90), 0, 0)); cones.append(o)
    # ---- four statue plinths (Verse 2 lights them): robot, flamingo, tree, ice cube ----
    pl = M("fz_plinth", (0.95, 0.95, 1.0), 0.3, coat=0.5)
    plm = [M(f"fz_plg{i}", cc, 0.3, emit=cc, emit_str=0.2) for i, cc in enumerate([(0.6, 0.65, 0.75), (1.0, 0.4, 0.65), (0.3, 0.85, 0.3), (0.6, 0.9, 1.0)])]
    statues = []
    for k, x in enumerate((-2.2, -0.7, 0.8, 2.3)):
        px, py = O.x + x * 1.0 + 0.0, O.y + 2.45
        if abs(x) < 1.0: py = O.y + 2.7
        box(sn + f"_pl{k}", (0.5, 0.5, 0.5), (px, py, 0.25), pl, c, 0.03)
        g = _grp(sn + f"_stat{k}", c, (px, py, 0.5))
        if k == 0:   # robot
            _p(box(sn + "_rb", (0.3, 0.22, 0.34), (0, 0, 0.2), plm[0], c, 0.03), g); _p(box(sn + "_rh", (0.22, 0.2, 0.18), (0, 0, 0.48), plm[0], c, 0.03), g)
            _p(cyl(sn + "_ra", 0.01, 0.12, (0, 0, 0.63), plm[0], c, 6), g)
        elif k == 1:  # flamingo
            _p(sph(sn + "_fb", 0.14, (0, 0, 0.45), plm[1], c, scale=(1.3, 0.8, 0.9), seg=12), g); _p(cyl(sn + "_fl", 0.015, 0.4, (0, 0, 0.2), plm[1], c, 6), g)
            _p(cyl(sn + "_fn", 0.02, 0.25, (0.12, 0, 0.62), plm[1], c, 6, rot=(0, math.radians(20), 0)), g); _p(sph(sn + "_fh", 0.05, (0.16, 0, 0.75), plm[1], c, seg=8), g)
        elif k == 2:  # tree
            _p(cyl(sn + "_tt", 0.04, 0.3, (0, 0, 0.15), plm[2], c, 8), g); _p(sph(sn + "_tc", 0.2, (0, 0, 0.45), plm[2], c, seg=12), g)
        else:         # ice cube
            _p(box(sn + "_ic", (0.36, 0.36, 0.36), (0, 0, 0.2), plm[3], c, 0.05), g)
        statues.append(g)
    # ---- lights ----
    area(sn + "_key", (O.x + 1.5, O.y - 5.0, 3.0), (O.x, O.y - 0.4, 1.0), 380, 4.0, c, (1.0, 0.95, 1.0))
    area(sn + "_fill", (O.x - 3.5, O.y - 3.2, 2.6), (O.x, O.y - 0.4, 1.0), 200, 3.0, c, (0.85, 0.9, 1.0))
    area(sn + "_top", (O.x, O.y - 0.4, H - 0.1), (O.x, O.y - 0.4, 0), 220, 6.0, c, (1.0, 0.92, 1.0))
    area(sn + "_rimp", (O.x - 3.8, O.y + 2.0, 3.0), (O.x, O.y - 0.8, 1.0), 220, 2.0, c, (1.0, 0.3, 0.75))
    area(sn + "_rimc", (O.x + 3.8, O.y + 2.0, 3.0), (O.x, O.y - 0.8, 1.0), 220, 2.0, c, (0.3, 0.85, 1.0))
    SETS[sn] = dict(origin=O, coll=c, tiles=tiles, tmats=tmats, COLS=COLS, neon=neon, go=go, stop=stop, sign=sign, ball=ball,
                    crystals=crystals, ice=ice, cones=cones, statues=statues, plm=plm,
                    cams={"freeze_wide": ((O.x, O.y - 6.6, 1.6), (O.x, O.y + 1.0, 1.35), 20),
                          "low_wide": ((O.x - 0.8, O.y - 5.6, 0.45), (O.x + 0.1, O.y + 1.0, 1.4), 18),
                          "high_wide": ((O.x + 0.3, O.y - 6.4, 3.4), (O.x, O.y + 0.2, 0.3), 20),
                          "insert:light": ((LX + 1.0, O.y + 0.4, 2.4), (LX, O.y + 3.1, 2.4), 30),
                          "insert:sign": ((O.x + 0.6, O.y + 0.2, 2.6), (O.x + 0.6, O.y + 3.3, 2.75), 26),
                          "insert:statues": ((O.x + 0.0, O.y + 0.0, 2.2), (O.x, O.y + 2.5, 0.75), 24)})
    return SETS[sn]

sets2.build_freeze = build_freeze
