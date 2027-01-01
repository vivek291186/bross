# Song 113 (Thank You Song, helpers' town square, gospel pop): a big glowing pink "THANK YOU!" pops up over the square on every
# "Thank you, thank you, from my heart!" and red hearts float up from the kids. On the helper lines the matching building lights
# up: the school on "Thank you, teacher", the clinic and bakery on "Thank you, doctor, thank you, cook", the market on "Thank you,
# farmer"; the yellow bus drives into the stop on "Thank you, bus driver". The fountain sparkles on "Every single day! THANK YOU!"
# and confetti falls through the last chorus.
import math, bpy
import propkit as pk; pk.init(F, sets2, vfx)
_LN = pk.lines(113); S = SETS["townsquare"]; O = S["origin"]; pc = sets2.col("props")
END = F(_LN[-1]["t1"]) + 100
pink = sets2.M("ty113_p", (1.0, 0.45, 0.7), 0.4, emit=(1.0, 0.45, 0.7), emit_str=3.0)
red = sets2.M("ht113_r", (1.0, 0.15, 0.25), 0.4, emit=(1.0, 0.15, 0.25), emit_str=2.0)
def heart(name, loc):
    e = pk.empty(name, loc, pc)
    for sx in (-1, 1): sets2.sph(name + f"_{sx}", 0.07, (0.05 * sx, 0, 0.03), red, pc, seg=14).parent = e
    bpy.ops.mesh.primitive_cone_add(vertices=24, radius1=0.105, depth=0.13, location=(0, 0, -0.05), rotation=(math.pi, 0, 0))
    cn = bpy.context.active_object; cn.name = name + "_c"
    for cc in list(cn.users_collection): cc.objects.unlink(cn)
    pc.objects.link(cn); cn.data.materials.append(red); cn.parent = e; return e
for i, l in enumerate(pk.having(_LN, "from my heart")):
    a, b = F(l["t0"]), F(l["t1"])
    t = pk.text3d(f"ty113_{i}", "THANK YOU!", (O.x, O.y + 1.0, 2.35), pink, pc, size=0.6, extrude=0.06); pk.vis(t, 1, False)
    pk.vis(t, a, True); pk.kscale(t, a, 0.01); pk.kscale(t, a + 7, 1.15); pk.kscale(t, a + 10, 1.0); pk.kscale(t, b + 20, 1.0); pk.kscale(t, b + 27, 0.01); pk.vis(t, b + 28, False)
    for k, x in enumerate((-1.7, -0.85, 0.0, 0.85, 1.7)):
        h = heart(f"ht113_{i}_{k}", (O.x + x, O.y - 1.2, 1.4)); pk.vis(h, 1, False); f = a + 4 * k
        pk.vis(h, f, True); pk.kloc(h, f, (O.x + x, O.y - 1.2, 1.4)); pk.kloc(h, f + 60, (O.x + x * 1.1, O.y - 1.0, 2.6))
        pk.kscale(h, f, 0.01); pk.kscale(h, f + 8, 1.2); pk.kscale(h, f + 52, 1.0); pk.kscale(h, f + 60, 0.01); pk.vis(h, f + 61, False)
def glow_shop(k, l):
    try:
        w_ = bpy.data.objects[f"townsquare_swin{k}"]; m = w_.active_material.copy(); w_.active_material = m
        inp = m.node_tree.nodes.get("Principled BSDF").inputs["Emission Strength"]; a, b = F(l["t0"]), F(l["t1"])
        inp.default_value = 0.8; inp.keyframe_insert("default_value", frame=a); inp.default_value = 6.0; inp.keyframe_insert("default_value", frame=a + 6)
        inp.keyframe_insert("default_value", frame=b + 12); inp.default_value = 0.8; inp.keyframe_insert("default_value", frame=b + 22)
        pk.hop(S["shops"][k], l, 0.05, 12)
    except Exception as e: print("shop", k, e)
for key, ks_ in (("thank you, teacher", (2,)), ("thank you, doctor", (0, 1)), ("thank you, farmer", (3,))):
    for l in pk.having(_LN, key):
        for k in ks_: glow_shop(k, l)
bus = S["bus"]; L0 = tuple(bus.location)
bd = pk.having(_LN, "bus driver")
pk.kloc(bus, 1, (L0[0] + 6, L0[1], L0[2]))
if bd:
    f = F(bd[0]["t0"]); pk.kloc(bus, f - 24, (L0[0] + 6, L0[1], L0[2])); pk.kloc(bus, f + 10, (L0[0] - 1.2, L0[1], L0[2]))
for l in pk.having(_LN, "every single day"):
    pk.burst("sp113", (O.x, O.y + 2.3, 2.0), pc, F(l["t0"]) + 6, (1.0, 0.85, 0.3), n=260); pk.pulse(S["spray"], l, 1.0, 0.3, 8)
last = [l for l in _LN if l["sect"] == "Chorus"][-4:]
if last: pk.confetti("cf113", (O.x, O.y - 0.5), pc, F(last[0]["t0"]), END - 40)
print("props113 ok")
