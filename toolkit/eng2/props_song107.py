# Song 107 (Snow Angel Shapes, frozen lake at night, chill pop): snow falls all song under the aurora. Four glowing ice shapes
# (circle, triangle, square, star) pop in one by one on each "Circle, triangle, square and star" and spin, then float away.
# On the verses the matching shape pops up big. A snowball rolls in on "A big snowball on the ground", the snowman wobbles on
# "Here and there", and a sparkle bursts and the aurora glows on "Snow angel! Wings so white!".
import math, bpy
import propkit as pk; pk.init(F, sets2, vfx)
_LN = pk.lines(107); S = SETS["icelake"]; O = S["origin"]; pc = sets2.col("props")
END = F(_LN[-1]["t1"]) + 100
def outline(name, pts, mat, loc, size):
    cu = bpy.data.curves.new(name, "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = 0.035 / size; cu.bevel_resolution = 3
    sp = cu.splines.new("POLY"); sp.points.add(len(pts) - 1)
    for p, (x, z) in zip(sp.points, pts): p.co = (x, 0, z, 1)
    sp.use_cyclic_u = True
    o_ = bpy.data.objects.new(name, cu); pc.objects.link(o_); o_.location = loc; o_.scale = (size, size, size); o_.data.materials.append(mat); return o_
def poly(n, r=0.5, rot=0.0): return [(r * math.cos(rot + 2 * math.pi * k / n), r * math.sin(rot + 2 * math.pi * k / n)) for k in range(n)]
def star(r=0.5, r2=0.22): return [((r if k % 2 == 0 else r2) * math.cos(math.pi / 2 + math.pi * k / 5), (r if k % 2 == 0 else r2) * math.sin(math.pi / 2 + math.pi * k / 5)) for k in range(10)]
SH = {"circle": (poly(40), (0.55, 0.85, 1.0)), "triangle": (poly(3, 0.55, math.pi / 2), (1.0, 0.6, 0.85)),
      "square": (poly(4, 0.55, math.pi / 4), (0.6, 1.0, 0.75)), "star": (star(0.6, 0.25), (1.0, 0.9, 0.4))}
small, big = {}, {}
for i, (k, (pts, c_)) in enumerate(SH.items()):
    m = sets2.M(f"sh107_{k}", c_, 0.3, emit=c_, emit_str=4.0)
    small[k] = outline(f"sh107_s_{k}", pts, m, (O.x - 1.8 + 1.2 * i, O.y + 0.2, 2.35), 0.55)
    big[k] = outline(f"sh107_b_{k}", pts, m, (O.x, O.y + 0.0, 2.1), 1.1)
    pk.vis(small[k], 1, False); pk.vis(big[k], 1, False)
def show(o_, f_in, f_out, s):
    pk.vis(o_, f_in, True); pk.kscale(o_, f_in, 0.01); pk.kscale(o_, f_in + 6, s * 1.15); pk.kscale(o_, f_in + 9, s)
    pk.kscale(o_, f_out, s); pk.kscale(o_, f_out + 7, 0.01); pk.vis(o_, f_out + 8, False)
for l in pk.having(_LN, "circle, triangle, square"):
    a, b = F(l["t0"]), F(l["t1"]); nxt = [x for x in _LN if x["t0"] > l["t0"]]
    out = F(nxt[0]["t1"]) if nxt else b + 60
    for i, k in enumerate(SH): show(small[k], a + int((b - a) * i / 4), out - 4 + 2 * i, 0.55); pk.spin(small[k], a, out, 0.25 if i % 2 else -0.25, 1)
for key, k in (("roll a circle", "circle"), ("a triangle", "triangle"), ("snowy square", "square"), ("twinkly star", "star")):
    h = pk.having(_LN, key)
    if h: show(big[k], F(h[0]["t0"]), F(h[0]["t1"]) + 8, 1.1); pk.spin(big[k], F(h[0]["t0"]), F(h[0]["t1"]) + 14, 0.5, 1)
snow = sets2.M("sb107_m", (0.96, 0.97, 1.0), 0.7, emit=(0.6, 0.65, 0.8), emit_str=0.15)
ball = sets2.sph("sb107", 0.28, (O.x - 3.6, O.y - 0.7, 0.28), snow, pc, seg=24)
sb = pk.having(_LN, "big snowball"); pk.vis(ball, 1, False)
if sb:
    a = F(sb[0]["t0"]) - 12; b = F(sb[0]["t1"])
    pk.vis(ball, a, True); pk.kloc(ball, a, (O.x - 3.6, O.y - 0.7, 0.28)); pk.kloc(ball, b, (O.x - 2.4, O.y - 0.7, 0.28))
    pk.krot(ball, a, (0, 0, 0)); pk.krot(ball, b, (0, math.radians(260), 0)); pk.kscale(ball, b + 90, 1.0); pk.kscale(ball, b + 96, 0.01); pk.vis(ball, b + 97, False)
for l in pk.having(_LN, "here and there"): pk.wobble(S["snowman"], l, 8, 8, 1)
pk.snowfall("sf107", (O.x, O.y), pc, 1, END)
for l in pk.having(_LN, "wings so white"):
    pk.burst("sp107", (O.x, O.y - 0.6, 1.6), pc, F(l["t0"]) + 4, (0.85, 0.95, 1.0), n=220)
    for p in S["aurora"]:
        try: pk.glow_pulse(p.data.materials[0], l, 2.5, 7.0, 16)
        except Exception as e: print("aur", e); break
print("props107 ok")
