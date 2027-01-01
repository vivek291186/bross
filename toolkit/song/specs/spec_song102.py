OUT = "/mnt/user-data/outputs/song102"; LINES = OUT + "/lines.json"; MIX = OUT + "/audio_full.wav"; VOX = OUT + "/vox16.wav"
SET = "buildsite"; TITLE = "TAP TAP! BUSY BUILDERS"; SUB = "Bro Bros"; NEXT = "New song tonight at 7 PM!"
CAST = {"himank": [-1.7, -1.1, 12, "Happy Sway Standing"], "aarav": [-0.85, -1.35, 6, "Happy Sway Standing"], "vanu": [0.0, -1.5, 0, "Happy Sway Standing"],
        "vihaan": [0.85, -1.35, -6, "Happy Sway Standing"], "buddy": [1.7, -1.1, -12, "Happy Sway Standing"]}
INTRO_CAM = "build_wide"; INTRO_CLIP = "Hammer Bang"; OUTRO_CAM = "build_wide"
YEL, BLU, PINK, RED, GRN = [255, 220, 120], [120, 170, 255], [240, 150, 200], [255, 120, 110], [150, 235, 140]
ALL = ["vanu", "aarav", "vihaan", "himank", "buddy"]
SECT = {
 "Intro": {"whos": ALL, "clip": "Hammer Bang", "clips2": "Happy Sway Standing", "cams": ["build_wide"], "cue": ["HELMETS ON!"], "cuecol": YEL},
 "Chorus": {"whos": ALL, "clip": ["Hammer Bang", "Rhythmic Dance", "Heavy Stomp March", "Show Both Arm Muscles"],
            "cams": ["build_wide", "insert:house", "low_wide", "high_wide"], "cue": ["TAP TAP!", "BUZZ BUZZ!", "BUSY BUILDERS!", "SAFETY FIRST!"], "cuecol": YEL},
 "Verse": {"whos": [["vanu"], ["aarav"], ["vihaan"], ALL], "clip": ["Hammer Bang", "Rhythmic Dance", "Count and Search", "Cheer with Both Hands Up"],
           "clips2": ["Happy Sway Standing", "Happy Sway Standing", "Happy Sway Standing", "Cheer with Both Hands Up"],
           "cams": ["close:lead", "close:lead", "insert:crane", "build_wide"], "cue": ["TAP, NAIL IN!", "ZZZ SAW!", "MEASURE TWICE!", "SO MUCH FUN!"], "cuecol": BLU},
 "Verse2": {"whos": [["himank"], ALL, ["buddy"], ALL], "clip": ["Collect Object", "Stretch Up Tall", "Wipe Circles", "Big Heart Gesture"],
            "clips2": ["Happy Sway Standing", "Happy Sway Standing", "Happy Sway Standing", "Big Heart Gesture"],
            "cams": ["insert:house", "insert:house", "close:lead", "build_wide"], "cue": ["1, 2, 3 BRICKS!", "UP GOES THE WALL!", "YELLOW AND BLUE!", "A BRAND NEW HOUSE!"], "cuecol": GRN},
 "Bridge": {"whos": ALL, "clip": ["Tiptoe Shh", "Victory Cheer"], "cams": ["low_wide", "insert:house"], "cue": ["STAND BACK...", "TA-DA!"], "cuecol": PINK},
 "Outro": {"whos": ALL, "clip": ["Big Wave Hello"], "cams": ["build_wide"], "cue": ["TAP TAP! BYE BYE!"], "cuecol": YEL},
 "default": {"clip": "Happy Sway Standing"}}
EXTRA = []
