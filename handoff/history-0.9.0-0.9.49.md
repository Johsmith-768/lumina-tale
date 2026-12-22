# Version history v0.9.0 – v0.9.49

Shipped notes, oldest first (includes the Christmas mockup notes).

## Christmas event (v0.9) — MOCKUPS done 4 Dec, waiting owner picks (NOT implemented)
- Gallery artifact: https://claude.ai/artifact/Uoeno7J6m1v2sDq5QSQSfn (slug e12a3ef2-90f6-4a61-9a19-7b61d1029fd5). Source page mockups/xmas/gallery.html, images mockups/xmas/png/.
- Art: mockups/xmas/xmas.js (inserted before drawHeadNew). build.py → /tmp/srv/xmas.html with hooks:
  xmGround after drawTown (frost tint + snow patches, field only); ambient uses 'ice' particles on field; tree replaces campfire in tpPush
  (sort key TOWN.y-96 so the guild NPC stays in front; side seats removed); xmTreeNight inside tpOver dusk 'lighter' pass; snow caps on deco tree/bush;
  santa hats on mobs after NMOB call in drawMobRaw (XHAT anchors per d, bosses skipped, baked into mob sprites); NPC frames pass hv/mo;
  Santa NPC = class 'santa' (CJ.santa palette, xmSack in cBack), NPC k:'santa' at 1702,1664, NPCL.santa lines.
  Looks: HY.xsanta / HY.xantler / HY.xelf (head), mouth 'sb' beard / 'rn' glowing nose (xmFace via cFaceAcc; add to MVS), wings WNG.frost (ev 'wf', add to EVS).
  Boss: NMOB.snowman = nSnowman (T._atk 0..1 swings the candy cane), mock MT entry r:46 h:250 sc:1.3 (name label still lands on the hat → raise h).
  Icons: xmIcon sock/cane/bell/globe/gift_r/gift_b/gift_g (real version should go through drawIcon).
- Shot scripts in mockups/xmas/: base.py (outpost, ?d=0/1 dusk), mobs.py (grid), cos.py (costumes), scene.py (boss GIF), items.py.
- Open questions to owner: tree replaces campfire vs. side spot; which costumes + stats or cosmetic; boss location (field vs icecastle), scaling, drops;
  exchange price table in gallery (draft); auto on 11 Dec–7 Jan by date + GM toggle.

## v0.9.0 — Christmas event SHIPPED 4 Dec (tools/apply_090.py + tools/v090.js; run on a v0.8.37 index.html)
- Live artifact 1796392044-4326, web pushed fc62b5d. Owner said "ทำเลย" without answering the open questions → defaults taken:
  tree replaces campfire, all 5 costumes + frost wings with small stats, snowman in Lumina Field (passive, fixed HP), draft prices.
- v090.js = v090_head.js + art blocks cut from mockups/xmas/xmas.js + v090_tail.js (regenerate if the mockup art changes; the cut is a small python snippet, see git history of this note).
- Active: XMA = GMS.xm 'on'/'off' (owner switch, gm/state.xm, kept by gmClean) else date 11 Dec–7 Jan (local). xmApply (5 s interval + gmApply) clears MSPR (hats baked in mob sprites), adds/removes XSANTA in NPC, re-runs tpGen (seats).
- Scene: xmGround (field only, batched), ambient uses 'ice' on field, tree cached per resolution (XTC) + live lights/star, xmTreeNight in dusk pass, deco tree/bush snow caps (decoSprite key +_x).
- Santa NPC k:'santa' (class 'santa' palette CJ.santa, xmSack) → santaUI (craft-style rows, data-xmr → santaDo). XMR recipes.
- Items: xsock xbell xcane xglobe xgift_r/b/g (use → xmOpen), costumes xc_santa xc_antler xc_elf (head hv xsanta/xantler/xelf), xc_beard xc_nose (mouth mv sb/rn), xc_frost (eye ev wf, WNG.frost). HVS/MVS/EVS extended. Icons: ic 'xm' + xi → xmIcon.
  NOTE ids are xc_* (xh_* is the v0.8.27 helmet set prefix; t187 counts /^x[hs]_/).
- Drops: xmKill in onKill participant block: normal 30% sock, mini 3, boss 5, cane 2%, red box .4%.
- Boss: MT[XBT] 'มนุษย์หิมะยักษ์' d:'snowman' xm:1 boss:1 ag:0 lv45 hp120k sc1.3. xmHost in hostTick (field host, first 3 min, respawn 40 min XBRE, 4 spots XBP); excluded from field-boss `boss` flag and bossAt timer; ps filtered to hitters (m.dm); loot xmBossLoot (bells 1–3, socks 15–30, blue box 30%, gold 5%) + mvp list.
- Owner tools 🎉 tab: "🎄 อีเวนต์คริสต์มาส" auto/on/off (data-gmxm, posts a notice when turned on) + "☃️ มนุษย์หิมะยักษ์" spawn (field host).
- mkdbg hooks added: addItem, xmOn(v), XMA, XBA/setXBA, XBT, XMR, XSANTA, santaDo, useItem, killMob, GMS, TP, MSPR.
- Tests: t199 (event end-to-end), t200 (owner switch via fakedb). Regressions passed: fuzz (0 errors), t16 t131 t155 t161 t165 t169 t171–t176 t180 t183 t186 t187 t190 t194 t195 t198.
  Env notes: online/build.py uses /home/claude/work/proj → `ln -sfn <proj> /home/claude/work/proj`; t195/t198 need `python3 online/build.py test /tmp/srv/dbg.html /tmp/srv/fbt.html`;
  t185 needs /tmp/fakedb.js and fails at the "B chip" step on v0.8.37 too; t177 crowd assertion fails on v0.8.37 too in this sandbox (load-sensitive).
- Not done / ideas: snowman candy-cane swing anim (sprite cache has no attack frames; T._atk unused), snowman HP scaling by players, Firebase rules unchanged (gm doc is a JSON string).

## v0.9.1 — wing glow over the body fixed (tools/apply_0901.py on top of 0.9.0)
- Owner video: at dusk the prism wings covered a novice's body. Cause: emiPass redrew wings additively AFTER the body (the body redraw only exists for refine ≥7).
- Now emiWing(): wing glow drawn into an offscreen layer (EWC[0]), the paired 'body' entry (next EMQ entry after the wing) drawn into EWC[1] and cut out with destination-out, then the layer is added with 'lighter'.
- Before/after: mockups/wings/aura/emi_fix_0901.png (/tmp/xm/wing.py renders old/new dbg). Live 1796397050-7908, web pushed.
- t192 luminance checks are load-sensitive (flaky when run in parallel); passes alone.
- Mailbox (กล่องจดหมาย) mockups: mockups/mail (mail.js, build.py, shot.py, png/). Waiting for owner picks: phase 1 system mail only (recommended), HUD 📬 button vs menu only, phase 2 friend mail with/without attachments (Firebase only).

