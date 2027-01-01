import json, datetime
# (title, topic/learning, music style (never used before), new set)
P = [
("Who Ate the Mango?", "snack mystery, sharing", "Afrobeats, 108 BPM, log drum, talking drum, marimba riff", "Mango orchard at sunrise"),
("Freeze Like a Statue!", "freeze dance game", "Amapiano kids groove, 112 BPM, log drum bass, shaker, piano stabs", "Museum of silly statues"),
("Hop on the Cable Car", "vehicles, up and down", "Swiss Alpine yodel folk pop, 118 BPM, accordion, cowbells", "Snowy mountain cable car station"),
("Dino Dig! Brush Brush Brush", "dinosaurs, patience", "Cumbia kids, 100 BPM, guiro, accordion, bass", "Desert dinosaur fossil dig"),
("Brush Brush Two Minutes", "healthy habit: teeth", "Motown soul 60s, 112 BPM, tambourine, horns, girl-group ooh", "Giant smiling tooth castle bathroom"),
("Tiranga Parade Song", "Republic Day 26 Jan, flag colours", "Indian brass band (baaja), 120 BPM, dhol, trumpets, shehnai", "India Gate style parade avenue"),
("Red Light, Green Light, Cross With Me", "road safety", "New Jack Swing kids, 104 BPM, swing beat, synth stabs", "Toy city zebra crossing with traffic cop booth"),
("Catch the Runaway Balloon!", "game: catch it, colours", "Eurodance 90s kids, 126 BPM, piano house, synth lead", "Hot air balloon festival field"),
("Five Little Penguins Slide", "counting down from 5", "Barbershop quartet a cappella + finger snaps, 96 BPM", "Antarctic ice floe with igloo village"),
("Garbage Truck, Stomp and Dump!", "recycling, helpers", "Drum and bass kids, 170 BPM half-time, breakbeat, wobble bass", "Recycling depot with colour bins"),
("Bath Bubble Boogie", "bath routine", "Boogie woogie piano, 128 BPM, rolling left hand, brushes", "Bubble bath in a giant clawfoot tub room"),
("The Floor Is Lava!", "movement game", "Moombahton kids, 108 BPM, bouncy moombah beat, horns", "Volcano island jungle with stepping stones"),
("Ladybug Rescue Squad", "insects, helping", "Celtic jig, 120 BPM 6/8, fiddle, tin whistle, bodhran", "Tiny bug-eye view of a giant garden"),
("Wash Wash Hands Cha Cha", "healthy habit: handwashing", "Cha-cha-cha, 116 BPM, guiro, timbales, piano montuno", "Sparkly soap-bubble school washroom"),
("Big Bro, Little Bro", "siblings, love", "Sunshine pop with stacked harmonies, 104 BPM, 12-string guitar", "Backyard tent and fairy-light garden at dusk"),
("Kite Day! Up Up Up", "Basant/kite festival, wind", "Rajasthani folk pop, 112 BPM, khartal, kamaicha, dholak", "Jaipur-style rooftops with kites"),
("Old MacDonald Had a Robot", "farm twist, animals sounds", "Chiptune 8-bit, 132 BPM, square leads, noise drums", "Futuristic farm with robot barn"),
("Shh! The Baby Is Sleeping", "quiet/loud contrast", "Baroque minuet, 90 BPM 3/4, harpsichord, pizzicato strings", "Royal palace nursery"),
("Doctor Check-Up, One Two Three Sticker!", "brave at doctor", "Kids musical theatre showtune, 112 BPM, piano, brass hits", "Bright children's clinic with fish tank"),
("Shape Hunt in the City", "shapes", "UK garage 2-step kids, 130 BPM, shuffling hats, chopped vox", "Colourful toy city of shape buildings"),
("Rain Rain Puddle Jump", "weather, jumping", "Brazilian samba batucada, 104 BPM, surdo, tamborim, cuica", "Rainy cobbled lane with big puddles and umbrellas"),
("Pirate Pete Lost His Parrot", "search game, left/right", "Balkan brass, 140 BPM, tuba, trumpets, tapan drum", "Pirate cove with shipwreck and treasure caves"),
("Say Please, Say Thank You, Say Sorry", "manners", "Bachata kids, 124 BPM, requinto guitar, guira, bongos", "Cosy bakery cafe"),
("Fire Truck to the Rescue!", "helpers: firefighters", "Rockabilly, 150 BPM, slap bass, twangy guitar, handclaps", "Fire station with pole and big red trucks"),
("Colour Mix Magic", "colour mixing", "K-pop style bubblegum dance pop, 124 BPM, synth bass, chant hooks", "Rainbow paint factory"),
("Lion Dance Drum Beat", "Chinese New Year 6 Feb, counting", "Chinese lion dance percussion pop, 116 BPM, gongs, cymbals, erhu", "Lantern street at night"),
("Sleepy Moon, Say Goodnight", "bedtime wind-down", "Slow lullaby waltz, 66 BPM 3/4, celeste, harp, no drums", "Moonlit sky-boat sailing on clouds"),
("Jump Like a Kangaroo", "animals, actions", "Aussie bush band, 124 BPM, didgeridoo drone, lagerphone, banjo", "Outback red desert with giant red rock"),
("Sharing Is Caring Sandwich", "sharing", "Zydeco, 122 BPM, accordion, rubboard, fiddle", "Riverside boardwalk picnic pier"),
("Alphabet Train, All Aboard!", "ABC", "Steam-train swing skiffle, 130 BPM, washboard, tea-chest bass", "Toy railway through alphabet hills"),
("Dance Like a Robot, Dance Like a Cat", "copy-me moves", "Electro funk 80s, 112 BPM, talkbox, 808, slap bass", "Arcade game room"),
("Veggie Superheroes!", "healthy food", "Superhero orchestral march, 118 BPM, brass, timpani, snare rolls", "Giant veggie patch city"),
("Ice Cream Truck Jingle", "counting money/flavours", "Italo disco kids, 118 BPM, arpeggiated bass, shiny synths", "Seaside promenade with ice cream truck"),
("Stretch Like a Tree (Kids Yoga)", "calm body, breathing", "Indian classical fusion, 80 BPM, sitar, tabla, tanpura", "Misty Himalayan meadow with prayer flags"),
("Zoom Zoom Rocket to the Moon", "countdown 10 to 1", "Future bass kids, 140 BPM half-time, supersaw chords, vocal chops", "Rocket launch pad at night"),
("Ten Little Fireflies", "counting to 10", "Gamelan pop, 100 BPM, bonang, gong, soft kendang", "Night rice terraces with fireflies"),
("Peekaboo Zoo", "animal hide and seek", "Soca kids, 124 BPM, soca drums, horn stabs, whistle", "Safari zoo with giraffe house"),
("Friendship Bracelet", "friends, 14 Feb kindness", "Indie bedroom pop, 96 BPM, soft synth, drum machine, glock", "Craft room with rainbow beads"),
("Mail Carrier Mia", "helpers: post", "Big band swing shout chorus, 140 BPM, saxes, trombones", "Old town post office and postboxes"),
("Tidy Tidy Toy Parade", "tidying", "New Orleans second-line brass, 112 BPM, sousaphone, snare", "Toy shop window display"),
("Stomp Like a T-Rex", "dinosaur moves", "Kids heavy rock 'n' roar (mild metal), 132 BPM, chunky riffs", "Prehistoric valley with volcano"),
("Garba Twirl", "circle dance, colours", "Garba/dandiya folk pop, 116 BPM, dhol, shehnai, dandiya clicks", "Festival courtyard with mirror-work canopies"),
("Where Did My Shoe Go?", "search game, socks/shoes", "Tango kids, 116 BPM, bandoneon, pizzicato, staccato strings", "Giant shoe-shop maze"),
("Bubble Trouble Pop!", "popping game", "Hyperpop kids (gentle), 140 BPM, glittery synths, pitched pops", "Bubble planet"),
("Little Seed, Grow Grow Grow", "plants lifecycle", "West African kora folk, 104 BPM, kora, djembe, balafon", "Greenhouse with giant sunflowers"),
("Honk Honk Tuk-Tuk!", "vehicles, India", "Bollywood retro 70s disco, 122 BPM, strings, wah guitar, tabla", "Busy bazaar street with tuk-tuks"),
("Hiccup Hop!", "silly body song", "Ragtime piano, 112 BPM, stride piano, clarinet", "Old-time theatre stage with curtains"),
("Whale Song Under the Sea", "ocean animals", "Ambient dream pop, 86 BPM, whale-like synths, soft beat", "Coral reef underwater"),
("Dabke Stomp Circle", "teamwork line dance", "Dabke-inspired folk pop, 120 BPM, darbuka, mijwiz-like reed", "Desert oasis with palm trees and tents"),
("Crayon Box Family", "colours + family", "Brazilian forro kids, 116 BPM, zabumba, triangle, accordion", "Giant crayon box art studio"),
("Snowplow Saves the Day", "helpers, winter", "Nordic folk pop, 110 BPM, nyckelharpa, frame drum", "Snowy Scandinavian village"),
("Ants Go Marching Remix", "counting 1-10, PD twist", "Drumline marching cadence, 124 BPM, snares, quads, bass drums", "Ant tunnel underground city"),
("Tooth Fairy's Night Flight", "losing a tooth", "Celtic harp dream folk, 84 BPM, harp, whistle, soft strings", "Moonlit fairy village in a mushroom forest"),
("Monster Under the Bed Is Friendly", "fear to friend", "Spooky-cute swamp blues, 96 BPM, slide guitar, harmonica", "Kids bedroom at night with glowing monster"),
("Rickshaw Race Around the World", "countries, greetings", "Mariachi, 128 BPM, trumpets, vihuela, guitarron", "Round-the-world racetrack with landmarks"),
("Mummy's Birthday Surprise", "family, surprise", "Glam rock stomp 70s, 120 BPM, stomp-clap, glitter guitars", "Living room party with streamers"),
("Opposites Dance: Up Down, Fast Slow", "opposites", "Jersey club kids, 140 BPM, bouncy kick pattern, chopped hey chants", "Split world: day side and night side"),
("Carrot Nose Snowman Builders", "winter building", "Mersey beat 60s Britpop, 136 BPM, jangly guitars, harmonies", "Snowy town park with skating rink"),
("Haircut Time, Snip Snip!", "routine, brave", "Tropical house kids, 110 BPM, marimba plucks, pan flute", "Fun barbershop with rocket chair"),
("Bro Bros Theme Song", "channel theme", "Anthem pop-rock with big hook, 118 BPM", "Bro Bros HQ treehouse studio"),
]
def move(t, idx):
    i = [k for k, x in enumerate(P) if x[0] == t][0]; item = P.pop(i); P.insert(idx, item)
_pin = {6: "Tiranga Parade Song", 28: "Lion Dance Drum Beat", 38: "Kite Day! Up Up Up", 44: "Friendship Bracelet"}
_items = {t: [x for x in P if x[0] == t][0] for t in _pin.values()}
P = [x for x in P if x[0] not in _items]
for idx in sorted(_pin): P.insert(idx, _items[_pin[idx]])
start = datetime.date(2027, 1, 23); out = []
for i, (t, topic, style, set_) in enumerate(P):
    d = start + datetime.timedelta(days=i // 2); slot = "10:00" if i % 2 == 0 else "19:00"
    out.append(dict(n=114 + i, date=d.isoformat(), slot=slot, title=t, topic=topic, style=style, set=set_))
json.dump(out, open("/home/claude/plan/plan2.json", "w"), indent=1)
print(len(out), out[0]["date"], out[-1]["date"], out[-1]["slot"])
