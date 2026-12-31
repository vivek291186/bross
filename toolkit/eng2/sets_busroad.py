# Story 53: THE BUS LOST ITS WHEEL! (origin x=11200). A sunny COUNTRY ROAD: rolling green hills and a blue sky with puffy clouds,
# a grey road with yellow dashes running behind the kids, a wooden fence and wildflowers, round trees, a red-roof cottage far away,
# a FARM signpost, and a big YELLOW SCHOOL BUS parked on the road (windows, stop sign, headlights, four wheels; the front near
# wheel is a separate group so it can pop off and roll away). Kids stand on the grass verge in front of the road.
import bpy, math, random
from mathutils import Vector
import sets2
from sets2 import SETS, M, box, cyl, sph, area, col
from sets_xmas import _grp, _p, _cone, _torus

def make_bus(sn, c, loc, scale=1.0):
    """Big yellow school bus facing -x (front on the left). Returns (root, wheels[fl_near, fl_far, rear_near, rear_far], parts)."""
    bus = _grp(sn + "_bus", c, loc)
    yel = M(sn + "_busy", (1.0, 0.72, 0.05), 0.35, coat=0.7); blk = M(sn + "_busk", (0.08, 0.08, 0.09), 0.6)
    glass = M(sn + "_busg", (0.55, 0.8, 1.0), 0.05, emit=(0.45, 0.7, 1.0), emit_str=0.45); chrome = M(sn + "_busc", (0.85, 0.85, 0.88), 0.2, metal=0.9)
    _p(box(sn + "_bbody", (4.2, 1.5, 1.55), (0.25, 0, 1.25), yel, c, 0.12), bus)
    _p(box(sn + "_bhood", (0.9, 1.4, 0.8), (-2.25, 0, 0.85), yel, c, 0.12), bus)
    _p(box(sn + "_broof", (4.15, 1.45, 0.08), (0.25, 0, 2.06), M(sn + "_busw", (0.97, 0.97, 0.95), 0.4), c, 0.04), bus)
    for k in range(6):
        _p(box(sn + f"_bwin{k}", (0.52, 0.04, 0.5), (-1.25 + k * 0.62, -0.76, 1.55), glass, c, 0.03), bus)
        _p(box(sn + f"_bwinf{k}", (0.52, 0.04, 0.5), (-1.25 + k * 0.62, 0.76, 1.55), glass, c, 0.03), bus)
    _p(box(sn + "_bwind", (0.05, 1.3, 0.6), (-1.83, 0, 1.55), glass, c, 0.03), bus)
    for z in (1.05, 0.95): _p(box(sn + f"_bstr{z}", (4.2, 0.02, 0.05), (0.25, -0.76, z), blk, c, 0.005), bus)
    _p(box(sn + "_bbump", (0.12, 1.5, 0.22), (-2.72, 0, 0.45), blk, c, 0.04), bus)
    for sy in (-0.5, 0.5):
        _p(sph(sn + f"_bhl{sy}", 0.11, (-2.72, sy, 0.85), M(sn + "_bushl", (1, 1, 0.9), 0.2, emit=(1, 0.95, 0.8), emit_str=2.0), c, seg=12), bus)
    stop = _p(_grp(sn + "_bstop", c, (-1.4, -0.78, 1.25)), bus)
    _p(cyl(sn + "_bstopd", 0.2, 0.03, (0, -0.05, 0), M(sn + "_busr", (0.9, 0.1, 0.1), 0.4), c, 8, rot=(math.radians(90), 0, 0)), stop)
    sets2.text(sn + "_bname", "SCHOOL BUS", (0.6, -0.78, 1.12), 0.2, blk, c)
    wheels = []
    for k, (x, sy) in enumerate([(-1.75, -1), (-1.75, 1), (1.55, -1), (1.55, 1)]):
        w = _p(_grp(sn + f"_bwh{k}", c, (x, sy * 0.72, 0.42)), bus)
        _p(cyl(sn + f"_btyre{k}", 0.42, 0.28, (0, 0, 0), blk, c, 28, rot=(math.radians(90), 0, 0)), w)
        _p(cyl(sn + f"_bhub{k}", 0.2, 0.3, (0, 0, 0), chrome, c, 16, rot=(math.radians(90), 0, 0)), w)
        for j in range(5):
            a = j * 2 * math.pi / 5
            _p(sph(sn + f"_bnut{k}{j}", 0.03, (0.1 * math.cos(a), -sy * 0.16, 0.1 * math.sin(a)), blk, c, seg=8), w)
        wheels.append(w)
    bus.scale = (scale, scale, scale)
    return bus, wheels

