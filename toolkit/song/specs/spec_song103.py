OUT = "/mnt/user-data/outputs/song103"; LINES = OUT + "/lines.json"; MIX = OUT + "/audio_full.wav"; VOX = OUT + "/vox16.wav"
SET = "sunflower"; TITLE = "HIDE AND SEEK IN THE MAZE!"; SUB = "Bro Bros"; NEXT = "New song tomorrow at 10 AM!"
CAST = {"himank": [-1.7, -1.1, 12, "Happy Sway Standing"], "aarav": [-0.85, -1.35, 6, "Happy Sway Standing"], "vanu": [0.0, -1.5, 0, "Happy Sway Standing"],
        "vihaan": [0.85, -1.35, -6, "Happy Sway Standing"], "buddy": [1.7, -1.1, -12, "Happy Sway Standing"]}
INTRO_CAM = "sun_wide"; INTRO_CLIP = "Peekaboo Hands"; OUTRO_CAM = "sun_wide"
YEL, BLU, PINK, RED, GRN = [255, 220, 120], [120, 170, 255], [240, 150, 200], [255, 120, 110], [150, 235, 140]
ALL = ["vanu", "aarav", "vihaan", "himank", "buddy"]
SECT = {
 "Intro": {"whos": ["vanu"], "clip": "Peekaboo Hands", "clips2": "Happy Sway Standing", "cams": ["sun_wide"], "cue": ["CLOSE YOUR EYES!"], "cuecol": YEL},
 "Chorus": {"whos": ALL, "clip": ["Count and Search", "Count and Search", "Peek Left Right", "Victory Cheer"],
            "cams": ["sun_wide", "low_wide", "insert:maze", "high_wide"], "cue": ["1, 2, 3, 4, 5", "6, 7, 8, 9, 10!", "READY OR NOT!", "SO MUCH FUN!"], "cuecol": YEL},
 "Verse": {"whos": [ALL, ["aarav"], ["vihaan"], ["vanu"]], "clip": ["Tiptoe Shh", "Look Left Right", "Peek Left Right", "Shrug"],
           "clips2": ["Happy Sway Standing", "Happy Sway Standing", "Happy Sway Standing", "Happy Sway Standing"],
           "cams": ["insert:maze", "close:lead", "insert:flowers", "close:lead"], "cue": ["TIPTOE, TIPTOE", "WHERE ARE YOU?", "PEEK!", "NOBODY THERE!"], "cuecol": GRN},
 "Verse2": {"whos": [["himank"], ["buddy"], ALL, ALL], "clip": ["Listening Gesture", "Peek Left Right", "Rightward Spin", "Cheer with Both Hands Up"],
            "clips2": ["Happy Sway Standing", "Happy Sway Standing", "Happy Sway Standing", "Cheer with Both Hands Up"],
            "cams": ["close:lead", "insert:flowers", "low_wide", "sun_wide"], "cue": ["HEE HEE HEE!", "BEHIND THE TREE?", "LEFT, RIGHT!", "FOUND YOU!"], "cuecol": PINK},
 "Bridge": {"whos": ALL, "clip": ["Tiptoe Shh", "Victory Cheer"], "cams": ["insert:maze", "sun_wide"], "cue": ["SHH...", "BOO!"], "cuecol": BLU},
 "Outro": {"whos": ALL, "clip": ["Big Wave Hello"], "cams": ["sun_wide"], "cue": ["FOUND YOU! BYE BYE!"], "cuecol": YEL},
 "default": {"clip": "Happy Sway Standing"}}
EXTRA = []
