# Small animation kit for song props (Dec 2026). Use from a props file: import propkit as pk; pk.init(F, sets2, vfx)
import bpy, json, math
from mathutils import Vector
_F = None; _S2 = None; _VFX = None
def init(F, sets2, vfx):
    global _F, _S2, _VFX; _F, _S2, _VFX = F, sets2, vfx
def lines(n): return json.load(open(f"/mnt/user-data/outputs/song{n}/lines.json"))["lines"]
def having(L, *words): return [l for l in L if any(w.lower() in l["text"].lower() for w in words)]
def sect(L, name): return [l for l in L if l["sect"] == name]
def empty(name, loc, coll):
    e = bpy.data.objects.new(name, None); coll.objects.link(e); e.location = loc; return e
def parent(objs, p):
    for o in objs: o.parent = p
    return p
def vis(obj, f, v):
    for o in [obj] + list(obj.children_recursive):
        o.hide_render = not v; o.hide_viewport = not v
        o.keyframe_insert("hide_render", frame=max(1, f)); o.keyframe_insert("hide_viewport", frame=max(1, f))
def kscale(obj, f, s):
    obj.scale = (s, s, s) if not isinstance(s, (tuple, list)) else s; obj.keyframe_insert("scale", frame=max(1, f))
def kloc(obj, f, loc): obj.location = loc; obj.keyframe_insert("location", frame=max(1, f))
def krot(obj, f, rot): obj.rotation_euler = rot; obj.keyframe_insert("rotation_euler", frame=max(1, f))
def pop_in(obj, f, size=1.0, dur=8):
    """hidden before f, then scales 0 -> 1.15 -> 1"""
    vis(obj, 1, False); vis(obj, f, True); kscale(obj, f, 0.01); kscale(obj, f + int(dur * 0.7), size * 1.15); kscale(obj, f + dur, size)
def pop_out(obj, f, size=1.0, dur=6):
    kscale(obj, f, size); kscale(obj, f + dur, 0.01); vis(obj, f + dur + 1, False)
def pulse(obj, l, size=1.0, amp=0.12, every=12):
    """bounce the scale on the beat through a lyric line"""
    f0, f1 = _F(l["t0"]), _F(l["t1"])
    kscale(obj, f0, size)
    for j, f in enumerate(range(f0, f1, every // 2)):
        kscale(obj, f, size * (1 + amp) if j % 2 == 0 else size)
    kscale(obj, f1, size)
def hop(obj, l, h=0.25, every=12):
    f0, f1 = _F(l["t0"]), _F(l["t1"]); base = Vector(obj.location)
    kloc(obj, f0, base)
    for j, f in enumerate(range(f0, f1, every // 2)):
        kloc(obj, f, base + Vector((0, 0, h)) if j % 2 == 0 else base)
    kloc(obj, f1, base)
def wobble(obj, l, deg=8, every=10, axis=1):
    f0, f1 = _F(l["t0"]), _F(l["t1"]); base = Vector(obj.rotation_euler)
    krot(obj, f0, base)
    for j, f in enumerate(range(f0, f1, every // 2)):
        r = Vector(base); r[axis] += math.radians(deg if j % 2 == 0 else -deg); krot(obj, f, r)
    krot(obj, f1, base)
def spin(obj, f0, f1, turns=1.0, axis=2):
    base = Vector(obj.rotation_euler); krot(obj, f0, base); r = Vector(base); r[axis] += turns * 2 * math.pi; krot(obj, f1, r)
def burst(name, loc, coll, f, color=(1.0, 0.85, 0.3), n=160, speed=1.6, size=0.025):
    return _VFX.emitter(name, loc, coll, n, f, f + 4, 22, color, size=size, vel_normal=speed, vel_rand=1.0, gravity=0.6, strength=30.0)
def confetti(name, center, coll, f0, f1, n=700):
    out = []
    for k, col in enumerate([(1, 0.3, 0.4), (0.3, 0.7, 1), (1, 0.85, 0.2), (0.4, 0.9, 0.4)]):
        out.append(_VFX.emitter(f"{name}{k}", (center[0] + (k - 1.5) * 1.4, center[1], 4.2), coll, n // 4, f0, f1, 70, col,
                                size=0.03, vel_normal=0.0, vel_rand=0.4, gravity=0.25, damp=0.1, strength=4.0, radius=0.8))
    return out
def snowfall(name, center, coll, f0, f1, n=1500):
    return _VFX.emitter(name, (center[0], center[1] - 1.0, 5.0), coll, n, f0, f1, 140, (1, 1, 1), size=0.02, vel_normal=0.0, vel_rand=0.15,
                        gravity=0.05, damp=0.3, strength=3.0, radius=3.5)
def glow_pulse(mat, l, base=2.0, peak=8.0, every=12):
    """emission strength pulses through a line (material with Emission Strength input)"""
    n = mat.node_tree.nodes.get("Principled BSDF")
    if not n: return
    inp = n.inputs.get("Emission Strength")
    f0, f1 = _F(l["t0"]), _F(l["t1"])
    for j, f in enumerate(range(f0, f1 + 1, every // 2)):
        inp.default_value = peak if j % 2 == 0 else base; inp.keyframe_insert("default_value", frame=f)
    inp.default_value = base; inp.keyframe_insert("default_value", frame=f1 + 2)
_FONT = None
def text3d(name, body, loc, mat, coll, size=0.6, extrude=0.03, face_cam=True):
    """3D title text standing upright facing the camera (-y), Fredoka Bold packed into the blend"""
    global _FONT
    o = _S2.text(name, body, loc, size, mat, coll, rot=(math.radians(90), 0, 0), extrude=extrude)
    try:
        if _FONT is None:
            _FONT = bpy.data.fonts.load("/home/claude/bbf/assets/Fredoka.ttf"); _FONT.pack()
        o.data.font = _FONT
    except Exception as e: print("font", e)
    o.data.bevel_depth = extrude * 0.25
    return o
