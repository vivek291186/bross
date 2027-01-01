OUT = "/mnt/user-data/outputs/song109"; LINES = OUT + "/lines.json"; MIX = OUT + "/audio_full.wav"; VOX = OUT + "/vox16.wav"
SET = "duckpond"; TITLE = "FIVE LITTLE DUCKS GO SPLASH"; SUB = "Bro Bros"; NEXT = "New song tomorrow at 10 AM!"
CAST = {"himank": [-1.7, -1.1, 12, "Happy Sway Standing"], "aarav": [-0.85, -1.35, 6, "Happy Sway Standing"], "vanu": [0.0, -1.5, 0, "Happy Sway Standing"],
        "vihaan": [0.85, -1.35, -6, "Happy Sway Standing"], "buddy": [1.7, -1.1, -12, "Happy Sway Standing"]}
INTRO_CAM = "pond_wide"; INTRO_CLIP = "Chicken Wing Flap"; OUTRO_CAM = "pond_wide"
YEL, BLU, PINK, RED, GRN = [255, 220, 120], [120, 170, 255], [240, 150, 200], [255, 120, 110], [150, 235, 140]
ALL = ["vanu", "aarav", "vihaan", "himank", "buddy"]
SECT = {
 "Intro": {"whos": ALL, "clip": "Chicken Wing Flap", "clips2": "Happy Sway Standing", "cams": ["pond_wide"], "cue": ["SNAP SNAP!"], "cuecol": YEL},
 "Chorus": {"whos": ALL, "clip": ["Chicken Wing Flap", "Penguin Walk", "Swim Idle", "Tail Swish Hips"],
            "cams": ["pond_wide", "low_wide", "insert:pond", "pond_wide"], "cue": ["QUACK QUACK!", "SPLASH!", "SWIM SWIM!", "HOME FOR TEA!"], "cuecol": YEL},
 "Verse": {"whos": [ALL, ["aarav"], ["vanu"], ALL], "clip": ["Swim Idle", "Look Left Right", "Talk With Left Hand on Hip", "Count and Search"],
           "clips2": ["Happy Sway Standing", "Happy Sway Standing", "Happy Sway Standing", "Happy Sway Standing"],
           "cams": ["pond_wide", "close:lead", "insert:house", "low_wide"], "cue": ["5 DUCKS!", "ONE SWAM OFF!", "QUACK QUACK QUACK!", "4 CAME BACK!"], "cuecol": BLU},
 "Verse2": {"whos": [ALL, ALL, ["vihaan"], ALL], "clip": ["Count and Search", "Surf Wave Ride", "Sleep Normally", "Cheer with Both Hands Up"],
            "clips2": ["Happy Sway Standing", "Happy Sway Standing", "Happy Sway Standing", "Cheer with Both Hands Up"],
            "cams": ["low_wide", "insert:pond", "close:lead", "pond_wide"], "cue": ["4, 3, 2, 1", "SUMMER SUN!", "BEDTIME!", "ALL 5 HOME!"], "cuecol": PINK},
 "Bridge": {"whos": ALL, "clip": ["Count and Search", "Victory Cheer"], "cams": ["low_wide", "pond_wide"], "cue": ["1, 2, 3, 4, 5!", "HOORAY!"], "cuecol": GRN},
 "Outro": {"whos": ALL, "clip": ["Big Wave Hello"], "cams": ["pond_wide"], "cue": ["QUACK QUACK! BYE BYE!"], "cuecol": YEL},
 "default": {"clip": "Happy Sway Standing"}}
EXTRA = []
