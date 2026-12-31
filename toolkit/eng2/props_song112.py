# Song 112 (Tidy Up, Robot Helper!, playroom, electro pop): the room starts messy. The toy box lid opens on the first chorus and
# the scattered toys fly into the box one by one through the first verse and the "Blocks in the box" lines; on "Crayons in the
# cup, click click click" the crayons hop into their cup; on "Dolls in the basket, balls in the bin" the socks fly into the
# basket. A red scanner beam sweeps across the floor on "Beep, beep, scan the floor" and "Scanning... scanning", while the
# round robot vacuum zooms about; the lid closes and stars sparkle on "Tidiest room you've ever seen!".
import math, bpy
import propkit as pk; pk.init(F, sets2, vfx)
_LN = pk.lines(112); S = SETS["playroom"]; O = S["origin"]; pc = sets2.col("props")
END = F(_LN[-1]["t1"]) + 100
lid = S["lid"]; pk.krot(lid, 1, (0, 0, 0))
ch = pk.having(_LN, "tidy up, tidy up, robot")
if ch: f = F(ch[0]["t0"]); pk.krot(lid, f, (0, 0, 0)); pk.krot(lid, f + 12, (math.radians(-100), 0, 0))
def fly(obj, f, dst, dur=14, h=0.8):
    s = tuple(obj.location); pk.kloc(obj, f, s)
    m = ((s[0] + dst[0]) / 2, (s[1] + dst[1]) / 2, max(s[2], dst[2]) + h); pk.kloc(obj, f + dur // 2, m); pk.kloc(obj, f + dur, dst)
    pk.spin(obj, f, f + dur, 1.0, 2)
toys = S.get("toys") or []
slots = []
for k in ("car, the teddy", "scan the floor", "one more, and one more", "blocks in the box"):
    for l in pk.having(_LN, k): slots.append((F(l["t0"]), F(l["t1"])))
slots.sort()
times = []
for a, b in slots:
    for j in range(3): times.append(a + int((b - a) * j / 3))
for (g, dst), f in zip(toys, times): fly(g, f, dst)
for l in pk.having(_LN, "crayons in the cup"):
    a, b = F(l["t0"]), F(l["t1"])
    for k, (cr, dst) in enumerate(S.get("crayons") or []): fly(cr, a + int((b - a) * k / 4), dst, 10, 0.3)
for l in pk.having(_LN, "dolls in the basket"):
    a, b = F(l["t0"]), F(l["t1"])
    for k, (sk, dst) in enumerate(S.get("socks") or []): fly(sk, a + int((b - a) * k / 3), dst, 12, 0.6)
beam = sets2.box("bm112", (0.06, 3.2, 0.01), (O.x - 2.6, O.y - 0.2, 0.03), sets2.M("bm112_m", (1, 0.1, 0.1), 0.3, emit=(1, 0.1, 0.1), emit_str=12), pc, 0)
pk.vis(beam, 1, False)
vac = S.get("vac")
for l in pk.having(_LN, "scan the floor", "scanning"):
    a, b = F(l["t0"]), F(l["t1"])
    pk.vis(beam, a, True); pk.kloc(beam, a, (O.x - 2.6, O.y - 0.2, 0.03)); pk.kloc(beam, (a + b) // 2, (O.x + 2.6, O.y - 0.2, 0.03)); pk.kloc(beam, b, (O.x - 2.6, O.y - 0.2, 0.03)); pk.vis(beam, b + 1, False)
    if vac is not None: pk.spin(vac, a, b, 2.0, 2)
ti = pk.having(_LN, "tidiest room")
if ti:
    f = F(ti[0]["t0"]); pk.krot(lid, f, (math.radians(-100), 0, 0)); pk.krot(lid, f + 12, (0, 0, 0))
    pk.burst("st112", (O.x, O.y - 0.4, 1.8), pc, f + 12, (1.0, 0.9, 0.4), n=260)
print("props112 ok")
