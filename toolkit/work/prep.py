# prep.py N : uploads/Downloads/sN_song.wav + sN_align.json -> outputs/songN/{audio_full.wav,vox16.wav,lines.json}
import json, sys, subprocess, os
n = sys.argv[1]; O = f"/mnt/user-data/outputs/song{n}"; os.makedirs(O, exist_ok=True)
d = json.load(open(f"/mnt/user-data/uploads/Downloads/s{n}_align{os.environ.get('SUF','')}.json"))
out, carry = [], None
for l in d["lines"]:
    if carry: l = dict(l, t0=carry["t0"], text=carry["text"] + " " + l["text"]); carry = None
    if l["t1"] - l["t0"] < 0.6: carry = l; continue
    out.append(l)
if carry and out: out[-1]["text"] += " " + carry["text"]; out[-1]["t1"] = carry["t1"]
for l in out: l["sect"] = {"Verse 1": "Verse", "Verse 2": "Verse2", "Final Chorus": "Chorus"}.get(l["sect"], l["sect"])
json.dump({"lines": out}, open(f"{O}/lines.json", "w"), indent=0)
w = f"/mnt/user-data/uploads/Downloads/s{n}_song{os.environ.get('SUF','')}.wav"
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", w, "-af", "loudnorm=I=-14:TP=-1:LRA=11", "-ar", "48000", f"{O}/audio_full.wav"], check=True)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{O}/audio_full.wav", "-ac", "1", "-ar", "16000", f"{O}/vox16.wav"], check=True)
print(n, "lines", len(out), sorted(set(l["sect"] for l in out)), "dur", d.get("dur"))
for l in out: print(" ", l["sect"], l["t0"], l["t1"], l["text"][:60])