## v0.9.2 — system mailbox (tools/apply_092.py + tools/v092.js, run on v0.9.1)
- Owner gifts (GMS.gifts) no longer auto-add in gmApply: they show as mail (claimed ids still me.gc). Local system mails in me.ml (saved in ser, max 50): mailAdd({id,ic,t,s,it,z,exp}) — use this for login calendar / rewards.
- mailList merges both (gift hidden after `until` if unclaimed; claimed mail hidden after 30 days). mailClaim: GM chars (me.gm) can't claim gifts, weight guard (der(me).maxw), adds items/zeny, log, save.
- UI: mailUI (list / read via mlSel), data-mlo (row, handled in the non-button branch of the #dB click handler), data-mlc, data-mlb, data-mlall → mailClick. Menu button data-act="mail" with live badge .mlc; HUD chip #mlI in #side only while unread; toast when the count grows. mailBar runs every 2 s (also adds the Christmas welcome mail xmMail: id 'xm'+year, socks 20 + cane 3, expires 8 Jan).
- Mail text is stored already translated (language at creation time).
- Owner gift tab header now says gifts go to the mailbox.
- Tests: t201 (mailbox), t185 updated (claims via mailbox, forces lumina-lang=th — it used to fail on English browsers). t195/t198 need fbt.html rebuilt from the current dbg each release.
- Phase 2 (friend mail, Firebase only, attachments risky) not started — see mockups/mail.

## v0.9.3 — bound items into storage (tools/apply_093.py, run on v0.9.2)
- Owner video: a prism card (pc_c_gloop-style, nt) couldn't be deposited (old rule: nt items never go in the shared storage; the only feedback was the banner).
- Now storPut allows nt items, tagging the storage entry o=frId() (character id) and on=name; stackable nt items merge only with the same o. storGet refuses entries whose o is another character. storClean0 keeps o/on.
- Storage sheet (kDet): note "🔒 bound…" and a disabled "🔒 ของ <name>" button for other characters' items.
- Tests: t202 new; t183 updated (bound egg is now stored and tagged). mkdbg hooks: storPut, storGet, storClean, kDet, setK(side,u), frId, STOR2 (live STOR).

## v0.9.4 — livelier flying (tools/apply_094.py, run on v0.9.3)
- Owner video: flying with wings looked stiff (body frozen in the standing pose, only the wings moved).
- wingPlayer: extra bob synced to the wing beat (wb=sin(t/(mv?150:330)+1.1), amp 2.4 moving / 1.6 idle), lean ×1.5 plus a beat wobble; stores o.__flyT/__flyM/__flyB.
- drawChar0: `fly` (WFLY && __flyT within 250 ms, not sit/dead) → no walk bob, legs drawn as hinged thigh+boot that dangle, swing and trail back (more when moving), back arm drifts out. Works for the dusk glow redraws in the same frame.
- Before/after strip: mockups/wings/fly_0904.png (/tmp/xm/fly.py renders old/new dbg side by side + GIF).

## v0.9.5 — smooth flight (tools/apply_095.py, run on v0.9.4)
- Owner video: flight still not smooth. Cause: every wing's fl(t,mv) switches period (e.g. t/150 ↔ t/330) the instant mv flips, so the wing angle (and the v0.9.4 body bob, leg pose) jumped up to ~0.7 rad between frames on every start/stop.
- Now per-player WST state: flyStep(st,wingKey,mv,dt) eases st.k 0→1 (≈0.4 s, smoothstep) and advances one continuous phase st.ph at a blended speed; st.fl / st.bs (flap angle / beat) are passed to drawWings (o.fl, o.bs, also through emiPush). WFP holds each wing's [period moving, period hover, amp moving, amp hover] — add an entry for any new wing (falls back to seraph's numbers).
- Body bob softened (1.0–1.4 px with the beat), lean eased slower, legs/arm use one period with amplitude blended by o.__flyM (now 0..1).
- Check: tools/perf/fly_compare.py renders old/new side by side while toggling move/stop every 12 frames and prints the largest per-frame flap step (new 0.092 rad = a normal flap step; old could jump 0.72).

## v0.9.6 — cheaper dusk wing glow (tools/apply_096.py, run on v0.9.5)
- Owner perf bar: FPS 14, draw 21.7 ms, alone in Lumina Field at dusk with prism wings and +10 gear, GFX high, DRS 60%.
- tools/perf/perf_wing.py reproduces that case (dusk, wprism, rod/mantle +10, CPU throttle). Sandbox fps (throttle 2): v0.9.0 13.4–13.8, v0.9.5 9.3–10.6 (the v0.9.1 cut-out layer + extra body draw), v0.9.6 12.2–14.5.
- emiPass wing: skipped when DRS<.75; when the paired body has +7 (it gets the lv≥7 body redraw on top anyway) the old direct glow is used; otherwise emiWing at half resolution (RS=.5).
- Dusk itself is still the biggest cost (dusk off ≈ +35% fps in the sandbox) — next candidate if the owner still sees red numbers.
- t192 luminance checks remain flaky (pass 2 of 3 runs alone, same as before).

## v0.9.7 — night effect setting (tools/apply_097.py, run on v0.9.6)
- Owner phone: day 40 fps / draw 8.8 ms vs dusk 14 fps / draw 21.7 ms → dusk (full-screen multiply tint + glow passes) is the cost.
- NGT (localStorage lumina-night): auto (default) / full / light / off. ☰ → ตั้งค่า row (data-ngt → setNight).
  off: duskK() returns 0 (no night at all). light: plain translucent tint (the GFX 0 path) + lamp glows + tree lights, no fireflies, lightK()=0 on the field (no emissive redraws). Dark maps unchanged.
  auto: nightAuto(t,dk) in tpOver measures frame time while dusk >.3; avg >38 ms over 2.5 s → NLOW=1 (light for the rest of the session) + toast. Skipped when window.__duskT is set (tests).
- Sandbox perf (tools/perf/perf_wing.py, new `night` param): day ≈26.7, dusk full ≈19, dusk light ≈23 fps. Screens: mockups/night_modes_097.jpg.

## v0.9.8 — perf bar breakdown (tools/apply_098.py, run on v0.9.7)
- PF.s[0..4] via pfm(i) marks: 0 logic (logic()), 1 ground (bg → before the object list draws, incl. building Ls), 2 objects (Ls draw loop; PF.ob = object count), 3 effects (tpOver dusk, fxs, ambient, atmo, darkness, emiPass, lowHp), 4 UI/rest (end of draw0).
- Lines 3–4 of #perf: per-frame ms per part + "การ์ดจอ/อื่น" = 1000/fps − avg draw (time not spent in our JS: GPU raster/compositing, browser, and vsync idle — ~13 ms is normal at 60 fps).
- Waiting for the owner's phone screenshots (day and dusk) to pick the next optimisation: ground cache, fewer full-screen layers, 30 fps lock.

