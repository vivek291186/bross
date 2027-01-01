OUT = "/mnt/user-data/outputs/song104"; LINES = OUT + "/lines.json"; MIX = OUT + "/audio_full.wav"; VOX = OUT + "/vox16.wav"
SET = "circus"; TITLE = "A TO Z ANIMAL PARADE"; SUB = "Bro Bros"; NEXT = "New song tonight at 7 PM!"
CAST = {"himank": [-1.7, -1.1, 12, "Happy Sway Standing"], "aarav": [-0.85, -1.35, 6, "Happy Sway Standing"], "vanu": [0.0, -1.5, 0, "Happy Sway Standing"],
        "vihaan": [0.85, -1.35, -6, "Happy Sway Standing"], "buddy": [1.7, -1.1, -12, "Happy Sway Standing"]}
INTRO_CAM = "circus_wide"; INTRO_CLIP = "Heavy Stomp March"; OUTRO_CAM = "circus_wide"
YEL, BLU, PINK, RED, GRN = [255, 220, 120], [120, 170, 255], [240, 150, 200], [255, 120, 110], [150, 235, 140]
ALL = ["vanu", "aarav", "vihaan", "himank", "buddy"]
SECT = {
 "Intro": {"whos": ALL, "clip": "Heavy Stomp March", "clips2": "Heavy Stomp March", "cams": ["circus_wide"], "cue": ["BOOM BOOM!"], "cuecol": RED},
 "Chorus": {"whos": ALL, "clip": ["Heavy Stomp March", "Elephant Trunk March", "Skip Forward", "Victory Cheer"],
            "cams": ["circus_wide", "low_wide", "insert:ring", "high_wide"], "cue": ["MARCH!", "1, 2, 3!", "LEFT, RIGHT!", "A TO Z!"], "cuecol": YEL},
 "Verse": {"whos": [["vanu"], ["aarav"], ["vihaan"], ["himank"]], "clip": ["Lion Roar Proud", "Clap Stomp Jump", "Cat Stretch Yawn", "Formal Bow"],
           "clips2": ["Happy Sway Standing", "Happy Sway Standing", "Happy Sway Standing", "Happy Sway Standing"],
           "cams": ["close:lead", "close:lead", "close:lead", "close:lead"], "cue": ["A: ALLIGATOR!", "B: BEAR!", "C: CAT!", "D: DOG!"], "cuecol": PINK},
 "Verse2": {"whos": [["buddy"], ["vanu"], ["aarav", "vihaan"], ALL], "clip": ["Elephant Trunk March", "Regular Jump", "Stretch Up Tall", "Tail Swish Hips"],
            "clips2": ["Happy Sway Standing", "Happy Sway Standing", "Happy Sway Standing", "Tail Swish Hips"],
            "cams": ["insert:ring", "close:lead", "low_wide", "circus_wide"], "cue": ["E: ELEPHANT!", "F: FROG!", "G: GIRAFFE!", "Z: ZEBRA!"], "cuecol": BLU},
 "Bridge": {"whos": ALL, "clip": ["Heavy Stomp March", "Victory Fist Pump"], "cams": ["insert:top", "circus_wide"], "cue": ["X, Y, Z...", "SALUTE!"], "cuecol": GRN},
 "Outro": {"whos": ALL, "clip": ["Big Wave Hello"], "cams": ["circus_wide"], "cue": ["MARCH MARCH! BYE BYE!"], "cuecol": YEL},
 "default": {"clip": "Happy Sway Standing"}}
EXTRA = []
