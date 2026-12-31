# Song 91 (Bubble Bath Time!, bathroom, bubblegum pop): a white bathtub full of foam behind the kids; bubbles burst out of
# the tub on every "POP"; a yellow rubber ducky pops onto the foam on "Rubber ducky" and bobs on "quack"; water pours on
# "pour the water" and drips on "drip drip"; a fluffy pink towel pops up on "Fluffy towel! WRAP!". Parts are at local coords.
import math, random
import propkit as pk; pk.init(F, sets2, vfx)
_LN = pk.lines(91); S = SETS["bathroom"]; O = S["origin"]; pc = sets2.col("props")
END = F(_LN[-1]["t1"]) + 100; rnd = random.Random(91)
TX, TY = O.x - 1.4, O.y + 2.2
wh = sets2.M("tb91_w", (0.97, 0.97, 1.0), 0.2, coat=0.6); foam = sets2.M("tb91_f", (1, 1, 1), 0.6)
tub = pk.empty("tb91", (TX, TY, 0), pc)
for o in [sets2.box("tb91_body", (1.6, 0.8, 0.55), (0, 0, 0.3), wh, pc, 0.12)] + \
         [sets2.sph(f"tb91_fm{k}", 0.22 + 0.08 * rnd.random(), (-0.65 + k * 0.13, rnd.uniform(-0.25, 0.25), 0.62 + 0.05 * rnd.random()), foam, pc, seg=12) for k in range(11)]:
    o.parent = tub
for l in pk.having(_LN, "pop"):
    pk.burst(f"bb91_{int(l['t0'] * 10)}", (TX, TY - 0.1, 0.9), pc, F(l["t0"]) + 4, (0.75, 0.9, 1.0), 140, 1.3, 0.04)
S["cams"]["insert:tub"] = ((TX + 0.9, O.y + 0.4, 1.5), (TX, TY, 0.7), 28)
# rubber ducky
ym = sets2.M("dk91_y", (1.0, 0.85, 0.1), 0.3, coat=0.6); om = sets2.M("dk91_o", (1.0, 0.5, 0.1), 0.4); km = sets2.M("dk91_k", (0.05, 0.05, 0.06), 0.3)
dk = pk.empty("dk91", (TX + 0.3, TY - 0.15, 0.82), pc)
for o in [sets2.sph("dk91_b", 0.16, (0, 0, 0), ym, pc, scale=(1.2, 0.95, 0.8), seg=16), sets2.sph("dk91_h", 0.1, (0, -0.1, 0.16), ym, pc, seg=14),
          sets2.sph("dk91_bk", 0.045, (0, -0.2, 0.15), om, pc, scale=(1.2, 1.0, 0.5), seg=10),
          sets2.sph("dk91_e0", 0.018, (-0.05, -0.18, 0.21), km, pc, seg=8), sets2.sph("dk91_e1", 0.018, (0.05, -0.18, 0.21), km, pc, seg=8)]:
    o.parent = dk
pk.vis(dk, 1, False)
rd = pk.having(_LN, "rubber ducky")
if rd:
    pk.pop_in(dk, F(rd[0]["t0"]), 1.0); pk.hop(dk, rd[0], 0.1, 8)
S["cams"]["insert:duck"] = ((TX + 0.6, O.y + 1.2, 1.2), (TX + 0.3, TY - 0.15, 0.85), 30)
# water pours and drips
for l in pk.having(_LN, "pour the water", "drip drip"):
    vfx.emitter(f"wt91_{int(l['t0'])}", (TX - 0.4, TY, 1.6), pc, 220, F(l["t0"]), F(l["t1"]) + 12, 14, (0.6, 0.85, 1.0), size=0.025,
                vel_normal=0.0, vel_rand=0.05, gravity=1.0, strength=2.0, radius=0.05)
# fluffy towel
pkm = sets2.M("tw91", (1.0, 0.6, 0.75), 0.9, bump=0.6)
tw = pk.empty("tw91", (O.x + 1.6, O.y + 2.3, 0.9), pc)
for o in [sets2.box("tw91_t", (0.6, 0.12, 0.8), (0, 0, 0), pkm, pc, 0.05), sets2.box("tw91_s", (0.62, 0.14, 0.08), (0, 0, -0.32), sets2.M("tw91_s", (1, 1, 1), 0.8), pc, 0.02)]:
    o.parent = tw
pk.vis(tw, 1, False)
ft = pk.having(_LN, "fluffy towel")
if ft:
    pk.pop_in(tw, F(ft[0]["t0"]) + 6, 1.0)
    pk.burst("tw91_w", (O.x + 1.6, O.y + 2.1, 1.3), pc, F(ft[0]["t0"]) + 10, (1, 0.75, 0.85), 180, 1.5)
print("props91 ok")
