# Bro Bros Fun: 60-song month (24 Dec 2026 - 22 Jan 2027), slots 10:00 + 19:00 IST
## RESTORED 31 Dec 16:45 after cloud workspace was replaced (all of /home/claude lost)
- Restored from bross/toolkit (22 Nov backup) + uploads copies (sets_*, propkit, props_song90-93) ; build9 patched to import all sets_*.py
- lib rebuilt by lib/make_lib.py (BASE song110.blend; tex from outputs/song110/tex) from all outputs song blends
- Rewritten: work/prep.py fixintro.py build.sh ship.sh fin.sh, tools/thumb.py; font Fredoka from google/fonts
- Specs/props 54-110 LOST (built blends are on Mac + outputs). New specs 111-113 written.
- TODO: back up /home/claude/{eng2,song,tools,work,lib/lib_index.json,lib/make_lib.py} into bross/toolkit after each change.
## Scheduling (Metricool blogId 7552626, Asia/Kolkata; YT madeForKids FILM_ANIMATION AI false; IG REEL showReelOnFeed AI false)
- AM slot: IG 10:00, YT 14:00, Short 14:05. PM slot: YT+IG 19:00, Short 19:05. Files -> bross songs/<date>/songN_<slug>.mp4, _short, _reel, _thumb.jpg
- Scheduled through 16 Jan 14:05 (song 100 AM 16 Jan). 16 Jan 19:00 EMPTY (needs Suno song after 8 Jan reset); song 75 lullaby too.
## Slots for built songs (on Mac queue; render HUNG at song103 frame 1984 since 30 Dec 22:42, user must restart daemon)
- 102 17 Jan AM (re-render with camfix insert:house), 103 17 Jan 19:00, 104 18 Jan AM, 105 18 Jan 19:00, 106 19 Jan AM, 107 19 Jan 19:00,
  108 20 Jan AM, 109 20 Jan 19:00, 110 21 Jan AM, 111 21 Jan 19:00, 112 22 Jan AM, 113 22 Jan 19:00
- Titles: 102 Tap Tap Busy Builders, 103 Hide and Seek in the Maze!, 104 A to Z Animal Parade, 105 Ants Stole My Sandwich!, 106 Big Feelings Song,
  107 Snow Angel Shapes, 108 Ready Steady GO! Sports Day, 109 Five Little Ducks Go Splash, 110 Planet Hop, 111 Pajama Party Freeze!, 112 Tidy Up Robot Helper!, 113 Thank You Song
## Mac: ~/Downloads/.bbf ; fetch1.sh N, unpack1.sh N, camfix.json per song, daemon.sh renders queue.txt
- restart: cd ~/Downloads/.bbf && pkill -f daemon.sh; pkill -x Blender; sleep 2; nohup caffeinate -dims bash daemon.sh > /dev/null 2>&1 &
- collect: mkdir -p upNc && (cd songN && tar cf - frames_sd | split -b 30m - ../upNc/frN_) ; stage 4-5 parts per call; cat > uploads/.../frN.tar ; fin.sh
- 17:25 31 Dec: WORKSPACE RESTORED (see top). 111 (Pajama Party Freeze, freeze set), 112 (Tidy Up Robot, playroom), 113 (Thank You, grandma) BUILT+shipped+unpacked+queued. ALL 60 songs built. Mac .bbf had lost daemon.sh + unpack1.sh (recreated, tex_stock/ added). Toolkit backed up to bross main 9769268. Render still HUNG at 103/1984.
- 13:40 1 Jan: USER asked: every song a NEW unique set + new music, never-heard, trending; redesign 8 reused-set songs (yes) + plan another 60 songs (23 Jan-21 Feb) after Suno reset 8 Jan.
  NEW SETS eng2/sets_new8.py: buildsite(102) sunflower(103) circus(104) cloudland(106) icelake(107) duckpond(109) robotfactory(112) townsquare(113). Specs via song/mkspec_newsets.py.
  All 8 rebuilt + shipped (branches ship102..113). Mac: old dirs moved to .bbf/done/oldsetN, old inbox parts to inbox/old_parts.
  Mac unpacked 102, 103 new. 104,106,107,109,112,113 fetch INCOMPLETE (Mac dropped) -> loop: fetch1.sh N (80s chunks) until md5 ok, then unpack1.sh N.
  Render still HUNG (daemon not restarted by user). Toolkit backed up bross main 45143ef.
  USED SETS so far (never reuse for new songs): see toolkit/eng2/sets_*.py list + new8 + picnic sports planet freeze.
- 14:25 1 Jan: all 8 new-set songs unpacked on Mac (102,103,104,106,107,109,112,113). Queue ready: 102-113. Render still HUNG (user must restart daemon). VM background jobs die: drive Mac with foreground calls (fetchall.sh N.. in 165s chunks).
  60-song plan: /home/claude/plan/plan2.json (114-173, 23 Jan-21 Feb), doc https://claude.ai/artifact/JYPado7K9pUyZ9J5Tjtoft. NEXT: write lyrics + Suno style per song (q6.json) before 8 Jan; design each new set as the song is built.
