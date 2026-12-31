OUT = "/mnt/user-data/outputs/song111"; LINES = OUT + "/lines.json"; MIX = OUT + "/audio_full.wav"; VOX = OUT + "/vox16.wav"
SET = "freeze"; TITLE = "PAJAMA PARTY FREEZE!"; SUB = "Bro Bros"; NEXT = "New song tomorrow at 10 AM!"
CAST = {"himank": [-1.7, -1.1, 12, "Happy Sway Standing"], "aarav": [-0.85, -1.35, 6, "Happy Sway Standing"], "vanu": [0.0, -1.5, 0, "Happy Sway Standing"],
        "vihaan": [0.85, -1.35, -6, "Happy Sway Standing"], "buddy": [1.7, -1.1, -12, "Happy Sway Standing"]}
INTRO_CAM = "freeze_wide"; INTRO_CLIP = "Cat Stretch Yawn"; OUTRO_CAM = "freeze_wide"
YEL, BLU, PINK, RED, GRN = [255, 220, 120], [120, 170, 255], [240, 150, 200], [255, 120, 110], [150, 235, 140]
ALL = ["vanu", "aarav", "vihaan", "himank", "buddy"]
SECT = {
 "Intro": {"whos": ALL, "clip": "Cat Stretch Yawn", "clips2": "Cat Stretch Yawn", "cams": ["freeze_wide"], "cue": ["PAJAMA PARTY!"], "cuecol": PINK},
 "Chorus": {"whos": ALL, "clip": ["Shake It Off Dance", "Funny Dancing 03", "Robot Freeze", "Groovy Walk"],
            "cams": ["freeze_wide", "low_wide", "insert:sign", "high_wide"], "cue": ["WIGGLE AND SHAKE!", "WIDE AWAKE!", "FREEZE!", "IF YOU PLEASE!"], "cuecol": PINK},
 "Verse": {"whos": [["vanu"], ["aarav"], ["vihaan"], ALL], "clip": ["Funky Walk", "Peekaboo Hands", "Rightward Spin", "Moon Bounce Hop"],
           "clips2": ["Happy Sway Standing", "Happy Sway Standing", "Happy Sway Standing", "Moon Bounce Hop"],
           "cams": ["close:lead", "close:lead", "low_wide", "freeze_wide"], "cue": ["SLIDE SLIDE SLIDE!", "HIDE HIDE HIDE!", "SPIN TEDDY!", "BOUNCE BOUNCE!"], "cuecol": YEL},
 "Verse2": {"whos": [ALL, ALL, ALL, ALL], "clip": ["Waltz Sway Turn", "Tiptoe Shh", "Stretch Up Tall", "Big Hug Squeeze"],
            "cams": ["freeze_wide", "low_wide", "high_wide", "freeze_wide"], "cue": ["SWAY SWAY SWAY", "TINY STEPS", "BIG YAWN!", "CUDDLE TEDDY"], "cuecol": BLU},
 "Bridge": {"whos": ALL, "clip": ["Shh Tiptoe Sneak", "Sleep Normally"], "cams": ["high_wide", "freeze_wide"], "cue": ["SHH... SHH...", "COSY AND WARM"], "cuecol": BLU},
 "Outro": {"whos": ALL, "clip": ["Big Wave Hello"], "cams": ["freeze_wide"], "cue": ["GOODNIGHT! BYE BYE!"], "cuecol": PINK},
 "default": {"clip": "Happy Sway Standing"}}
EXTRA = []
