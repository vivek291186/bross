# Story 53: THE BUS LOST ITS WHEEL! (origin x=12000). A bright BUS GARAGE workshop: light grey walls with a blue stripe, a big
# roll-up door (open, showing a sunny yard), a blue PEGBOARD tool wall with a hammer, wrenches, screwdrivers and a saw, a red tool
# CHEST, a wooden workbench with a vice, a stack of TYRES, an oil drum, a traffic cone, safety posters, ceiling strip lights, and the
# yellow school bus parked at the back with its near front wheel missing (a NOTE is taped to the wall: 'Tools on the wall!').
import bpy, math, random
from mathutils import Vector
import sets2
from sets2 import SETS, M, box, cyl, sph, area, col
from sets_xmas import _grp, _p, _cone, _torus
from sets_busroad import make_bus

def build_garage(O=Vector((12000, 0, 0))):
    sn = "garage"; c = col(sn); rnd = random.Random(532)
    W, D, H = 10.0, 9.0, 4.2
    wall = M("gr_wall", (0.86, 0.87, 0.88), 0.8, bump=0.15); stripe = M("gr_stripe", (0.15, 0.45, 0.9), 0.5)
    floor = M("gr_floor", (0.55, 0.57, 0.6), 0.35, bump=0.3, bump_scale=15, coat=0.4)
    box(sn + "_floor", (W + 2, D + 4, 0.2), (O.x, O.y - 0.5, -0.1), floor, c, 0)
    for k in range(6): box(sn + f"_fl{k}", (0.1, 2.4, 0.004), (O.x - 4.0 + k * 1.6, O.y + 2.6, 0.003), M("gr_line", (1, 0.85, 0.1), 0.5), c, 0)
    box(sn + "_back", (W + 2, 0.2, H), (O.x, O.y + 4.4, H / 2), wall, c, 0)
    for sx in (-1, 1): box(sn + f"_side{sx}", (0.2, D + 4, H), (O.x + sx * (W / 2 + 0.6), O.y - 0.5, H / 2), wall, c, 0)
    box(sn + "_ceil", (W + 2, D + 4, 0.2), (O.x, O.y - 0.5, H + 0.1), M("gr_ceil", (0.92, 0.92, 0.93), 0.8), c, 0)
    box(sn + "_front", (W + 2, 0.2, H), (O.x, O.y - 8.4, H / 2), wall, c, 0)
    box(sn + "_strb", (W + 2, 0.05, 0.25), (O.x, O.y + 4.28, 1.1), stripe, c, 0)
    for sx in (-1, 1): box(sn + f"_strs{sx}", (0.05, D + 4, 0.25), (O.x + sx * (W / 2 + 0.48), O.y - 0.5, 1.1), stripe, c, 0)
    # ceiling strip lights
    lamp = M("gr_lamp", (1, 1, 1), 0.2, emit=(1, 0.98, 0.94), emit_str=6.0)
    for k, x in enumerate((-3.0, 0.0, 3.0)):
        for j, y in enumerate((-2.0, 1.5)): box(sn + f"_lamp{k}{j}", (1.6, 0.18, 0.05), (O.x + x, O.y + y, H - 0.03), lamp, c, 0.01)
    # roll-up door on the right wall area of the back, open to a sunny yard
    box(sn + "_dooropen", (2.6, 0.05, 2.6), (O.x + 3.4, O.y + 4.28, 1.3), M("gr_yard", (0.55, 0.8, 1.0), 0.9, emit=(0.6, 0.85, 1.0), emit_str=1.6), c, 0)
    box(sn + "_doorgrass", (2.6, 0.04, 0.6), (O.x + 3.4, O.y + 4.26, 0.3), M("gr_ygrass", (0.4, 0.75, 0.3), 0.9, emit=(0.3, 0.6, 0.2), emit_str=0.8), c, 0)
    for k in range(5): box(sn + f"_shut{k}", (2.7, 0.08, 0.1), (O.x + 3.4, O.y + 4.22, 2.65 + k * 0.1), M("gr_shut", (0.6, 0.62, 0.65), 0.4, metal=0.6), c, 0.005)
    for sx in (-1, 1): box(sn + f"_dfr{sx}", (0.12, 0.12, 2.7), (O.x + 3.4 + sx * 1.36, O.y + 4.25, 1.35), M("gr_yel", (1, 0.8, 0.1), 0.4), c, 0.01)
    # pegboard tool wall (left of back wall)
    TX, TY = O.x - 3.0, O.y + 4.25
    box(sn + "_peg", (3.2, 0.05, 1.6), (TX, TY, 2.1), M("gr_peg", (0.2, 0.42, 0.85), 0.6), c, 0.01)
    for i in range(14):
        for j in range(7): box(sn + f"_ph{i}{j}", (0.025, 0.01, 0.025), (TX - 1.5 + i * 0.23, TY - 0.03, 1.4 + j * 0.23), M("gr_hole", (0.08, 0.15, 0.3), 0.8), c, 0)
    steel = M("gr_steel", (0.8, 0.82, 0.85), 0.25, metal=0.9); redh = M("gr_redh", (0.9, 0.15, 0.12), 0.4); yelh = M("gr_yelh", (1, 0.8, 0.1), 0.4)
    tools = {}
    hm = _grp(sn + "_hammer", c, (TX - 1.1, TY - 0.06, 2.15))
    _p(box(sn + "_hmh", (0.05, 0.04, 0.55), (0, 0, -0.1), M("gr_wood", (0.65, 0.45, 0.25), 0.7), c, 0.01), hm)
    _p(box(sn + "_hmhd", (0.28, 0.07, 0.09), (0, 0, 0.2), steel, c, 0.01), hm); tools["hammer"] = hm
    wr = _grp(sn + "_wrench", c, (TX - 0.5, TY - 0.06, 2.1))
    _p(box(sn + "_wrb", (0.06, 0.03, 0.6), (0, 0, 0), steel, c, 0.01), wr)
    _p(_torus(sn + "_wrt", 0.07, 0.025, (0, 0, 0.33), steel, c, rot=(math.radians(90), 0, 0)), wr); tools["wrench"] = wr
    for k, (x, m_) in enumerate([(0.0, redh), (0.25, yelh), (0.5, redh)]):
        _p(box(sn + f"_sdh{k}", (0.06, 0.05, 0.18), (0, 0, 0.12), m_, c, 0.015), _grp(sn + f"_sd{k}", c, (TX + x, TY - 0.06, 2.0)))
        cyl(sn + f"_sdb{k}", 0.012, 0.28, (TX + x, TY - 0.06, 1.88), steel, c, 8)
    box(sn + "_saw", (0.6, 0.02, 0.18), (TX + 1.1, TY - 0.06, 2.4), steel, c, 0.005)
    box(sn + "_sawh", (0.16, 0.04, 0.16), (TX + 1.45, TY - 0.07, 2.4), redh, c, 0.02)
    for k in range(3): cyl(sn + f"_wr2{k}", 0.02, 0.35 - k * 0.06, (TX + 0.9 + k * 0.12, TY - 0.06, 1.75), steel, c, 8)
    # tool chest + workbench (left)
    box(sn + "_chest", (0.9, 0.55, 1.1), (O.x - 4.3, O.y + 3.6, 0.55), redh, c, 0.03)
    for k in range(4): box(sn + f"_drw{k}", (0.8, 0.02, 0.02), (O.x - 4.3, O.y + 3.32, 0.25 + k * 0.25), steel, c, 0)
    box(sn + "_bench", (1.8, 0.7, 0.08), (O.x - 1.9, O.y + 3.7, 0.9), M("gr_bench", (0.7, 0.5, 0.3), 0.6), c, 0.02)
    for sx in (-1, 1):
        for sy in (-1, 1): box(sn + f"_bl{sx}{sy}", (0.06, 0.06, 0.86), (O.x - 1.9 + sx * 0.82, O.y + 3.7 + sy * 0.3, 0.43), steel, c, 0.005)
    box(sn + "_vice", (0.2, 0.25, 0.18), (O.x - 1.2, O.y + 3.5, 1.03), M("gr_vice", (0.2, 0.5, 0.3), 0.4, metal=0.5), c, 0.02)
    # the note taped on the wall above the bench
    NX, NY = O.x - 1.9, O.y + 4.27
    box(sn + "_note", (0.6, 0.02, 0.42), (NX, NY, 1.45), M("gr_note", (1, 0.97, 0.75), 0.6), c, 0.003)
    sets2.text(sn + "_notet", "TOOLS ON", (NX, NY - 0.02, 1.52), 0.09, M("gr_ink", (0.15, 0.2, 0.5), 0.6), c)
    sets2.text(sn + "_notet2", "THE WALL!", (NX, NY - 0.02, 1.38), 0.09, M("gr_ink", (0.15, 0.2, 0.5), 0.6), c)
    # tyre stack + oil drum + cone (right front)
    tyre = M("gr_tyre", (0.08, 0.08, 0.09), 0.7)
    for k in range(4): _torus(sn + f"_tyre{k}", 0.36, 0.13, (O.x + 4.3, O.y + 1.6, 0.13 + k * 0.26), tyre, c)
    cyl(sn + "_drum", 0.32, 0.9, (O.x + 4.4, O.y + 0.4, 0.45), M("gr_drum", (0.15, 0.55, 0.3), 0.4, metal=0.5), c, 24)
    cyl(sn + "_drumt", 0.33, 0.04, (O.x + 4.4, O.y + 0.4, 0.92), steel, c, 24)
    _cone(sn + "_cone", 0.2, 0.03, 0.55, (O.x - 4.4, O.y + 1.0, 0.28), M("gr_cone", (1, 0.45, 0.05), 0.5), c)
    # posters
    for k, (x, cc, t) in enumerate([(-0.2, (1, 0.85, 0.2), "SAFETY FIRST"), (1.4, (0.3, 0.8, 0.4), "TEAM WORK!")]):
        box(sn + f"_post{k}", (1.0, 0.03, 0.6), (O.x + x, O.y + 4.28, 2.6), M(f"gr_post{k}", cc, 0.6), c, 0.01)
        sets2.text(sn + f"_postt{k}", t, (O.x + x, O.y + 4.25, 2.55), 0.11, M("gr_pink", (0.1, 0.1, 0.12), 0.6), c)
    # the bus at the back, nose left; near front wheel hidden (it is the lost one), the loose wheel prop lives in props
    bus, wheels = make_bus(sn, c, (O.x - 0.2, O.y + 2.5, 0))
    # ---- lights ----
    area(sn + "_key", (O.x + 1.5, O.y - 5.0, 3.4), (O.x, O.y - 0.4, 1.0), 420, 4.0, c, (1.0, 0.97, 0.92))
    area(sn + "_fill", (O.x - 3.5, O.y - 3.2, 2.6), (O.x, O.y - 0.4, 1.0), 220, 3.0, c, (0.92, 0.96, 1.0))
    area(sn + "_top", (O.x, O.y - 0.4, H - 0.2), (O.x, O.y - 0.4, 0), 300, 6.0, c, (1.0, 0.98, 0.95))
    area(sn + "_back", (O.x, O.y - 1.5, 2.8), (O.x, O.y + 3.5, 1.2), 200, 8.0, c, (1.0, 0.97, 0.92))
    SETS[sn] = dict(origin=O, coll=c, bus=bus, wheels=wheels, tools=tools, note=(NX, NY),
                    cams={"garage_wide": ((O.x, O.y - 6.6, 1.6), (O.x, O.y + 1.2, 1.45), 20),
                          "low_wide": ((O.x - 0.8, O.y - 5.6, 0.45), (O.x + 0.1, O.y + 1.2, 1.5), 18),
                          "high_wide": ((O.x + 0.3, O.y - 6.2, 3.3), (O.x, O.y + 0.6, 0.4), 20),
                          "insert:tools": ((TX + 0.2, O.y + 1.6, 1.9), (TX, TY, 2.05), 24),
                          "insert:note": ((NX + 0.4, O.y + 2.6, 1.5), (NX, NY, 1.45), 30),
                          "insert:wheel": ((O.x - 2.5, O.y + 0.3, 0.75), (O.x - 1.95, O.y + 1.78, 0.42), 28),
                          "insert:tyres": ((O.x + 3.0, O.y - 0.6, 1.0), (O.x + 4.3, O.y + 1.6, 0.6), 28)})
    return SETS[sn]

sets2.build_garage = build_garage
