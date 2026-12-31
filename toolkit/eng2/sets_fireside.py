# Song 49: DEAR SANTA, I'M THIS TALL! (origin x=10000). A cosy Christmas LIVING ROOM at night: warm red walls, a brick FIREPLACE
# with a flickering fire and three STOCKINGS, a garland on the mantel, a window with falling snow outside, a white DOOR FRAME (left)
# with a HEIGHT CHART and a moving height MARK, a small writing DESK with a LETTER and crayons, a red post BOX (right) with a flag that
# pops up, a little decorated tree in the corner, an armchair, a round rug and fairy lights along the ceiling.
import bpy, math, random
from mathutils import Vector
import sets2
from sets2 import SETS, M, box, cyl, sph, area, col
from sets_xmas import _grp, _p, _cone, _torus

def build_fireside(O=Vector((10000, 0, 0))):
    sn = "fireside"; c = col(sn); rnd = random.Random(49)
    W, H = 10.0, 4.0
    wall = M("fs_wall", (0.75, 0.25, 0.22), 0.8); wall2 = M("fs_wall2", (0.95, 0.88, 0.75), 0.8)
    box(sn + "_floor", (W, 14, 0.1), (O.x, O.y - 2, -0.05), sets2.M_wood("fs_floor", (0.55, 0.35, 0.2), (0.45, 0.27, 0.15), scale=4.0, coat=0.0), c, 0)
    box(sn + "_ceil", (W, 14, 0.1), (O.x, O.y - 2, H + 0.05), M("fs_ceil", (0.95, 0.92, 0.85), 0.9), c, 0)
    box(sn + "_back", (W, 0.12, H), (O.x, O.y + 3.3, H / 2), wall, c, 0)
    box(sn + "_wains", (W, 0.14, 1.1), (O.x, O.y + 3.25, 0.55), wall2, c, 0)
    for nm, x in (("_left", -W / 2), ("_right", W / 2)):
        box(sn + nm, (0.12, 14, H), (O.x + x, O.y - 2, H / 2), wall, c, 0)
    box(sn + "_front", (W, 0.12, H), (O.x, O.y - 8.4, H / 2), wall, c, 0)
    # fireplace (centre back)
    brick = sets2.M_tiles("fs_brick", (0.7, 0.3, 0.22), (0.6, 0.25, 0.18), mortar=(0.85, 0.8, 0.75), scale=6.0, rough=0.8, brick=True)
    box(sn + "_fpl", (2.4, 0.5, 1.7), (O.x, O.y + 3.05, 0.85), brick, c, 0.02)
    box(sn + "_fhole", (1.2, 0.3, 0.9), (O.x, O.y + 2.85, 0.5), M("fs_soot", (0.06, 0.04, 0.03), 0.9), c, 0.02)
    box(sn + "_mantel", (2.7, 0.65, 0.12), (O.x, O.y + 2.95, 1.76), M("fs_mantel", (0.95, 0.92, 0.85), 0.5), c, 0.02)
    fire = M("fs_fire", (1.0, 0.5, 0.1), 0.3, emit=(1.0, 0.45, 0.08), emit_str=6.0)
    flames = []
    for k, (dx, h) in enumerate([(-0.25, 0.45), (0.0, 0.6), (0.25, 0.42)]):
        fl = _cone(sn + f"_flame{k}", 0.14, 0.0, h, (O.x + dx, O.y + 2.85, 0.12 + h / 2), fire, c, v=12); flames.append(fl)
    for k in range(3): cyl(sn + f"_log{k}", 0.06, 0.6, (O.x, O.y + 2.85 + (k - 1) * 0.08, 0.08), M("fs_log", (0.35, 0.2, 0.1), 0.9), c, 10, rot=(0, math.radians(90), math.radians(10 * (k - 1))))
    garl = M("fs_garland", (0.1, 0.45, 0.2), 0.8, bump=0.8)
    cyl(sn + "_garland", 0.06, 2.6, (O.x, O.y + 2.7, 1.86), garl, c, 12, rot=(0, math.radians(90), 0))
    for k, (dx, cc) in enumerate([(-0.75, (0.9, 0.15, 0.15)), (0.0, (0.15, 0.6, 0.25)), (0.75, (0.95, 0.95, 0.95))]):
        st = _grp(sn + f"_stock{k}", c, (O.x + dx, O.y + 2.62, 1.7))
        sm = M(f"fs_stock{k}", cc, 0.8)
        _p(box(sn + f"_stl{k}", (0.2, 0.08, 0.4), (0, 0, -0.2), sm, c, 0.03), st)
        _p(box(sn + f"_stf{k}", (0.3, 0.08, 0.14), (0.05, 0, -0.42), sm, c, 0.04), st)
        _p(box(sn + f"_stc{k}", (0.24, 0.1, 0.08), (0, 0, -0.02), M("fs_cuff", (1, 1, 1), 0.9), c, 0.03), st)
    # window (back right) with snow outside
    box(sn + "_winf", (1.5, 0.1, 1.3), (O.x + 3.0, O.y + 3.22, 2.4), M("fs_winf", (1, 1, 1), 0.4), c, 0.02)
    box(sn + "_winsky", (1.3, 0.06, 1.1), (O.x + 3.0, O.y + 3.2, 2.4), M("fs_night", (0.08, 0.12, 0.35), 0.5, emit=(0.1, 0.15, 0.45), emit_str=1.2), c, 0)
    box(sn + "_winbar", (1.3, 0.07, 0.04), (O.x + 3.0, O.y + 3.18, 2.4), M("fs_winf", (1, 1, 1), 0.4), c, 0)
    box(sn + "_winbar2", (0.04, 0.07, 1.1), (O.x + 3.0, O.y + 3.18, 2.4), M("fs_winf", (1, 1, 1), 0.4), c, 0)
    # door frame with height chart (left)
    DX, DY = O.x - 3.3, O.y + 3.2
    for sx in (-1, 1): box(sn + f"_dpost{sx}", (0.14, 0.18, 2.6), (DX + sx * 0.6, DY, 1.3), M("fs_dframe", (0.97, 0.97, 0.95), 0.4), c, 0.01)
    box(sn + "_dtop", (1.34, 0.18, 0.14), (DX, DY, 2.6), M("fs_dframe", (0.97, 0.97, 0.95), 0.4), c, 0.01)
    box(sn + "_door", (1.06, 0.05, 2.5), (DX, DY + 0.06, 1.25), M("fs_door", (0.45, 0.3, 0.18), 0.6), c, 0.01)
    chart = box(sn + "_chart", (0.22, 0.02, 1.6), (DX + 0.6, DY - 0.1, 1.0), M("fs_chart", (1, 0.95, 0.6), 0.6), c, 0.005)
    for k in range(9): box(sn + f"_tick{k}", (0.12 if k % 2 else 0.2, 0.025, 0.012), (DX + 0.6, DY - 0.115, 0.3 + k * 0.18), M("fs_tick", (0.2, 0.2, 0.25), 0.6), c, 0)
    mark = box(sn + "_mark", (0.3, 0.03, 0.03), (DX + 0.6, DY - 0.13, 0.75), M("fs_mark", (0.9, 0.15, 0.2), 0.5, emit=(0.9, 0.1, 0.15), emit_str=1.0), c, 0.005)
    # desk with letter + crayons (front left)
    KX, KY = O.x - 2.9, O.y + 0.9
    box(sn + "_desk", (1.1, 0.6, 0.05), (KX, KY, 0.55), M("fs_desk", (0.9, 0.8, 0.6), 0.5), c, 0.02)
    for dx in (-0.48, 0.48):
        for dy in (-0.25, 0.25): cyl(sn + f"_dl{dx}{dy}", 0.03, 0.55, (KX + dx, KY + dy, 0.27), M("fs_dleg", (0.5, 0.35, 0.2), 0.5), c, 10)
    letter = _grp(sn + "_letter", c, (KX, KY - 0.05, 0.585))
    paper = M("fs_paper", (1, 1, 0.97), 0.7, emit=(1, 1, 0.95), emit_str=0.15)
    _p(box(sn + "_paper", (0.42, 0.3, 0.006), (0, 0, 0), paper, c, 0.002), letter)
    lines = []
    for k in range(4):
        ln = _p(box(sn + f"_pline{k}", (0.32, 0.015, 0.002), (0, 0.09 - k * 0.06, 0.004), M(f"fs_pl{k}", [(0.9, 0.2, 0.2), (0.2, 0.5, 0.95), (0.2, 0.7, 0.3), (0.9, 0.5, 0.1)][k], 0.6), c, 0), letter)
        ln.scale = (0.001, 1, 1); lines.append(ln)
    for k in range(3): cyl(sn + f"_cr{k}", 0.012, 0.12, (KX + 0.35, KY - 0.1 + k * 0.05, 0.59), M(f"fs_cr{k}", [(0.9, 0.2, 0.2), (0.2, 0.5, 0.95), (0.2, 0.7, 0.3)][k], 0.5), c, 8, rot=(0, math.radians(90), 0))
    # red post box (right front)
    PX, PY = O.x + 3.2, O.y + 1.0
    redm = M("fs_post", (0.9, 0.12, 0.12), 0.35, coat=0.6)
    cyl(sn + "_postb", 0.32, 1.1, (PX, PY, 0.55), redm, c, 32)
    sph(sn + "_postt", 0.32, (PX, PY, 1.1), redm, c, scale=(1, 1, 0.5), seg=24)
    box(sn + "_slot", (0.32, 0.04, 0.05), (PX, PY - 0.31, 0.92), M("fs_slot", (0.05, 0.05, 0.05), 0.6), c, 0.01)
    flag = _grp(sn + "_pflag", c, (PX + 0.33, PY, 0.8))
    _p(box(sn + "_pfm", (0.03, 0.03, 0.35), (0, 0, 0.17), M("fs_flagp", (1, 0.85, 0.2), 0.4, metal=0.5), c, 0.005), flag)
    _p(box(sn + "_pff", (0.03, 0.18, 0.12), (0, -0.09, 0.3), M("fs_flagp", (1, 0.85, 0.2), 0.4, metal=0.5), c, 0.005), flag)
    flag.rotation_euler = (math.radians(-90), 0, 0)
    # corner tree + armchair + rug
    needle = M("fs_needle", (0.1, 0.45, 0.2), 0.8)
    for k, (r, z, d) in enumerate([(0.55, 0.5, 0.6), (0.42, 0.95, 0.55), (0.28, 1.35, 0.45)]):
        _cone(sn + f"_tree{k}", r, 0.03, d, (O.x + 4.2, O.y + 2.6, z), needle, c)
    tl = [M("fs_tlA", (1, 0.85, 0.3), 0.3, emit=(1, 0.8, 0.3), emit_str=5.0), M("fs_tlB", (1, 0.3, 0.4), 0.3, emit=(1, 0.3, 0.4), emit_str=5.0)]
    for k in range(12):
        a = rnd.uniform(3.4, 6.0); z = rnd.uniform(0.35, 1.45); rr = (1.7 - z) * 0.38
        sph(sn + f"_tlt{k}", 0.03, (O.x + 4.2 + math.cos(a) * rr, O.y + 2.6 + math.sin(a) * rr, z), tl[k % 2], c, seg=6)
    box(sn + "_chair", (1.0, 0.9, 0.45), (O.x - 4.1, O.y + 1.9, 0.23), M("fs_chair", (0.25, 0.45, 0.75), 0.8), c, 0.08)
    box(sn + "_chairb", (1.0, 0.25, 0.9), (O.x - 4.1, O.y + 2.3, 0.7), M("fs_chair", (0.25, 0.45, 0.75), 0.8), c, 0.08)
    cyl(sn + "_rug", 2.2, 0.012, (O.x, O.y - 0.7, 0.006), M("fs_rug", (0.95, 0.85, 0.65), 0.9), c, 48)
    cyl(sn + "_rug2", 1.7, 0.014, (O.x, O.y - 0.7, 0.007), M("fs_rug2", (0.8, 0.25, 0.25), 0.9), c, 48)
    # fairy lights along the back top
    fl = [M("fs_fA", (1, 0.85, 0.4), 0.3, emit=(1, 0.8, 0.35), emit_str=4.0), M("fs_fB", (0.5, 0.8, 1.0), 0.3, emit=(0.5, 0.8, 1.0), emit_str=4.0)]
    for k in range(20):
        x = -4.6 + k * 0.48; z = 3.7 - 0.18 * abs(math.sin(k * 0.8))
        sph(sn + f"_fl{k}", 0.04, (O.x + x, O.y + 3.18, z), fl[k % 2], c, seg=6)
    # ---- lights (warm, cosy) ----
    area(sn + "_key", (O.x + 1.5, O.y - 5.0, 3.2), (O.x, O.y - 0.4, 1.0), 380, 4.0, c, (1.0, 0.93, 0.85))
    area(sn + "_fill", (O.x - 3.5, O.y - 3.2, 2.6), (O.x, O.y - 0.4, 1.0), 200, 3.0, c, (1.0, 0.9, 0.8))
    area(sn + "_top", (O.x, O.y - 0.4, H - 0.1), (O.x, O.y - 0.4, 0), 260, 6.0, c, (1.0, 0.95, 0.88))
    area(sn + "_fireglow", (O.x, O.y + 2.2, 0.7), (O.x, O.y - 0.5, 0.8), 120, 1.5, c, (1.0, 0.55, 0.25))
    SETS[sn] = dict(origin=O, coll=c, flames=flames, fire=fire, mark=mark, letter=letter, plines=lines, flag=flag, tlights=tl, flights=fl,
                    door=(DX, DY), desk=(KX, KY), post=(PX, PY),
                    cams={"room_wide": ((O.x, O.y - 6.6, 1.6), (O.x, O.y + 1.0, 1.4), 20),
                          "low_wide": ((O.x - 0.8, O.y - 5.6, 0.45), (O.x + 0.1, O.y + 1.0, 1.45), 18),
                          "high_wide": ((O.x + 0.3, O.y - 6.4, 3.3), (O.x, O.y + 0.4, 0.3), 20),
                          "insert:chart": ((DX + 1.6, O.y + 0.6, 1.3), (DX + 0.6, DY - 0.1, 1.0), 30),
                          "insert:letter": ((KX + 0.9, O.y - 0.3, 1.4), (KX, KY, 0.58), 30),
                          "insert:post": ((PX - 1.3, O.y - 0.6, 1.2), (PX, PY, 0.85), 28),
                          "insert:fire": ((O.x + 0.6, O.y + 0.2, 1.2), (O.x, O.y + 2.9, 0.9), 30)})
    return SETS[sn]

sets2.build_fireside = build_fireside
