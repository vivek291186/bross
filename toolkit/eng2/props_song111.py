# Song 111 (Pajama Party Freeze!, freeze-dance arena, funk): the disco ball spins all song and a teddy bear sits on the dance
# floor. On every "When the music stops... FREEZE!" the big neon FREEZE! sign and the STOP light flash on and ice crystals pop out
# on the walls (they melt away at the next line). The teddy spins on "Teddy dances, spin him round" and hops on "Bounce bounce".
# From the bridge ("Lights go dim") the neon tubes and dance floor dim down for bedtime; on the last chorus "sleep" the sign
# glows softly instead of flashing.
import math, bpy
import propkit as pk; pk.init(F, sets2, vfx)
_LN = pk.lines(111); S = SETS["freeze"]; O = S["origin"]; pc = sets2.col("props")
END = F(_LN[-1]["t1"]) + 100
if S.get("ball") is not None: pk.spin(S["ball"], 1, END, END / 240.0, 2)
def emit_key(mat, f, v):
    try:
        n = mat.node_tree.nodes.get("Principled BSDF"); inp = n.inputs["Emission Strength"]; inp.default_value = v; inp.keyframe_insert("default_value", frame=max(1, f))
    except Exception as e: print("emit", mat.name, e)
sign = S["sign"]; emit_key(sign, 1, 0.1)
stop = S.get("stop"); stopm = stop.active_material if hasattr(stop, "active_material") else stop
if stopm is not None: emit_key(stopm, 1, 0.3)
crys = S.get("crystals") or []
for cr_ in crys: pk.vis(cr_, 1, False)
for l in pk.having(_LN, "freeze!", "sleep..."):
    a, b = F(l["t0"]), F(l["t1"]); soft = "sleep" in l["text"].lower()
    h = int((a + b) / 2) if not soft else a
    emit_key(sign, h - 1, 0.1); emit_key(sign, h + 2, 2.0 if soft else 9.0); emit_key(sign, b + 10, 2.0 if soft else 9.0); emit_key(sign, b + 18, 0.1)
    if stopm is not None: emit_key(stopm, h - 1, 0.3); emit_key(stopm, h + 2, 8.0); emit_key(stopm, b + 18, 8.0); emit_key(stopm, b + 26, 0.3)
    if not soft:
        for k, cr_ in enumerate(crys):
            pk.vis(cr_, h + k, True); pk.kscale(cr_, h + k, 0.01); pk.kscale(cr_, h + k + 6, 1.0); pk.kscale(cr_, b + 16, 1.0); pk.kscale(cr_, b + 24, 0.01); pk.vis(cr_, b + 25, False)
br = pk.having(_LN, "lights go dim")
if br:
    f = F(br[0]["t0"])
    for m in (S.get("tmats") or []) + [x for x in (S.get("neon") or []) if hasattr(x, "node_tree")]:
        try:
            inp = m.node_tree.nodes.get("Principled BSDF").inputs["Emission Strength"]; v = inp.default_value
            inp.keyframe_insert("default_value", frame=f); inp.default_value = v * 0.25; inp.keyframe_insert("default_value", frame=f + 48)
        except Exception as e: print("dim", e)
fur = sets2.M("td111_f", (0.7, 0.45, 0.25), 0.95, bump=0.5, bump_scale=200); dk = sets2.M("td111_k", (0.05, 0.04, 0.04), 0.4)
td = pk.empty("td111", (O.x + 2.6, O.y - 1.0, 0.0), pc)
for nm, r, loc, scl in (("b", 0.2, (0, 0, 0.22), (1, 0.85, 1.1)), ("h", 0.15, (0, 0, 0.52), (1, 1, 1)), ("el", 0.06, (-0.11, 0, 0.64), (1, 0.6, 1)),
                       ("er", 0.06, (0.11, 0, 0.64), (1, 0.6, 1)), ("al", 0.07, (-0.2, 0, 0.27), (0.8, 0.8, 1.4)), ("ar", 0.07, (0.2, 0, 0.27), (0.8, 0.8, 1.4)),
                       ("ll", 0.08, (-0.11, -0.05, 0.06), (1, 1.2, 0.8)), ("lr", 0.08, (0.11, -0.05, 0.06), (1, 1.2, 0.8))):
    sets2.sph(f"td111_{nm}", r, loc, fur, pc, scale=scl, seg=16).parent = td
for sx in (-1, 1): sets2.sph(f"td111_e{sx}", 0.02, (0.05 * sx, -0.13, 0.56), dk, pc, seg=8).parent = td
sets2.sph("td111_n", 0.03, (0, -0.15, 0.5), dk, pc, seg=8).parent = td
for l in pk.having(_LN, "spin him round"): pk.spin(td, F(l["t0"]), F(l["t1"]), 1.0, 2)
for l in pk.having(_LN, "bounce bounce"): pk.hop(td, l, 0.2, 10)
print("props111 ok")
