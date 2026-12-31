# Song 51: RED LIGHT, GREEN LIGHT, CROSS WITH ME! (origin x=10800). A sunny school street: the kids stand on the pavement in front of
# a road with a bold ZEBRA CROSSING; a pedestrian TRAFFIC LIGHT on each side (red and green lamps that switch), a friendly CROSSING
# GUARD lollipop sign on a post, a SCHOOL building behind with a clock and a flag, a little yellow CAR and a blue CAR that drive past and
# stop at the red light, trees, flower boxes and a blue sky with clouds.
import bpy, math, random
from mathutils import Vector
import sets2
from sets2 import SETS, M, box, cyl, sph, area, col
from sets_xmas import _grp, _p, _cone, _torus

def _car(sn, name, c, loc, colr):
    g = _grp(sn + name, c, loc)
    body = M(sn + name + "_m", colr, 0.3, coat=0.7); dark = M("cx_tyre", (0.08, 0.08, 0.09), 0.8)
    glass = M("cx_glass", (0.6, 0.85, 1.0), 0.05, emit=(0.4, 0.7, 1.0), emit_str=0.4)
    _p(box(sn + name + "_b", (1.5, 0.75, 0.45), (0, 0, 0.42), body, c, 0.12), g)
    _p(box(sn + name + "_t", (0.85, 0.7, 0.4), (-0.1, 0, 0.82), body, c, 0.12), g)
    _p(box(sn + name + "_w", (0.8, 0.72, 0.28), (-0.1, 0, 0.84), glass, c, 0.08), g)
    for k, (x, y) in enumerate([(-0.5, -0.38), (-0.5, 0.38), (0.5, -0.38), (0.5, 0.38)]):
        _p(cyl(sn + name + f"_wh{k}", 0.18, 0.12, (x, y, 0.18), dark, c, 20, rot=(math.radians(90), 0, 0)), g)
    for sy in (-1, 1): _p(sph(sn + name + f"_hl{sy}", 0.06, (-0.76, sy * 0.25, 0.48), M("cx_head", (1, 1, 0.8), 0.3, emit=(1, 1, 0.8), emit_str=2.0), c, seg=8), g)
    return g

