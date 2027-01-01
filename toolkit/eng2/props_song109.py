# Song 109 (Five Little Ducks Go Splash, duck pond, doo wop): five yellow ducklings stand on the bank in front of the pond with a
# bigger Mummy duck by her little duck house. On "One swam off to chase a fin" the first duckling glides out onto the pond and
# shrinks; it comes back on "Four little ducks came swimming back". On "Four, then three, then two, then one" four ducklings glide
# off one by one and on "All five ducks came home instead" they all glide home. The ducklings hop with a water splash on every
# "Quack quack, splash splash", hop one by one on "one, two, three, four, five", and Mummy bobs on "Quack quack quack".
import math, bpy
import propkit as pk; pk.init(F, sets2, vfx)
_LN = pk.lines(109); S = SETS["duckpond"]; O = S["origin"]; pc = sets2.col("props")
END = F(_LN[-1]["t1"]) + 100
PX, PY = S["pond"]
yel = sets2.M("dk109_y", (1.0, 0.85, 0.15), 0.5); org = sets2.M("dk109_o", (1.0, 0.5, 0.08), 0.5); blk = sets2.M("dk109_k", (0.03, 0.03, 0.03), 0.3)
wht = sets2.M("dk109_w", (0.95, 0.95, 0.9), 0.6)
def duck(name, loc, s, body):
    e = pk.empty(name, loc, pc); e.scale = (s, s, s)
    parts = [sets2.sph(name + "_b", 0.16, (0, 0, 0.15), body, pc, scale=(1.3, 1.0, 0.85), seg=20), sets2.sph(name + "_h", 0.1, (0.14, 0, 0.32), body, pc, seg=18),
             sets2.sph(name + "_t", 0.06, (-0.2, 0, 0.22), body, pc, scale=(1.2, 0.8, 0.6), seg=12), sets2.sph(name + "_bk", 0.045, (0.24, 0, 0.3), org, pc, scale=(1.4, 0.9, 0.45), seg=12)]
    for sy in (-1, 1): parts.append(sets2.sph(name + f"_e{sy}", 0.018, (0.19, 0.065 * sy, 0.36), blk, pc, seg=8))
    for p in parts: p.parent = e
    e.rotation_euler = (0, 0, math.radians(-90)); return e
HOME = [(O.x - 1.6 + 0.8 * k, O.y + 0.2, 0.0) for k in range(5)]
SEA = [(PX - 2.0 + 1.0 * k, PY + 0.6, 0.02) for k in range(5)]
D = [duck(f"dk109_{k}", HOME[k], 1.0, yel) for k in range(5)]
mum = duck("dk109_m", (PX - 2.9, PY - 1.9, 0.0), 1.7, wht)
for k, d_ in enumerate(D): pk.kloc(d_, 1, HOME[k]); pk.kscale(d_, 1, 1.0)
def away(d_, k, f, dur=36): pk.kloc(d_, f, HOME[k]); pk.kscale(d_, f, 1.0); pk.kloc(d_, f + dur, SEA[k]); pk.kscale(d_, f + dur, 0.75)
def back(d_, k, f, dur=36): pk.kloc(d_, f, SEA[k]); pk.kscale(d_, f, 0.75); pk.kloc(d_, f + dur, HOME[k]); pk.kscale(d_, f + dur, 1.0)
a1 = pk.having(_LN, "one swam off"); b1 = pk.having(_LN, "came swimming back")
if a1 and b1: away(D[0], 0, F(a1[0]["t0"])); back(D[0], 0, F(b1[0]["t0"]))
c1 = pk.having(_LN, "four, then three"); h1 = pk.having(_LN, "came home instead")
if c1 and h1:
    f0, f1 = F(c1[0]["t0"]), F(c1[0]["t1"])
    for k in range(4): away(D[k], k, f0 + int((f1 - f0) * k / 4), 24)
    away(D[4], 4, f1 + 6, 24); g = F(h1[0]["t0"])
    for k in range(5): back(D[k], k, g + 3 * k, 30)
for l in pk.having(_LN, "splash splash"):
    for k, d_ in enumerate(D): pk.hop(d_, l, 0.12, 10 + k % 2)
    pk.burst(f"spl109_{int(l['t0'])}", (PX, PY + 0.2, 0.15), pc, F(l["t0"]) + 10, (0.75, 0.9, 1.0), n=200, speed=2.2)
cnt = pk.having(_LN, "count them all")
if cnt:
    a_, b_ = F(cnt[0]["t0"]) + int((F(cnt[0]["t1"]) - F(cnt[0]["t0"])) * 0.35), F(cnt[0]["t1"])
    for k, d_ in enumerate(D):
        f = a_ + int((b_ - a_) * k / 5); pk.kloc(d_, f, HOME[k]); pk.kloc(d_, f + 5, (HOME[k][0], HOME[k][1], 0.25)); pk.kloc(d_, f + 10, HOME[k])
for l in pk.having(_LN, "quack quack quack", "time for bed", "and mummy"): pk.wobble(mum, l, 10, 10, 1)
for l in pk.having(_LN, "summer sun"):
    for k, r_ in enumerate(S["reeds"][::3]): pk.wobble(r_, l, 8, 10 + k % 4, 1)
print("props109 ok")
