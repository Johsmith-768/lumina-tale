# Lumina Tale (LT1) — handoff index

RO-like multiplayer browser game in ONE HTML file, published as a Claude artifact.
The owner writes Thai → **always reply in Thai**.

## Read in this order (new chat)
1. This file — **Session state** (live version, how the owner works, what is waiting).
2. `handoff/setup.md` — build / i18n / debug server / tests / publish / GitHub.
3. `handoff/history-0.9.83+.md` — the newest releases (one line each; newest at the bottom).
4. Only when needed: `handoff/systems.md` (where systems live), `handoff/wishlist.md` (designed, not built),
   older history: `handoff/history-0.9.50-0.9.82.md`, `handoff/history-0.9.0-0.9.49.md`, `handoff/history-0.8.md`.

## Owner workflow (important)
- "ออกแบบ / ขอภาพ / ทำภาพก่อน / ขอคำแนะนำ" → render mockups with the REAL game code (debug page + Playwright) and send PNGs; do NOT implement.
- "ทำเลย" → implement in master, bump `VER`, append Thai `NEWS` (+English in en.json; set `NEWSN` = number of new lines), build, regressions, publish.
- "ทดสอบหาบั๊กแล้วแก้ไข" → test & fix.
- Replies are read on a phone: lead with the answer, short sections.

