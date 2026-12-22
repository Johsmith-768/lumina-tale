# Game systems map

Where the big systems live (older notes use index.html names; code now lives in src/js/). Online/Firebase notes included.

## Major systems added recently (where to look in index.html)
- v0.6.18–20: refine auras (`groundAura`, `glowOn`, `wSheen`, `rbSparks`), element weapon fx (`weFx`), new face `cFace`, job idle stances `idleOf`.
- v0.7.0: signature weapons `WSX`/`WSB` + `iconSig` (presence `ws`); elite monsters (`eliteRoll`, `ERGB`, `eGlow`, sync index 7);
  card tiers `cardTier`/`CTR`/`cardArt`; elite cards `ec_*`; accessories `AXV` drawn by `cAccN/cAccE/cAccH` (presence `ax`); BK keys aef/aew/mvs/cst/expP.
- v0.7.1: living NPCs (`npcFrame`, `npcLife`, `NPCL` lines, bubbles); duplicate item-uid fix (`uDedupe`).
- v0.7.2: perf — CPU scratch canvases `rcv()`, sprite-build budget `SPB` per frame, faster `trimCv`, sprite cache kept across maps.
- v0.8.0: PvP arena map `MAPS.arena` (2000², dirt ellipse = battle zone, grass = safe, forest edges, camps both sides with Lumi/shop/nurse),
  west gate + portal on field, NPC "ผู้คุมลานประลอง" (k:'arena'). Enemy players become proxy "mobs" (`pvSync`, `m.pv`), damage via presence `pk`, kill feed `kf`,
  stats `me.pvk/pvd`. Host mob logic is disabled in arena.
- v0.8.11: archer pets — `petFox` (ar, in cExtra), `petFalcon` (ht, in drawChar0 replacing old bird), `petWolf` (rg, replaces old wolf in cExtra); `pBlink`; legs/ears drawn with RIMON=0 for perf.
  PvP fix: `pvHurt` also accepts attacker's reported presence x/y (interpolated o.rx lagged after warps → hits silently dropped).
- v0.8.1: summon items `dbranch` (random monster) / `bbranch` (random boss, 10-min timer) — `smnUse/smnDo/smnReq/smnTick`, non-host requests via presence `sm`, mob sync index 8–9.