def build_busroad(O=Vector((11200, 0, 0))):
    sn = "busroad"; c = col(sn); rnd = random.Random(53)
    W, H = 10.0, 5.0
    sky = M("br_sky", (0.45, 0.72, 1.0), 0.9, emit=(0.47, 0.75, 1.0), emit_str=1.05)
    for nm, sz, loc in (("_sky", (W + 8, 0.1, H + 5), (O.x, O.y + 7.4, H / 2 + 1.5)), ("_skyl", (0.1, 17, H + 5), (O.x - W / 2 - 1.5, O.y - 1.0, H / 2 + 1.5)),
                        ("_skyr", (0.1, 17, H + 5), (O.x + W / 2 + 1.5, O.y - 1.0, H / 2 + 1.5)), ("_skyf", (W + 4, 0.1, H + 5), (O.x, O.y - 8.6, H / 2 + 1.5)),
                        ("_skyt", (W + 4, 17, 0.1), (O.x, O.y - 1.0, H + 3.95))):
        box(sn + nm, sz, loc, sky, c, 0)
    cloud = M("br_cloud", (1, 1, 1), 0.9, emit=(1, 1, 1), emit_str=1.25)
    for k, (x, z) in enumerate([(-4.0, 6.0), (-0.5, 6.6), (3.5, 5.8), (6.0, 6.4)]):
        for j in range(4): sph(sn + f"_cl{k}{j}", 0.42 + 0.12 * (j % 2), (O.x + x + (j - 1.5) * 0.46, O.y + 7.2, z + 0.1 * (j % 2)), cloud, c, scale=(1, 0.3, 0.75), seg=12)
    sun = M("br_sun", (1, 0.92, 0.4), 0.5, emit=(1, 0.9, 0.35), emit_str=4.0)
    sph(sn + "_sun", 0.6, (O.x + 4.6, O.y + 7.2, 6.8), sun, c, scale=(1, 0.2, 1), seg=20)
    # rolling hills backdrop
    for k, (x, r, g) in enumerate([(-6.0, 4.2, 0.62), (-1.5, 5.0, 0.55), (3.5, 4.6, 0.6), (7.5, 4.0, 0.5)]):
        sph(sn + f"_hill{k}", r, (O.x + x, O.y + 7.0, -r * 0.72), M(f"br_hill{k}", (0.3, g, 0.25), 0.9, emit=(0.06, 0.14, 0.05), emit_str=0.3), c, scale=(1.3, 0.35, 1), seg=24)
    # grass ground, road behind kids, far grass
    grass = M("br_grass", (0.38, 0.72, 0.28), 0.9, bump=0.5, bump_scale=30, emit=(0.05, 0.12, 0.04), emit_str=0.25)
    box(sn + "_floor", (W + 6, 13.5, 0.2), (O.x, O.y + 0.4, -0.1), grass, c, 0)
    road = M("br_road", (0.32, 0.32, 0.34), 0.85, bump=0.25)
    RY = O.y + 2.7
    box(sn + "_road", (W + 8, 2.8, 0.02), (O.x, RY, 0.011), road, c, 0)
    for k in range(9): box(sn + f"_dash{k}", (0.75, 0.1, 0.005), (O.x - 6.4 + k * 1.6, RY, 0.024), M("br_dash", (1, 0.85, 0.15), 0.5), c, 0)
    for sy in (-1, 1): box(sn + f"_edge{sy}", (W + 8, 0.06, 0.005), (O.x, RY + sy * 1.3, 0.024), M("br_edge", (0.95, 0.95, 0.92), 0.5), c, 0)
    # fence along the far side of the road
    wood = M("br_wood", (0.62, 0.42, 0.24), 0.8, bump=0.3)
    for k in range(15):
        box(sn + f"_fp{k}", (0.1, 0.1, 0.9), (O.x - 7.0 + k * 1.0, O.y + 4.6, 0.45), wood, c, 0.01)
    for z in (0.35, 0.7): box(sn + f"_fr{z}", (14.2, 0.05, 0.1), (O.x, O.y + 4.58, z), wood, c, 0.01)
    # trees
    trunk = M("br_trunk", (0.42, 0.28, 0.15), 0.9); leaf = M("br_leaf", (0.25, 0.62, 0.22), 0.8, emit=(0.05, 0.15, 0.04), emit_str=0.25)
    leaf2 = M("br_leaf2", (0.45, 0.72, 0.2), 0.8, emit=(0.08, 0.15, 0.03), emit_str=0.25)
    for k, (x, y, s) in enumerate([(-4.6, 0.6, 1.0), (4.8, 0.7, 1.1), (-2.6, 5.6, 0.8), (1.0, 5.8, 0.9), (3.8, 5.5, 0.75)]):
        cyl(sn + f"_tt{k}", 0.11 * s, 1.7 * s, (O.x + x, O.y + y, 0.85 * s), trunk, c, 12)
        sph(sn + f"_tl{k}", 0.8 * s, (O.x + x, O.y + y, 2.1 * s), leaf if k % 2 else leaf2, c, seg=18)
        sph(sn + f"_tl{k}b", 0.55 * s, (O.x + x + 0.45 * s, O.y + y, 1.9 * s), leaf if k % 2 == 0 else leaf2, c, seg=14)
    # cottage far away (left)
    box(sn + "_cot", (1.6, 1.0, 1.1), (O.x - 4.0, O.y + 6.0, 0.55), M("br_cot", (0.98, 0.92, 0.8), 0.7), c, 0.02)
    roof = _cone(sn + "_cotr", 1.25, 0.0, 0.8, (O.x - 4.0, O.y + 6.0, 1.5), M("br_cotr", (0.85, 0.2, 0.15), 0.6), c)
    roof.scale = (1.0, 0.75, 1.0)
    # wildflowers on the verge
    fcols = [(1, 0.3, 0.4), (1, 0.85, 0.2), (0.6, 0.4, 1), (1, 1, 1)]
    for k in range(40):
        x = rnd.uniform(-5.2, 5.2); y = rnd.choice([rnd.uniform(-3.2, -2.0), rnd.uniform(0.6, 1.2)])
        if abs(x) < 2.2 and y > 0: continue
        cyl(sn + f"_fs{k}", 0.012, 0.22, (O.x + x, O.y + y, 0.11), M("br_stem", (0.2, 0.55, 0.2), 0.8), c, 6)
        sph(sn + f"_fh{k}", 0.05, (O.x + x, O.y + y, 0.23), M(f"br_fl{k % 4}", fcols[k % 4], 0.6, emit=fcols[k % 4], emit_str=0.25), c, seg=8)
    # FARM signpost (right)
    box(sn + "_spost", (0.08, 0.08, 1.4), (O.x + 3.6, O.y + 1.0, 0.7), wood, c, 0.01)
    box(sn + "_sboard", (0.9, 0.05, 0.35), (O.x + 3.85, O.y + 0.97, 1.25), wood, c, 0.02)
    sets2.text(sn + "_stext", "FARM >", (O.x + 3.85, O.y + 0.94, 1.2), 0.17, M("br_stxt", (1, 1, 1), 0.5, emit=(1, 1, 1), emit_str=0.3), c)
    # the yellow school bus, parked on the road behind the kids
    bus, wheels = make_bus(sn, c, (O.x - 0.6, RY, 0))
    # ---- lights ----
    area(sn + "_key", (O.x + 1.5, O.y - 5.0, 3.6), (O.x, O.y - 0.4, 1.0), 450, 4.0, c, (1.0, 0.96, 0.88))
    area(sn + "_fill", (O.x - 3.5, O.y - 3.2, 2.6), (O.x, O.y - 0.4, 1.0), 230, 3.0, c, (0.9, 0.95, 1.0))
    area(sn + "_top", (O.x, O.y - 0.4, H), (O.x, O.y - 0.4, 0), 300, 6.0, c, (1.0, 0.98, 0.92))
    area(sn + "_back", (O.x, O.y - 1.5, 3.0), (O.x, O.y + 2.7, 1.0), 200, 8.0, c, (1.0, 0.95, 0.88))
    SETS[sn] = dict(origin=O, coll=c, bus=bus, wheels=wheels, ry=RY,
                    cams={"road_wide": ((O.x, O.y - 6.8, 1.6), (O.x, O.y + 1.2, 1.45), 20),
                          "low_wide": ((O.x - 0.8, O.y - 5.6, 0.45), (O.x + 0.1, O.y + 1.2, 1.5), 18),
                          "high_wide": ((O.x + 0.3, O.y - 6.4, 3.6), (O.x, O.y + 0.6, 0.4), 20),
                          "insert:bus": ((O.x - 3.2, O.y - 1.6, 1.3), (O.x - 0.6, RY, 1.2), 24),
                          "insert:wheel": ((O.x - 2.6, O.y - 0.2, 0.7), (O.x - 2.35, RY - 0.72, 0.42), 30),
                          "insert:road": ((O.x + 3.8, O.y - 1.4, 0.5), (O.x + 6.5, RY - 0.8, 0.3), 24),
                          "insert:sign": ((O.x + 2.6, O.y - 1.2, 1.3), (O.x + 3.85, O.y + 0.97, 1.2), 30)})
    return SETS[sn]

sets2.build_busroad = build_busroad
