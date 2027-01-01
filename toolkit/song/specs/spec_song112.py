OUT = "/mnt/user-data/outputs/song112"; LINES = OUT + "/lines.json"; MIX = OUT + "/audio_full.wav"; VOX = OUT + "/vox16.wav"
SET = "robotfactory"; TITLE = "TIDY UP, ROBOT HELPER!"; SUB = "Bro Bros"; NEXT = "New song tonight at 7 PM!"
CAST = {"himank": [-1.7, -1.1, 12, "Happy Sway Standing"], "aarav": [-0.85, -1.35, 6, "Happy Sway Standing"], "vanu": [0.0, -1.5, 0, "Happy Sway Standing"],
        "vihaan": [0.85, -1.35, -6, "Happy Sway Standing"], "buddy": [1.7, -1.1, -12, "Happy Sway Standing"]}
INTRO_CAM = "factory_wide"; INTRO_CLIP = "Robot Freeze"; OUTRO_CAM = "factory_wide"
YEL, BLU, PINK, RED, GRN = [255, 220, 120], [120, 170, 255], [240, 150, 200], [255, 120, 110], [150, 235, 140]
ALL = ["vanu", "aarav", "vihaan", "himank", "buddy"]
SECT = {
 "Intro": {"whos": ALL, "clip": "Robot Freeze", "clips2": "Robot Freeze", "cams": ["factory_wide"], "cue": ["ACTIVATE!"], "cuecol": BLU},
 "Chorus": {"whos": ALL, "clip": ["Robot Tidy Walk", "Collect Object", "Toy Toss Basket", "Thumbs Up Bounce"],
            "cams": ["factory_wide", "insert:belt", "insert:toybox", "high_wide"], "cue": ["BEEP BOOP!", "MAKE A PILE!", "IN THE BOX!", "DO IT YOURSELF!"], "cuecol": BLU},
 "Verse": {"whos": [ALL, ["aarav"], ["vihaan"], ["vanu"]], "clip": ["Wiggle Sky Reach", "Collect Object", "Look Left Right", "Count and Search"],
           "clips2": ["Robot Freeze", "Happy Sway Standing", "Happy Sway Standing", "Happy Sway Standing"],
           "cams": ["factory_wide", "close:lead", "low_wide", "close:lead"], "cue": ["UP AND DOWN!", "CAR, TEDDY, CROWN!", "SCAN THE FLOOR!", "ONE MORE!"], "cuecol": YEL},
 "Verse2": {"whos": [["himank"], ["buddy"], ALL, ALL], "clip": ["Collect Object", "Toy Toss Basket", "Toy Toss Basket", "Clean Hooray Jump"],
            "clips2": ["Happy Sway Standing", "Happy Sway Standing", "Happy Sway Standing", "Clean Hooray Jump"],
            "cams": ["insert:belt", "close:lead", "insert:toybox", "factory_wide"], "cue": ["CLICK CLICK CLICK!", "QUICK QUICK QUICK!", "IN THE BIN!", "SO CLEAN!"], "cuecol": GRN},
 "Bridge": {"whos": ALL, "clip": ["Robot Freeze", "Victory Cheer"], "cams": ["low_wide", "high_wide"], "cue": ["SCANNING...", "TIDIEST ROOM!"], "cuecol": RED},
 "Outro": {"whos": ALL, "clip": ["Big Wave Hello"], "cams": ["factory_wide"], "cue": ["BEEP BOOP! BYE BYE!"], "cuecol": BLU},
 "default": {"clip": "Happy Sway Standing"}}
EXTRA = []
