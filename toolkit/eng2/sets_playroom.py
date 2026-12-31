# Song 48: VROOM VROOM VACUUM! (origin x=9600). A cheerful kids PLAYROOM that starts messy: lilac walls with a big round window (sky +
# sun), a striped rug, a TOY BOX (left back) whose lid opens, scattered TOYS on the floor (blocks, toy cars, a ball, socks) that fly into
# the box / basket, a SOCK BASKET, a little BED with a TEDDY, a low TABLE (right) with crayon smudges that get wiped clean, a crayon CUP,
# a folded BLANKET, wall shelves with toys, star stickers, and a round ROBOT VACUUM that zooms around the floor.
import bpy, math, random
from mathutils import Vector
import sets2
from sets2 import SETS, M, box, cyl, sph, area, col
from sets_xmas import _grp, _p, _cone, _torus

def build_playroom(O=Vector((9600, 0, 0))):
    sn = "playroom"; c = col(sn); rnd = random.Random(48)
    W, H = 10.0, 4.0
    wall = M("pr_wall", (0.78, 0.68, 0.95), 0.8); wall2 = M("pr_wall2", (1.0, 0.85, 0.55), 0.8)
    box(sn + "_floor", (W, 14, 0.1), (O.x, O.y - 2, -0.05), sets2.M_wood("pr_floor", (0.78, 0.6, 0.42), (0.68, 0.5, 0.34), scale=4.0, coat=0.0), c, 0)
    box(sn + "_ceil", (W, 14, 0.1), (O.x, O.y - 2, H + 0.05), M("pr_ceil", (0.98, 0.98, 0.96), 0.9, emit=(1, 1, 1), emit_str=0.3), c, 0)
    box(sn + "_back", (W, 0.12, H), (O.x, O.y + 3.3, H / 2), wall, c, 0)
    box(sn + "_wains", (W, 0.14, 1.0), (O.x, O.y + 3.25, 0.5), wall2, c, 0)
    for nm, x in (("_left", -W / 2), ("_right", W / 2)):
        box(sn + nm, (0.12, 14, H), (O.x + x, O.y - 2, H / 2), wall, c, 0)
    box(sn + "_front", (W, 0.12, H), (O.x, O.y - 8.4, H / 2), wall, c, 0)
    # round window with sky + sun
    _torus(sn + "_winf", 0.85, 0.08, (O.x, O.y + 3.22, 2.5), M("pr_frame", (1, 1, 1), 0.4), c, rot=(math.radians(90), 0, 0))
    cyl(sn + "_winsky", 0.82, 0.02, (O.x, O.y + 3.24, 2.5), M("pr_sky", (0.45, 0.75, 1.0), 0.5, emit=(0.5, 0.8, 1.0), emit_str=1.6), c, 40, rot=(math.radians(90), 0, 0))
    sph(sn + "_winsun", 0.18, (O.x + 0.35, O.y + 3.21, 2.8), M("pr_sun", (1, 0.85, 0.3), 0.3, emit=(1, 0.85, 0.3), emit_str=4.0), c, scale=(1, 0.2, 1), seg=16)
    for k, (dx, dz) in enumerate([(-0.35, 2.3), (0.2, 2.15)]):
        sph(sn + f"_wincl{k}", 0.16, (O.x + dx, O.y + 3.21, dz), M("pr_wcl", (1, 1, 1), 0.8, emit=(1, 1, 1), emit_str=1.5), c, scale=(1.6, 0.2, 0.8), seg=12)
    # star stickers
    starm = M("pr_star", (1, 0.85, 0.2), 0.4, emit=(1, 0.8, 0.2), emit_str=0.6)
    for k, (x, z) in enumerate([(-3.0, 3.2), (-1.8, 3.5), (1.7, 3.4), (3.1, 3.1), (-3.9, 2.4), (3.9, 2.5)]):
        _cone(sn + f"_star{k}", 0.14, 0.0, 0.02, (O.x + x, O.y + 3.22, z), starm, c, rot=(math.radians(90), 0, 0), v=5)
    # rug
    for k in range(7):
        cc = [(1, 0.5, 0.5), (1, 0.85, 0.4), (0.5, 0.8, 1.0), (0.6, 0.9, 0.6), (0.85, 0.6, 1.0), (1, 0.7, 0.4), (0.5, 0.85, 0.85)][k]
        box(sn + f"_rug{k}", (0.5, 3.2, 0.012), (O.x - 1.5 + k * 0.5, O.y - 0.6, 0.006), M(f"pr_rug{k}", cc, 0.9), c, 0)
    # toy box (left back)
    BXX, BXY = O.x - 3.2, O.y + 2.2
    boxm = M("pr_box", (0.95, 0.35, 0.3), 0.5, coat=0.3)
    box(sn + "_tbox", (1.2, 0.8, 0.7), (BXX, BXY, 0.35), boxm, c, 0.04)
    box(sn + "_tboxin", (1.08, 0.68, 0.05), (BXX, BXY, 0.62), M("pr_boxin", (0.4, 0.15, 0.12), 0.8), c, 0)
    lid = _grp(sn + "_lid", c, (BXX, BXY + 0.4, 0.7))
    _p(box(sn + "_lidm", (1.24, 0.84, 0.08), (0, -0.42, 0.04), M("pr_lid", (1, 0.8, 0.25), 0.5, coat=0.3), c, 0.03), lid)
    lid.rotation_euler = (math.radians(-100), 0, 0)
    # scattered toys (start on the floor around the kids, tidy targets inside the box)
    toys = []
    tcol = [(1, 0.3, 0.3), (0.3, 0.6, 1), (1, 0.85, 0.2), (0.4, 0.85, 0.4), (0.9, 0.5, 0.9), (1, 0.55, 0.2)]
    for k in range(8):
        x = rnd.choice([-1, 1]) * rnd.uniform(0.9, 3.4); y = rnd.uniform(-2.2, 0.8)
        g = _grp(sn + f"_toy{k}", c, (O.x + x, O.y + y, 0))
        if k % 3 == 0:
            _p(box(sn + f"_blk{k}", (0.2, 0.2, 0.2), (0, 0, 0.1), M(f"pr_t{k}", tcol[k % 6], 0.4, coat=0.4), c, 0.02), g)
        elif k % 3 == 1:
            _p(box(sn + f"_car{k}", (0.32, 0.16, 0.1), (0, 0, 0.09), M(f"pr_t{k}", tcol[k % 6], 0.3, coat=0.6), c, 0.03), g)
            _p(box(sn + f"_carc{k}", (0.16, 0.14, 0.08), (-0.03, 0, 0.17), M(f"pr_t{k}", tcol[k % 6], 0.3, coat=0.6), c, 0.03), g)
            for sx in (-1, 1):
                for sy in (-1, 1): _p(cyl(sn + f"_cw{k}{sx}{sy}", 0.04, 0.03, (sx * 0.1, sy * 0.08, 0.04), M("pr_tyre", (0.1, 0.1, 0.1), 0.8), c, 12, rot=(math.radians(90), 0, 0)), g)
        else:
            _p(sph(sn + f"_ball{k}", 0.13, (0, 0, 0.13), M(f"pr_t{k}", tcol[k % 6], 0.3, coat=0.6), c, seg=16), g)
        g.rotation_euler = (0, 0, rnd.uniform(0, 6.28))
        toys.append((g, (BXX + rnd.uniform(-0.35, 0.35), BXY + rnd.uniform(-0.2, 0.2), 0.45 + 0.08 * (k % 3))))
    # socks + basket (right back)
    KX, KY = O.x + 3.4, O.y + 2.4
    cyl(sn + "_basket", 0.35, 0.45, (KX, KY, 0.23), M("pr_basket", (0.85, 0.7, 0.45), 0.8, bump=0.8), c, 24)
    socks = []
    for k in range(3):
        s = box(sn + f"_sock{k}", (0.22, 0.08, 0.04), (O.x + rnd.uniform(-2.5, 2.5), O.y + rnd.uniform(-1.8, 0.6), 0.02), M(f"pr_sock{k}", tcol[(k + 2) % 6], 0.8), c, 0.02)
        socks.append((s, (KX + (k - 1) * 0.1, KY, 0.42)))
    # bed + teddy (left)
    DX, DY = O.x - 4.0, O.y + 0.4
    box(sn + "_bed", (1.0, 1.9, 0.35), (DX, DY, 0.25), M("pr_bed", (0.55, 0.75, 1.0), 0.6), c, 0.04)
    box(sn + "_head", (1.0, 0.1, 0.8), (DX, DY + 0.95, 0.4), M("pr_bedw", (0.95, 0.95, 0.98), 0.5), c, 0.03)
    blanket = box(sn + "_blanket", (1.0, 1.2, 0.05), (DX, DY - 0.3, 0.45), M("pr_blanket", (1.0, 0.6, 0.7), 0.8), c, 0.02)
    fur = M("pr_teddy", (0.75, 0.5, 0.3), 0.9)
    teddy = _grp(sn + "_teddy", c, (O.x - 1.6, O.y + 1.8, 0))
    _p(sph(sn + "_tdb", 0.22, (0, 0, 0.25), fur, c, seg=16), teddy); _p(sph(sn + "_tdh", 0.17, (0, 0, 0.58), fur, c, seg=16), teddy)
    for sx in (-1, 1): _p(sph(sn + f"_tde{sx}", 0.06, (sx * 0.12, 0, 0.72), fur, c, seg=10), teddy)
    # table (right) with crayon smudges + crayon cup
    TX, TY = O.x + 2.9, O.y + 0.9
    box(sn + "_table", (1.2, 0.7, 0.06), (TX, TY, 0.5), M("pr_table", (1, 1, 1), 0.4), c, 0.02)
    for dx in (-0.5, 0.5):
        for dy in (-0.28, 0.28): cyl(sn + f"_tl{dx}{dy}", 0.03, 0.5, (TX + dx, TY + dy, 0.25), M("pr_tleg", (0.4, 0.7, 1.0), 0.4), c, 10)
    smudges = []
    for k in range(4):
        sm = cyl(sn + f"_smudge{k}", 0.09, 0.004, (TX + rnd.uniform(-0.4, 0.4), TY + rnd.uniform(-0.2, 0.2), 0.535), M(f"pr_smudge{k}", tcol[k], 0.8), c, 16)
        smudges.append(sm)
    cyl(sn + "_cup", 0.07, 0.15, (TX + 0.4, TY + 0.15, 0.6), M("pr_cup", (0.3, 0.8, 0.6), 0.4), c, 16)
    crayons = []
    for k in range(4):
        cr = cyl(sn + f"_cray{k}", 0.015, 0.14, (TX - 0.3 + k * 0.12, TY - 0.15, 0.55), M(f"pr_cr{k}", tcol[k], 0.5), c, 8, rot=(0, math.radians(90), 0))
        crayons.append((cr, (TX + 0.4 + (k - 1.5) * 0.02, TY + 0.15, 0.7)))
    # shelves
    for k, z in enumerate((1.5, 2.1)):
        box(sn + f"_shelf{k}", (1.4, 0.3, 0.05), (O.x + 3.3, O.y + 3.1, z), M("pr_shelf", (1, 1, 1), 0.5), c, 0.01)
        for j in range(3): box(sn + f"_sb{k}{j}", (0.18, 0.18, 0.25), (O.x + 2.9 + j * 0.4, O.y + 3.05, z + 0.15), M(f"pr_sbk{(k + j) % 6}", tcol[(k + j) % 6], 0.5), c, 0.02)
    # robot vacuum
    vac = _grp(sn + "_vac", c, (O.x - 2.0, O.y - 1.8, 0))
    _p(cyl(sn + "_vacb", 0.28, 0.09, (0, 0, 0.05), M("pr_vac", (0.25, 0.3, 0.38), 0.35, coat=0.6), c, 32), vac)
    _p(cyl(sn + "_vact", 0.2, 0.02, (0, 0, 0.1), M("pr_vact", (0.4, 0.8, 1.0), 0.3, emit=(0.3, 0.7, 1.0), emit_str=1.5), c, 32), vac)
    for sx in (-1, 1): _p(sph(sn + f"_vace{sx}", 0.035, (sx * 0.08, -0.2, 0.11), M("pr_vace", (1, 1, 1), 0.3, emit=(1, 1, 1), emit_str=3.0), c, seg=8), vac)
    # ---- lights ----
    area(sn + "_key", (O.x + 1.5, O.y - 5.0, 3.2), (O.x, O.y - 0.4, 1.0), 400, 4.0, c, (1.0, 0.97, 0.92))
    area(sn + "_fill", (O.x - 3.5, O.y - 3.2, 2.6), (O.x, O.y - 0.4, 1.0), 220, 3.0, c, (0.95, 0.9, 1.0))
    area(sn + "_top", (O.x, O.y - 0.4, H - 0.1), (O.x, O.y - 0.4, 0), 300, 6.0, c, (1.0, 0.98, 0.95))
    area(sn + "_back", (O.x, O.y - 1.5, 2.8), (O.x, O.y + 2.0, 0.8), 160, 7.0, c, (1.0, 0.95, 0.9))
    SETS[sn] = dict(origin=O, coll=c, lid=lid, toys=toys, socks=socks, blanket=blanket, smudges=smudges, crayons=crayons, vac=vac, teddy=teddy,
                    stars=starm, boxpos=(BXX, BXY), table=(TX, TY),
                    cams={"room_wide": ((O.x, O.y - 6.6, 1.6), (O.x, O.y + 1.0, 1.4), 20),
                          "low_wide": ((O.x - 0.8, O.y - 5.6, 0.45), (O.x + 0.1, O.y + 1.0, 1.45), 18),
                          "high_wide": ((O.x + 0.3, O.y - 6.4, 3.3), (O.x, O.y + 0.4, 0.3), 20),
                          "insert:toybox": ((BXX + 1.4, O.y - 0.2, 1.3), (BXX, BXY, 0.5), 28),
                          "insert:table": ((TX - 1.2, O.y - 0.6, 1.2), (TX, TY, 0.55), 28),
                          "insert:vac": ((O.x - 0.2, O.y - 3.6, 0.8), (O.x - 1.0, O.y - 1.8, 0.1), 30)})
    return SETS[sn]

sets2.build_playroom = build_playroom
