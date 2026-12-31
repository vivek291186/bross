# Song 92 (Pull Pull Radish!, garden, country rock): a giant pink radish half buried in the veg patch behind the kids, with
# big green leaves. It wobbles on every pull/heave line (harder as more friends join), stays stuck until "PULL! POP!", then
# shoots up out of the soil with a dirt burst and sparkles, and bounces on the final chorus. Parts at local coords under empties.
import math
import propkit as pk; pk.init(F, sets2, vfx)
_LN = pk.lines(92); S = SETS["garden"]; O = S["origin"]; pc = sets2.col("props")
END = F(_LN[-1]["t1"]) + 100
RX, RY = O.x + 0.4, O.y + 1.3
pkm = sets2.M("rd92_p", (0.95, 0.35, 0.55), 0.35, coat=0.4); whm = sets2.M("rd92_w", (0.98, 0.95, 0.95), 0.5)
lfm = sets2.M("rd92_l", (0.3, 0.72, 0.25), 0.6); dirt = sets2.M("rd92_d", (0.42, 0.28, 0.15), 0.9, bump=0.8)
ek = sets2.M("rd92_k", (0.05, 0.05, 0.06), 0.3)
sets2.sph("rd92_mound", 0.75, (RX, RY, 0.0), dirt, pc, scale=(1.2, 1.0, 0.25), seg=18)
rd = pk.empty("rd92", (RX, RY, 0.0), pc)
for o in [sets2.sph("rd92_body", 0.55, (0, 0, 0.35), pkm, pc, scale=(1.0, 1.0, 1.1), seg=24),
          sets2.sph("rd92_tip", 0.2, (0, 0, -0.25), whm, pc, scale=(0.8, 0.8, 1.6), seg=14),
          sets2.sph("rd92_e0", 0.05, (-0.15, -0.5, 0.5), ek, pc, seg=10), sets2.sph("rd92_e1", 0.05, (0.15, -0.5, 0.5), ek, pc, seg=10),
          sets2.box("rd92_sm", (0.16, 0.03, 0.03), (0, -0.53, 0.35), ek, pc, 0.01)] + \
         [sets2.sph(f"rd92_lf{k}", 0.3, (0.25 * math.cos(k * 1.57), 0.25 * math.sin(k * 1.57), 1.2), lfm, pc, scale=(0.45, 0.25, 1.4), seg=12) for k in range(4)]:
    o.parent = rd
pulls = pk.having(_LN, "pull", "heave", "won't let go", "go, go, go")
for l in pulls:
    if "PULL! POP" in l["text"].upper(): continue
    pk.wobble(rd, l, 8 if F(l["t0"]) < F(60) else 14, 6, 2)
pop = pk.having(_LN, "pull! pop")
if pop:
    f = F(pop[0]["t0"]) + int(0.6 * 24)
    pk.kloc(rd, f - 1, (RX, RY, 0.0)); pk.kloc(rd, f + 8, (RX, RY, 1.3)); pk.kloc(rd, f + 16, (RX, RY, 0.9))
    pk.burst("rd92_dirt", (RX, RY, 0.2), pc, f, (0.5, 0.35, 0.2), 220, 1.8, 0.04)
    pk.burst("rd92_sp", (RX, RY, 1.4), pc, f + 6, (1, 0.85, 0.4), 220, 1.6)
    for l in [l for l in _LN if l["sect"] == "Chorus" and F(l["t0"]) > f]: pk.hop(rd, l, 0.15, 12)
S["cams"]["insert:radish"] = ((RX + 0.3, O.y - 0.6, 1.5), (RX, RY, 0.8), 24)
print("props92 ok")
