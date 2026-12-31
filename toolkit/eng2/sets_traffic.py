# Song 40: TOY TOWN TRAFFIC PARK (origin x=6400). Sunny sky with a toy-town skyline of colourful block houses, a grey ROAD that runs
# across the back with dashed lines, a zebra CROSSING under the kids, a big TRAFFIC LIGHT (left) that switches red/amber/green, a
# little red TOY CAR (with eyes) that drives along the road, a HILL ramp (right) it can climb, a CAR WASH arch with spinning brushes
# and bubbles, a parking sign "P", traffic cones and round trees.
import bpy, math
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
def _txt(name, body, loc, size, mat, c, rot=(math.radians(90), 0, 0)):
    cu = bpy.data.curves.new(name, "FONT"); cu.body = body; cu.size = size; cu.align_x = "CENTER"; cu.align_y = "CENTER"; cu.extrude = 0.02
    t = bpy.data.objects.new(name, cu); c.objects.link(t); t.location = loc; t.rotation_euler = rot; t.data.materials.append(mat); return t

def build_traffic(O=Vector((6400, 0, 0))):
    sn = "traffic"; c = col(sn)
    W, H = 10.0, 4.6
    sky = M("tr_sky", (0.55, 0.82, 1.0), 0.9, emit=(0.55, 0.82, 1.0), emit_str=0.8)
    grass = M("tr_grass", (0.45, 0.8, 0.35), 0.9, bump=0.3)
    box(sn + "_ground", (W, 14, 0.1), (O.x, O.y - 2, -0.05), grass, c, 0)
    road = M("tr_road", (0.3, 0.3, 0.33), 0.8); wline = M("tr_line", (1, 1, 1), 0.6); yline = M("tr_yline", (1, 0.85, 0.2), 0.6)
    RY = O.y + 2.1
    box(sn + "_road", (W, 1.5, 0.04), (O.x, RY, 0.02), road, c, 0)
    for k in range(10):
        box(sn + f"_dash{k}", (0.5, 0.08, 0.01), (O.x - 4.5 + k * 1.0, RY, 0.045), yline, c, 0)
    # zebra crossing under the kids + pavement
    box(sn + "_pave", (7.0, 2.6, 0.06), (O.x, O.y - 0.9, 0.03), M("tr_pave", (0.8, 0.78, 0.75), 0.8), c, 0.01)
    for k in range(7):
        box(sn + f"_zeb{k}", (0.5, 2.2, 0.01), (O.x - 3.0 + k * 1.0, O.y - 0.9, 0.065), wline, c, 0)
    # sky + walls
    box(sn + "_sky", (W + 2, 0.1, H + 2), (O.x, O.y + 5.4, H / 2), sky, c, 0)
    for nm, x in (("_left", -W / 2 - 0.5), ("_right", W / 2 + 0.5)):
        box(sn + nm, (0.1, 14, H + 2), (O.x + x, O.y - 2, H / 2), sky, c, 0)
    box(sn + "_front", (W + 2, 0.1, H + 2), (O.x, O.y - 8.6, H / 2), sky, c, 0)
    box(sn + "_top", (W + 2, 14, 0.1), (O.x, O.y - 2, H + 1.4), sky, c, 0)
    sph(sn + "_sun", 0.5, (O.x - 3.6, O.y + 5.2, 3.9), M("tr_sun", (1.0, 0.85, 0.2), 0.3, emit=(1.0, 0.85, 0.2), emit_str=3.0), c, scale=(1, 0.2, 1), seg=20)
    # toy-town houses behind the road
    roofm = [M(f"tr_roof{i}", cc, 0.6) for i, cc in enumerate([(0.9, 0.25, 0.2), (0.25, 0.45, 0.9), (0.95, 0.6, 0.15)])]
    wallm = [M(f"tr_wall{i}", cc, 0.7) for i, cc in enumerate([(1.0, 0.85, 0.4), (0.6, 0.9, 0.8), (1.0, 0.7, 0.75), (0.75, 0.75, 1.0)])]
    winm = M("tr_win", (0.5, 0.8, 1.0), 0.1, emit=(0.6, 0.85, 1.0), emit_str=0.6)
    for k, (x, w, h) in enumerate([(-4.0, 1.4, 1.8), (-2.4, 1.2, 2.4), (-0.9, 1.4, 1.6), (0.7, 1.2, 2.2), (2.3, 1.4, 1.9), (3.9, 1.3, 2.5)]):
        hy = O.y + 3.6
        box(sn + f"_house{k}", (w, 1.0, h), (O.x + x, hy, h / 2), wallm[k % 4], c, 0.02)
        _cone(sn + f"_hroof{k}", w * 0.8, 0.0, 0.7, (O.x + x, hy, h + 0.35), roofm[k % 3], c, rot=(0, 0, math.radians(45)), v=4).scale = (1.0, 0.7, 1.0)
        for j in range(2):
            box(sn + f"_hwin{k}{j}", (0.28, 0.04, 0.3), (O.x + x + (j - 0.5) * 0.5, hy - 0.51, h * 0.65), winm, c, 0.01)
        box(sn + f"_hdoor{k}", (0.3, 0.04, 0.55), (O.x + x, hy - 0.51, 0.28), roofm[k % 3], c, 0.01)
    # ---- traffic light (left, near the kids) ----
    TX, TY = O.x - 3.3, O.y + 1.0
    pole = M("tr_pole", (0.25, 0.25, 0.28), 0.4, metal=0.6)
    cyl(sn + "_tlpole", 0.07, 2.4, (TX, TY, 1.2), pole, c, 12)
    box(sn + "_tlbox", (0.5, 0.35, 1.3), (TX, TY, 2.9), M("tr_tlbox", (0.12, 0.12, 0.13), 0.4, coat=0.4), c, 0.06)
    lamps = {}
    for nm, z, cc in (("red", 3.3, (1.0, 0.08, 0.05)), ("amber", 2.9, (1.0, 0.6, 0.05)), ("green", 2.5, (0.1, 1.0, 0.25))):
        m = M(f"tr_{nm}", (cc[0] * 0.35, cc[1] * 0.35, cc[2] * 0.35), 0.2, emit=cc, emit_str=0.2)
        sph(sn + f"_tl{nm}", 0.15, (TX, TY - 0.17, z), m, c, scale=(1, 0.4, 1), seg=14); lamps[nm] = m
    # ---- little red toy car on the road ----
    car = _grp(sn + "_car", c, (O.x - 4.2, RY, 0.04))
    carm = M("tr_car", (0.95, 0.12, 0.12), 0.25, coat=0.9); tyre = M("tr_tyre", (0.08, 0.08, 0.08), 0.8); glass = M("tr_glass", (0.6, 0.85, 1.0), 0.05, coat=1.0)
    body = _grp(sn + "_carbody", c, (0, 0, 0.0), car)
    _p(box(sn + "_carb", (1.2, 0.65, 0.35), (0, 0, 0.35), carm, c, 0.12), body)
    _p(box(sn + "_carc", (0.7, 0.58, 0.32), (-0.05, 0, 0.66), carm, c, 0.1), body)
    _p(box(sn + "_carw", (0.05, 0.5, 0.22), (0.31, 0, 0.66), glass, c, 0.02), body)
    for sx in (-1, 1):
        _p(sph(sn + f"_cew{sx}", 0.08, (0.6, sx * 0.17, 0.42), M("tr_white", (1, 1, 1), 0.3), c, seg=10), body)
        _p(sph(sn + f"_cep{sx}", 0.045, (0.66, sx * 0.17, 0.42), M("tr_eye", (0.03, 0.03, 0.03), 0.3), c, seg=8), body)
    wheels = []
    for k, (wx, wy) in enumerate([(-0.38, -0.33), (0.38, -0.33), (-0.38, 0.33), (0.38, 0.33)]):
        wgr = _grp(sn + f"_wheel{k}", c, (wx, wy, 0.17), car)
        _p(cyl(sn + f"_tyre{k}", 0.17, 0.12, (0, 0, 0), tyre, c, 20, rot=(math.radians(90), 0, 0)), wgr)
        _p(cyl(sn + f"_hub{k}", 0.08, 0.13, (0, 0, 0), M("tr_hub", (0.9, 0.9, 0.9), 0.2, metal=0.8), c, 10, rot=(math.radians(90), 0, 0)), wgr)
        wheels.append(wgr)
    # ---- hill ramp (right of the road) ----
    hillm = M("tr_hill", (0.4, 0.75, 0.3), 0.9)
    sph(sn + "_hill", 1.6, (O.x + 3.3, O.y + 3.0, -0.9), hillm, c, scale=(1.4, 0.6, 1.0), seg=24)
    # ---- car wash arch (centre-right, over the road) ----
    WX = O.x + 1.6
    archm = M("tr_arch", (0.3, 0.6, 1.0), 0.4, coat=0.5)
    for sx in (-1, 1):
        box(sn + f"_washp{sx}", (0.25, 0.25, 2.0), (WX, RY + sx * 0.85, 1.0), archm, c, 0.03)
    box(sn + "_washt", (0.4, 2.0, 0.3), (WX, RY, 2.1), archm, c, 0.04)
    _txt(sn + "_washtxt", "CAR WASH", (WX - 0.21, RY, 2.1), 0.17, M("tr_white", (1, 1, 1), 0.3), c, rot=(math.radians(90), 0, math.radians(-90)))
    brush = []
    brm = M("tr_brush", (1.0, 0.45, 0.7), 0.9, bump=0.8, bump_scale=30)
    for sx in (-1, 1):
        b = _grp(sn + f"_brush{sx}", c, (WX, RY + sx * 0.6, 0.9))
        _p(cyl(sn + f"_brushc{sx}", 0.22, 1.4, (0, 0, 0), brm, c, 16), b)
        for j in range(6):
            _p(box(sn + f"_bristle{sx}{j}", (0.05, 0.5, 1.3), (0, 0, 0), brm, c, 0.02), b).rotation_euler = (0, 0, j * math.pi / 6)
        brush.append(b)
    # ---- parking sign + cones + trees ----
    PXX = O.x - 1.4
    cyl(sn + "_ppole", 0.04, 1.6, (PXX, RY + 0.9, 0.8), pole, c, 8)
    box(sn + "_psign", (0.5, 0.04, 0.5), (PXX, RY + 0.88, 1.75), M("tr_pblue", (0.15, 0.35, 0.9), 0.4), c, 0.04)
    _txt(sn + "_ptxt", "P", (PXX, RY + 0.85, 1.75), 0.38, M("tr_white", (1, 1, 1), 0.3), c)
    for k in range(4):
        box(sn + f"_pline{k}", (0.06, 1.2, 0.01), (PXX - 0.7 + k * 0.0 + (k - 1.5) * 0.9, RY, 0.045), wline, c, 0)
    conem = M("tr_cone", (1.0, 0.45, 0.05), 0.5)
    for k, (x, y) in enumerate([(-4.3, -1.4), (-4.0, -2.0), (4.3, -1.5), (4.0, -2.1)]):
        _cone(sn + f"_cone{k}", 0.17, 0.02, 0.5, (O.x + x, O.y + y, 0.25), conem, c)
        box(sn + f"_conebase{k}", (0.36, 0.36, 0.04), (O.x + x, O.y + y, 0.02), conem, c, 0.01)
    trunk = M("tr_trunk", (0.5, 0.32, 0.18), 0.8); leaf = M("tr_leaf", (0.25, 0.7, 0.3), 0.8)
    for k, (x, y) in enumerate([(-4.5, 0.8), (4.5, 0.8), (-4.6, -3.4), (4.6, -3.4)]):
        cyl(sn + f"_trunk{k}", 0.08, 1.2, (O.x + x, O.y + y, 0.6), trunk, c, 10)
        sph(sn + f"_tree{k}", 0.55, (O.x + x, O.y + y, 1.5), leaf, c, seg=16)
    # ---- lights ----
    area(sn + "_key", (O.x + 1.5, O.y - 5.0, 3.2), (O.x, O.y - 0.4, 1.0), 380, 4.0, c, (1.0, 0.97, 0.9))
    area(sn + "_fill", (O.x - 3.5, O.y - 3.2, 2.6), (O.x, O.y - 0.4, 1.0), 200, 3.0, c, (0.92, 0.96, 1.0))
    area(sn + "_top", (O.x, O.y - 0.4, H), (O.x, O.y - 0.4, 0), 260, 6.0, c, (1.0, 0.97, 0.9))
    area(sn + "_road", (O.x, O.y - 1.0, 2.8), (O.x, RY, 0.4), 160, 8.0, c, (1.0, 0.97, 0.9))
    SETS[sn] = dict(origin=O, coll=c, lamps=lamps, car=car, carbody=body, wheels=wheels, brushes=brush, road_y=RY, wash_x=WX, park_x=PXX,
                    hill_x=O.x + 3.3,
                    cams={"traffic_wide": ((O.x, O.y - 6.6, 1.6), (O.x, O.y + 1.0, 1.4), 20),
                          "low_wide": ((O.x - 0.8, O.y - 5.6, 0.45), (O.x + 0.1, O.y + 1.0, 1.5), 18),
                          "high_wide": ((O.x + 0.3, O.y - 6.4, 3.6), (O.x, O.y + 0.6, 0.4), 20),
                          "insert:light": ((TX + 1.1, O.y - 0.2, 2.5), (TX, TY, 2.9), 30),
                          "insert:road": ((O.x - 0.5, O.y + 0.2, 1.6), (O.x - 0.5, RY, 0.5), 18),
                          "insert:wash": ((WX - 0.9, O.y + 0.4, 1.6), (WX, RY, 0.9), 26)})
    return SETS[sn]

sets2.build_traffic = build_traffic
