# Song 93 (Treehouse Kindness Club, treehouse, indie folk): a pink glowing heart pops up above the kids on every
# "Kind words, kind hands, kind hearts too" line; a cocoa mug hops on "share your cup"; the puppy wags on "give a hug";
# the swing swings on "take turns on the swing"; on "Kindness! GROW!" a big glowing heart grows over the deck with sparkles.
import math, random
import propkit as pk; pk.init(F, sets2, vfx)
_LN = pk.lines(93); S = SETS["treehouse"]; O = S["origin"]; pc = sets2.col("props")
END = F(_LN[-1]["t1"]) + 100; rnd = random.Random(93)
hm = sets2.M("ht93", (1, 0.45, 0.65), 0.3, emit=(1, 0.4, 0.6), emit_str=4.0)
def heart(name, loc, r):
    e = pk.empty(name, loc, pc)
    for o in [sets2.sph(name + "_l", r, (-0.55 * r, 0, 0.3 * r), hm, pc, seg=14), sets2.sph(name + "_r", r, (0.55 * r, 0, 0.3 * r), hm, pc, seg=14),
              sets2.sph(name + "_b", r * 1.05, (0, 0, -0.55 * r), hm, pc, scale=(1.0, 0.8, 1.1), seg=14)]:
        o.parent = e
    e.rotation_euler = (0, 0, 0); pk.vis(e, 1, False); return e
for i, l in enumerate(pk.having(_LN, "kind hearts too")):
    f0 = F(l["t0"])
    for k in range(3):
        h = heart(f"ht93_{i}_{k}", (O.x - 1.6 + 1.6 * k, O.y + 0.6, 3.0 + 0.2 * (k % 2)), 0.16)
        pk.pop_in(h, f0 + k * 5, 1.0); pk.pop_out(h, F(l["t1"]) + 30 + k * 3, 1.0)
mugs = S.get("mugs") or []
for l in pk.having(_LN, "share your cup"):
    for j, m in enumerate(mugs[:3]): pk.hop(m, l, 0.12, 8 + j)
tail = S.get("tail")
if tail is not None:
    for l in pk.having(_LN, "give a hug", "snuggle tight"): pk.wobble(tail, l, 30, 6, 2)
sw = S.get("swing")
if sw is not None:
    for l in pk.having(_LN, "on the swing"): pk.wobble(sw, l, 18, 16, 0)
gr = pk.having(_LN, "kindness! grow")
if gr:
    f = F(gr[0]["t0"]) + 12
    big = heart("ht93_big", (O.x, O.y + 0.8, 3.1), 0.45)
    pk.pop_in(big, f, 1.2); pk.burst("ht93_sp", (O.x, O.y + 0.8, 3.1), pc, f + 6, (1, 0.6, 0.75), 260, 2.2)
S["cams"]["insert:swing"] = S["cams"].get("insert:puppy")
print("props93 ok")
