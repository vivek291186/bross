# Song 102 (Tap Tap! Busy Builders, build site, country swing): the tower crane's jib swings slowly all song and its hook bobs.
# Sparks fly at the house board on every "Tap tap, hammer!" and the wheelbarrow wobbles on "Buzz buzz, drill!". The toy house
# is built on the board: three rows of coloured bricks pop in on "Stack the bricks, one, two, three", the walls rise on "Up goes
# the wall", yellow and blue paint panels appear on "Paint it yellow, paint it blue", the red roof drops on "A brand new house",
# and golden sparkles burst on "TA-DA! It's done!".
import math, bpy
import propkit as pk; pk.init(F, sets2, vfx)
_LN = pk.lines(102); S = SETS["buildsite"]; O = S["origin"]; pc = sets2.col("props")
END = F(_LN[-1]["t1"]) + 100
jib = S["crane"]; hook = S["hook"]
for f, z in ((1, 0.0), (END // 3, 0.5), (2 * END // 3, -0.3), (END, 0.2)): pk.krot(jib, f, (0, 0, z))
for f in range(1, END, 90): pk.kloc(hook, f, (hook.location.x, hook.location.y, 3.2)); pk.kloc(hook, f + 45, (hook.location.x, hook.location.y, 2.6))
HX, HY = S["house"]
for l in pk.having(_LN, "tap tap, hammer"):
    pk.burst(f"spk102_{int(l['t0'])}", (HX, HY - 0.2, 0.5), pc, F(l["t0"]) + 6, (1.0, 0.8, 0.3), n=120, speed=1.2)
for l in pk.having(_LN, "buzz buzz, drill"): pk.wobble(S["barrow"], l, 8, 6, 1)
br = S["bricks"]; rows = []
for r_ in range(5):
    row = []
    for k in range(4):
        side = k // 2; kk = k % 2
        x = HX - 0.45 + 0.9 * side if False else HX - 0.42 + 0.28 * k
        row.append(sets2.box(f"hb102_{r_}_{k}", (0.26, 0.2, 0.16), (x + 0.14 * (r_ % 2) - 0.07, HY - 0.2, 0.16 + 0.17 * r_), br[(k + r_) % 4], pc, 0.02))
    rows.append(row)
for row in rows:
    for o_ in row: pk.vis(o_, 1, False)
st = pk.having(_LN, "stack the bricks"); up = pk.having(_LN, "up goes the wall")
if st:
    a, b = F(st[0]["t0"]), F(st[0]["t1"])
    for r_ in range(3):
        for k, o_ in enumerate(rows[r_]): pk.pop_in(o_, a + int((b - a) * r_ / 3) + 2 * k, 1.0)
if up:
    a, b = F(up[0]["t0"]), F(up[0]["t1"])
    for r_ in (3, 4):
        for k, o_ in enumerate(rows[r_]): pk.pop_in(o_, a + int((b - a) * (r_ - 3) / 2) + 2 * k, 1.0)
pn = pk.having(_LN, "paint it yellow")
ylw = sets2.box("hp102_y", (0.52, 0.02, 0.5), (HX - 0.28, HY - 0.32, 0.5), sets2.M("hp102_ym", (1.0, 0.85, 0.15), 0.5), pc, 0.01)
blu = sets2.box("hp102_b", (0.52, 0.02, 0.5), (HX + 0.28, HY - 0.32, 0.5), sets2.M("hp102_bm", (0.25, 0.55, 1.0), 0.5), pc, 0.01)
door = sets2.box("hp102_d", (0.2, 0.025, 0.34), (HX, HY - 0.335, 0.3), sets2.M("hp102_dm", (0.55, 0.3, 0.15), 0.6), pc, 0.01)
for o_ in (ylw, blu, door): pk.vis(o_, 1, False)
if pn:
    a, b = F(pn[0]["t0"]), F(pn[0]["t1"]); pk.pop_in(ylw, a + 4, 1.0); pk.pop_in(blu, (a + b) // 2, 1.0); pk.pop_in(door, b, 1.0)
bpy.ops.mesh.primitive_cone_add(vertices=4, radius1=0.62, depth=0.4, location=(HX, HY - 0.2, 1.15), rotation=(0, 0, math.radians(45)))
roof = bpy.context.active_object; roof.name = "hr102"
for cc in list(roof.users_collection): cc.objects.unlink(roof)
pc.objects.link(roof); roof.data.materials.append(sets2.M("hr102_m", (0.9, 0.2, 0.15), 0.5)); pk.vis(roof, 1, False)
nh = pk.having(_LN, "brand new house")
if nh:
    f = F(nh[0]["t0"]); pk.vis(roof, f, True); pk.kloc(roof, f, (HX, HY - 0.2, 2.4)); pk.kloc(roof, f + 14, (HX, HY - 0.2, 1.15))
td = pk.having(_LN, "ta-da")
if td: pk.burst("td102", (HX, HY - 0.3, 1.2), pc, F(td[0]["t0"]) + 4, (1.0, 0.85, 0.3), n=260)
print("props102 ok")
