# Song 47: HERE COMES THE GARBAGE TRUCK! (origin x=9200). A bright neighbourhood street: road behind the kids, pavement, house fronts
# with doors and windows, round trees, three RECYCLING BINS on the right (blue paper, green glass, yellow bottles; lids can pop), a
# wheelie BIN at the kerb (left) that the truck lifts, a squashable CAN, and a big green GARBAGE TRUCK (body, cab, hopper, lifting ARM
# with forks, flashing beacon, turning wheels) that drives in, lifts and dumps the bin, and drives away. Blue sky box with clouds.
import bpy, math, random
from mathutils import Vector
import sets2
from sets2 import SETS, M, box, cyl, sph, area, col
from sets_xmas import _grp, _p, _cone, _torus

def build_recycle(O=Vector((9200, 0, 0))):
    sn = "recycle"; c = col(sn); rnd = random.Random(47)
    W, H = 10.0, 5.0
    sky = M("rc_sky", (0.5, 0.75, 1.0), 0.9, emit=(0.52, 0.78, 1.0), emit_str=1.0)
    for nm, sz, loc in (("_sky", (W + 6, 0.1, H + 5), (O.x, O.y + 5.4, H / 2 + 1.5)), ("_skyl", (0.1, 15, H + 5), (O.x - W / 2 - 0.5, O.y - 1.5, H / 2 + 1.5)),
                        ("_skyr", (0.1, 15, H + 5), (O.x + W / 2 + 0.5, O.y - 1.5, H / 2 + 1.5)), ("_skyf", (W + 2, 0.1, H + 5), (O.x, O.y - 8.6, H / 2 + 1.5)),
                        ("_skyt", (W + 2, 15, 0.1), (O.x, O.y - 1.5, H + 3.95))):
        box(sn + nm, sz, loc, sky, c, 0)
    cloud = M("rc_cloud", (1, 1, 1), 0.9, emit=(1, 1, 1), emit_str=1.2)
    for k, (x, z) in enumerate([(-3.5, 5.8), (0.5, 6.4), (3.8, 5.6)]):
        for j in range(4): sph(sn + f"_cl{k}{j}", 0.38 + 0.1 * (j % 2), (O.x + x + (j - 1.5) * 0.42, O.y + 5.25, z + 0.1 * (j % 2)), cloud, c, scale=(1, 0.3, 0.8), seg=12)
    # ground: pavement front, kerb, road behind kids, far pavement
    pave = M("rc_pave", (0.78, 0.78, 0.75), 0.8, bump=0.4, bump_scale=10); road = M("rc_road", (0.25, 0.25, 0.28), 0.85, bump=0.3)
    box(sn + "_floor", (W + 2, 10.5, 0.2), (O.x, O.y + 0.2, -0.1), pave, c, 0)
    for k in range(13): box(sn + f"_pv{k}", (W + 2, 0.02, 0.004), (O.x, O.y - 5.0 + k * 0.6, 0.002), M("rc_pvl", (0.6, 0.6, 0.58), 0.9), c, 0)
    box(sn + "_road", (W + 6, 2.6, 0.02), (O.x, O.y + 2.6, 0.011), road, c, 0)
    box(sn + "_kerb", (W + 6, 0.18, 0.1), (O.x, O.y + 1.25, 0.05), M("rc_kerb", (0.9, 0.9, 0.88), 0.7), c, 0.01)
    for k in range(8): box(sn + f"_dash{k}", (0.7, 0.1, 0.005), (O.x - 5.6 + k * 1.6, O.y + 2.6, 0.024), M("rc_dash", (1, 0.95, 0.9), 0.6), c, 0)
    box(sn + "_far", (W + 6, 1.4, 0.06), (O.x, O.y + 4.6, 0.03), pave, c, 0)
    # house fronts behind the far pavement
    hcol = [(0.95, 0.75, 0.45), (0.6, 0.8, 0.95), (0.95, 0.6, 0.6), (0.7, 0.9, 0.6)]
    winm = M("rc_win", (0.75, 0.9, 1.0), 0.1, emit=(0.6, 0.8, 1.0), emit_str=0.6)
    for k in range(4):
        hx = O.x - 4.2 + k * 2.8
        box(sn + f"_house{k}", (2.5, 0.4, 2.8), (hx, O.y + 5.25, 1.4), M(f"rc_h{k}", hcol[k], 0.7), c, 0.02)
        box(sn + f"_roof{k}", (2.7, 0.5, 0.25), (hx, O.y + 5.2, 2.9), M("rc_roof", (0.55, 0.25, 0.2), 0.6), c, 0.03)
        box(sn + f"_door{k}", (0.55, 0.05, 1.0), (hx - 0.6, O.y + 5.03, 0.5), M("rc_door", (0.4, 0.25, 0.15), 0.5), c, 0.01)
        for j in range(2): box(sn + f"_w{k}{j}", (0.5, 0.05, 0.5), (hx + 0.2 + j * 0.65, O.y + 5.03, 1.6), winm, c, 0.01)
    trunk = M("rc_trunk", (0.4, 0.27, 0.15), 0.9); leaf = M("rc_leaf", (0.3, 0.7, 0.3), 0.8, emit=(0.08, 0.2, 0.08), emit_str=0.2)
    for k, x in enumerate((-4.7, 4.7)):
        cyl(sn + f"_tt{k}", 0.1, 1.6, (O.x + x, O.y + 0.4, 0.8), trunk, c, 12)
        sph(sn + f"_tl{k}", 0.75, (O.x + x, O.y + 0.4, 2.0), leaf, c, seg=18)
    # recycling bins (right, on pavement)
    lids = []; bins = []
    for k, (x, cc, nm) in enumerate([(2.6, (0.15, 0.4, 0.95), "blue"), (3.35, (0.15, 0.7, 0.3), "green"), (4.1, (1.0, 0.8, 0.1), "yellow")]):
        bm = M(f"rc_bin_{nm}", cc, 0.4, coat=0.3, emit=cc, emit_str=0.0)
        box(sn + f"_bin{k}", (0.6, 0.6, 0.85), (O.x + x, O.y + 0.6, 0.43), bm, c, 0.04)
        lid = _grp(sn + f"_lid{k}", c, (O.x + x, O.y + 0.92, 0.86))
        _p(box(sn + f"_lidm{k}", (0.64, 0.64, 0.06), (0, -0.32, 0.03), bm, c, 0.02), lid)
        lids.append(lid); bins.append(bm)
    # wheelie bin at kerb (left) that the truck lifts
    WX, WY = O.x - 1.9, O.y + 1.05
    wb = _grp(sn + "_wbin", c, (WX, WY, 0))
    wbm = M("rc_wbin", (0.25, 0.3, 0.35), 0.5, coat=0.3)
    _p(box(sn + "_wbb", (0.55, 0.6, 0.9), (0, 0, 0.5), wbm, c, 0.03), wb)
    _p(box(sn + "_wbl", (0.6, 0.65, 0.06), (0, 0, 0.98), wbm, c, 0.02), wb)
    for sx in (-1, 1): _p(cyl(sn + f"_wbw{sx}", 0.08, 0.05, (sx * 0.2, 0.3, 0.08), M("rc_tyre", (0.08, 0.08, 0.08), 0.8), c, 16, rot=(0, math.radians(90), 0)), wb)
    # can (front right of centre)
    can = cyl(sn + "_can", 0.07, 0.18, (O.x + 1.9, O.y - 0.2, 0.09), M("rc_can", (0.85, 0.2, 0.2), 0.25, metal=0.8), c, 20)
    # garbage truck (drives along the road), origin at its centre on the road
    TY = O.y + 2.6
    truck = _grp(sn + "_truck", c, (O.x + 9.0, TY, 0))
    green = M("rc_truck", (0.2, 0.7, 0.35), 0.35, coat=0.6); white = M("rc_white", (0.95, 0.95, 0.95), 0.4); dark = M("rc_dark", (0.12, 0.12, 0.14), 0.6)
    glass = M("rc_glass", (0.5, 0.8, 1.0), 0.05, emit=(0.4, 0.7, 1.0), emit_str=0.5)
    _p(box(sn + "_tbody", (2.6, 1.3, 1.5), (0.4, 0, 1.15), green, c, 0.08), truck)
    _p(box(sn + "_tcab", (1.0, 1.3, 1.2), (-1.4, 0, 1.0), white, c, 0.1), truck)
    _p(box(sn + "_twin", (0.05, 1.1, 0.5), (-1.92, 0, 1.25), glass, c, 0.02), truck)
    _p(box(sn + "_tside", (0.6, 0.05, 0.4), (-1.45, -0.66, 1.25), glass, c, 0.02), truck)
    _p(box(sn + "_tstripe", (2.6, 0.02, 0.18), (0.4, -0.66, 0.85), white, c, 0.01), truck)
    _p(box(sn + "_thop", (0.5, 1.2, 0.9), (1.85, 0, 0.75), dark, c, 0.05), truck)
    wheels = []
    for k, (x, sy) in enumerate([(-1.3, -1), (-1.3, 1), (1.1, -1), (1.1, 1)]):
        w = _p(_grp(sn + f"_twh{k}", c, (x, sy * 0.62, 0.32)), truck)
        _p(cyl(sn + f"_tw{k}", 0.32, 0.22, (0, 0, 0), dark, c, 24, rot=(math.radians(90), 0, 0)), w)
        _p(cyl(sn + f"_thub{k}", 0.14, 0.24, (0, 0, 0), M("rc_hub", (0.8, 0.8, 0.82), 0.3, metal=0.8), c, 16, rot=(math.radians(90), 0, 0)), w)
        wheels.append(w)
    beacon = M("rc_beacon", (1.0, 0.6, 0.1), 0.3, emit=(1.0, 0.55, 0.1), emit_str=2.0)
    _p(sph(sn + "_tbeac", 0.1, (-1.4, 0, 1.7), beacon, c, seg=12), truck)
    # lifting arm on the near side (towards the kids) at the front of the body
    arm = _p(_grp(sn + "_tarm", c, (-0.4, -0.7, 1.7)), truck)
    _p(box(sn + "_tarmb", (0.12, 0.12, 1.3), (0, 0, -0.65), M("rc_arm", (0.95, 0.8, 0.1), 0.4, metal=0.4), c, 0.02), arm)
    _p(box(sn + "_tfork", (0.5, 0.35, 0.06), (0, -0.15, -1.3), M("rc_arm", (0.95, 0.8, 0.1), 0.4, metal=0.4), c, 0.01), arm)
    # ---- lights ----
    area(sn + "_key", (O.x + 1.5, O.y - 5.0, 3.4), (O.x, O.y - 0.4, 1.0), 420, 4.0, c, (1.0, 0.97, 0.9))
    area(sn + "_fill", (O.x - 3.5, O.y - 3.2, 2.6), (O.x, O.y - 0.4, 1.0), 220, 3.0, c, (0.9, 0.95, 1.0))
    area(sn + "_top", (O.x, O.y - 0.4, H), (O.x, O.y - 0.4, 0), 280, 6.0, c, (1.0, 0.98, 0.92))
    area(sn + "_back", (O.x, O.y - 1.5, 2.8), (O.x, O.y + 2.6, 1.0), 170, 7.0, c, (1.0, 0.95, 0.88))
    SETS[sn] = dict(origin=O, coll=c, truck=truck, wheels=wheels, arm=arm, beacon=beacon, wbin=wb, lids=lids, bins=bins, can=can, ty=TY, wpos=(WX, WY),
                    cams={"street_wide": ((O.x, O.y - 6.6, 1.6), (O.x, O.y + 1.0, 1.45), 20),
                          "low_wide": ((O.x - 0.8, O.y - 5.6, 0.45), (O.x + 0.1, O.y + 1.0, 1.5), 18),
                          "high_wide": ((O.x + 0.3, O.y - 6.4, 3.4), (O.x, O.y + 0.4, 0.4), 20),
                          "insert:truck": ((O.x - 0.6, O.y - 1.6, 1.6), (O.x - 1.6, O.y + 2.4, 1.2), 26),
                          "insert:bins": ((O.x + 2.3, O.y - 1.3, 1.3), (O.x + 3.4, O.y + 0.6, 0.6), 26),
                          "insert:can": ((O.x + 1.4, O.y - 1.0, 0.6), (O.x + 1.9, O.y - 0.2, 0.12), 28)})
    return SETS[sn]

sets2.build_recycle = build_recycle
