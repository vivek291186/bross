# Song 112 (Tidy Up, Robot Helper!, robot toy factory, electro pop): the wall gears turn and the panel lamps blink all song. The
# toy box lid opens on the first chorus. The toys on the conveyor belt ride left, one after another, and drop into the toy box
# through the verses and the "Blocks in the box" lines while the robot arms swing up and down. A red scanner beam sweeps the
# floor on "Beep, beep, scan the floor" and "Scanning... scanning"; the lid closes and stars sparkle on "Tidiest room you've ever seen!".
import math, bpy
import propkit as pk; pk.init(F, sets2, vfx)
_LN = pk.lines(112); S = SETS["robotfactory"]; O = S["origin"]; pc = sets2.col("props")
END = F(_LN[-1]["t1"]) + 100
for k, g in enumerate(S["gears"]): pk.spin(g, 1, END, (END / 120.0) * (1 if k % 2 else -1), 1)
for k, lm in enumerate(S["lamps"]):
    for f in range(1 + 6 * k, END, 48): pk.kscale(lm, f, 1.0); pk.kscale(lm, f + 3, 1.6); pk.kscale(lm, f + 8, 1.0)
lid = S["lid"]; pk.krot(lid, 1, (0, 0, 0))
ch = pk.having(_LN, "tidy up, tidy up")
if ch: f = F(ch[0]["t0"]); pk.krot(lid, f, (0, 0, 0)); pk.krot(lid, f + 12, (math.radians(-105), 0, 0))
for l in pk.having(_LN, "arms go up", "tidy up, tidy up"):
    for k, ar in enumerate(S["arms"]):
        a, b = F(l["t0"]), F(l["t1"]); m_ = (a + b) // 2
        pk.krot(ar, a, (0, 0, 0)); pk.krot(ar, m_, (math.radians(-25), 0, math.radians(20 * (1 - 2 * k)))); pk.krot(ar, b, (0, 0, 0))
TB = S["toybox"]; BY = S["belty"]
slots = []
for key in ("car, the teddy", "scan the floor", "one more, and one more", "blocks in the box", "puzzle in the box", "dolls in the basket"):
    for l in pk.having(_LN, key): slots.append((F(l["t0"]), F(l["t1"])))
slots.sort(); times = []
for a, b in slots: times += [a, (a + b) // 2]
for tk, f in zip(S["toys"], times):
    s0 = tuple(tk.location); pk.kloc(tk, f - 40, s0)
    pk.kloc(tk, f, (TB[0] + 0.9, BY, s0[2])); pk.kloc(tk, f + 8, (TB[0] + 0.3, TB[1], 1.3)); pk.kloc(tk, f + 14, (TB[0], TB[1], 0.55))
    pk.spin(tk, f, f + 14, 1.0, 1)
for k, rl in enumerate(S["rollers"]): pk.spin(rl, 1, END, END / 30.0, 1)
beam = sets2.box("bm112", (0.06, 3.2, 0.01), (O.x - 2.6, O.y - 0.6, 0.03), sets2.M("bm112_m", (1, 0.1, 0.1), 0.3, emit=(1, 0.1, 0.1), emit_str=12), pc, 0)
pk.vis(beam, 1, False)
for l in pk.having(_LN, "scan the floor", "scanning"):
    a, b = F(l["t0"]), F(l["t1"])
    pk.vis(beam, a, True); pk.kloc(beam, a, (O.x - 2.6, O.y - 0.6, 0.03)); pk.kloc(beam, (a + b) // 2, (O.x + 2.6, O.y - 0.6, 0.03)); pk.kloc(beam, b, (O.x - 2.6, O.y - 0.6, 0.03)); pk.vis(beam, b + 1, False)
ti = pk.having(_LN, "tidiest room")
if ti:
    f = F(ti[0]["t0"]); pk.krot(lid, f, (math.radians(-105), 0, 0)); pk.krot(lid, f + 12, (0, 0, 0))
    pk.burst("st112", (O.x, O.y - 0.4, 1.8), pc, f + 12, (1.0, 0.9, 0.4), n=260)
print("props112 ok")
