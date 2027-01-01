import json
CAST = '''{"himank": [-1.7, -1.1, 12, "Happy Sway Standing"], "aarav": [-0.85, -1.35, 6, "Happy Sway Standing"], "vanu": [0.0, -1.5, 0, "Happy Sway Standing"],
        "vihaan": [0.85, -1.35, -6, "Happy Sway Standing"], "buddy": [1.7, -1.1, -12, "Happy Sway Standing"]}'''
HEAD = '''OUT = "/mnt/user-data/outputs/song{n}"; LINES = OUT + "/lines.json"; MIX = OUT + "/audio_full.wav"; VOX = OUT + "/vox16.wav"
SET = "{set}"; TITLE = "{title}"; SUB = "Bro Bros"; NEXT = "{nxt}"
CAST = {cast}
INTRO_CAM = "{w}"; INTRO_CLIP = "{ic}"; OUTRO_CAM = "{w}"
YEL, BLU, PINK, RED, GRN = [255, 220, 120], [120, 170, 255], [240, 150, 200], [255, 120, 110], [150, 235, 140]
ALL = ["vanu", "aarav", "vihaan", "himank", "buddy"]
SECT = {sect}
EXTRA = []
'''
AM, PM = "New song tonight at 7 PM!", "New song tomorrow at 10 AM!"
S = {}
S[102] = ("buildsite", "TAP TAP! BUSY BUILDERS", AM, "build_wide", "Hammer Bang", '''{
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
 "default": {"clip": "Happy Sway Standing"}}''')
S[103] = ("sunflower", "HIDE AND SEEK IN THE MAZE!", PM, "sun_wide", "Peekaboo Hands", '''{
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
 "default": {"clip": "Happy Sway Standing"}}''')
S[104] = ("circus", "A TO Z ANIMAL PARADE", AM, "circus_wide", "Heavy Stomp March", '''{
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
 "default": {"clip": "Happy Sway Standing"}}''')
S[106] = ("cloudland", "BIG FEELINGS SONG", AM, "cloud_wide", "Listening Gesture", '''{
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
 "default": {"clip": "Happy Sway Standing"}}''')
S[107] = ("icelake", "SNOW ANGEL SHAPES", PM, "ice_wide", "Snowflake Twirl Hands", '''{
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
 "default": {"clip": "Happy Sway Standing"}}''')
S[109] = ("duckpond", "FIVE LITTLE DUCKS GO SPLASH", AM, "pond_wide", "Chicken Wing Flap", '''{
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
 "default": {"clip": "Happy Sway Standing"}}''')
S[112] = ("robotfactory", "TIDY UP, ROBOT HELPER!", AM, "factory_wide", "Robot Freeze", '''{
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
 "default": {"clip": "Happy Sway Standing"}}''')
S[113] = ("townsquare", "THANK YOU SONG", PM, "town_wide", "Joyful Dance With Hand Sway", '''{
 "Intro": {"whos": ALL, "clip": "Joyful Dance With Hand Sway", "clips2": "Joyful Dance With Hand Sway", "cams": ["town_wide"], "cue": ["LA LA LA!"], "cuecol": YEL},
 "Chorus": {"whos": ALL, "clip": ["Big Heart Gesture", "Heart Hands Sway", "Stand Clap and Sit Down", "Cheer with Both Hands Up"],
            "cams": ["town_wide", "low_wide", "high_wide", "town_wide"], "cue": ["THANK YOU!", "LOVE YOU SHARE!", "CLAP CLAP!", "EVERYWHERE!"], "cuecol": PINK},
 "Verse": {"whos": [["vanu"], ["aarav"], ["vihaan"], ["himank"]], "clip": ["Thank You Bow Hug", "Big Hug Squeeze", "Formal Bow", "Big Wave Hello"],
           "clips2": ["Happy Sway Standing", "Happy Sway Standing", "Happy Sway Standing", "Happy Sway Standing"],
           "cams": ["close:lead", "close:lead", "insert:shops", "low_wide"], "cue": ["MUMMY! PAPA!", "DADI! DADA!", "TEACHER!", "FRIENDS!"], "cuecol": YEL},
 "Verse2": {"whos": [["buddy"], ["vanu"], ["aarav", "vihaan"], ALL], "clip": ["Gentlemans Bow", "Steering Wheel Drive", "Female Stand Pick Fruit Basket", "Thumbs Up Bounce"],
            "clips2": ["Happy Sway Standing", "Happy Sway Standing", "Happy Sway Standing", "Thumbs Up Bounce"],
            "cams": ["insert:shops", "insert:bus", "close:lead", "town_wide"], "cue": ["DOCTOR! COOK!", "BUS DRIVER!", "FARMER!", "FEELS SO GOOD!"], "cuecol": GRN},
 "Bridge": {"whos": ALL, "clip": ["Big Heart Gesture", "Victory Cheer"], "cams": ["low_wide", "town_wide"], "cue": ["THANK YOU FOR SINGING!", "EVERY DAY!"], "cuecol": PINK},
 "Outro": {"whos": ALL, "clip": ["Big Wave Hello"], "cams": ["town_wide"], "cue": ["THANK YOU! BYE BYE!"], "cuecol": YEL},
 "default": {"clip": "Happy Sway Standing"}}''')
import re
ks = set(json.load(open("/home/claude/lib/lib_index.json"))["clips"])
for n, (st, ti, nx, w, ic, sect) in S.items():
    nx = AM if n in (102, 104, 106, 112) else PM
    open(f"/home/claude/song/specs/spec_song{n}.py", "w").write(HEAD.format(n=n, set=st, title=ti, nxt=nx, cast=CAST, w=w, ic=ic, sect=sect))
    for m in set(re.findall(r'"([A-Z][a-z]+(?: [A-Za-z0-9]+)+)"', sect)):
        if m.lower().replace(" ", "") not in ks: print(n, "MISSING", m)
