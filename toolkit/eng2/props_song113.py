# Song 113 (Thank You Song, grandma's cottage garden, gospel pop): a big glowing pink "THANK YOU!" pops up above the kids on
# every "Thank you, thank you, from my heart!" and red hearts float up from the kids; Grandma's kitchen window glows warmly on
# "Thank you, Dadi, thank you, Dada"; the tomato plants bob on "Thank you, farmer, for the food"; golden sparkles burst on
# "Every single day! THANK YOU!" and confetti falls through the last chorus.
import math, bpy
import propkit as pk; pk.init(F, sets2, vfx)
_LN = pk.lines(113); S = SETS["grandma"]; O = S["origin"]; pc = sets2.col("props")
END = F(_LN[-1]["t1"]) + 100
pink = sets2.M("ty113_p", (1.0, 0.45, 0.7), 0.4, emit=(1.0, 0.45, 0.7), emit_str=3.0)
red = sets2.M("ht113_r", (1.0, 0.15, 0.25), 0.4, emit=(1.0, 0.15, 0.25), emit_str=2.0)
def heart(name, loc, s=1.0):
    e = pk.empty(name, loc, pc)
    for sx in (-1, 1): sets2.sph(name + f"_{sx}", 0.07 * s, (0.05 * sx * s, 0, 0.03 * s), red, pc, seg=14).parent = e
    bpy.ops.mesh.primitive_cone_add(vertices=24, radius1=0.105 * s, depth=0.13 * s, location=(0, 0, -0.05 * s), rotation=(math.pi, 0, 0))
    c = bpy.context.active_object; c.name = name + "_c"
    for cc in list(c.users_collection): cc.objects.unlink(c)
    pc.objects.link(c); c.data.materials.append(red); c.parent = e
    return e
for i, l in enumerate(pk.having(_LN, "from my heart")):
    a, b = F(l["t0"]), F(l["t1"])
    t = pk.text3d(f"ty113_{i}", "THANK YOU!", (O.x, O.y + 1.0, 2.25), pink, pc, size=0.6, extrude=0.06); pk.vis(t, 1, False)
    pk.vis(t, a, True); pk.kscale(t, a, 0.01); pk.kscale(t, a + 7, 1.15); pk.kscale(t, a + 10, 1.0); pk.kscale(t, b + 20, 1.0); pk.kscale(t, b + 27, 0.01); pk.vis(t, b + 28, False)
    for k, x in enumerate((-1.7, -0.85, 0.0, 0.85, 1.7)):
        h = heart(f"ht113_{i}_{k}", (O.x + x, O.y - 1.2, 1.4)); pk.vis(h, 1, False); f = a + 4 * k
        pk.vis(h, f, True); pk.kloc(h, f, (O.x + x, O.y - 1.2, 1.4)); pk.kloc(h, f + 60, (O.x + x * 1.1, O.y - 1.0, 2.6))
        pk.kscale(h, f, 0.01); pk.kscale(h, f + 8, 1.2); pk.kscale(h, f + 52, 1.0); pk.kscale(h, f + 60, 0.01); pk.vis(h, f + 61, False)
win = S.get("window")
for l in pk.having(_LN, "thank you, dadi"):
    try:
        m = win.active_material if hasattr(win, "active_material") else win; inp = m.node_tree.nodes.get("Principled BSDF").inputs["Emission Strength"]
        v = inp.default_value; a, b = F(l["t0"]), F(l["t1"])
        inp.keyframe_insert("default_value", frame=a); inp.default_value = v * 4 + 3; inp.keyframe_insert("default_value", frame=a + 8)
        inp.keyframe_insert("default_value", frame=b + 10); inp.default_value = v; inp.keyframe_insert("default_value", frame=b + 20)
    except Exception as e: print("win", e)
for l in pk.having(_LN, "farmer"):
    for k, tm in enumerate(S.get("tomatoes") or []):
        o = tm[0] if isinstance(tm, (tuple, list)) else tm
        pk.hop(o, l, 0.08, 8 + k % 3)
for l in pk.having(_LN, "every single day"):
    pk.burst("sp113", (O.x, O.y - 0.6, 1.8), pc, F(l["t0"]) + 6, (1.0, 0.85, 0.3), n=260)
last = [l for l in _LN if l["sect"] == "Chorus"][-4:]
if last: pk.confetti("cf113", (O.x, O.y - 0.5), pc, F(last[0]["t0"]), END - 40)
print("props113 ok")
