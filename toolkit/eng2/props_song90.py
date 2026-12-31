# Song 90 (Five Cheeky Monkeys, jungle, calypso): a banana tree behind the kids with five monkeys on its branches and five
# yellow bananas. One banana and one monkey leave on each "take away" line (5 -> 0); on "Monkeys sharing! HOORAY!" all five
# monkeys and bananas pop back with a sparkle burst. Monkeys hop on every chorus line.
import math, bpy
import propkit as pk; pk.init(F, sets2, vfx)
_LN = pk.lines(90); S = SETS["jungle"]; O = S["origin"]; pc = sets2.col("props")
END = F(_LN[-1]["t1"]) + 100
def adopt(parent, *kids):
    bpy.context.view_layer.update()
    for k in kids: k.parent = parent; k.matrix_parent_inverse = parent.matrix_world.inverted()
TX, TY = O.x, O.y + 2.6
trunkM = sets2.M("mk90_tr", (0.45, 0.28, 0.15), 0.7); leafM = sets2.M("mk90_lf", (0.3, 0.7, 0.25), 0.6)
banM = sets2.M("mk90_bn", (1.0, 0.85, 0.15), 0.45, coat=0.4)
furM = sets2.M("mk90_fur", (0.5, 0.3, 0.15), 0.7); faceM = sets2.M("mk90_face", (0.95, 0.78, 0.6), 0.6)
ew = sets2.M("mk90_ew", (1, 1, 1), 0.3); ek = sets2.M("mk90_ek", (0.05, 0.05, 0.06), 0.3)
sets2.cyl("mk90_trunk", 0.25, 3.0, (TX, TY, 1.5), trunkM, pc, 16)
for k in range(6):
    a = k * math.pi / 3
    sets2.sph(f"mk90_leaf{k}", 0.9, (TX + 0.9 * math.cos(a), TY + 0.4 * math.sin(a), 3.1), leafM, pc, scale=(1.3, 0.5, 0.25), seg=14)
BX = [-1.6, -0.8, 0.0, 0.8, 1.6]
monkeys, bananas = [], []
for i, bx in enumerate(BX):
    z = 2.0 + (0.35 if i % 2 else 0.0)
    sets2.cyl(f"mk90_br{i}", 0.06, abs(bx) + 0.2, (TX + bx / 2, TY - 0.1, z - 0.05), trunkM, pc, 8).rotation_euler = (0, math.radians(90), 0)
    m = pk.empty(f"mk90_m{i}", (TX + bx, TY - 0.2, z), pc)
    adopt(m, sets2.sph(f"mk90_mb{i}", 0.2, (TX + bx, TY - 0.2, z + 0.2), furM, pc, scale=(0.9, 0.8, 1.0), seg=12),
          sets2.sph(f"mk90_mh{i}", 0.17, (TX + bx, TY - 0.25, z + 0.52), furM, pc, seg=12),
          sets2.sph(f"mk90_mf{i}", 0.12, (TX + bx, TY - 0.38, z + 0.5), faceM, pc, scale=(1.0, 0.6, 0.85), seg=10),
          *[sets2.sph(f"mk90_me{i}{s}", 0.07, (TX + bx + s * 0.17, TY - 0.22, z + 0.58), faceM, pc, seg=8) for s in (-1, 1)],
          *[sets2.sph(f"mk90_mw{i}{s}", 0.035, (TX + bx + s * 0.05, TY - 0.44, z + 0.56), ew, pc, seg=8) for s in (-1, 1)],
          *[sets2.sph(f"mk90_mk{i}{s}", 0.018, (TX + bx + s * 0.05, TY - 0.47, z + 0.56), ek, pc, seg=6) for s in (-1, 1)],
          sets2.sph(f"mk90_mt{i}", 0.05, (TX + bx + 0.15, TY - 0.1, z - 0.15), furM, pc, scale=(0.6, 0.6, 4.0), seg=8))
    b = pk.empty(f"mk90_b{i}", (TX + bx * 0.55, TY - 0.45, 2.75), pc)
    adopt(b, sets2.sph(f"mk90_bb{i}", 0.09, (TX + bx * 0.55, TY - 0.45, 2.75), banM, pc, scale=(0.8, 0.8, 2.4), seg=10))
    b.rotation_euler = (0, math.radians(18 if i % 2 else -18), 0)
    monkeys.append(m); bananas.append(b)
for l in [l for l in _LN if l["sect"] == "Chorus"]:
    for j, m in enumerate(monkeys): pk.hop(m, l, 0.15, 10 + j)
# take-away lines: 5 -> 4 -> 3 -> 2 -> 1 -> 0
steps = pk.having(_LN, "grabbed one") + pk.having(_LN, "now there are three", "two on the tree", "just one is there", "none anywhere")
for k, l in enumerate(steps[:5]):
    f = F(l["t0"]) + 6
    pk.pop_out(bananas[4 - k], f, 1.0); pk.pop_out(monkeys[4 - k], f + 4, 1.0)
    pk.burst(f"mk90_x{k}", (TX + BX[4 - k], TY - 0.4, 2.4), pc, f, (1, 0.9, 0.3), 60, 0.8)
sh = pk.having(_LN, "monkeys sharing")
if sh:
    f = F(sh[0]["t0"]) + 10
    for k in range(5): pk.pop_in(monkeys[k], f + k * 3, 1.0); pk.pop_in(bananas[k], f + k * 3 + 2, 1.0)
    pk.burst("mk90_hooray", (TX, TY - 0.5, 2.6), pc, f + 6, (1, 0.85, 0.3), 260, 2.0)
S["cams"]["insert:tree"] = ((TX + 0.3, O.y - 0.2, 1.9), (TX, TY, 2.3), 24)
print("props90 ok")