def build_crossing(O=Vector((10800, 0, 0))):
    sn = "crossing"; c = col(sn); rnd = random.Random(51)
    W, H = 10.0, 5.0
    sky = M("cx_sky", (0.45, 0.72, 1.0), 0.9, emit=(0.47, 0.75, 1.0), emit_str=1.0)
    for nm, sz, loc in (("_sky", (W + 6, 0.1, H + 5), (O.x, O.y + 5.4, H / 2 + 1.5)), ("_skyl", (0.1, 15, H + 5), (O.x - W / 2 - 0.5, O.y - 1.5, H / 2 + 1.5)),
                        ("_skyr", (0.1, 15, H + 5), (O.x + W / 2 + 0.5, O.y - 1.5, H / 2 + 1.5)), ("_skyf", (W + 2, 0.1, H + 5), (O.x, O.y - 8.6, H / 2 + 1.5)),
                        ("_skyt", (W + 2, 15, 0.1), (O.x, O.y - 1.5, H + 3.95))):
        box(sn + nm, sz, loc, sky, c, 0)
    cloud = M("cx_cloud", (1, 1, 1), 0.9, emit=(1, 1, 1), emit_str=1.2)
    for k, (x, z) in enumerate([(-3.0, 6.2), (2.2, 6.6), (4.6, 5.6)]):
        for j in range(4): sph(sn + f"_cl{k}{j}", 0.36 + 0.1 * (j % 2), (O.x + x + (j - 1.5) * 0.4, O.y + 5.25, z + 0.1 * (j % 2)), cloud, c, scale=(1, 0.3, 0.8), seg=12)
    pave = M("cx_pave", (0.8, 0.78, 0.74), 0.8, bump=0.4, bump_scale=10); road = M("cx_road", (0.22, 0.22, 0.25), 0.85, bump=0.3)
    box(sn + "_floor", (W + 2, 10.5, 0.2), (O.x, O.y + 0.2, -0.1), pave, c, 0)
    box(sn + "_road", (W + 6, 2.8, 0.02), (O.x, O.y + 1.9, 0.011), road, c, 0)
    for sy in (0.45, 3.35): box(sn + f"_kerb{sy}", (W + 6, 0.16, 0.1), (O.x, O.y + sy, 0.05), M("cx_kerb", (0.92, 0.92, 0.9), 0.7), c, 0.01)
    stripes = []
    for k in range(6):
        stripes.append(box(sn + f"_zebra{k}", (2.2, 0.28, 0.006), (O.x, O.y + 0.8 + k * 0.45, 0.025), M("cx_zebra", (0.98, 0.98, 0.98), 0.6, emit=(1, 1, 1), emit_str=0.2), c, 0))
    box(sn + "_far", (W + 6, 1.6, 0.06), (O.x, O.y + 4.2, 0.03), pave, c, 0)
    # school building
    box(sn + "_school", (6.0, 0.6, 3.0), (O.x, O.y + 5.1, 1.5), M("cx_school", (0.95, 0.75, 0.5), 0.7), c, 0.02)
    box(sn + "_sroof", (6.4, 0.8, 0.3), (O.x, O.y + 5.0, 3.1), M("cx_sroof", (0.7, 0.25, 0.2), 0.6), c, 0.03)
    box(sn + "_sdoor", (1.0, 0.06, 1.5), (O.x, O.y + 4.79, 0.75), M("cx_sdoor", (0.25, 0.45, 0.8), 0.5), c, 0.02)
    winm = M("cx_win", (0.7, 0.88, 1.0), 0.1, emit=(0.6, 0.8, 1.0), emit_str=0.5)
    for k, x in enumerate((-2.3, -1.3, 1.3, 2.3)):
        for j, z in enumerate((1.0, 2.1)): box(sn + f"_sw{k}{j}", (0.6, 0.05, 0.6), (O.x + x, O.y + 4.79, z), winm, c, 0.01)
    cyl(sn + "_clock", 0.32, 0.05, (O.x, O.y + 4.77, 2.3), M("cx_clock", (1, 1, 1), 0.4), c, 32, rot=(math.radians(90), 0, 0))
    sets2.text(sn + "_stxt", "SCHOOL", (O.x, O.y + 4.77, 2.85), 0.3, M("cx_stxt", (0.2, 0.3, 0.7), 0.4), c)
    cyl(sn + "_fpole", 0.03, 1.4, (O.x + 2.9, O.y + 4.9, 3.8), M("cx_pole", (0.85, 0.85, 0.9), 0.3, metal=0.8), c, 8)
    box(sn + "_flag", (0.6, 0.02, 0.4), (O.x + 3.22, O.y + 4.9, 4.3), M("cx_flag", (0.3, 0.75, 0.4), 0.6), c, 0.005)
    # pedestrian traffic lights (both sides of the crossing)
    red = M("cx_red", (1.0, 0.15, 0.1), 0.3, emit=(1.0, 0.1, 0.05), emit_str=6.0); green = M("cx_green", (0.2, 1.0, 0.3), 0.3, emit=(0.15, 1.0, 0.25), emit_str=0.2)
    for k, sx in enumerate((-1, 1)):
        lx = O.x + sx * 1.6
        cyl(sn + f"_tpole{k}", 0.05, 2.1, (lx, O.y + 0.35, 1.05), M("cx_tpole", (0.2, 0.2, 0.22), 0.4, metal=0.6), c, 12)
        box(sn + f"_tbox{k}", (0.32, 0.25, 0.7), (lx, O.y + 0.35, 2.3), M("cx_tbox", (0.12, 0.12, 0.14), 0.5), c, 0.04)
        sph(sn + f"_tred{k}", 0.1, (lx, O.y + 0.21, 2.48), red, c, scale=(1, 0.4, 1), seg=14)
        sph(sn + f"_tgrn{k}", 0.1, (lx, O.y + 0.21, 2.12), green, c, scale=(1, 0.4, 1), seg=14)
    # crossing guard lollipop sign (left)
    GX, GY = O.x - 3.0, O.y + 0.1
    guard = _grp(sn + "_guard", c, (GX, GY, 0))
    _p(cyl(sn + "_gpole", 0.035, 1.6, (0, 0, 0.8), M("cx_gpole", (0.95, 0.95, 0.95), 0.4), c, 10), guard)
    _p(cyl(sn + "_gsign", 0.38, 0.04, (0, 0, 1.75), M("cx_gsign", (1.0, 0.85, 0.1), 0.4, emit=(1.0, 0.8, 0.1), emit_str=0.3), c, 32, rot=(math.radians(90), 0, 0)), guard)
    _p(_torus(sn + "_gring", 0.38, 0.03, (0, 0, 1.75), M("cx_gring", (0.9, 0.15, 0.1), 0.4), c, rot=(math.radians(90), 0, 0)), guard)
    t = sets2.text(sn + "_gtxt", "STOP", (0, -0.03, 1.75), 0.2, M("cx_gtxt", (0.1, 0.1, 0.1), 0.5), c); t.parent = guard
    # cars on the road
    car1 = _car(sn, "_car1", c, (O.x + 9.0, O.y + 1.35, 0), (1.0, 0.8, 0.1))
    car2 = _car(sn, "_car2", c, (O.x - 9.0, O.y + 2.5, 0), (0.25, 0.5, 0.95)); car2.rotation_euler = (0, 0, math.radians(180))
    # trees + flower boxes
    for k, x in enumerate((-4.7, 4.7)):
        cyl(sn + f"_tt{k}", 0.1, 1.6, (O.x + x, O.y - 0.2, 0.8), M("cx_trunk", (0.4, 0.27, 0.15), 0.9), c, 12)
        sph(sn + f"_tl{k}", 0.75, (O.x + x, O.y - 0.2, 2.0), M("cx_leaf", (0.3, 0.7, 0.3), 0.8, emit=(0.08, 0.2, 0.08), emit_str=0.2), c, seg=18)
    for k, x in enumerate((-3.6, 3.6)):
        box(sn + f"_fbox{k}", (0.9, 0.35, 0.3), (O.x + x, O.y - 2.0, 0.15), M("cx_fbox", (0.55, 0.35, 0.2), 0.7), c, 0.02)
        for j in range(5): sph(sn + f"_fbf{k}{j}", 0.07, (O.x + x - 0.32 + j * 0.16, O.y - 2.0, 0.36), M(f"cx_fl{j % 3}", [(1, 0.4, 0.5), (1, 0.85, 0.2), (0.6, 0.5, 1)][j % 3], 0.5), c, seg=8)
    # ---- lights ----
    area(sn + "_key", (O.x + 1.5, O.y - 5.0, 3.4), (O.x, O.y - 0.4, 1.0), 420, 4.0, c, (1.0, 0.97, 0.9))
    area(sn + "_fill", (O.x - 3.5, O.y - 3.2, 2.6), (O.x, O.y - 0.4, 1.0), 220, 3.0, c, (0.9, 0.95, 1.0))
    area(sn + "_top", (O.x, O.y - 0.4, H), (O.x, O.y - 0.4, 0), 260, 6.0, c, (1.0, 0.98, 0.92))
    area(sn + "_back", (O.x, O.y - 1.5, 2.8), (O.x, O.y + 2.0, 1.0), 170, 7.0, c, (1.0, 0.95, 0.88))
    SETS[sn] = dict(origin=O, coll=c, red=red, green=green, guard=guard, car1=car1, car2=car2, stripes=stripes,
                    cams={"street_wide": ((O.x, O.y - 6.6, 1.6), (O.x, O.y + 1.0, 1.45), 20),
                          "low_wide": ((O.x - 0.8, O.y - 5.6, 0.45), (O.x + 0.1, O.y + 1.0, 1.5), 18),
                          "high_wide": ((O.x + 0.3, O.y - 6.4, 3.6), (O.x, O.y + 0.6, 0.3), 20),
                          "insert:light": ((O.x + 0.4, O.y - 0.4, 2.1), (O.x + 1.6, O.y + 0.3, 2.3), 30),
                          "insert:guard": ((GX + 1.4, O.y - 1.2, 1.5), (GX, GY, 1.5), 28),
                          "insert:zebra": ((O.x + 1.8, O.y - 0.5, 1.8), (O.x, O.y + 1.9, 0.0), 22)})
    return SETS[sn]

sets2.build_crossing = build_crossing
