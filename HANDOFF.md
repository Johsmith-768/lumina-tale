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
- Faces have no mouth. Lighting = rim light inside `shade()` (RIMON).
- Online: the Claude artifact plays online only for the owner; the GitHub Pages build (online/index.html with fbshim.js → Firebase) plays online for everyone.
- PvP damage (only in arena map): physical ×0.6 (crit ×1.3 ignores DEF; DEF as ×100/(100+DEF) − VIT/2),
  magic ×0.3 with MDEF×1.5, one hit ≤ 30% target MaxHP, hit = 80+HIT−FLEE (5–95), no EXP loss, lifesteal/autocast cards ×0.5.

## Session state (updated 22 ธ.ค. 2026) — start here in a new chat
- Version numbering (owner 20 ธ.ค.): after v0.9.92 the next releases are v0.9.921, v0.9.922, v0.9.923 … (one step per "ทำเลย"). VER is display-only (string compare in tests still works: '0.9.921'>'0.9.92'). Script names tools/apply_09921.py etc.
- Live: v0.9.9918, artifact version `1798178102-6f07`. GitHub Johsmith-768/lumina-tale (push on every "ทำเลย"; repo holds online index.html, src/, tools/, tests/, HANDOFF.md, handoff/).
- Firebase: database.rules.json of v0.9.9917 was published by the owner on 25 Dec 2026; guild on the real database waits for the owner's check (wishlist 37b).
- **Version numbers (owner, 24 ธ.ค.):** the version after 0.9.991 is **0.9.9910**, then 0.9.9911, 0.9.9912 … (+1 on the last number). Do not go to 0.9.992 or 1.0 unless the owner says so.
- Source of truth = `src/` (page/*.html, js/*.js, data/*.json, order.txt). Patches: tools/apply_09XX.py via tools/srcpatch.py (`rep(old,new,n)`, `done()` rebuilds index.html). Never restore src from a snapshot after adding files.
- Online build: copy i18n output to dist.html, then `cd online && python3 build.py` → online/index.html (includes fbshim.js) → GitHub. The artifact gets dist.html (publish_files), not online/index.html.
- NOTE: HANDOFF was split into handoff/*.md on 22 ธ.ค. 2026 (nothing removed; only headings moved). Release lines now go to the end of handoff/history-0.9.83+.md (tools/ship.sh does it).
- Owner workflow: "ขอคำแนะนำ/คำถาม/ขอภาพ/ออกแบบ/gif" = advise or mock up with real game code and wait; "ทำเลย/ทำต่อ/เลข" = implement, test, publish, push, HANDOFF line, zip. Short Thai replies for phone. Original designs only.
- Waiting on owner: (1) check Firebase Rules in the console (not test mode) — offer to write safe rules; (2) wishlist picks (handoff/wishlist.md: 14 MMO plan, 15 guardian↔Templar, 16 ideas of 22 ธ.ค.); (3) อสนีกาฬ leftovers: party help + shout DONE v0.9.937; lightning auras designed, 3 power-burst ones saved by the owner → wishlist 19 (not built). (4) Phone frame-rate feedback on the new character look (asked 22 ธ.ค., no answer yet).
- Owner 22 ธ.ค.: not convenient to use Firebase now → pick work that needs no console/rules changes. Friend mail (mail phase 2) is parked in wishlist 17. ตะเกียงดวงใจลูมินา built in v0.9.937.
- Saved for later 23 ธ.ค. (owner "เก็บเข้ารายการก่อน"): new map ขอบฟ้ามหาสมุทร, fully designed (map, 12 predators, serpent shadow, danger rules, drops, rounds) in handoff/wishlist.md item 21. Not in the game. Art: handoff/drafts/cloudland_draft.js → skysea_draft.js → skyhunt_draft.js, pictures with skyhunt_shot.py. Start on ทำเลย; ask only for the death option if the owner does not name it (ก recommended). **Newer version (24 ธ.ค., also saved for later): wishlist item 44, three zones from gentle to fierce, art in handoff/drafts/skywind_draft.js.**
- จอมยุทธ (2nd job, v0.9.938) is in; ยาวิเศษ for testing are in (v0.9.939, GM/owner only); 3rd job ปรมาจารย์กระบี่ `jm` is in (v0.9.940; กระบี่อสนีสวรรค์ raised from the owner's table 140% to 200% per จังหวะ, told the owner). จอมยุทธ's ultimate was raised from the 1,200% on the owner's table to 1,500% after measuring (told the owner).
- Character look v2 (v0.9.935): rounds 1–2 done (NPC outfits v0.9.936; the arena guard keeps the knight look on purpose). Round 3 (hands, cleric mace, boots) done in v0.9.937. AI NPC idea (talk to Lumi via the artifact `sample` capability, Claude version only) was advised, owner has not picked.
- New chat: GitHub has src/tools/tests/handoff but NOT mockups/ or private/ — those are only in the project zip (lumina-tale-v0.9.9918.zip, sent to the owner 25 ธ.ค.). Ask the owner to attach it if mockup art/drafts are needed. Debug/test helpers live in tools/ (mkdbg.py, up.sh, h.py, fuzz.py copies → /tmp).
- **Trade book (v0.9.9918, src/js/38zl_ledger.js, rules by tools/mk_rules_v09918.py; tests t361 + tests/trade_rules_test.js):** TL.on 1 = records at the server, 0 = old way. Owner must paste the new rules (told him 25 ธ.ค.; the game works without them, records/server bans/growth list start only after). Next in the owner's order: 0.9.9919 one owner per valuable item (serial numbers), 0.9.9920 consignment market (38), then guild round 2 (55), king (56).
