OUT = "/mnt/user-data/outputs/song106"; LINES = OUT + "/lines.json"; MIX = OUT + "/audio_full.wav"; VOX = OUT + "/vox16.wav"
SET = "cloudland"; TITLE = "BIG FEELINGS SONG"; SUB = "Bro Bros"; NEXT = "New song tonight at 7 PM!"
CAST = {"himank": [-1.7, -1.1, 12, "Happy Sway Standing"], "aarav": [-0.85, -1.35, 6, "Happy Sway Standing"], "vanu": [0.0, -1.5, 0, "Happy Sway Standing"],
        "vihaan": [0.85, -1.35, -6, "Happy Sway Standing"], "buddy": [1.7, -1.1, -12, "Happy Sway Standing"]}
INTRO_CAM = "cloud_wide"; INTRO_CLIP = "Listening Gesture"; OUTRO_CAM = "cloud_wide"
YEL, BLU, PINK, RED, GRN = [255, 220, 120], [120, 170, 255], [240, 150, 200], [255, 120, 110], [150, 235, 140]
ALL = ["vanu", "aarav", "vihaan", "himank", "buddy"]
SECT = {
 "Intro": {"whos": ["vanu"], "clip": "Listening Gesture", "clips2": "Happy Sway Standing", "cams": ["cloud_wide"], "cue": ["HOW DO YOU FEEL?"], "cuecol": PINK},
 "Chorus": {"whos": ALL, "clip": ["Happy Sway Standing", "Thumbs Up Bounce", "Long Breathe and Look Around", "Heart Hands Sway"],
            "cams": ["cloud_wide", "low_wide", "high_wide", "insert:rainbow"], "cue": ["HAPPY, SAD, ANGRY, CALM", "I'M OKAY!", "BREATHE IN... OUT...", "COME AND GO"], "cuecol": YEL},
 "Verse": {"whos": [["vanu"], ["aarav"], ["vihaan", "himank"], ALL], "clip": ["Joyful Dance With Hand Sway", "Shrug", "Big Hug Squeeze", "Heart Hands Sway"],
           "clips2": ["Happy Sway Standing", "Happy Sway Standing", "Big Hug Squeeze", "Happy Sway Standing"],
           "cams": ["close:lead", "close:lead", "low_wide", "cloud_wide"], "cue": ["HAPPY!", "SAD...", "A BIG HUG", "WARM AND SNUG"], "cuecol": BLU},
 "Verse2": {"whos": [["buddy"], ALL, ["vanu"], ALL], "clip": ["Angry Ground Stomp", "Stand Clap and Sit Down", "Blow It Better", "Thumbs Up Bounce"],
            "clips2": ["Happy Sway Standing", "Happy Sway Standing", "Happy Sway Standing", "Thumbs Up Bounce"],
            "cams": ["close:lead", "cloud_wide", "close:lead", "low_wide"], "cue": ["STOMP STOMP!", "1, 2, 3, 4, 5", "SMELL... BLOW!", "I CAN HANDLE IT!"], "cuecol": RED},
 "Bridge": {"whos": ALL, "clip": ["Long Breathe and Look Around", "Heart Hands Sway"], "cams": ["high_wide", "insert:rainbow"], "cue": ["IN... AND OUT...", "CALM"], "cuecol": GRN},
 "Outro": {"whos": ALL, "clip": ["Big Wave Hello"], "cams": ["cloud_wide"], "cue": ["I'M OKAY! BYE BYE!"], "cuecol": PINK},
 "default": {"clip": "Happy Sway Standing"}}
EXTRA = []
