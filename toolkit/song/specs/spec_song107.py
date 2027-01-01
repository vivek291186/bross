OUT = "/mnt/user-data/outputs/song107"; LINES = OUT + "/lines.json"; MIX = OUT + "/audio_full.wav"; VOX = OUT + "/vox16.wav"
SET = "icelake"; TITLE = "SNOW ANGEL SHAPES"; SUB = "Bro Bros"; NEXT = "New song tomorrow at 10 AM!"
CAST = {"himank": [-1.7, -1.1, 12, "Happy Sway Standing"], "aarav": [-0.85, -1.35, 6, "Happy Sway Standing"], "vanu": [0.0, -1.5, 0, "Happy Sway Standing"],
        "vihaan": [0.85, -1.35, -6, "Happy Sway Standing"], "buddy": [1.7, -1.1, -12, "Happy Sway Standing"]}
INTRO_CAM = "ice_wide"; INTRO_CLIP = "Snowflake Twirl Hands"; OUTRO_CAM = "ice_wide"
YEL, BLU, PINK, RED, GRN = [255, 220, 120], [120, 170, 255], [240, 150, 200], [255, 120, 110], [150, 235, 140]
ALL = ["vanu", "aarav", "vihaan", "himank", "buddy"]
SECT = {
 "Intro": {"whos": ALL, "clip": "Snowflake Twirl Hands", "clips2": "Happy Sway Standing", "cams": ["ice_wide"], "cue": ["SWISH SWISH!"], "cuecol": BLU},
 "Chorus": {"whos": ALL, "clip": ["Chicken Wing Flap", "Wiggle Sky Reach", "Letter O Circle", "Star Twinkle Hands"],
            "cams": ["ice_wide", "low_wide", "insert:sky", "ice_wide"], "cue": ["FLAP FLAP FLAP!", "", "CIRCLE, TRIANGLE...", "SQUARE AND STAR!"], "cuecol": BLU},
 "Verse": {"whos": [["vanu"], ["aarav"], ["vihaan"], ["himank"]], "clip": ["Letter O Circle", "Collect Object", "Talk With Hands Open", "Stretch Up Tall"],
           "clips2": ["Happy Sway Standing", "Happy Sway Standing", "Happy Sway Standing", "Happy Sway Standing"],
           "cams": ["close:lead", "close:lead", "low_wide", "close:lead"], "cue": ["ROUND AND ROUND", "BIG SNOWBALL!", "1, 2, 3 LINES", "POINTY TOP!"], "cuecol": YEL},
 "Verse2": {"whos": [["buddy"], ALL, ["vanu", "aarav"], ALL], "clip": ["Wipe Circles", "Writeletter Wiggle", "Star Twinkle Hands", "Thumbs Up Bounce"],
            "clips2": ["Happy Sway Standing", "Happy Sway Standing", "Star Twinkle Hands", "Thumbs Up Bounce"],
            "cams": ["close:lead", "ice_wide", "high_wide", "low_wide"], "cue": ["1, 2, 3, 4 SIDES", "HERE AND THERE!", "5 POINTS!", "SO CLEVER!"], "cuecol": PINK},
 "Bridge": {"whos": ALL, "clip": ["Long Breathe and Look Around", "Chicken Wing Flap"], "cams": ["insert:lake", "ice_wide"], "cue": ["ARMS UP... ARMS DOWN...", "SNOW ANGEL!"], "cuecol": GRN},
 "Outro": {"whos": ALL, "clip": ["Big Wave Hello"], "cams": ["ice_wide"], "cue": ["SWISH SWISH! BYE BYE!"], "cuecol": BLU},
 "default": {"clip": "Happy Sway Standing"}}
EXTRA = []