## Online (Firebase) — started 4 Dec 2026
- Project lumina-tale (Spark). Web config + databaseURL (asia-southeast1) in online/firebase-config.js. Auth: Anonymous + Google enabled by owner.
- online/fbshim.js: provides window.claude.use('room'|'db'|'user') on top of Firebase compat SDK (skipped inside Claude where window.claude exists).
  Sign-in gate (#fbGate: Google / Guest), guest→Google linking (linkWithPopup, fallback redirect), corner button #fbAcc on start screen.
  room: rooms/<room>/<pushKey> {by:uid,g,t,p:{key: JSON string}}; only changed keys written, ≤~7 writes/s; onDisconnect remove; .info/connected → onConnection.
  db docs: {v: JSON string, t}; user.isOwner = uid === /config/owner (set by hand in console).
- online/database.rules.json: owner-only gm/bans, per-user data, per-peer room writes, size limits.
- online/build.py → online/index.html (gstatic compat SDK 10.14.1); `build.py test <dbg> <out>` with online/fakefb.js (test double). Test t195 (gate, 2 players see/move, save under uid, owner via config/owner, peer removal).
- Next: owner pastes rules; host index.html (GitHub Pages planned) + add the domain to Auth → Settings → Authorized domains; owner logs in with Google → copy UID → add config/owner in RTDB Data.
- LIVE: https://johsmith-768.github.io/lumina-tale/ (GitHub repo Johsmith-768/lumina-tale, Pages from main/root). config/owner set (Google acct). Authorized domain added.
- Deploy each release: cd online && python3 build.py; add_repo(Johsmith-768/lumina-tale, push) → clone /home/claude/lumina-tale; cp online/index.html there; commit "vX.Y.Z"; git -c push.negotiate=true push origin main.
- 4 Dec fix (online only, pushed bd2d76e): chat bubbles missing — game matches lobby-room chat to map-room players by peer id; shim used a new push key per room. Now one TABID per tab in all rooms; leave() only removes if still the active join (ACT[room] token); listeners detached by callback (no global off()). t195 checks the bubble.
- v0.8.37 (live 1796385531-6420, web pushed): owner-only perf bar. PERF flag (localStorage lumina-perf) + cloud.gm; draw() times draw0 → perfFrame; perfTick every 1s renders #perf (bottom center, above hotbar): FPS, avg/max draw ms, hitches (>50ms gap), ping (window.__netRtt = ack time of shim room writes; '—' inside Claude), players, live mobs, fxs, DRS%, GFX, heap MB. Toggle button data-gmperf under owner tool tabs (GMCK). Test t198. Also t197 (account chip placement).
- Docs: owner checklist doc "คู่มือดูแลเกม Lumina Tale" https://claude.ai/artifact/QFxLF29ydatcJAcc2iYTX4
- Pending: Christmas event (before 20 Dec), boss VFX (mockups/bossfx), wing-matching hats/shields, GM tools pick, title screen A/B/C, allow [GM] names for GM char (asked, no answer), lobby main-room count report (couldn't reproduce; asked for screenshot).
- v0.9.938: job จอมยุทธ `jy` — rules/effects `src/js/35d_jomyut.js` (stacks me.jyS, jyDer in der(), jyGuard in hurtMe, jyExec, light swords jyFan, NFX jyline/jyshield/jysw), looks/poses `25n_jomyut_look.js` (SKN jA2 jB2 jC2, JYM keyframes, jyMove, jyBlade). Presence field `jy` = light swords. Damage check tool: tests/dps_jobs.py.
- v0.9.940: 3rd job ปรมาจารย์กระบี่ `jm` — `src/js/35e_jm.js` (jmm +5 max stacks, buff jmf → jmFly every 0.5 s, jmd line dash, jmu giant sword; cooldowns in JYCD), looks/poses `25o_jm_look.js` (jA3 = CLK.jm, jB3/jC3 = what sk_jyb/sk_jyc become via jySkn). jyJob(c) = both jobs. me.jmh = own hair colour instead of silver. Presence `jy`: bits 0-2 light swords, bit 3 jmh. `python3 dps_jobs.py 3 [rk|gx|jm]` measures 3rd jobs at Lv120; dash skills there need the pinned position.
- Bug hunt tools (v0.9.941): `tests/hidden_errors.py` lists errors that a try/catch swallows (maps, NPCs, jobs); `tests/t302.py` uses every active skill of every job. Tests whose expectation is out of date (game is right): t186 t187 t204b t205 t213 t215 t218 t219 t220 t261 t264; t177 needs work/perf, t195 t197 t198 need fbt.html; t192 t210 t259 t266 are timing/drawing-cost checks.
- Arena (v0.9.944): pvGuard = the guards of hurtMe for player hits (dash dodge, parry, block, moon blessing, dvo/aeg, kyrie); pvCap = all hits of one skill use share the 30% MaxHP limit (reset by microtask), so numbers shown are real; party()/zoneTick skip everyone standing in the battle zone. Presence: pk = PvP hits, pik = Pike follower. Story: sqWay(map) = next portal, use NPCS (current map) not NPC (town). ESLint over the joined src (no-dupe-keys, no-undef) finds this kind of bug quickly.
- Skill display (v0.9.942): give a new skill its OWN effect key (FXN = name overhead, MFX = drawing, FXA = sound/fallback); a borrowed key shows the wrong name and lets โจรมายา copy the wrong skill. MFX returns the delay of the number (null = none) and the number is drawn at x2,y2. `aoe(...,delay)` delays the number only. Keys heu/hbt = heal effects without a name. Check with `tests/t303.py` (names, %, numbers of all skills) and `tests/skill_sheets.py [jobs] [skills]` (pictures, caster + friend).
- v0.9.939: ยาวิเศษ mp1–mp4 `src/js/38g_magic_potion.js` — testing only, mpOk() = GM character or game owner (cloud.gm); buttons in the GM menu and owner tools → แจกของ. No auto skills, job change stays at the job master (owner's rule). Not in the public news.