## v0.9.9 — cached wings / smith, frost in the grass (tools/apply_099.py, run on v0.9.8)
- Owner phone (v0.9.8 bar), Lumina Field outpost, wings + +10 gear: day FPS 29 / draw 14.3 (objects 11.4 for 87 objects, GPU/other 20); dusk full FPS 19 / draw 20.7 (objects 12.1, effects 5.8, GPU/other 31).
- Per-object timing (tools/perf/objprof.py on a dbg build whose Ls loop is wrapped with timers): own winged player and the refine smith NPC (live drawChar) were the top costs.
- SFC frame cache: sfcGet(key,ks,W,H,X0,Y0,drawFn) builds a canvas once per resolution bucket (sfcKs: device scale rounded to .5, ≤2.5), ≤2 builds/frame (SFCB reset in draw0), ~6 M px cap oldest-out.
  wingFrame: 6 frames over 1885 ms per wing side (W.st=1 → 1 frame; dragon); used by both the plain and the glow ("hi") wing paths. Refine smith: 14 frames of its 1400 ms hammer loop.
- Event snow: frost tint baked into a frosted copy of the field grass pattern (xmPatX) instead of a full-screen fill each frame (roads/outpost dirt are no longer frosted).
- Sandbox: object draw 1.42 → 1.00 ms/frame (−30%). Next candidates if still slow: cache the player body, ground chunk cache, fewer full-screen layers, 30 fps lock.

## v0.9.10 — night body reuse + 30 fps cap (tools/apply_0910.py, run on v0.9.9)
- Owner phone after v0.9.9: day FPS 47 (draw 7.5, objects 5.3, GPU 14); dusk full FPS 24 (draw 16.3, objects 8.0, effects 5.8, GPU 25).
- drawChar: when its body entry was queued (LK>0) and the character has +7 (chLv), drawChar0 renders once into a pooled device-pixel layer (bodyLayer, EBC/EBI reset per frame) that is blitted now and reused by emiPass for the .62 redraw instead of a second drawChar. Emissive items queued while drawing into the layer (EMLG/EMX/EMY) keep their main-canvas transform.
- Sandbox dusk full fps 17.7 → 19.5 (+10%), visuals identical (wing_ba compare).
- FPSC (localStorage lumina-fps '30'): draw() skips until 29 ms passed → ~30 draws/s (tools/perf/fpscap.py). Settings row data-fpsc. rAF still runs at display rate, so the DRS monitor is unaffected; nightAuto won't trigger at 30 fps (33 ms < 38 ms).
- mkdbg hook: lastRaf.

## v0.9.11 — auto frame pacing (tools/apply_0911.py, run on v0.9.10)
- Owner video (flying still jerky): screen recording showed repeated frames at irregular spacing — the game ran 33–46 fps on a 60 Hz screen, so frames were shown for 1 or 2 refreshes unevenly (judder), even though motion itself is time-based.
- FPM (localStorage lumina-fps): 'auto' (default, key unset) / '60' / '30'. Auto (fpsAuto in draw): after 6 s warm-up, 3 s windows of drawn frames; two windows in a row <50 fps → cap to 30 (FPSC); every 3 min uncaps for one window to re-test. Disabled under navigator.webdriver unless window.__fpaT (tests).
- Settings: 3 buttons data-fpsc auto/60/30 (setFpm). Perf bar shows "· ล็อก30" while capped.
- Test t203 (throttle 6 → caps; buttons). mkdbg hooks FPA, FPSC.

## v0.9.12 — boss framework + Snowman / Golem moves (tools/apply_0912.py + tools/v0912.js, run on v0.9.11)
- Events: bossEvent(k,x,y,r,delay,bt,angle,len,mobId) → e=[seq,k,x,y,r,delay,bt,angle*1000,len,mid] (old clients ignore the extra fields). Synced as before through host presence o.ev.
- BZK table = shaped damage kinds: s 'c' circle (r), 'l' line (from x,y along angle, length L, half-width r), 'r' ring (safe inside r, hits r..L). m = damage × T.atk (− mdef), slow:1 → me.slowU 3 s (movement ×.55).
  Shapes are in ground space (dy/.42) so the hit area matches the drawn ellipse (old nova/lance keep their circle test). bIn(v,x,y) margin 14.
  Kinds: stomp, rock (falling rock fx 650 ms before impact via bfq), quake (outer ring), sball (snowball line; rolling ball drawn in bfx), blizz (circle + slow), roll (charge line).
