# fixintro.py N : make sure lines.json starts with the [Intro] line from the lyrics (q5.json), timed just before the first sung line
import json, sys, re
n = sys.argv[1]; p = f"/mnt/user-data/outputs/song{n}/lines.json"; d = json.load(open(p)); L = d["lines"]
q = {x["n"]: x for x in json.load(open("/home/claude/bross/q5.json"))}
ly = q[n]["ly"]; m = re.search(r"\[Intro\]\n(.+)", ly)
if not m: print(n, "no intro in lyrics"); sys.exit()
txt = m.group(1).strip()
if L and L[0]["sect"] == "Intro": L[0]["text"] = txt
else:
    t1 = round(L[0]["t0"] - 0.05, 2); L.insert(0, {"sect": "Intro", "t0": round(max(0.2, t1 - 2.95), 2), "t1": t1, "text": txt, "words": []})
json.dump(d, open(p, "w"), indent=0); print(n, "intro ->", L[0])
