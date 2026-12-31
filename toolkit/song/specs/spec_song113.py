OUT = "/mnt/user-data/outputs/song113"; LINES = OUT + "/lines.json"; MIX = OUT + "/audio_full.wav"; VOX = OUT + "/vox16.wav"
SET = "grandma"; TITLE = "THANK YOU SONG"; SUB = "Bro Bros"; NEXT = "Thank you for watching Bro Bros Fun!"
CAST = {"himank": [-1.7, -1.1, 12, "Happy Sway Standing"], "aarav": [-0.85, -1.35, 6, "Happy Sway Standing"], "vanu": [0.0, -1.5, 0, "Happy Sway Standing"],
        "vihaan": [0.85, -1.35, -6, "Happy Sway Standing"], "buddy": [1.7, -1.1, -12, "Happy Sway Standing"]}
INTRO_CAM = "grandma_wide"; INTRO_CLIP = "Joyful Dance With Hand Sway"; OUTRO_CAM = "grandma_wide"
YEL, BLU, PINK, RED, GRN = [255, 220, 120], [120, 170, 255], [240, 150, 200], [255, 120, 110], [150, 235, 140]
ALL = ["vanu", "aarav", "vihaan", "himank", "buddy"]
SECT = {
 "Intro": {"whos": ALL, "clip": "Joyful Dance With Hand Sway", "clips2": "Joyful Dance With Hand Sway", "cams": ["grandma_wide"], "cue": ["LA LA LA!"], "cuecol": YEL},
 "Chorus": {"whos": ALL, "clip": ["Big Heart Gesture", "Heart Hands Sway", "Stand Clap and Sit Down", "Cheer with Both Hands Up"],
            "cams": ["grandma_wide", "low_wide", "high_wide", "grandma_wide"], "cue": ["THANK YOU!", "LOVE YOU SHARE!", "CLAP CLAP!", "EVERYWHERE!"], "cuecol": PINK},
 "Verse": {"whos": [["vanu"], ["aarav"], ["vihaan"], ["himank"]], "clip": ["Thank You Bow Hug", "Big Hug Squeeze", "Formal Bow", "Big Wave Hello"],
           "clips2": ["Happy Sway Standing", "Happy Sway Standing", "Happy Sway Standing", "Happy Sway Standing"],
           "cams": ["close:lead", "insert:window", "close:lead", "low_wide"], "cue": ["MUMMY! PAPA!", "DADI! DADA!", "TEACHER!", "FRIENDS!"], "cuecol": YEL},
 "Verse2": {"whos": [["buddy"], ["vanu"], ["aarav", "vihaan"], ALL], "clip": ["Gentlemans Bow", "Steering Wheel Drive", "Female Stand Pick Fruit Basket", "Thumbs Up Bounce"],
            "clips2": ["Happy Sway Standing", "Happy Sway Standing", "Happy Sway Standing", "Thumbs Up Bounce"],
            "cams": ["close:lead", "close:lead", "insert:veg", "grandma_wide"], "cue": ["DOCTOR! COOK!", "BUS DRIVER!", "FARMER!", "FEELS SO GOOD!"], "cuecol": GRN},
 "Bridge": {"whos": ALL, "clip": ["Big Heart Gesture", "Victory Cheer"], "cams": ["low_wide", "grandma_wide"], "cue": ["THANK YOU FOR SINGING!", "EVERY DAY!"], "cuecol": PINK},
 "Outro": {"whos": ALL, "clip": ["Big Wave Hello"], "cams": ["grandma_wide"], "cue": ["THANK YOU! BYE BYE!"], "cuecol": YEL},
 "default": {"clip": "Happy Sway Standing"}}
EXTRA = []