- Control events (no warning, bCtl): 'stag' (dizzy, delay = duration; bosses stop moving/swinging, you deal +50%), 'arm' (stone armor: −80% dmg; delay 0 = broken), 'ph' (r = phase; banner text bPhTxt). Client state BST: mobId → {stag,arm,ph}; bReset on setMap.
- Phases by HP (bPh): >60% 1, >30% 2, else 3 (enrage: red ring at feet + embers, speed ×1.3, cooldowns ×.65). Host: bAI (skills, phase entry bPhase, scheduled steps m.bq via bLater) and bMove (charge / dizzy freeze). Bosses tagged with T.bk: MT[XBT].bk='snow', golem boss bk='golem'.
  Snowman: sball every 6 s (3 balls in P3), blizzard every 15 s, P2+ roll charge every 11 s (1.4 s telegraph, dash 1050/s, then dizzy 2.5 s); P2 and P3 entry spawn 3 snow sprites (BSNM, a minion clone with bmin, no drops; removed when the boss dies).
  Golem: stomp every 7 s, rock every 4.8 s (2 rocks from P2); P2 entry stone armor 14 s + glowing core (BCORE, d:'shard', 900 HP, doesn't attack) — kill it → armor breaks + dizzy 3.5 s; P3 stomp is followed by a quake ring then dizzy 1.8 s.
- HUD: #bhud bottom-centre bar for the nearest boss within 900 (phase marks at 60/30% for bk bosses, armor / dizzy / enraged tags); #bban banners for intro (first sight of each boss id), phase change, victory (bDeath also adds gold burst). bDecor draws armor rocks, dizzy stars, core glow.
- Other raid bosses still use the generic nova/lance AI (next rounds: give each its own moves with BZK kinds).
- Test t204 (22 checks: shapes, snowman phases/minions/roll/dizzy/death cleanup, golem stomp hit/miss, armor/core, quake). mkdbg hooks BST, BCORE, BSNM, bPh, bIn, bHitMod, hurtMe, bHudEl, bBanEl, shake (getters — the code is defined after __g).
- Screens: mockups/boss_0912.jpg.
- Published: artifact version 1796867398-6fcc; GitHub commit e972768 (online build). Regression run: t181–t190, t193, t199–t204, t204b (2 clients: guest sees shaped warnings, phases and the HUD) all pass.

## v0.9.13 — boss round 2: Skeleton King, Tower Knight, Snow Queen (tools/apply_0913.py; v0913.js is generated by tools/mk_v0913.py from v0912.js)
- apply_0913 swaps the whole v0912 block for v0913.js, hooks killMob (bRez first), and skips the generic raid nova/lance block for bosses with T.bk.
- New shapes/kinds: 'k' cone (r = half-angle in degrees, L = radius; sweep), bspike / pillar lines (spikes pop along the line, pillar freezes 1.5 s via bFreeze → me.sts.frz), thrust (line + dash), rslash (ring: safe within 80), wave / waver (pulsing circle then rings 120–240, 240–360).
- Control events added: 'refl' (reflect shield 3 s: you deal 50%, 30% of it comes back to you, capped 8% max HP, max once per 250 ms), 'chill' (after delay, anyone within 800 who hasn't moved for 1.2 s is frozen 2 s + 0.8× atk), 'rez' (1 = revive window, 0 = ended, 2 = rose again).
- bCharge(m,at,angle,len,speed,stagMs) generalises the snowman roll; bMove handles charges and the revive window.
- Skeleton King (bk skel, lv42): cone sweep every 6 s (P3 adds a back sweep), P2 bone-spike line every 7 s, 2 skeleton adds (BSKM bmin clone) every 16 s. First lethal hit → bRez: stays at 1 HP (you deal 1), bone pile BPILE (4000 HP, d:'bpile') for 8 s; smash it → real death, else he rises with 35% HP. Only once.
- Tower Knight (bk knight, raid, lv60): dash thrust every 8 s (+1.3 s dizzy; P3 double thrust), reflect shield every 14 s, P2 ring slash every 9 s; P2/P3 call 3 T.mn adds like the old raid AI.
- Snow Queen (bk queen, raid, lv65): pillar line every 6 s (3 in P3), chill every 9 s, P2 waves every 14 s; adds like the knight.
- Golem core now draws as a golden crystal (NMOB.gcore). Boss HP bar moved up to bottom +146 px (clears the ✋ sweep button at +96).
- Test t205 (22 checks). Screens: mockups/boss_0913.jpg (revive window, knight ring slash, queen waves).
- Still to do: Ancient Dragon (world boss), Leviathan, Fire Dragon King, Astral Dragon (generic nova/lance raid AI) and Corpse King (no special moves yet).
- Published: artifact version 1796873776-5c82; GitHub commit e0eeebf. Regression t181–t190, t193, t199–t205, t204b pass.

## v0.9.14 — boss round 3: every boss reworked (tools/apply_0914.py; v0914.js generated by tools/mk_v0914.py from v0913.js)
- bossEvent gains a target player id: e[10] = 6-char peer id (tg param). Used by 'curse'.
- New kinds: drain (circle; host heals boss 3% at impact), fcone / tail (cones), meteor (falling rock fx then circle), tidal / beam (lines), burst / whirl / slam / star (circles), lava (circle + 4 s burning ground: 0.25× atk every 0.5 s while inside, drawn in bfx 'burn').
- New control events: curse (on the target, ring follows that player on every client; at the end everyone within r of them takes 2.2× atk, the cursed one 1.4×), dive / fly (S.hide: untargetable, you deal 1, faded/lifted via bOff in drawMobRaw), pull (players within 520 dragged 110 px/s toward the boss), shade (clones guard: you deal 40%), dark (S.dark: darkness() also turns on near the boss; your light radius bDarkR = 150 +60 (+7) / +100 (+9) / +140 (+10) from your best refined equipped item).
- Corpse King (bk corpse, sking lv75): curse every 11 s (two in P3), drain every 9 s, P2 wraith adds (BWRA ghost clone, fast, bmin) every 15 s.
- Ancient Dragon world boss (WBT, bk adragon): breath cone 7 s, tail cone behind 9 s, P2 meteor rain (6) every 12 s. Note: wbHost deletes it on the field outside its hour, so tests run it in the volcano.
- Leviathan (bk levi, lv112): tidal line 8 s, dive + burst under a player 13 s (boss teleports there), P2 whirlpool pull + centre hit 15 s.
- Fire Dragon King (bk fking, lv115): breath 6.5 s, 5 lava eruptions 10 s, P2 fly-up + slam (r 260) on a player then dizzy 1.5 s, P3 two eggs (BEGG 40k HP) hatch into 2 T.mn each after 15 s.
- Astral Dragon (bk astral, lv125): 4 sweeping beams 9 s, 8-star ring around it 11 s, P2 two shades (BSHD, 5% HP, semi-transparent) for 20 s — kill both → guard off + dizzy 3 s; P3 darkness 20 s (repeats every 30 s).
- Tests t206 (24 checks) and t206b (2 clients: curse lands on the guest and hits the host standing next to them). Screens: mockups/boss_0914.jpg.
- Published: artifact version 1796875169-30f6; GitHub commit 4608e2f. Regression t181–t190, t193, t199–t206, t204b, t206b pass.

## v0.9.15 — new base EXP curve (tools/apply_0915.py)
- need0 = the old formula. need(lv) = max(need0, log-interpolation of NXP checkpoints) for lv > 20; Lv 1–20 unchanged.
- NXP was built from the regular monster table (same-level monster EXP, log-interpolated) × target kills per level: Lv20 ~8, Lv40 ~12, Lv50 ~15, Lv80 ~35, Lv99 ~70, Lv120 ~150 (old curve: 2–7 kills everywhere past Lv 50).
- Rough solo time at ~5 s per kill: 1–20 ~12 min (same), 20–50 ~28 min, 50–80 ~66 min, 80–99 ~77 min, 99–120 ~3 h (old total ≈45 min to 120). Quests / bosses / party / GM EXP events still add on top.
- Saves keep level and the EXP number; the bar just becomes longer. Things scaled by need() follow: death −3% of the bar, 8% bonus rewards, the EXP bar and the character-select %.
- Not done (offered): lower EXP from monsters far below your level.
- Test t207.
- Published: artifact version 1796876199-417e; GitHub commit a3429d2. Regression t181–t190, t193, t199–t207 pass.

## v0.9.16 — "Lumina Tale" + new title art + low-level EXP penalty (tools/apply_0916.py)
- Renamed everywhere the player sees it: <title>, welcome message, settings footer, room-invite text (and the artifact title). The field map is still "ทุ่งลูมินา / Lumina Fields".
- Title screen: owner's key art assets/title_art.webp (756×1344, WebP q80, ~136 KB, embedded as a CSS var on #sxArt). #start shows it unless it has class noart (sxShow toggles noart for every screen except title). Phones: cover from the top; wider than 9:16: contain + blurred fill. Old logo <img> removed; on the title the tagline and the 6-character line (#sxLine, no longer drawn) are hidden, "แตะเพื่อเริ่ม" + news box sit in the sky between the logo and the heroes.
- xpLvK(T) multiplies kill EXP (base + job) by your level minus monster level: ≤10 → 1, 11–15 → .7, 16–20 → .4, >20 → .1; tip in chat at most every 10 min. MVP/quest/bonus EXP unaffected.
- Test t208. Screen: mockups/title_0916.png.
- Published: artifact version 1796885130-e9bd (title renamed to Lumina Tale); GitHub commit e0d8619. Regression t181–t190, t193, t199–t208 pass (t205 flaked once, passes on rerun).

## v0.9.17 — New Year 2027 (tools/apply_0917.py + tools/v0917.js, inserted before mailAdd)
- nyOn(): 20 Dec – 7 Jan by gmNow() (window.__nyForce overrides for tests). Season = next year in December. me.nyc={y,n,d}: n claims (0–14), d = last claim date; one claim per calendar day; saved in ser/load (sanitised).
- NYR rewards by claim number: red 20, 5,000z, nyfw 5, orange 10, nyfw 5 + title, blue 10, 10,000z, nyfw 10, nyexp 1, smithc 2 (refine protection), orange 20, 20,000z, nyexp 1, wfw (wings).
- Title: achievement ny27 "ผู้ต้อนรับปี 2027" unlocks at cn.nyd ≥ 5 (uses the existing title system → shows «…» under the name for everyone).
- Wings: IT.wfw (eye slot, ev 'wn', character-bound nt) → WEV.wn='fwk', WNG.fwk (night-blue feathers, gold tips, little bursts at the tips), WFP.fwk, EVS += 'wn'.
- Firecracker IT.nyfw: useItem → nyUse → pushFx('nyfw',x,y,0,0,seed); playFx short-circuits 'nyfw' → nyBurst (3 bursts via bfq, so other players see it too).
- EXP x2 ticket IT.nyexp: me.xpbU (real ms, stacks); gainExp doubles base + job EXP while active; side chip #xpI shows minutes left.
- UI: side chip #nyI (🎆 ปีใหม่ n/14 + "รับได้"), menu ☰ → 🎆 ปฏิทินปีใหม่, dialog kind 'ny' with data-nyc claim button. One chat hint per session when claimable. Icons xmIcon 'nyfw' (firecracker) / 'nyxp' (ticket).
- One-time mail 'exp0915' (players above Lv 20, flag cn.m915): explains the new EXP curve, gives 2 EXP x2 tickets + 1 smith crystal, expires in 30 days.
- Test t209 (10 checks incl. a 2nd player seeing the fireworks). Screens: mockups/newyear_0917.jpg.
- Published: artifact version 1796907068-5302; GitHub commit 3bd7461. Regression t181–t190, t193, t199–t209 pass (t201 updated: it now removes the one-time EXP mail before counting mails).

## v0.9.18 — smoothness level 1 (tools/apply_0918.py)
- Frame clock: `let FT,FTL` next to now(); draw(ts) sets FT = rAF vsync timestamp and FTL=1 while draw0 runs, so now() returns one time per frame (logic + drawing sample the same instant on the vsync grid). Outside frames now() is still performance.now(). DRS / nightAuto measure their own intervals and are unaffected.
- 30 FPS cap: allowed when ts ≥ FPL+29.3; FPL advances on a 33.333 ms grid, resyncs to ts when ≥ 41 ms late. Headless measurement (tools/perf → tests/pace.py, no throttle): old intervals sd 3.5 ms with 11/154 off-grid, new sd 0.06 ms with 0 off-grid. Under CPU throttle ×2 both miss frames; new has fewer off-grid (38 vs 72 of 154).
- label() and NPC name pills (npcTag) draw from an image cache LBC (key text|colour|size|scale, cleared above 600). window.__lblOff=1 switches back to direct text for comparisons. Headless swiftshader benchmarks were too noisy to show a gain; real phones (GPU raster) should benefit — check with the perf bar.
- bWarmTick() after every frame: on a new map / new wings in view it queues every frame of each monster type's sprite and each wing (6 frames × near/far) and builds ≤2 per frame within 4 ms, so first sight no longer builds during drawing.
- Test t210 (pacing sd < 3 ms at 30 FPS).
- Published: artifact version 1796909166-b7e9; GitHub commit 91bed15. Regression t181–t190, t193, t199–t210 pass.

## v0.9.19 — automatic backups + hit feel (tools/apply_0919.py)
- snapTake(d,force) runs inside save(): at most every 10 min per character (key fid|name), stores bakEnc(d) codes in localStorage 'lumina-snap' (3 per character, 12 total, oldest dropped if storage is full). Skips when the level went down (likely damage).
- 💾 backup screen: snapHtml() lists them (name, Lv, zeny, age). On the select screen "กู้จุดนี้" fills the restore box and presses the existing restore button, so the same anti-dupe rule applies (only a character that is gone from the slots can be restored). In game it only lists them.
- Downloading every player's save is not possible from the game: each player's cloud save is private to them. For the web version the owner can export the whole database from the Firebase console (Realtime Database → ⋮ → Export JSON).
- Hit feel (your own hits): hitFeel(m) in dealt() → knockback offset 9 px (4 for bosses) easing out over 170 ms, monster animation frozen 45 ms (95 ms on crit: m.crT set in basic()), white silhouette flash (mobWhite caches a white copy per sprite frame) + slight squash; crits add shake 4 and a small ring. Normal monsters that die burst into white shards + a ring.
- Test t211. Screens: mockups/hitfeel_0919.jpg.
- Published v0.9.19: artifact version 1796913062-7da0 + GitHub lumina-tale main.

## v0.9.20 — costume skins + boss bar fix (tools/apply_0920.py, tools/v0920_skins.js)
- New equip slot `skin` (added to SLOTS, SLN). Items: sk_sol / sk_dragon / sk_seraph (k:'eq', sl:'skin', ic:'skin', skn:key, uq:1, no stats).
- SKN table (v0920_skins.js) is inserted before drawChar0. Each skin: p = palette override for CJ, under(t) aura at the feet (before body), back(t), torso(t), head(t), fx(t) particles, full=closed helm (hides face, hair, hats, face/ear accessories, helmet halo), wg=hides wing items (eye-slot wings) in drawPlayer.
- Look field `skn` added next to every `ax:axOf(X)` (state packet, me, bots, portraits, lookOf) via sknOf(p); remote uses sknIn(p.skn). me.skh=1 hides the skin (👁 button in the portrait, saved in ser/load).
- Inventory: portrait column is a flex column: 👁 button (top-right), portrait, skin cell (data-isel → same item sheet / take-off as other slots).
- Drops (dr/mvp): sk_sol from Inferno Dragon King (fdragon lv115) .01/.04, sk_dragon from Ancient Dragon world boss (T.wb) .01/.05, sk_seraph from Eternal Star Dragon (fdragon lv125) .008/.03. The drop setup runs after the world boss is pushed into MT.
- Boss HUD: #bhud z-index 5 (dialogs are 6) and hidden while #dlg is open.
- Test t212. Mockups: gold_skins.jpg, skin_slot_0920.png.
- Published v0.9.20: artifact version 1796915334-2fe2 + GitHub lumina-tale main.

## v0.9.21 — GM skin spawn buttons (tools/apply_0921.py)
- GM panel → "เสกไอเทม" gets a row of 3 buttons (data-gma="sk_sol|sk_dragon|sk_seraph"), handled in gmAct before 'it'. Test t213.
- Published v0.9.21: artifact version 1796915531-f65e + GitHub lumina-tale main.

## v0.9.22 — star points after max level (tools/apply_0922.py, tools/v0922.js)
- stOn(p): third job at maxLv (120). starTick() runs in gainExp after the level loop: every SPN=4,000,000 EXP → me.stp+1 (cap SPMAX=170). At the cap, extra EXP is clamped below SPN.
- me.sta {atk,matk,hp,def,acc,crit} spent stars (limits 30/30/30/30/30/20, table SPT). starBon(p,b) adds them at the end of eqBonus (so der() picks them up; me._eb=null after a change).
- UI: menu "⭐ ดาว" → starUI (dialog kind 'star'), buttons data-stu="key", "key:5", "reset" (SPR=500,000 z, refunds all). HUD EXP bar shows ⭐ progress (#bEx.star) when stars are active.
- Save: stp, sta in ser; load runs stSane (clamps, zeroes spending if it is more than stp). GM panel: "⭐ ดาว +10".
- Names: STN/STR/STMAX already existed → star constants are SPN/SPR/SPT/SPMAX.
- Test t214. Screen: mockups/star_0922.png.
- Published v0.9.22: artifact version 1796916752-dc89 + GitHub lumina-tale main.

## v0.9.23 — main story "ตามหาเทพธิดาลูมินา" chapters 1–2 (tools/apply_0923.py, tools/v0923.js, docs/story_lumina.md)
- Story: Lumi (storage NPC, also the outpost Lumi) is secretly the goddess Lumina. The full 8-chapter plan is in docs/story_lumina.md. The goddess form drawing is ready in tools/lumina_goddess_draft.js (SKN.lumina, wing 'shard' chosen), for the finale.
- State me.sq {c chapter 1..9, s step, n kill count, g spot bitmask, nv guide arrow on}. sqSane on load. Data SQC[1..2] steps: talk (Lumi dialogue lines L; any Lumi: town 'stor' or outpost 'kout'), spot (points P with lines S; collected within 48px in sqTick), kill (n kills of non-boss mobs in step.map; hooked in onKill).
- Statue of the faceless goddess at SQS (1688,1646) beside the field campfire (drawStatue, depth sorted). Spots draw a ground glow (layer -1e9) + a light pillar on top (1e9) so they show above forest trees. Gold guide arrow (drawSqArrow) toward Lumi/spot/portal to the step's map.
- UI: HUD line 📖 (click opens journal), menu "📖 ตามหาลูมินา" → sqUI (feathers 8, chapter list, current steps, reward, 🧭 guide toggle, Lumi hint quote). Lumi hub shows the story box (sqLumiBox, button data-sqt) and sometimes a hint bubble (SQH).
- Rewards: ch1 2,500 EXP 1,500 z red x10 · ch2 30,000 EXP 6,000 z orange x10 blue x3. Ch3+ shown as "เร็วๆ นี้".
- Test t215.
- Published v0.9.23: artifact version 1796919762-6ccf + GitHub lumina-tale main.

## v0.9.24 — Ancient Dragon world boss redesign (tools/apply_0924.py, tools/v0924.js)
- World boss MT[WBT] gets dv:'ancient' → NMOB.ancient (nAncient). Animation is driven only by ph (U=ph) so it loops over the 10 cached mob sprite frames.
- Outer outline only: NMOB.ancient draws a silhouette pass (ANOL=1, ANOG=1) into a temp canvas, tints it OL and stamps it 12 times around (1.15 units), then draws the body with no inner lines (shade(...,0)); parts are separated by darker far parts + soft shadows.
- Rage (<30% HP, ancRage(m)): drawMob asks mobSprite(T,ti,q,kx=1) → separate cached frames (key +1e6) baked with ANCRG=1 (gold cracks, red eye).
- Live effects over the sprite: ancFx in drawMobRaw's extra pass (breath cone every 1.8s / 0.9s in rage, nostril smoke, embers, heat pulse).
- Boss hit flash is lighter now (32% white instead of 80%) so big bosses don't look white while being hit.
- Test t216. Screens: mockups/ancient_dragon_outline.jpg, ancient_dragon_ingame_0924.jpg.
- Published v0.9.24: artifact version 1796921999-7173 + GitHub lumina-tale main.

## v0.9.25 — idle stances for unique + legendary weapons (tools/apply_0925.py, tools/v0925.js)
- poseOf → sigIdle(o,t,wt,idleOf(...)) when standing still with a signature weapon (o.ws, isSig). Blends in over ~0.3s after the last walk/attack/sit (SIGT map keyed by name, sigMark in the walk/attack branches).
- Unique by weapon type (SIGU): sword low guard (ww 2.05), dagger/katar held level ready (1.57), staff pointed forward (.38), mace resting on the ground ahead (2.55), bow lowered (pose bw rotates the bow). Class idles for normal weapons are unchanged (swordsman still plants the sword, thief reverse grip, etc.).
- Legendary (SIGLG, the 7 lg_ items): weapon floats beside the right hand (wx 12, bob), hand drawn at the side (PZ.nh), aura per weapon colour.
- cWeapon: PZ.nh draws the resting hand + aura, PZ.bw rotates bows, grip hand skipped when floating.
- Tests: t217. t200/t201 made season-proof (Christmas turns on by date in mid-Dec). t215 now stands next to Lumi before opening her dialog (dialogs close when far from the NPC).
- Published v0.9.25: artifact version 1796925454-b860 + GitHub lumina-tale main.

## v0.9.26 — story chapters 3–4 (tools/apply_0926.py, tools/v0926.js)
- SQC.push(ch3, ch4) before sqLast is computed. SQH hints for chapters 4–5+.
- New step kinds: order (P in required order; entering a pillar out of order resets lit pillars; drawn as stone pillars with E/S/W/N labels), mural (reaching the wall opens dialog 'sqm' with lines M and advances), boss (sqKill: kill of MT[MAPS[map].boss.t] with credit).
- sqTick rewritten: enter-detection with sqNear so a pillar only reacts when stepped onto.
- Ch3 desert: temple spot (1100,600), pillars E(1310,340) S(1100,480) W(890,340) N(1100,190), 12 kills, mural (1100,330). Ch4 dungeon: graves (820,1560) (1620,1320) (1200,980), 20 kills, Skeleton King.
- Rewards ch3: 60,000 EXP 10,000 z orange x15 blue x5 · ch4: 150,000 EXP 20,000 z orange x20 blue x8.
- Test t218.
- Published v0.9.26: artifact version 1796926748-644a + GitHub lumina-tale main.

## v0.9.27 — story chapters 5–8 + finale (tools/apply_0927.py, tools/v0927.js, tools/v0927_lumina.js)
- SQC now has all 8 chapters (5 icecastle Lv40, 6 volcano Lv70, 7 abyss Lv80, 8 starfall Lv104). Boss steps have mini:1 → the map boss OR any mini-boss (T.mini) killed in that map counts. Scene steps reuse 'mural' with a title S.h.
- Last step k 'finale' at the field Lumi tent (1738,1748): sqFinaleGo → chapter reward, item sk_dawn (skin 'lumina'), me.cn.sqd=1 → achievement/title 'lumina' (ผู้ได้รับพรลูมินา), finale dialog kind 'sqf'.
- Lumi's goddess form: SKN.lumina (from the approved mockup, wing 'shard'); hair follows the wearer via SKO (set in drawChar0). While sqGod() (30 s after the reveal or while the 'sqf' dialog is open) the field Lumi NPC is drawn as the goddess with a light beam. After the story (sqDone) Lumi NPCs get small sparkles and the statue by the campfire gets a calm face.
- Lumina's blessing: eqBonus adds +1 to all six stats when me.sq.c>SQN.
- Test t219 (plays chapters 5–8 and the finale).
- Published v0.9.27: artifact version 1796929145-746c + GitHub lumina-tale main.

## v0.9.28 — pre-New-Year check (tools/apply_0928.py)
- GM panel: skin spawn row now lists every item with sl:'skin' automatically. New section "ทดสอบอีเวนต์ / เนื้อเรื่อง": 🎆 New Year preview toggle (window.__nyForce + localStorage 'lumina-nyprev', GM only, this device only), spawn firecrackers x20 / EXP x2 ticket x3 / New Year wings, story jump buttons บท 1–8 + จบ (sets me.sq).
- Story EXP rebalanced to ≈1.5 levels at each chapter's typical level: 600 / 4,500 / 8,000 / 20,000 / 70,000 / 600,000 / 1,250,000 / 7,000,000 (job EXP 60% of that).
- Performance check (headless, CPU ×4, software GL): base volcano 21 fps vs 6 players with skins/auras + legendary float + Ancient Dragon 24 fps → the new visuals add no measurable cost (frame time is dominated by the base scene; 30 fps cap).
- Tests: t220 (GM tools + EXP), t213 updated for 4 skins.
- Published v0.9.28: artifact version 1796952991-a510 + GitHub lumina-tale main.

## v0.9.29 — smoother flying with wings (tools/apply_0929.py)
- Owner video: flying character + legendary staff looked shaky while moving. Causes found in code: (1) while flying (wings, WFLY) the walking pose was still used — arm swing ±0.6 rad and weapon bob ±1.2 at 2 Hz on a body that doesn't step; (2) the flap bob got bigger while moving ((1+.4·fe)·wb).
- Fix: poseOf mv branch → glide pose when flying (lean .1, slow small arm sway, weapon wy 0, no dust); flap bob while moving is now (1−.5·fe)·wb.
- Weapon idle stance now waits 0.6 s (fade 0.35 s) so short stops don't flip the weapon between hand and stance.
- t217 timing updated.
- Published v0.9.29: artifact version 1796954191-ae37 + GitHub lumina-tale main.
- v0.9.30 Published 11 Dec: Templar line sw→tp→lu (tools/apply_0930.py, v0930.js, v0930_look.js; class looks via CLK in the skin hook; oath at Lumina statue needs story ch2; skills tpm/sms/hcr/dvo/kbl, lum/gns/aeg; test /tmp/t221.py). Artifact 1796960946-b85d
- v0.9.31 Published 11 Dec: Holy Moonlight set ms_* (tools/apply_0931.py, v0931.js, v0931_look.js; full-set look SKN.lset via sknOf; moon altar at statue for tp/lu after story; mshard drops in onKill; keys hlP/hrcv/msb/msP; test /tmp/t222.py). Artifact 1796962857-19e8
- v0.9.32 Published 11 Dec: BUG fix — weekly challenge stored state in me.wk (= walk phase) → NaN legs → gradient threw → char vanished while walking. Weekly now me.wkq (+migration), draw guards +o.wk||0 (tools/apply_0932.py, test /tmp/t223.py). Artifact 1796963634-28b3
- v0.9.33 Published 11 Dec: NSLOT 12, select screen pages of 6 (SPG, sxPager), cloud docs s0..s11 (tools/apply_0933.py, test /tmp/t224.py). Artifact 1796968767-d4c4
- v0.9.34 Published 11 Dec: adragon sweep breath (ph2), skyfall slam + lava ring, meteor ring (ph3), enrage text; Lumina banners (lfPos/drawLFlag) at outpost + beside kout Lumi (tools/apply_0934.py, v0934.js, test /tmp/t225.py). Artifact 1796971231-8db9
- v0.9.35 Published 11 Dec: legs2 walk (knees, foot lift, contact dip bob), T2 outfits sw/mg/ar/ac with sh2 shading (tools/apply_0935.py, v0935.js, test /tmp/t226.py pose gallery + benchmark ~same speed). Artifact 1796992654-e9e0
- v0.9.36 Published 11 Dec: generic outfit polish in cTorso (tBase flared robe sway + belt flaps TFLC, tShade lighting) for all jobs not in T2 (tools/apply_0936.py, v0936.js, test /tmp/t227.py). Artifact 1796992990-cf97
- v0.9.37 Published 11 Dec: T2 outfits nv/kn/rk/wz/wl/ht/rg (tools/v0937.js), petWolf outline-only via SHM two-pass in shade() (apply_0937a.py), t225 made time-independent (world boss only exists :30-:45). Artifact 1796993983-3b50
- v0.9.38 Published 11 Dec: T2 outfits pr/ab/th/as/gx/ro/sc/mc/bs/mt (tools/v0938.js, apply_0938.py) — every job now has a detailed outfit. Artifact 1796994353-7746
- v0.9.39 Published 11 Dec: player sprite cache (tools/v0939.js: pcState/pcFrame/pcDraw in drawChar; 8 walk + 12 idle frames per look, PCB=2 bakes/frame, LRU 40MB; live for attack/cast/hit/sit/dead/emote/wings/stance-transition/refine>=7; localStorage lumina-nopc=1 disables). Bench: cached draw 30-50x faster; tests t230-t232. Artifact 1796995397-1fde
- v0.9.40 Published 11 Dec: Lunar Frames จักรกลจันทรา (tools/v0940_art.js = RBH/RB3H helpers + LFS side views + RBF front views + RBA summon aura; tools/v0940.js = system; apply_0940.py). me.lfk = active mech {k,t0,end,hp,mhp,cd[3],sh,inv,fly,jam}; me.lfm saved {c cores max 3 (+2/day), own, cd}; me.lfE end anim {kind time|boom|out}. hurtMe→lfHurt; me.hp drops by other paths transfer to mech in lfTick. Net fields lfk/lfe (lfOut/lfNet). HUD #lfBtn/#lfPan, dialog lfUI (kind 'lf'). Knight unlocks at sqS().c>=3; others cost acoin+zeny; core 80 acoin; +1 core weekly claim & world boss. Rules: HP<35% / boss&no red-orange pots / 5 mobs in 260; not in town (inTown) or arena; 1/map (lfMapAt), 1/boss, 10-min cd, max 2 per map no duplicate; 40s; boss ph3 halves time; WB dmg 50%. Test t231 24/0. Artifact 1797000828-8696, commit 7ece8ca
- v0.9.41 Published 11 Dec: map mfactory ซากโรงงานจักรกลโบราณ Lv115-135 (gate x2520 in starfall). tools/v0941_mobs.js = RBM robot art (drone/soldier/spider/golem/boss) wired via NMOB rdrone/rsold/rspider/rgolem/rboss; MT RB0..RB0+6 (4 mobs, boss Astra bk 'astra', reactor core RB0+5, escort drone RB0+6). Kit: stomp, fcone beam, ph2+ drones/18s, ph3 quake+meteor; core spawns each phase (arm 14s), destroying it = bStag 5s. Items mpart (unlock Lunar Frames 40/40/60 + zeny) and lcore (use: +1 core). Props mfProps in ground layer, embers in atmo. decoN 0. Test t232 12/0. Artifact 1797001901-5721
- v0.9.42 Published 11 Dec: Lunar Frame animation (tools/v0942.js = LFA rigged side views {mv,wk,atk:{i,p},hit} + RBB back views + lfDirUpd/lfBody/lfAtkA; front RBF legs lift via LFRL/LFW). Direction from movement (down=front, up=back, else side; attacks force side; idle keeps last), turn squash 170ms, landing squash in intro, idle steam. M.act/M.aat/M.hitT; net lfk[6]=act idx (3=auto), [7]=age. drawPlayer sets o.__y. Test t233 22/0. Artifact 1797003475-4fb6
- v0.9.43 Published 11 Dec: hotbar entries 'a:atk|pick|tgt|sit|lf' (BAC, isBA, baDo; long-press+release = alt action via pointerup on same slot), lfQuick picker #lfPick; bar shows 8 slots/page (index k%9<8; hotMig moves slot 9, adds a:tgt, casters a:atk, lv<=3 a:atk+a:pick; me.hotV saved); removed tgt/melee buttons; skCat atk/sup/def colours (c-*) on bar + skill window; skill window group '🧩 ปุ่มพื้นฐาน'; piloting: slots 1-3 = frame skills (data-lfs), slot 8 = exit (data-lfx), key 8 exits; floating 🌙 hidden if a:lf on bar. Test t234 21/0. Artifact 1797005053-ffa3
- v0.9.44 Published 11 Dec: square rounded hotbar slots (CSS #bar #slotrow .sq radius 10, aspect 1/1.08), floating #lfBtn always hidden, hotMig v2 adds a:lf at Lv30+ (me.hotV=2), menu ☰ button data-act=lf → lfUI. Tests t234 21/0, t235 square check. Artifact 1797006185-1e50
- v0.9.45 Published 11 Dec: combos (tools/v0945.js): me.cmb[4]={n,ic,s[<=4]} saved; hot 'c:i' (isCB, cbSlot, cbRun toggle/cancel, cbTick casts via useSk with CMBin flag, waits cast/pend/acd, skips no-SP/1.5s stuck, stops on stun/death/target dead/arena/piloting); #cbPop progress; skill window group ⚡ คอมโบ + editor cbUI (dialog kind 'cb'); manual useSk cancels combo. skCat refined (damage-around-self → atk, heals → sup, 'ดาเมจลดลง' → def). Test t236 9/0. Artifact 1797007774-f98f
- v0.9.46 Published 12 Dec: bottom boss bar #bhud always hidden (bHud still computes tags → BHI={id,tags,ph}); tgFrame shows nearest boss automatically when no special target, with phase marks (.pm 60/30%), enrage pulse (.en) and warning line (.tgw); astra armor text 'ตีแกนปฏิกรณ์'. t204 updated to read #tgF; test t237 6/0. Artifact 1797011075-314f
- v0.9.47 Published 12 Dec: side chapter (tools/v0947.js) NPC FQN ลุงเกียร์ k:'fq' at mfactory (330,1210); me.fq={s 0-8,c[],tb[],core}; steps talk→15 drones→pike spot→3 tablets→10 mpart→10 each RB0+1..3→core+Astra→Gear; fqKill hooked in onKill participants; fqTick proximity; fqMarks drawn in ground layer; #fqT tracker. Rewards: me.pike/pkOn Pike follower (pkDraw after drawPlayer, net pk), title ACH 'iron' (cn.fqd), strider unlock, lcore. Cards c_rdrone/rsold/rspider/rgolem (.004), c_astra (.1), mini mk2 'ดรอนผู้บัญชาการ' c_rcmd; ALBM/ALBB mfactory. Test t238 14/0. Artifact 1797012974-1018
- v0.9.48 Published 12 Dec: bug sweep (t239 smoke: all maps, new mobs/mini/core/escort kills, Astra phases, 2-player mech/pike, dialogs). Fixes: combo stops if pending target vanished + 25s cap (CMB.t0); reactor-core quest credit in onKill for anyone within 900px; BA long-press alt only when released on same slot. t233 moved to forest (world boss minutes blocked summons). Test t240 4/0. Artifact 1797014729-1903
- v0.9.49 (12 ธ.ค.): โบนัสค่าพื้นฐาน 99 (x99/S99 ใน der; STR ATK+5% + ทุบเกราะ brk m.brkU ใน provK ผ่าน pushFx; AGI FLEE+10 เดิน+5%; VIT HP+5% ต้านมึน/พิษ+20; INT MATK+5% SP+20%; DEX HIT+20 castK×0.9; LUK CRIT+5 คริตีปกติ x1.5), ⭐ หน้าสถานะ, ฉายา ACH s99*. test t242 13/0. apply_0949.py
