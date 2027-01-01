# Song 103 (Hide and Seek in the Maze!, sunflower maze, reggaeton lite): the windmill turns all song. Big glowing numbers count
# up above the sunflowers on each chorus count ("One, two, three, four, five" then "Six ... ten"). The sunflowers nod on "Tiptoe,
# tiptoe", the front row shakes on "I hear a giggle", a white bunny pops up from behind the left hay bale on "Found you! Found
# you!" and a puppy pops out of the sunflowers on "BOO! Found you too!".
import math, bpy
import propkit as pk; pk.init(F, sets2, vfx)
_LN = pk.lines(103); S = SETS["sunflower"]; O = S["origin"]; pc = sets2.col("props")
END = F(_LN[-1]["t1"]) + 100
pk.spin(S["blades"], 1, END, END / 200.0, 1)
cols = [(1, 0.35, 0.35), (1, 0.65, 0.2), (1, 0.9, 0.25), (0.35, 0.85, 0.4), (0.3, 0.6, 1.0)]
def show(t, f_in, f_out):
    pk.vis(t, f_in, True); pk.kscale(t, f_in, 0.01); pk.kscale(t, f_in + 5, 1.2); pk.kscale(t, f_in + 8, 1.0)
    pk.kscale(t, f_out, 1.0); pk.kscale(t, f_out + 5, 0.01); pk.vis(t, f_out + 6, False)
for i, l in enumerate(pk.having(_LN, "one, two, three, four, five", "six, seven, eight")):
    base = 1 if "one, two" in l["text"].lower() else 6; a, b = F(l["t0"]), F(l["t1"])
    for k in range(5):
        m = sets2.M(f"num103_{k}", cols[k], 0.4, emit=cols[k], emit_str=3.0)
        t = pk.text3d(f"num103_{i}_{k}", str(base + k), (O.x - 2.0 + 1.0 * k, O.y + 0.6, 2.5), m, pc, size=0.6, extrude=0.06); pk.vis(t, 1, False)
        show(t, a + int((b - a) * k / 5), b + 6)
fl = S["flowers"]
for l in pk.having(_LN, "tiptoe, tiptoe"):
    for k, o_ in enumerate(fl[:30]): pk.wobble(o_, l, 5, 14 + k % 4, 1)
for l in pk.having(_LN, "i hear a giggle", "behind the tree"):
    for k, o_ in enumerate(fl[:13]): pk.wobble(o_, l, 10, 6 + k % 3, 0)
wht = sets2.M("bn103_w", (0.97, 0.96, 0.95), 0.7); pnk = sets2.M("bn103_p", (1.0, 0.6, 0.7), 0.6); blk = sets2.M("bn103_k", (0.05, 0.05, 0.05), 0.3)
bn = pk.empty("bn103", (O.x - 3.0, O.y + 0.05, -0.5), pc)
sets2.sph("bn103_b", 0.18, (0, 0, 0.2), wht, pc, seg=16, scale=(1, 0.9, 1.1)).parent = bn
sets2.sph("bn103_h", 0.13, (0, -0.04, 0.45), wht, pc, seg=16).parent = bn
for sx in (-1, 1):
    sets2.sph(f"bn103_e{sx}", 0.04, (0.05 * sx, -0.02, 0.68), wht, pc, seg=10, scale=(1, 0.6, 3)).parent = bn
    sets2.sph(f"bn103_i{sx}", 0.02, (0.045 * sx, -0.15, 0.49), blk, pc, seg=8).parent = bn
sets2.sph("bn103_n", 0.02, (0, -0.17, 0.44), pnk, pc, seg=8).parent = bn
fy = pk.having(_LN, "found you! found you")
pk.kloc(bn, 1, (O.x - 3.0, O.y + 0.05, -0.5))
if fy:
    f = F(fy[0]["t0"]); pk.kloc(bn, f, (O.x - 3.0, O.y + 0.05, -0.5)); pk.kloc(bn, f + 8, (O.x - 3.0, O.y - 0.35, 0.35)); pk.kloc(bn, f + 12, (O.x - 3.0, O.y - 0.35, 0.3))
brn = sets2.M("pp103_b", (0.75, 0.5, 0.3), 0.8)
pp = pk.empty("pp103", (O.x + 1.6, O.y + 1.4, -0.6), pc)
sets2.sph("pp103_b", 0.2, (0, 0, 0.22), brn, pc, seg=16, scale=(1.2, 0.9, 0.9)).parent = pp
sets2.sph("pp103_h", 0.15, (0, -0.15, 0.42), brn, pc, seg=16).parent = pp
for sx in (-1, 1):
    sets2.sph(f"pp103_e{sx}", 0.06, (0.13 * sx, -0.12, 0.42), sets2.M("pp103_ear", (0.45, 0.28, 0.15), 0.8), pc, seg=10, scale=(0.6, 0.5, 1.4)).parent = pp
    sets2.sph(f"pp103_i{sx}", 0.022, (0.05 * sx, -0.29, 0.46), blk, pc, seg=8).parent = pp
sets2.sph("pp103_n", 0.03, (0, -0.31, 0.4), blk, pc, seg=8).parent = pp
boo = pk.having(_LN, "boo")
pk.kloc(pp, 1, (O.x + 1.6, O.y + 1.4, -0.6))
if boo:
    f = F(boo[0]["t0"]); pk.kloc(pp, f, (O.x + 1.6, O.y + 1.4, -0.6)); pk.kloc(pp, f + 8, (O.x + 1.6, O.y + 0.9, 0.45)); pk.kloc(pp, f + 12, (O.x + 1.6, O.y + 0.9, 0.4))
    pk.burst("boo103", (O.x + 1.6, O.y + 0.9, 0.8), pc, f + 8, (1.0, 0.9, 0.4), n=180)
print("props103 ok")
