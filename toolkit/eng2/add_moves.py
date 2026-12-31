# Add newly downloaded Meshy motions (mixamo, no skin) to bbf_lib.blend for all 5 kids.
# usage: python3.11 add_moves.py <dir with *_Animation_*_without_skin.fbx>
import bpy, sys, glob, os, re, json
sys.path.insert(0, "/home/claude/eng2")
from retarget import load_clip, retarget
KIDS = ["vanu", "aarav", "vihaan", "himank", "buddy"]
LOCOW = ("skipforward", "funkywalk", "proudstrut")
def norm(s): return re.sub(r"[^a-z0-9]", "", re.sub(r"\.\d{3}$", "", s).lower().replace(".fbx", ""))
SRC = sys.argv[-1]
bpy.ops.wm.open_mainfile(filepath="/home/claude/lib/bbf_lib.blend")
idx = json.load(open("/home/claude/lib/lib_index.json"))
for k in KIDS:
    for pb in bpy.data.objects[f"{k}_rig"].pose.bones: pb.rotation_mode = "QUATERNION"
added = []
for p in sorted(glob.glob(SRC + "/*.fbx")):
    m = re.search(r"Animation_(.+?)_without_skin", os.path.basename(p))
    name = m.group(1).replace("_", " ").strip()
    key = norm(name)
    if key in idx["clips"] and len(idx["clips"][key]) == 5: print("have", key); continue
    clipn, frames, hh = load_clip(p)
    for k in KIDS:
        nm = f"{k}|{key}"
        if nm in bpy.data.actions: bpy.data.actions.remove(bpy.data.actions[nm])
        act = retarget(frames, hh, bpy.data.objects[f"{k}_rig"], nm, loco=key in LOCOW)
        act.name = nm; act.use_fake_user = True
    idx["clips"][key] = KIDS[:]; added.append((key, len(frames)))
    print("added", key, len(frames), "frames", flush=True)
json.dump(idx, open("/home/claude/lib/lib_index.json", "w"), indent=0)
bpy.ops.wm.save_as_mainfile(filepath="/home/claude/lib/bbf_lib.blend", compress=False)
print("DONE", added)