## Standing decisions
- Before writing story for chapter 9 and later, read the notes in private/ (only in the project zip, never on GitHub or in the news).
- **ART RULE for everything drawn in the game (owner, 25 Dec 2026: "การออกแบบต่างๆในเกมส์ให้ยึดหลักการนี้"):** monsters, bosses, NPCs, players, gear, cards, icons, props and maps all follow one direction.
  1. Outer edge: one thin black line, the same width for all (monsters: `fOut(fn,0,.9)`; map props may use a dark tone of their own colour, so creatures stay clearest).
  2. Inside: no black lines between parts (arms, armour, fur, cloth). Light and shade separate them; at most a faint seam (30%, what fOut leaves).
  3. Dark lines kept inside only when the line has a job: pupils, brows, mouth, writing.
  4. Gold trims: brown line (#8a5418), not black.
  5. Shade in 3 tones with light from the upper left, tilted poses, parts in front of and behind each other. New work must sit beside existing art and look like one set.
  6. Drafts sent to the owner go through the same outline pass as the game, never the raw drawing.
- Faces have no mouth. Lighting = rim light inside `shade()` (RIMON).
- Online: the Claude artifact plays online only for the owner; the GitHub Pages build (online/index.html with fbshim.js → Firebase) plays online for everyone.
- PvP damage (only in arena map): physical ×0.6 (crit ×1.3 ignores DEF; DEF as ×100/(100+DEF) − VIT/2),
  magic ×0.3 with MDEF×1.5, one hit ≤ 30% target MaxHP, hit = 80+HIT−FLEE (5–95), no EXP loss, lifesteal/autocast cards ×0.5.

## Session state (updated 29 ธ.ค. 2026) — start here in a new chat
- **WHERE WE STOPPED (29 ธ.ค., after v0.99622):** v0.99622 is live and pushed; nothing half done in the code.
  1. **Skill forks, round 1 = the smith line is IN** (src/js/31c_forks.js: FK, FKN numbers, FKSET ready-made sets; page forkUI, banner fkBan in the skill window, fkRow at the job master; me.fk, me.fkr). He asked to try the smith line for real first. Waiting for what he thinks of the feel, then: the other 8 lines, one group at a time (draft doc link in private/story_secret.md, last lines), then 6 stat pairs, then 8 weapon inscriptions. Numbers differ from the draft after measuring (tests/t419_balance.py): wide cart -10 % (draft -20), hold hammer -20 % (draft half), double hammer 70 % each, heavy cannon blast 60 instead of 90, rapid cannon 37 % a shot (draft 30). To add a line: skills in FK, sets in FKSET (FKSET is for the smith line only now: give it a line key then), pictures in fkPic.
  2. **Phone log of v0.99621 is still to come.** Look at `win` {window: [s, hitches]} and `sharp`, compare with tests/data/phone_perf_99620.txt (27 hitches/min, 192 of 279 with a window open, sharpness 85 %). Not proven on his phone yet: bhWin() and the stepped rainbow edge of +10.
  3. Not asked yet: how the new world map feels on his phone (smooth? easy to read?).
  4. Offered, not ordered: map round 2 + the rope legend (Lv 14+) in the game; pictures of the seven / of the wind-bell pole. Story decisions and holds: private/story_secret.md (the notebook doc is at v0.15).
- Known test failures that are older than v0.99619: t336, t337, t396 (2 lines), t399 (4 lines).
- Quick build: `bash tools/bld.sh | tail -1; cat i18n/missing.txt; bash tools/nc.sh /tmp/i18n/out.html` (needs the /tmp set-up in handoff/setup.md). The map picture tools are in private/map/ (bake.py, terrain7.py).
- **Goal of the game (owner, 28 ธ.ค. 2026):** "เพชรเม็ดงาม ที่แม้หายากแต่เมื่อเจอแล้ววางไม่ลง" — made for die-hard fans who miss the old days, a world to rest in, away from the real one. So: warm, easy to read, calm, crafted; no pressure to log in, no noise. Quality rounds: 1 clear view (v0.99611 done) → 2 sound (v0.99612: town, forest, peak; other maps next if the owner likes it; v0.99613 night music, v0.99614 day music + classic choice, v0.99615 desert mushwood icecastle; v0.99616 canyon volcano abyss; v0.99617 dungeon cathedral starfall mfactory towers arena = every map (tower2-4: tower tune with the background of icecastle/volcano/starfall); phone log came 28 ธ.ค.: fine (GM > record smoothness; the log has a line 'snd'); to add a map: two mp3 in src/snd, its id in PSN1 (38zzg) and its length in NGMS (38zzh)) → 3 fight feel (firm but soft, little shake or flash).
- **World map (v0.99618, src/js/38zzi_world_map.js, pictures src/map/, baked by mockups/map/bake.py):** tap the round map / N / menu; places open when visited, neighbours are shadows with level, the rest clouds; existing characters start with what their level reaches. A new map needs an entry in WMP (and WML from its bands). Only released places may be in the pictures or the code. A changed picture gets a new number (land-2.webp) because phones keep them. **Item pictures** are kept over releases under ICH (tools/build.py, list ICF): a new js file that draws item icons must be added to ICF.
- **Owner phone log 0.99617 (28 ธ.ค.):** sounds fine (0 failed, avg 55 FPS); the hold on new things is over.
- Artifact files since v0.99612: index.html (dist.html) + snd/*.mp3 (from src/snd; a republish keeps them, send them again only when one changes). A changed sound gets a new number in its file name (town_d-2.mp3) and in 38zzg.
- Version numbering (owner 20 ธ.ค.): after v0.9.92 the next releases are v0.9.921, v0.9.922, v0.9.923 … (one step per "ทำเลย"). VER is display-only (string compare in tests still works: '0.9.921'>'0.9.92'). Script names tools/apply_09921.py etc.
- Live: v0.99622, artifact version `1798521651-97a8`. GitHub Johsmith-768/lumina-tale (push on every "ทำเลย"; repo holds online index.html, src/, tools/, tests/, HANDOFF.md, handoff/).
- Firebase: database.rules.json of v0.9.9917 was published by the owner on 25 Dec 2026; guild on the real database waits for the owner's check (wishlist 37b).
- **Version numbers (owner, 24 ธ.ค.):** the version after 0.9.991 is **0.9.9910**, then 0.9.9911, 0.9.9912 … (+1 on the last number). Do not go to 0.9.992 or 1.0 unless the owner says so.
- Source of truth = `src/` (page/*.html, js/*.js, data/*.json, order.txt). Patches: tools/apply_09XX.py via tools/srcpatch.py (`rep(old,new,n)`, `done()` rebuilds index.html). Never restore src from a snapshot after adding files.
- Online build: copy i18n output to dist.html, then `cd online && python3 build.py` → online/index.html (small, includes fbshim.js) + online/js/game-VER.js, en-VER.js (since v0.9.9940; ship.sh keeps the last 4) → GitHub. The artifact gets dist.html (publish_files), not online/index.html.
- NOTE: HANDOFF was split into handoff/*.md on 22 ธ.ค. 2026 (nothing removed; only headings moved). Release lines now go to the end of handoff/history-0.9.83+.md (tools/ship.sh does it).
- Owner workflow: "ขอคำแนะนำ/คำถาม/ขอภาพ/ออกแบบ/gif" = advise or mock up with real game code and wait; "ทำเลย/ทำต่อ/เลข" = implement, test, publish, push, HANDOFF line, zip. Short Thai replies for phone. Original designs only.
- Waiting on owner: (1) check Firebase Rules in the console (not test mode) — offer to write safe rules; (2) wishlist picks (handoff/wishlist.md: 14 MMO plan, 15 guardian↔Templar, 16 ideas of 22 ธ.ค.); (3) อสนีกาฬ leftovers: party help + shout DONE v0.9.937; lightning auras designed, 3 power-burst ones saved by the owner → wishlist 19 (not built). (4) Phone frame-rate feedback on the new character look (asked 22 ธ.ค., no answer yet).
- Owner 22 ธ.ค.: not convenient to use Firebase now → pick work that needs no console/rules changes. Friend mail (mail phase 2) is parked in wishlist 17. ตะเกียงดวงใจลูมินา built in v0.9.937.
- Saved for later 23 ธ.ค. (owner "เก็บเข้ารายการก่อน"): new map ขอบฟ้ามหาสมุทร, fully designed (map, 12 predators, serpent shadow, danger rules, drops, rounds) in handoff/wishlist.md item 21. Not in the game. Art: handoff/drafts/cloudland_draft.js → skysea_draft.js → skyhunt_draft.js, pictures with skyhunt_shot.py. Start on ทำเลย; ask only for the death option if the owner does not name it (ก recommended). **Newer version (24 ธ.ค., also saved for later): wishlist item 44, three zones from gentle to fierce, art in handoff/drafts/skywind_draft.js.**
- จอมยุทธ (2nd job, v0.9.938) is in; ยาวิเศษ for testing are in (v0.9.939, GM/owner only); 3rd job ปรมาจารย์กระบี่ `jm` is in (v0.9.940; กระบี่อสนีสวรรค์ raised from the owner's table 140% to 200% per จังหวะ, told the owner). จอมยุทธ's ultimate was raised from the 1,200% on the owner's table to 1,500% after measuring (told the owner).
- Character look v2 (v0.9.935): rounds 1–2 done (NPC outfits v0.9.936; the arena guard keeps the knight look on purpose). Round 3 (hands, cleric mace, boots) done in v0.9.937. AI NPC idea (talk to Lumi via the artifact `sample` capability, Claude version only) was advised, owner has not picked.
- New chat: GitHub has src/tools/tests/handoff but NOT mockups/ or private/ — private/ is only in the project zip (lumina-tale-v0.99622.zip, sent to the owner 29 ธ.ค.), mockups/ only in lumina-tale-mockups.zip (since v0.99616; send it again with tools/zip_mockups.sh when there are new pictures worth keeping). Ask the owner to attach it if mockup art/drafts are needed. Debug/test helpers live in tools/ (mkdbg.py, up.sh, h.py, fuzz.py copies → /tmp).
- **Trade book (v0.9.9918, src/js/38zl_ledger.js, rules by tools/mk_rules_v09918.py; tests t361 + tests/trade_rules_test.js):** TL.on 1 = records at the server, 0 = old way. Owner must paste the new rules (told him 25 ธ.ค.; the game works without them, records/server bans/growth list start only after).
- **Serial numbers + consignment market (v0.9.9919: src/js/38zm_serial.js, 38zn_market.js; rules tools/mk_rules_v09919.py; tests t362, tests/market_rules_test.js):** x.sn on gear +7 up / with a card / from a boss; uniq/<sn> has one owner; SN.on 1 only with the new rules. Market mkt/<uid>_0..9, purse, mbuy, msold; whole lots only; steps are kept in me.mkp. The owner must paste the rules ONCE for 9918 + 9919 together (told 25 ธ.ค.). Not in the Claude artifact (no Firebase there). Next in his order: guild round 2 (55), then king/castle (56); a content round (story chapter 9 or a new map) was suggested in between.
- Tests with the fake database: jumping around the map marks players as suspicious (SUS), which blocks shops; clear SUS in tests. rt.sh stops at 150 s, t361/t362 need up to 280 s, one at a time.
- **Guild round 2 (v0.9.9920: src/js/38zo_guild2.js; rules tools/mk_rules_v09920.py, which runs the 9918 and 9919 steps first; tests t363, tests/guild2_rules_test.js):** guild level 1-10 (guilds/<g>/x grows only with a member's points; seats 20-40, storage 30-120), weekly work gwk (Monday 00:00 Bangkok) with a chest, storage gst + money gbank + log glog + day counts gtake, open steps in me.gsp. The owner pastes one rules file for 9918-9920 (told 25 ธ.ค.); without it the guild stays as in round 1. Next: castle + army, then land taking, then king (56, 35); a content round was suggested in between.
