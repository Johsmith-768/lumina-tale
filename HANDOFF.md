# Lumina Fields Online — handoff (v0.8.16, 3 Dec 2026)

RO-like multiplayer browser game in ONE HTML file, published as a Claude artifact.
The owner writes Thai → **always reply in Thai**.

## Live artifact
- Slug `f9a3508a-1646-4d8d-ab2e-bf0b26344132` — https://claude.ai/artifact/XpvsNVmSrSRtArPgHUhiHX
- Latest published version at handoff: `1796441592-7c3b` (v0.9.11). Always check with `get_artifact` first.
- Publish: `publish_files` with `files:[{as:'index.html',path:<dist.html>}]`, `base_version` = live version.
- If `get_artifact` says `read:"public"`, publishing is refused → ask the owner to set Share → "Only you",
  publish, then tell them to re-share as "Anyone with the link".
- Capabilities: db (rules `bans` and `gm`: read view / write owner), room, user, downloads.
  room/user only work for the owner (+org/invitees). Public-link viewers play SOLO — this is why
  friends can't play online. Real fix = Firebase migration (owner postponed it: "เอาไว้ก่อน").

## Files
- `index.html` — MASTER source (Thai strings). Edit only this.
- `i18n/build.js`, `i18n/en.json` — build bilingual page:
  `rm -f i18n/missing.txt; node i18n/build.js index.html /tmp/i18n/out.html`
  then add every line of `i18n/missing.txt` to en.json (json.dump indent=1, ensure_ascii=False) and rebuild until no missing file.
  Segments split at digits/emoji/HTML; avoid tiny generic keys that collide.
- `dist.html` — last built output (= what is published).
- `tools/` — debug build + local server. Setup:
  `mkdir -p /tmp/srv /tmp/i18n; cp tools/up.sh tools/add*.py tools/fake3.js /tmp/; cp tools/mkdbg.py tools/mock.js tools/lobby.js /tmp/srv/`
  `bash /tmp/up.sh` (http :8765, dies between calls — run it in the same command),
  `cd /tmp/srv && python3 mkdbg.py && for f in adddrop addui adddm addcz addns; do python3 /tmp/$f.py; done`
  (mkdbg reads /tmp/i18n/out.html → writes /tmp/srv/dbg.html with `window.__g` test hooks).
- `tests/` — Playwright (copy to /tmp). `t80.py` = harness (`page2(ctx,errs,tag,data,keepstor,slot)`, `sv(name,cls,lv,code,inv,z,jlv=)`).
  Regression set: fuzz (must print `page errors: 0`), t16 (2 players/guild/trade), t131, t155, t161, t165 (backup rules),
  t169 (storage), t171 (aura/perf), t172, t173 (elite+look sync), t174 (PvP arena 2 players), t175 (summon items), t176 (archer pets: all states + perf + in-game), t177 (field mobs in game + crowd mode on/off; pins lumina-gfx=2 because auto-quality drops GFX under test load).
  Tip: run tests in parallel groups of 4 (separate processes) — fuzz takes ~5 min; `sed` fuzz classes to ar/rg for an archer fuzz.
- Syntax check: extract `<script>` blocks to /tmp/c.js, `node --check /tmp/c.js`.
- Code lives inside a closure: top-level let/const are NOT reachable from page.evaluate; use `__g` or add hooks in the debug copy.

## Owner workflow (important)
- "ออกแบบ / ขอภาพ / ทำภาพก่อน / ขอคำแนะนำ" → render mockups with the REAL game code (debug page + Playwright) and send PNGs; do NOT implement.
- "ทำเลย" → implement in master, bump `VER`, append Thai `NEWS` (+English in en.json; set `NEWSN` = number of new lines), build, regressions, publish.
- "ทดสอบหาบั๊กแล้วแก้ไข" → test & fix.
- Replies are read on a phone: lead with the answer, short sections.

## Standing decisions
- Faces have no mouth. Lighting = rim light inside `shade()` (RIMON).
- Firebase migration postponed; stays on Claude artifact for now.
- PvP damage (only in arena map): physical ×0.6 (crit ×1.3 ignores DEF; DEF as ×100/(100+DEF) − VIT/2),
  magic ×0.3 with MDEF×1.5, one hit ≤ 30% target MaxHP, hit = 80+HIT−FLEE (5–95), no EXP loss, lifesteal/autocast cards ×0.5.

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

## v0.8.12 (3 Dec) — done
- Lumina Field mobs redrawn: `nSlime/nShroom/nBee/nWolf/nGolem` via `NMOB` in drawMobRaw (old code removed). Mob sprites are built with t=0 →
  dispatcher passes `t||ph*200` and sets `NLIVE=0` (no blink) for sprite frames.
- Archer outfit: `LC` per class, `leafCloak` (cBack, replaces old rg grey cloak), `leafMantle`+`leafClasp` after cTorso, `bracer` on back arm.
- Crowd mode: `crowdTick` (500 ms): ≥4 visible others (+bots) for 1 s → `CROWD=1`; ≤2 for 3 s → off. CROWD → others drawn with `NORIM`
  (no rim light, set in drawPlayer when !mine) and GFX2 DPR cap 1.5 (resize). Existing auto-quality (drops GFX if avg frame >30 ms) still runs.
  Perf (tools/perf/perf.py): 10 geared players 28 → 45 fps (alone 50).
- drawPlayer sets `o.x=x` if missing (pet animation phase per player).

## v0.8.13 (3 Dec) — done
- Nilwan Forest mobs: `nEnt/nMoth/nBear` in master, `NMOB.ent/moth/bear`; old drawMob2 branches removed. Test t178 (forest in game).
- CORRECTION: the v0.8.11 "PvP hits without damage" diagnosis was wrong — t174 flaked because 6 hits sometimes KILL B
  (B respawns at camp with full HP). t174 now also accepts `pvd>0`. The pvHurt change (also accept reported p.x/p.y) is kept as harmless
  robustness; news line reworded.

## v0.8.14 (3 Dec) — done
- Suriya Desert mobs: `nScorp/nWorm/nSwisp`, NMOB.scorp/worm/swisp. Dispatcher uses `T.dv||T.d` (draw-only key).
  MT[10] (desert wind wisp) has `dv:'swisp'`; `d` stays 'wisp' because d drives race (wisp:'formless'), CS list, dA drops and mk() minis.
  Candle ghost keeps the old wisp branch in drawMob2. Mini "Sandworm Mother" (d worm) uses the new worm. Test t179.

## v0.8.15 (3 Dec) — done: EVERY monster redrawn
- Art sources: mockups/art/A.js (skel sking bat ghost wisp=candle), B.js (iwolf igolem snowsp fknight squeen shard),
  C.js (salam imp lgolem drake fdragon), D.js (merman crab jelly siren levi). Each file has a /*REG{...}*/ map d→function.
  Tools: mockups/art/build.py <batches> → /tmp/srv/vxart.html (+__setF toggle, __dm draw hook); render.py out "title" '[[ti,"label"],..]'.
  Integration script: tools/apply_0815.py (inserts batches before drawMobRaw, registers NMOB, removes old drawMob2 body,
  drawMob3, drawSea, dragon via brace matcher).
- NMOB functions now receive T as 4th arg (nMerman uses T.alt for the blue royal guard palette).
- All monster drawing now goes through NMOB; `drawMob2` is an empty stub. Hue variants (starfall, cathedral…) still use T.hue sprite rotation.
- Test t180: warps through dungeon/cathedral/icecastle/volcano/starfall/abyss and spawns every type incl. bosses/minis/minions (GM god on).

## Pending
## v0.8.16 (3 Dec) — done: new skill VFX for mage + knight lines (SHIPPED; tools/apply_0816.py)
- Kit + compositions from mockups/fx/mage.js + knight.js inserted before addFx (test toggles stripped). Hook: `if(MFX[k]){...}` is the
  FIRST branch of playFx's chain (sets vQual from GFX/CROWD/other-player/vPerf). Draw loop: vTick(t) before fx loop, 'vfx' entries go to
  vList, vDrawLayer(t) right before ambient(). darkness(): vfx boom/lbolt/pillar/glow/circle/trail punch light holes (uses now()).
- Old per-skill branches for these keys are now dead code (left in place as fallback). Tests: t181 (all 21 effects, field + dark map,
  GFX 2 and 0). tests/gbench.py = in-game fps prev vs new (dbg_prev.html built from previous master).
  Result: realistic play 37→39 fps (same), light spam 43→39, heavy spam 39→32 (CPU raster, both pages in one browser).
- Next: same treatment for archer, priest, thief, merchant lines (owner will ask "ขอดู…" first).
- (history) Skill VFX redesign mockup notes: mockups/fx/mage.js = VFX kit
  (NFX primitives: shk flash glow trail boom lbolt arcs circle spikes vortex cloud pillar crack shards; VPAL palettes with a normal-blend
  'd' layer so colors survive bright maps) + MFX compositions for fb cb lb nb fball ts sg ms lov jt crk sxp (return = shownum delay).
  build.py patches dbg → /tmp/srv/fx.html (window.__MFX toggle, 'vfx' fx kind in draw loop, __push hook); capture.py records
  before/after with a frozen performance.now clock (45 ms steps). To ship: insert kit before addFx, MFX branch first in playFx chain,
  'vfx' branch in fx draw loop, add vfx to darkness hole() light list; consider fewer particles when CROWD/GFX<2.
  Knight line mock too: mockups/fx/knight.js (adds VPAL steel/blood/star; NFX slash thrust dome beam streaks dust; MFX bash prov mb
  b_end b_thq pierce bb ib hsp). MFX hook now sits at the START of playFx's chain (before k==='sw'), since bash/b_* come early.
  Note FXA aliases: crv/hmf→mb, mam→bash, b_adrn/b_pwt→b_end, acn/fln→fball, so those other-class skills inherit the new looks.
  capture.py args: skills, class, target-x (e.g. `capture.py bash,bb rk 1270`).
  PERF pass (owner asked "ลื่นขึ้นได้ไหม"): vBlob = cached 64px glow textures (key = colours + alpha profile); per-effect quality
  tier e.q (vQual: 2 own / 1 others, GFX<2, CROWD or vPerf>24ms / 0 GFX0 or vPerf>40ms) scales particle counts via vN();
  cap on vfx count for low-priority pieces; all flashes merged into one full-screen fill per frame; circle/crack/crystal
  pre-rendered to textures; particles batched in Path2D; shorter linger. Effects collect into vList and vDrawLayer() draws them
  directly when few, or into a half-res layer (0.4 when slow) when many. Bench (bench.py, interleaved medians, CPU raster):
  heavy spam old 50 / new 35 (was 20–24 before pass); realistic mix ~old (37–49 vs 39–42); light 49 vs 46.
- Owner picked title style #3 (moonlit) + RENAME to "Lumina Tale", tagline "กาลครั้งหนึ่ง ณ ดินแดนสุดขอบฟ้า",
  characters as fantasy-novel illustrations (not chibi). Mock: mockups/title/tale.html (#A two travelers from behind, #B elf heroine
  profile portrait, #C party silhouettes + dragon across moon). Figures = Path2D SVG paths + part() shading + moonlight rim. Waiting pick.
- (earlier) Title screen + logo redesign — MOCKUP only (3 classic novel-cover styles): mockups/title/cover.html (#1 epic dawn, #2 leather tome,
  #3 moonlit tale, #L logos only). Needs /tmp/srv/title/game.html (dbg + __dm hook, iframe for drawCharTo) and fonts/ from npm @fontsource
  (cinzel, cinzel-decorative, taviraj, charm, cormorant-garamond). In-game version would load the same fonts from Google Fonts.
  Current title = #start/#sxTitle (webp logo img, #sxLine canvas lineup, .sxNews).
- Firebase migration: steps explained to owner (Spark: 100 concurrent RTDB connections, ~10GB/mo RTDB download, hosting 360MB/day);
  waiting for owner's firebaseConfig + choice of deploy (GitHub auto-deploy recommended).

## Roadmap / pending (owner-approved plan, doc: "Lumina Fields Online — แผนอัปเดตเกม" in Claude Docs)
1. ~~Archer pets~~ DONE in v0.8.11.
2. Christmas event (v0.9): planned 11–20 Dec, runs until 7 Jan — snow, tree in outpost, santa hats on mobs, gift boxes, Santa NPC exchange, event costumes, boss "มนุษย์หิมะยักษ์". Not started (do mockups first).
3. New Year / login calendar, then mounts, then Firebase gate → v1.0.
4. Small: bag "sell all materials" + filters; PvP heal 70% + status effects vs players; summon items #3 (ม้วนเรียกฝูง) & #4 (กรงสัตว์ป่า, arena);
   gradual monster redraws (start with Lumina Field); leveling-guide doc still uses old names.

## v0.8.17 — archer/priest/thief/merchant skill effects (shipped)
- `mockups/fx/others.js` merged by `tools/apply_0817.py` (MFX2 → Object.assign(MFX)). New primitives: motes, ray, smoke, net, cart, cone, spin, dspikes; trail styles arrow/dagger/ball.
- playFx hook now `const _F=MFX[k0]||MFX[k]` and passes `dmg` (heal/aid show the heal number through HEALN; sanct uses dmg for zone length). FXA aliases still feed old fallback + sounds.
- ctm reuses the 'mam' effect. stl still has no effect.
- Test t182 (all 40 keys, field + dark map, gfx 2/0; clears vfx per key because the global cap drops low-priority pieces when >130).
- gbench2.py = gbench with the new skill sets. Heavy prev ≈30 / new ≈33, real 41 / 40, light 35 / 40 (noisy CPU raster, roughly equal).
- Preview gallery artifact: 4WTNfzCRQFzTo3ofkgJ7ZW. Preview tools: build2.py / capture2.py (build2 now needs the pre-0.8.17 dbg since MFX2 is merged).

## Wings — mockups (shipped in v0.8.18, see below)
- `mockups/wings/wings.js`: WNG.{seraph,dragon,luna,astral,phoenix} (draw right wing; mirrored), `drawWings`, `wingPlayer` (float 12±3px, ground shadow, NOSH=1 for body). `sea.js` = sky/sea concept scene.
- `build.py` → /tmp/srv/wings.html (hooks drawPlayer: `window.__WING` puts wings on me; `__drawP(ctx,o,x,y,t)`; `o.nobar`). `shot.py` (in-game GIFs; shifts Date +12h and advances fake clock after warp so the warp fade is done), `seashot.py`.
- Gallery artifact MrGQX8VptvQPzcThgVQhWi. Plan: eye-slot items with `wing:` key; send via look sync like `ey`.

## Unique rainbow monsters — mockups (shipped in v0.8.18, see below)
- `mockups/unique/unique.js` (m.un = unique: EK 1.85, rainbow rim glow from 6 cached eGlow colours, conic ring, sparks + light crown; m.unm = minion idx → elite-style glow in UNPAL colour). `icons.js` = item icons. build.py → /tmp/srv/uniq.html; shot.py field,forest,desert; iconshot.py.
- Gallery artifact WwjzijX3aLrJ8QyGjL81ED. Design: no normal drops; prism shards 100% (5–12 each hitter), prism card 3%, unique item 1% (prism accessory, rainbow cloak, prism glasses [eye slot], rainbow egg); shard shop 30/120/500/800 (prism wings).

## v0.8.18 — wings + unique rainbow monsters (shipped)
- Patch: `tools/apply_0818.py` (inserts `tools/v0818_data.js` right after the PVT line, `tools/v0818.js` before drawPlayer). Re-run from a v0.8.17 index.html.
- Wings: items wseraph/wdragon/wluna/wastral/wphoenix/wprism, sl:'eye', ic:'pwing', ev codes ws/wd/wl/wa/wp/wr (added to EVS so others see them via `ey`).
  drawPlayer → wingPlayer (body floats, legs still: o.mv/o.wk forced off while drawing body, lean while moving, ground shadow scales).
  Aura = one shadowBlur per wing via offscreen canvas (WCV), only when GFX>0 and (mine or GFX2 & !CROWD). Cost in CPU raster ≈1–2 ms per winged player.
- Unique monsters: clones appended to MT per normal type: unique (T.un, ub=base idx, lv/hp/exp = highest-level mini, atk ×0.9, sc×1.75) + minion (T.umn, hp 10%).
  Both have minion:1 so pools/quests/pets/bands ignore them. UQT[base]=[u,mn].
  Host: uniqRoll on band refill (p=1/1200 × (1+kills/250), cap 3%; 1 per map; cooldown 30–60 min after kill; UQS per map, resets on host change).
  uniqMake converts the spawned mob (type change now synced: syncFromHost updates m.t), 4 minions. Passive (ag 0); hit → whole pack targets the hitter.
  Shield: unique takes 20% while any minion of the same base is within 700. Affix = UAF[id%5]: warp, split (at 50%), reflect (5% back, client side), regen (1%/s while shielded), burst (bossEvent nova on death).
  Loot (onKill → uLoot, no rollDrops): shards 5–12 (+2 with rainbow pet), prism card 3% (pc_<card>, stats ×1.5 +3% ATK/MATK, prism frame), unique item 1%.
  Participants = only players who damaged it (m.dm). me.uk (base indices) and me.lud saved in ser().
- Unique items: uprism (prz: every 6th hit undoes element resist ×1.25), ucloak (ucl: <25% HP → me.hid 3s, 90s CD), uglass (ev 'pg', pgl: rainbow dot on minimap), uegg (rainbow pet: me.pet.rb, synced as pt[2], hue-rotate filter).
  nt:1 = character-bound: no sell, vend, trade, shared storage. uq:1 → rar 'boss'.
- Craftsman tab 🌈 ปริซึม: wings 300/300/300/400/600/800 shards + zeny; prism cards 500 shards, only for bases in me.uk (r[5]='uk:<idx>').
- Test t183 (wings sync, unique spawn/sync/shield/loot/craft/egg/cloak/prism/bound). No dye or protection stone (not in game).

## v0.8.19 — wing bug fixes (tools/apply_0819.py on top of 0.8.18)
- drawCharFlash restored NOSH to 0 and always drew a ground shadow → floating shadow under a winged player's feet when hit. Now keeps the caller's NOSH.
- Lean rotated the whole drawPlayer (name plate + HP bar tilted). Now wings rotate in their own save and the body via `o.__ln` inside drawPlayer's translate block.
- Off-screen wing box enlarged to X0=-34,Y0=-112,150x190 (luna tail reached y≈53 of 54, phoenix tips y≈-92 of -96).
- Craft note "uses unrefined gear" only when a recipe consumes gear.
- Checks: /tmp/wmatrix.py (6 wings × idle/move R/move L/attack/hit/sit/gfx0/dark), /tmp/wclip.py (extent per wing), t183.
- (fixed in v0.8.20) refine ground aura used to float with a winged body.

## v0.8.20 — wings: higher float, ground stuff stays on the ground (tools/apply_0820.py on top of 0.8.19)
- Float height 13→21 (sit 4). `WFLY` flag: drawChar0 skips groundAura and the 3rd-job glow while a winged body is drawn; wingPlayer draws them at ground level instead.
- Name plate and HP bar are offset by `o.__fy`, so they stay at ground level under the aura ring.
- Before/after captures: mockups/wings/aura/ (/tmp/aura.py builds them from /tmp/srv/dbg19.html vs dbg.html).

## v0.8.21 — name plate fix (tools/apply_0821.py)
- v0.8.20 moved name + HP bar to ground level but title («ttl», y+39) and guild name (y+41) stayed at the floating body → guild/title landed on the name. Both now add `o.__fy`.
- Before/after: mockups/wings/aura/nameplate.png (/tmp/nm.py).
- Pre-existing (not wing related): a pet walking beside the player can overlap the guild name with its own name label.

## v0.8.22 — name plate below the refine ring (tools/apply_0822.py)
- Owner picked option 1 of mockups/nameplate/compare.png (np.js has all 4 options for reference; /tmp/npshot.py).
- drawPlayer: `NPY=(o.__fy||0)+npRing(o.ar)` (+7:10, +8:11, +9:12, +10:15 px, 0 when dead) offsets name, HP bar, title, guild.
- Before/after: mockups/nameplate/after_v0822.png.

## v0.8.23 — headgear on Assassin / Guillotine Cross (tools/apply_0823.py + tools/asmask.js)
- drawChar0 skipped drawHead for c==='as'||'gx' (their hood was always drawn). Now with a hat: hair + `cMaskAs` (eye band, eyes, brows, face mask; gx keeps red eyes) + drawHead.
- Check: /tmp/hat.py renders 21 classes × 11 hat looks (mockups/hats_all_classes.png). Only the as/gx rows changed vs before; all other classes already showed every hat.

## v0.8.24 — endless tower, daily challenges, coin exchange (tools/apply_0824.py + tools/v0824.js)
- Mockups first: mockups/endgame/*.png.
- Endless tower = map `etower` (clone of `tower`, `endless:1`, own room). Tower Keeper dialog has tabs (twTabs/twMode) for Lv90+; etUI start buttons 1,11,21… up to floor(best/10)*10+1 → me.etSel, sent as presence `es`; host starts at the lowest `es` (etStart).
  Host etTick states: 0 idle → 1 countdown 12s → 2 floor (etFloor: mods via etMods(r,f) seeded, 2 mods from floor 20; etSpawn: 4 nearest-level normal types, count grows with floor/party, elite chance f*1.2% (all with ★ mod); f%5 mini, f%10 unique via uniqMake) → 3 rest 6s → next floor; 5 = time-out fail (time mod: 60s) → reset.
  TW sync adds index 4 = mods csv; f clamp 999 and s 0..5 for endless.
  Mods: fast (host speed ×1.5), dark (darkness()), half (updMe halves HP gains), elite, boom (bossEvent lance on non-boss death), time.
  Clients: etWatch → etClear(f) on s3: record me.cn.etb (presence `eb`), challenge progress, rewards every 5 floors (tcoin 5+f/5, pshard 3+f/10, orange 5, gbox at %10). ACH et50/et100 titles.
- Challenges (Lv90+): Adventurer Guild tabs (qTabs/qTab): daily 3 of elite(map)/tower/pvp/mini/k80/boss (me.chd), weekly unique kill (me.wk). Rewards acoin (+50 for all 3), weekly 150 + random prism card. Hooks: chKill in onKill participants block, chEv('pvp') on arena kill, chEv('tower') in etClear.
- Coins are items acoin/tcoin (nt:1, w:0). Craftsman tab "🪙 แลกเหรียญ" (CRR r[4]='coin'); r[6]='m' → once per month per item (me.cm, crLimHit/crLimUse).
- Saved: chd, wk, cm (+ cn.etb). Test t184. Note: walking away from an NPC closes its dialog, so tests must open + click in one evaluate.

## v0.8.25 — owner (GM) tools (tools/apply_0825.py + tools/v0825.js)
- New db rule `gm` (read view, write owner) declared BEFORE publishing. One doc `gm/state` = {notice[], pin, bonus, gifts[], sanc{uid:{k,until,n}}, ou(owner uid), t}; gmWatch (started from banWatch) → GMS (gmClean sanitises) → gmApply.
- Menu button "🛠️ เจ้าของเกม" (cloud.gm only) → gmUI2 with tabs say / ev / gift / pl / mod (mod = old modUI with tabs on top). Clicks: GMCK keys → gmClick (async, owner only).
- Notices: id/at/ttl, shown once per device (localStorage lumina-gmseen) as #gmBan banner + sys line; scheduled ones fire from the 1 s gmTick. Pin + bonus show in chip #gmI under the minimap.
- Bonus: gmExpK() in gainExp, gmDropK() in rollDrops. Gifts: to 'all' or a uid, until date; claimed ids in me.gc (saved), not for GM test chars.
- Sanctions by account uid (room p.by is platform-provided, can't be faked): mute (chat() blocked + showChat drops their lines), kick 10 min / ban 1 d / 7 d (banned() includes gmBlk → peers filtered; the target self-blocks with blockScreen). Permanent bans still bans/list.
- Invisible (owner): netTick/globPush send {gmh:1}; receivers skip gmh===1 only when p.by===GMS.ou; electHost ignores the invisible owner; chat blocked while invisible.
- Player menu (tap a player) shows sanction buttons for the owner. Warp-to-player uses lobby presence `mp` + gmFollow.
- Test t185 uses tools/fakedb.js (BroadcastChannel+localStorage db with user.id/isOwner via window.__fakeBy/__fakeOwner).
- Not done: viewing another player's inventory (needs a server); remote spawns in a map you're not hosting.

## v0.8.26 — hat / shield refine visuals (tools/apply_0826.py + tools/v0826.js)
- Hat (head item with hv): +7..+9 glowOn around drawHead (hatGlowOn); +10 = hatHalo (14 rotating rainbow rays + ring, drawn before cBack so the head/body cover the centre) and hatSparks (5 twinkling rainbow 4-point sparks over the hat front, after drawHead).
- Shield: cShield ends with glowOff();shSheen(r,t) (+9 moving white band, clipped) ;shSparks(r,t) (+10 orbiting rainbow sparks).
- New presence field `hrf` = hrfOf(p) (head refine 0..10, 0 if no hv); receivers clamp cl(p.hrf|0,0,10). Added to me / own bots / inventory portrait / char-select draw objects. Remote bot arrays don't carry it (0).
- Mockup source: mockups/refine/rf.js (hatRays = old rejected version). Test t186.

## v0.8.27 — 10 helmet + shield sets (tools/apply_0827.py + tools/v0827.js + tools/v0827_data.js)
- Items xh_<k> (head, hv=<k>) and xs_<k> (shield) for k in abyss, coni, aseraph, waste, void, chrono, bone, valk, plague, shogun. Lv110–125, existing stat keys only. Set per pair in SETS (id 'x<k>', 2-piece bonus).
- Drawing: HY[hv](t) dispatched first in drawHeadNew; SHY[letter](t) first in cShield. SHV maps xs_* → A..J, SDRE now /^[wkdA-J]\d{1,2}$/, HVS includes the 10 hv keys (remote validation).
- Sources: tcoin 350 monthly (abyss, coni, shogun), acoin 500 monthly (waste, valk, plague), prism craft pshard 400 + 60k zeny (aseraph, void, chrono), Eternal Star Dragon drop (bone: dr .08 each, mvp .15).
- Mockups: mockups/refset (rs.js, helmets/shields png+gif). Earlier wing-matching hat/shield mockups in mockups/wingset are NOT implemented. Test t187.

## v0.8.28 — draw hardening (tools/apply_0828.py)
- Owner report: after taking wings off, own character vanished (only ground aura + a pick-target ring left). Could NOT reproduce (brute-forced classes × hats × eye/mouth items × refine × hit-flash × GFX; UI unequip flow; state-leak probe per Ls entry). Hardening instead:
  - draw() = try{draw0()} catch → drawErr + reset main ctx; rAF always re-armed (a throw used to freeze the frame).
  - Each Ls entry drawn inside g.save/try/finally g.restore + alpha/composite/shadow reset; errors → drawErr('obj').
  - drawErr keeps last 8 in ERRL + localStorage 'lumina-errlog' {t,w,m,st,n,v}; the owner (cloud.gm) gets one toast per session with the message.
  - darkness() hole(): skip non-finite positions (a player whose x/y is NaN right after a warp used to throw every frame → black screen on dark maps).
- Emissive "glow in the dark" pass is still only a mockup (mockups/emissive/emi.js), not implemented.
- Test t188.
- Tower NPC end-to-end test t189 (Lv20/50/95 requirements, tabs + mode memory, 5-floor run + chest + cooldown, endless start/floors/record/death). en.json: ผ่านชั้น → 'Cleared floor'.

## v0.8.29 — every shield has its own look (tools/apply_0829.py + tools/v0829.js)
- kshield (Death Knight) and stshield (Star) had no SHV entry → drawn as the iron shield 'k'. Added SHY.K / SHY.S, SHV kshield:'K', stshield:'S', SDRE /^[wkdA-JKS]\d{1,2}$/.
- Rule for new shields: add an SHV letter + SHY drawer + extend SDRE, otherwise they fall back to the iron shield. Test t190 checks all 15 shields have distinct looks and sync.

## v0.8.30 — element badge layering (tools/apply_0830.py)
- .ico .eld (element badge, z-index:2) painted over the sticky dialog title (#dlg .tt z-index:1) while scrolling the bag. Fix: .ico{isolation:isolate} (badge z-index stays inside the icon), #dlg .tt z-index:5, sticky bars (.isheet,.kdet,.selbar,.rfbar,.skbar,.stbar,.jft,#selBox.sxFoot) z-index:4. Before/after: mockups/eld_fix.png.
- Legendary weapon designs (5) are mockups only: mockups/legend (leg.js, legend.png/gif), awaiting owner choice.

## v0.8.31 — Astral Cipher legendary weapons (tools/apply_0831.py + tools/v0831.js)
- Items (Lv120, nt:1 uq:1, cs:2, all stats +6, atkP/matkP +8, acM:8 meteor autocast): lg_great (sw line, atk 380, two), lg_staff (mg, atk 110 matkP 158), lg_bow (ar, 250, two), lg_scep (ac, 240, healP 15), lg_katar (as, 270, crit 8, two), lg_dag (th, 230, crit 12), lg_ham (mc, 260).
- Look: WSX lg_* → AST.* (galaxy fill via asGal); bow has its own branch in cWeapon (o.ws==='lg_bow' → AST.bow). lg_bow is in WSX as a no-op only so isSig/wsOf accept it.
- Material astcore (แก่นดารา): Eternal Star Dragon dr .2, mvp guaranteed.
- Craft: CRR prism tab, area 'et:100' → crOpen checks etBest(me)>=100; locked rows show "ผ่านหอคอยไร้ที่สิ้นสุดชั้น 100 ก่อน (ตอนนี้ N)". Recipe astcore 5 + pshard 800 + 500,000 z.
- Mockups: mockups/legend/astral.js, astral_set.png/gif. Test t191.

## v0.8.32 — icons match the worn look (tools/apply_0832.py)
- shBody(ty,t) = shield drawing split out of cShield; drawIcon 'shield' uses shBody(SHV[id]) for every shield with a look.
- drawIcon head (cap/crown) with I.hv in HY → skin head + HY[hv]. iconSig handles lg_bow via AST.bow.
- Paper-doll slot names: 2-line clamp instead of single-line ellipsis.
- Sheets: mockups/icons_fix.png, mockups/equip_fix.png.

## v0.8.33 — glow in the dark (tools/apply_0833.py + tools/v0833.js)
- LK=lightK() each frame (field dusk duskK(), dark map / etower 'dark' mod ≥ .55; 0 when GFX<1). While drawing, emiPush() queues {k:wing|aura|halo|rf|body, M:transform, A:alpha} — only when g===main, not inside the pass (EMIN), and not for hidden players (EMH set around hidden others / hidden or GM-invisible me).
- After darkness(): emiPass(t) (wrapped in try → drawErr('emi')) redraws additively: wing bloom + wings, refine glow sprites, hat halo/sparks, ground aura; 'body' = warm personal light + refine-colour light + character redrawn at .62·L·k with NOSH=1 and WFLY=1 (no double ground aura) + rising sparkles (rainbow at +10). Body glow needs max(wr, ar, hrf, shield refine) ≥ 7.
- Hit-flash path queues the body too (drawCharFlash draws offscreen).
- Bugs found+fixed while testing: hidden assassins would have been revealed by the body redraw (EMH); double ground aura under flying players (WFLY in redraw); missing loop brace in the mockup code.
- Test t192 (brightness dusk on/off, day off, hidden stays hidden, dead not lit, GFX0 off, dark map).

## v0.8.34 — smoothness (tools/apply_0834.py)
- Profiled with CDP (/tmp/prof.py pattern: Profiler + rAF frame times, inclusive per function).
- Main leak: emiSpr cached glow sprites by exact rgb; rainbow (+10) colours change every frame → new 64px canvas every frame (GC + allocation stutter). Now keys quantised to 51-steps, cache capped (300).
- hatHalo: 14 linear gradients per frame → pre-rendered ray sprite per 15° hue step (haloSpr), glow via emiSpr. Same look (rays pulse via scale).
- Dynamic resolution DRS (st [1,.85,.72,.6]): every 2 s, avg frame >21 ms → step down canvas resolution (DPR*DRS, never below 1); <14.5 ms for 3 windows → step up. Independent of the player's graphics setting.
- When DRS<.8, own wings skip the offscreen shadowBlur aura (hi path).
- Headless numbers (DPR 2, +10 set, prism wings, dusk): max frame 74 → ~38–48 ms, avg 29 → 18 ms (headless raster is CPU, phones differ).
- t16 guild invite step is timing-flaky under load (passes on rerun).

## v0.8.35 — no flicker (tools/apply_0835.py)
- Owner video: screen flashed blank. Cause: resize() (sets canvas width → clears it) called from rAF ticks outside the draw (v0.8.34 DRS, old auto-quality GFX--, CROWD toggle in crowdTick, setGfx) → one blank frame shown.
- Now all of those set DRSP=1 and draw0 applies resize() at its very start, then draws the frame. Only the real window 'resize' event still calls resize() directly.
- DRS hysteresis: down after 2 windows avg >24 ms (then locked 60 s), up only after 5 windows <12.5 ms (lock 30 s).
- Test t193 samples the canvas every frame under forced load: 0 blank frames.

## v0.8.36 — counter-attack in GM god mode (tools/apply_0836.py)
- rtHit() returned early for me.gm&&me.god, so a GM character never fought back (owner video: golem Lv112 swinging, Miss/Lucky, no reply). Now only skipped when AUTORT is off or dead. mobHitMe already calls rtHit before the hit roll, so misses/Lucky dodges trigger it too. Test t194.
- v0.8.36 second publish: owner said the video char was NOT a GM. Real cause: the target was "locked" (me.lk=1 — set when you walk while having a target; the char then idles next to it). rtHit returned whenever me.at was set, so a locked idle target blocked fighting back. Now `if(me.at&&!me.lk||rtBusy())return` → a locked target no longer blocks; rtStart unlocks and attacks the attacker. t194 covers god / normal / locked.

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

## Source layout (from v0.9.50)
- index.html is now BUILT from src/ (44 parts in src/order.txt: page/*.html + js/00_core.js … js/39_start_news.js). Do not hand-edit index.html.
- Build: `python3 tools/build.py` (or `--check` to confirm index.html matches src/).
- Version scripts: `sys.path.insert(0,'tools'); from srcpatch import rep, add, done` → `rep(old,new)` finds the one src file that holds the text; `done()` writes parts and rebuilds. Then i18n/debug/tests/publish exactly as before.
- The split was verified byte-identical to v0.9.49 (tools/split.py, one-time).
- Source split (12 ธ.ค., commit 3685f1b): game file unchanged, not republished.

## v0.9.50 — item data table + 10 full helmets (tools/apply_0950.py; artifact 1797047849-424f)
- src/data/items.json: every pure-literal item block (318 items, 19 groups named by area: basics, drops_early, ice_castle, gear_mid, skins, helm_shield_sets, moonlight_set, helmets10 …). Code keeps the order: `Object.assign(IT,ITJ.<group>)`. build.py inlines `/*@json:data/x.json*/{}`. Generated items (card loops, prism variants, Object.assign patches with expressions) stay in code. Verified: final IT identical to v0.9.49 (dump compare). tools/extract_items.js was one-time.
- Add/edit plain items in items.json from now on (one item per line).
- Helmets: src/js/17b_helmets10.js (art HMZ0 from tools/helmets10_draft.js, HMZ keys 'hz_<k>'), items xz_<k> (head, hv 'hz_<k>', Lv100). drawChar0: HZK=HMZ[o.hv] unless a skin item (o.skn) → hides hair/face/hats/face accs, keeps class outfit (incl. CLK templar). Refine +7 glow, +10 sparks. Icon branch in 23_item_icons. HVS has hz_* (net validated).
- Sources at the crafter (CRR, tools/v0950_crr.txt): tcoin 300 monthly sol/bph/oni/jug · acoin 400 monthly aby/wyv/ver · pshard 300 + 50k aut/ser/ast.
- Test t243 16/0 (stats, equip, remote hv, icons, crafter, gallery /tmp/hz_gallery.png). t187 filter updated for the 2 new prism helmets.

## v0.9.51 — skill names, combo drag, skill miss (tools/apply_0951.py; artifact 1797049653-1bbf)
- Hotbar skill slots: full SKL name in `<b class="sn">`, 2-line clamp, 9px (rule `#bar #slotrow .sq b.sn` must beat the older #slotrow b rule). abbr() is no longer used for slots.
- Combo editor: `.cbq[data-cbq]` pointer drag → elementFromPoint target `.cbov`, splice reorder; ◀/✕ buttons unchanged.
- Physical skills can miss: pd() rolls skCh = cl(98+HIT-1.6×mobLv,60,100) (basic stays hitCh 78+HIT-1.6×lv, 8-98). Miss → 'MISS' num, returns 0, dealt() ignores ≤0 dmg within 200 ms of m.msT. PvP (m.pv) unchanged. hitWarn toast (basic chance <60%, once per mob type per 2 min) from pd misses and basic misses; tgFrame shows a 🎯 HIT line for bosses/elites.
- Tests: t244 (bar screenshot), t245 10/0 (miss rate, no-damage miss, DEX99 never misses, warning, drag reorder). t221 tester now DEX 99 (Templar skills could miss).
- Pending item 6 "dragon hidden while flying": unclear; boss 'fly' event (Fire Dragon King P2/P3) fades the boss to 12% and lifts it 160px (bOff in 25_boss_framework.js). Asked the owner.

## v0.9.52 — monster table + 🎯 weekly hunt board (tools/apply_0952.py; artifact 1797056091-40e5)
- src/data/mobs.json: pure-literal MT blocks (53 monsters, groups fields/forest/ice_castle/tower_guard/starfall/mfactory/cathedral/sunken_city/xmas/golem_core/bone_pile/dragon_egg). Order kept: `const MT=[...MTJ.fields]`, `MT.push(...MTJ.x)`. Blocks with expressions (volcano VB summons `mn:VB+k`, elite/rainbow/minion generators, MINI mk) stay in code. Verified MT identical to v0.9.51 (153 entries, dump compare). tools/extract_mobs.js one-time.
- Hunt board src/js/21b_hunt.js (after 21_tower_daily_gm): me.hb={k:weekKey(),lv,b:[{ty n|h|b,t,n,map,need,have,cl}],rr,ch}, me.hbw weeks. Seeded by week+name. Pools: spawnable band mobs (not boss/mini/minion/rainbow/pvp, no tower/arena/endless maps); normal L-6..L+2 (60), hard L+4..L+10 (30), boss = MINI of any map L-20..L+12 (2). Prefer different maps. Reroll once/week 5,000z with wider ranges. Rewards hbRw: exp/jx = mob exp×need×f (n .6, h .8, b 8), zeny lv×need×(10/14/400). Chest: 60 acoin + random card from bill mobs' drops. ACH 'hunter' at 4 chests. Bills re-find their monster by name if MT indexes shift.
- Credit: hbKill(t) next to questKill(t) in the kill path (participants `ps`).
- Tabs: qTabs shows from Lv10 (ประจำวัน + 🎯 หมายล่า; ท้าทาย/ประจำสัปดาห์ still Lv90+). questUI routes qTab 'h' → hbUI. Dispatcher: data-hbdo / data-hbrr / data-hbchest.
- Test t246 19/0 (real kill credit, reroll, claim, chest, title, name re-find, week reset, Lv9/10/140). Mock draft tools/hunt_mock_draft.py.

## v0.9.53 — character select fits a phone screen (tools/apply_0953.py; artifact 1797056945-7ce2)
- Stage view (เวที): `#sxSel .stgm/.stg` flex:1 1 0 (min 150px) so the stage takes only the space left; hero canvas height = stage − 92px (max 300); compact footer (sxBig 46px). Checked no scroll at 360×520/592/700, 390×664, 412×800 with GM + account rows.
- `#selBox .sxLinks` is a 6-col grid: 3 buttons per row; GM + account chip share row 2 (each alone → full row). Uses :has().
- online/fbshim.js: account chip (#fbAcc) now goes INTO `.sxLinks` via window.__accPlace(), called by renderSlots after every re-render (no 1 s flicker); corner style kept in FBACC. Checked in online test build (python3 build.py test).
- Grid view (ตาราง) still scrolls (6 cards); not changed.

## v0.9.54 — LUK 99 drop bonus (tools/apply_0954.py; artifact 1797067906-ca6a)
- Correction: drops were never host-rolled. rollDrops runs on each participant's own client inside the kill path (`ps.includes(my6())`), so loot is already per player. LUK 99 now multiplies the player's own T.dr chances ×1.1 (relative). The crit ×1.5 from v0.9.49 stays. Test t247 (0.201 → 0.223 over 40k rolls).
- promo/ folder: promo images (LuminaTale_sq/wide/story/feat.jpg, compose.html) and the TikTok clip (LuminaTale_TikTok.mp4, scripts in promo/clip: stepped-clock capture clock.js + clip_cap.py, captions cap.html, original music music.py, render.sh).

## v0.9.55 — damage numbers stack instead of overlapping (tools/apply_0955.py; artifact 1797069088-3c85)
- Cause: num() placed a new number by k = count of near numbers within 650 ms; at ≥4 hits/s (archer AGI 99, delay 250 ms) k sat at 4-5, so new numbers spawned on the same 2 spots and drew over the older ones (looked like they vanished after ~0.25 s). The 40 cap was not the cause (measured).
- Now: new number at the hit point (±9 px), live numbers nearby get offT += 22 (27 for big) and ease up (n.off); past 90 px they fade out in 260 ms, so ~4 newest stay readable. 'รวม' totals untouched.
- Traces: t248 (per-skill counts, no early cap removals), t249 (stepped-clock frame trace of positions).

## v0.9.56 — 3-hit rhythm for basic attacks (tools/apply_0956.py, src/js/10b_hit3.js; artifact 1797096140-88b8)
- basic(): S3=h3Step(m,D) (me.h3={n,t,tg}); chain resets after max(1.2 s, 2.6×attack delay), new target, or begin() (any skill). K3 = .95 for hits 1-2, H3P[wt] for hit 3 (120%; dagger 105% + h3Bleed 3×≈5% ticks; katar 90% but forced crit). PvP uses the same pct via pvPd.
- Hit 3 is still ONE hit (one dealt, cards/armor break/steal once). Extras: sword aoe 95 px 40% to others; staff aoe 70 px 40% to others; mace 25% root 1.5 s (dealt st 2, not bosses/WB) shown as "💫 มึน!".
- Net: hit 3 sends pushFx('h3',…,c) c: 1 crit, 2 double, bits 2-4 weapon index (H3K), 32 stun → h3Play draws h3Fx + number "ฮิต 3!" and sets o.h3P for h3Pose (body move in drawPlayer: sword spin flip, bow lean, dagger lunge, mace hop-smash, katar dash, staff lift). Pips under own name: h3Pips.
- Test t250 14/0 (cycle, resets, avg dmg by step 323/329/426, skill reset, remote pose for all 6 weapons, bleed, stun ≈25%). Mock GIF mockups/hit3_rhythm.gif; capture tools/h3_cap.py (+pinRes hook: GFX/DRS pinned for captures).

## v0.9.57 — dragon body outline fix (tools/apply_0957.py; artifact 1797097167-bd75)
- Checked all 153 monsters (tools/mobcheck/mobgal.py renders each with mobArt → contact sheets; dark-interior ranking). Found: nDragonCore (drake, fdragon K: Fire Drake, Fire Dragon King, Star Dragon, shadow dragon) stroked the neck's closing edge and the front-leg tops on top of the body → dark lines across chest/belly.
- Fix: front legs drawn before the body; neck filled with SHM=2 (no stroke) then outlined on its open outer edges only (silhouette pass SHM=1 unchanged).
- Note: t204 "phase 3: stomp + quake ring" now fails on v0.9.56 too (boss AI timing window on this slower machine) — not related.

## v0.9.58 — invisible floating joystick (tools/apply_0958.py, src/js/32b_joystick.js; artifact 1797098258-4700)
- Touch/pen only (pointerType); mouse keeps the old hold-drag. joyDown on every canvas pointerdown records a candidate; joyMove turns it on after 12 px (clears target/npc/pick/cast), DOM ring #joyR + nub #joyN (pointer-events none), dir = unit vector, nub clamped 48 px. joyTick (start of updMe) sets me.tx/ty 80 px ahead. joyUp (window pointerup/cancel, same pointerId) stops the hero.
- Multi-touch: other fingers may tap things, but a second-finger ground tap returns before moving; a monster tapped meanwhile is stored in JS.tg (me.at cleared each tick) and becomes the target on release.
- canvas setPointerCapture now in try/catch (it threw on synthetic/inactive pointers and aborted the handler).
- Setting ☰ → ตั้งค่า "อนาล็อกเมื่อแตะแล้วลาก" (localStorage lumina-joy, default on); one-time tip lumina-joytip; help text updated.
- Test t251 13/0 (dispatches PointerEvents with pointerType 'touch'). Demo GIF mockups/joystick_demo.gif (tools/joy_cap.py, draft tools/joy_draft.js).

- v0.9.59 (13 ธ.ค.): แมพใหม่ หุบผาวายุ canyon Lv56–70 (js/25b_canyon.js, data groups "canyon" in mobs.json/items.json; MT index CY..CY+3 + mini at the end so old indexes never move). Mobs cram/gsprite(ranged)/adillo/teagle, mini ราชันตัวนิ่มหินผา (c_madillo), cards c_cram/c_gsprite/c_adillo/c_teagle, mats cn*. Portals ice castle ⇄ canyon ⇄ volcano (old ice→volcano kept). Warp unlock canyon:56, album page + title al_canyon, VSMAPS. Mob sprites: inner part outlines off (SHM=2 while baking), outer ring 1.4 → outer outline only. Tests t253 (+regress t239/240/245/246/250/251).
- v0.9.60 (13 ธ.ค.): fix — load sanitiser (migrate) wiped combo (c:N) and basic (a:x) hotbar slots every login; now kept when valid. New ★ Skill Mastery: me.skm={id:0..5} for maxed active non-free skills, 1 spare skill point per rank, +2% skill damage (via CPK in exec/execG, also kept for delayed ground waves GZ.k) and −2% after-cast delay per rank. Counts toward skCap in saneSave, clamped/validated on load, refunded by skill reset. UI: ★ button replaces + on maxed rows. Test tools/t254.py (11/11).
- v0.9.61 (14 ธ.ค.): SONGS.canyon (D mixolydian, drum 'canyon' = hand-drum + wind gust). Note: maps without a SONGS entry are silent (AU.want=MAP.id) — cathedral, starfall, mfactory still have none. Bow hit-3 arrows: addFx('arrow',…,{big:1}) drawn ×1.7 with dark outline, red fletching, gold head and light trail. Drafts kept: tools/dragonknight_draft.js (mount art), tools/boxer_draft.js (Muay skin; needs CSK hand-wrap hook for real use).
- v0.9.62 (14 ธ.ค.): SONGS for cathedral (A minor, slow, bell), starfall (E major waltz 6/8, bell+arp), mfactory (D minor square lead, new drum 'factory': kick/clank/hat); etower shares tower's song. Every MAPS id now has music.
- v0.9.63 (14 ธ.ค.): balance pass. Canyon atk to level curve (cram 270, gsprite 275 + hp 8800, adillo 315, teagle 340; mini follows ×1.5 = 473). Mastery after-cast delay −1%/rank (max −5%), damage still +2%/rank → max skill-spam DPS ≈ +16% (was ≈ +22%). Spare points at 3rd job Lv50 (cap 149): rk 19, lu 9, wl 9, rg 44, ab 15, gx 19, sc 29, mt 19.
- v0.9.64 (14 ธ.ค.): title screen redesign (styles block "v0.9.64 title screen"): news card moved under the logo (order:2), shows NEWS.slice(-3) newest first, 2-line clamp, whole card opens newsAll; tap-to-start is a glowing pill at the bottom (order:3); compact glass chips; fullscreen label "ย่อจอ". fbshim account pill centred, glass style, email local-part only on title. Note: NEWSN is NOT a count of new lines (it only grows) — title no longer uses it. Draft for next map: tools/mushwood_draft.js (ป่าเห็ดเรืองแสง Lv34–41).

- Test tooling fix (17 ธ.ค., game unchanged, not republished): tools/mkdbg.py was an old copy — hooks added after v0.9.12 (bIn, BST, lfPos, bev, WBT …) had only lived in /tmp/srv and were lost, so most tests after t203 threw "__g.x is not a function". Now `window.__g` is a Proxy: any name not in the list is read from the game's closure by direct eval (and assignment writes the game variable, e.g. `__g.bAI=wrapper`). New tests never need a hook. Rebuilt test helpers benchChar(C,off) / parity(C,off,mv) for t231/t232 (sprite cache; parity diff mean 6.6 / 1.9). All 125 __g names used by tests resolve.
- t204 fixed (22/0, 8 runs in a row): HUD checks read #tgF (bottom bar hidden since v0.9.46); phase 3 was flaky because (a) the golem could chase past its 650 px leash and drop its target (passive → never re-aggros) and (b) the Lv60 tester killed the 25%-HP golem ~0.2 s before the queued quake. Test now resets it to spawn with a target, clears me.at and keeps HP at 25% while waiting. No game bug.
- Missing test files: t233–t254 (and t239/t240/t242 smoke) were never saved into tools/ or tests/; only their HANDOFF notes remain. Save every new test into tests/ from now on.
- 19 ธ.ค.: tests/t262.py rewrites the core of the lost t245 (skill miss skCh/hitCh, pd miss rate), t250 (h3Step cycle/resets, H3P, remote h3Play all 6 weapons), t251 (touch PointerEvents joystick, mouse ignored) and t254 (mastery skmOk/skmK, saneSave caps skm). 13/13. Note: the debug page sets window.__nosane → set it to 0 when testing saneSave. Lost tests now rewritten (t262, t265, t271); t241/t244 had no notes left and are not recreated.
- 19 ธ.ค.: tests/t265.py rewrites t236 (combo: steps in order via CMB.st sampling, cancel, stop when target gone — note `__g.useSk=` does not replace the closure binding, sample state instead), t246 (hunt board: week board, kill credit/cap, claim, reroll 5,000z once, chest 60 acoin once, none below Lv10), t238 (Gear: start, 15 drones, scrap pile) and t239 (all 15 maps load with monsters). 14/14.

- v0.9.65 (17 ธ.ค.) living scenery — new src/js/22b_scenery_life.js (order after 22_scenery). drawDeco now wraps drawDeco0: SWAY kinds (tree/ftree/snowpine/bush/fern/kelp/mush/coral2) skew with gusting scnWind(t); TALL trees (tree/ftree/snowpine) go alpha .42 while me stands behind (always on, even GFX 0). scnTufts(t) at top of drawGround: grass/forest themes, 48px hash grid, 4 shapes x 7 bend sprites cached in TUFT (no per-frame stroking), skips TOWN r+30, roads ±44, portals. scnClouds(t) before the y-sorted objects (one cached blob CLD). scnLeaves() after draw0 in draw(), GFX 2 only. Setting SCN {on,lf} in localStorage lumina-scn, ☰ → ตั้งค่า → ฉากเคลื่อนไหว (data-scn). Everything but tree fade off when GFX 0 or SCN.on 0. Tests: tests/t255.py 14/14 (sway/fade/off/GFX0/cache/town+road skip/cost tufts ~0.75 ms headless software render, clouds+leaves 0.03 ms/settings toggle), t204 22/0 x3 under load (#tgF check now polls), t225 ok, t232 parity 6.7/1.8, fuzz 0 errors. online/build.py path made relative. Artifact `1797524393-e3f7` (published from dist.html — online/index.html carries Firebase <script>s the artifact CSP blocks; use dist.html for the artifact, online/index.html for GitHub Pages). Mock-ups for option 1 (light + colour grade) in mockups/light + tools/light_draft.js, waiting on owner.

- v0.9.66 (18 ธ.ค.) GM device test — new src/js/27b_gpu_probe.js (after 27_flight_frame). Owner's phone (Android Chrome, วิหารดาราร้าง) showed FPS 36, draw 10.1 ms, "การ์ดจอ/อื่น" 17 ms (= 1000/fps − draw, so it also holds vsync waiting: a frame just over 16.7 ms waits for the 33 ms vsync). GM ☰ → เครื่องมือเจ้าของเกม (with แถบวัดผล on) → 🧪 ทดสอบการ์ดจอ: gpuProbe() runs GPC 7 setups x (1 s settle + 4 s): ปกติ / ไม่มีเงาเรือง (shadowBlur setter → 0 on CanvasRenderingContext2D.prototype) / ไม่มีแสงบวก ('lighter'/'screen' → source-over) / ไม่มีบรรยากาศ (atmo, darkness, emiPass no-op + #atmo hidden) / ซ่อน HUD (body.gpNoHud) / ความละเอียด 1x (DPR 1) / ปิดทั้งหมด; reports FPS, draw ms (perfFrame wrap), other ms, % frames <20 ms, long-task ms/s; panel #gpP; result saved in localStorage lumina-gpuprobe. gpSet({}) restores every patch. Second GM button: ผืนผ้าใบทึบ (getContext alpha:false) via lumina-cvop, applies after reload. GMCK gained gmgpu, gmcvop (tools/apply_0966b.py). Tests: tests/t256.py 10/10, t255 14/14 alone (tufts cost >1.5 ms only when 4 tests share the 2 CPUs), t204 22/0, fuzz 0. Artifact `1797560276-eca0`. Waiting on owner's phone screenshot of the probe table (+ a run with ผืนผ้าใบทึบ on) to pick the real fix.

- v0.9.67 (18 ธ.ค.) glow. Owner's probe (Android, field town, @3): normal 35 fps, no shadowBlur 46 (+11), no 'lighter' 40; later rows drifted down (phone heating). Opaque canvas (alpha:false) = whole screen green + a 1-fps freeze on that phone → option removed, lumina-cvop cleared on load. Cause found by counting shadowed draw calls: refine glow (glowOn wr/hrf/shield ≥7) blurs every part between glowOn/glowOff = 13-17 blur passes per character per frame; แสงอรุณ skin (SKN.lumina wings + halo) = 38. Added glow batching in 13_draw_chars (gbBegin(col,bl,box)/gbEnd, GB scratch canvas sized to the item's screen AABB from local boxes GBW/GBH/GBS/GBF, drawn GBX+1=3 times with the shadow to match the old stacked brightness, emiPush offsets GB.ox/oy; plain bow passes box 1 = never batched). BUT in Chrome's software renderer batching measured ~2x slower (old 45 ms vs 95 ms for 10 glowing chars), and we cannot measure a phone GPU here, so the default stays the old per-part glow (GBOFF=1). What surely helps: auto quality (33_gfx) now has a first step NOGLW=1 (no shadow glow, same resolution) before lowering DRS (st=[1,1,.85,.72,.6]); perf bar shows "เงาเรืองปิด"; probe pauses auto quality. Probe rows now: ปกติ / เงาแบบรวม (GBOFF=0) / ไม่มีเงาเรือง / ไม่มีแสงบวก / ไม่มีบรรยากาศ / ซ่อน HUD / ความละเอียด 1x / ปิดทั้งหมด / ปกติ (ซ้ำ). Next: owner runs the probe → if "เงาแบบรวม" beats "ปกติ" on the phone, set GBOFF=0 by default. Known old issue: DRS step-back needs avg frame <12.5 ms, impossible at 60 Hz, so a lowered step never comes back up (not changed). Tests: tests/t257.py 18/18 (17→3 passes, lumina 38→8, parity mean diff ≤1.3, NOGLW → 0 passes, rows), t256 8/8 (opaque part removed), t255 14/14 alone, t204 22/0, fuzz 0; auto steps seen [[0,1],[1,1],[1,.85]]. Artifact `1797562581-bf92`.

- v0.9.68 (19 ธ.ค.) owner video: weapon shook while flying diagonally. wingPlayer draws the body with o.mv=false (idle pose) and idleOf/sigIdle/pose sit/blink/pets/pcState idle frame all used phase sin(t/… + o.x): in flight x changes every frame → phase jumped. New idPh(o) (13_draw_chars, PHC Map): fixed phase from o.name||o.id (nameless → o.x), used at all 10 places. Note: the poseOf branch `if(o.mv){…WFLY…}` for a flying pose is dead code (mv is forced false during flight) — left as is. Test helper note: lookEv/lookSl are const — equip wings via me.inv + me.eq.eye (item 'wseraph' ev 'ws'); look name key is the char name ('Flyer'), me.name is undefined. Tests: tests/t258.py 5/5 (pose step ≤0.002 in live diagonal flight), t257 18/18, t255 14/14, t232 parity 1.31, t204 22/0, fuzz 0. Artifact `1797643994-1ad4`. Owner's probe screenshots on 18 ธ.ค. were still v0.9.66 (phone cache): normal 34-35, no glow 38-39; asked to clear Chrome cache and rerun on v0.9.67+.

- v0.9.69 (19 ธ.ค.) owner's v0.9.68 probe (GFX กลาง): normal 56, batched glow 49 (+13 long tasks), no glow 60, …, normal-again 38 → batched glow is slower on the phone too, and a heating/auto-lock drift of ~18 fps made the sequential table unfair. Changes: (1) glow batching removed (GB/GBOFF/GBX/box consts gone); gbBegin/gbEnd are now thin shadow set/reset that skip when NOGLW on the screen; แสงอรุณ feathers + seraph/lumina halos also skip under NOGLW. (2) 27b probe rewritten: 6 setups each measured right after a normal run (1 s settle + 3 s), columns FPS / ปกติ / ต่าง / วาด / ทันเวลา + line "ปกติ a → b fps (ตกลง = เครื่องร้อน)"; fpsAuto (auto 30-lock, existed since earlier: <50 fps for 2x3 s → cap 180 s) and DRS are paused, FPSC/NOGLW forced 0 and restored; 1x setup via GPLR (declared in 00_core — GP is a TDZ const when resize() runs at load). (3) DRS step-back now needs avg frame <18 ms and !FPSC (was <12.5 ms = impossible at 60 Hz, so a lowered resolution never came back). (4) Perf bar: "(ล็อก30 อัตโนมัติ)" right after the FPS number (the old note at the end of line 2 was cut off on phones). Test tool: mkdbg Proxy set() now falls back to eval assignment when the listed __g property is a getter without setter (writes to __g.FPSC etc. were silently dropped). tests/t257.py removed (tested batching); new tests/t259.py 10/10; t256 8/8 (wait 56 s), t258 5/5, t255 14/14, t204 22/0, t232 4.1/1.6, fuzz 0. Artifact `1797645734-cb75`.

- v0.9.70 (19 ธ.ค.) new-player path — new src/js/35b_newbie.js (after 35_templar). MLK level gates for menu buttons (friend/ach/ny 5, pet/album 10, guild/vend 15, lf 30; star only for 3rd job) applied in hud() via mlkApply (key lv|third); mlkLv(lv) after each Base Level up → toast + logAdd + "ใหม่" chip on #iMenu (me.__mlkNew, cleared on click). Story arrow (sq.nv) on by default below Lv 40 once per char (sq.nd, kept by sqSane). sqTarget: mapHop(from,to) BFS over MAPS[].portals for the next hop; kill/boss steps point at the nearest fitting mob. #bossI hidden when the map boss is >15 levels above; #wbI hidden below WB lv-20. #mhint top = below #info/.sqh/.tut. Tests: tests/t260.py 14/14, t259 10/10, t258 5/5, t255 14/14, t204 22/0, fuzz 0. Artifact `1797650530-1731`.

- v0.9.71 (19 ธ.ค. 2026): แมพใหม่ ป่าเห็ดเรืองแสง `mushwood` Lv34–41 — src/js/25c_mushwood.js (ลายมอน nHopShroom/nSporeMoth/nGlowSlug/nShroomBear, MW0=MT.length=158, มินิบอส ราชาหมีเห็ดเรืองแสง MT[162] การ์ด c_mbear, mwProps) + กลุ่ม "mushwood" ท้าย mobs.json/items.json. ประตู: สุสานทราย(ขอบบน 1200,80) ⇄ mushwood ⇄ วิหาร(ขอบขวา 2520,1300). เพิ่มใน KWIDS/KWMIN/KW(1400)/sanitizer W,L/visit list/VSMAPS/ALBM+ALBB(al_mush)/SONGS. tools/apply_0971.py, tests/t261.py 13/13; fuzz/t260/t259/t255/t204 ผ่าน. artifact 1797651280-a80e
- v0.9.72 (19 ธ.ค.) Glowcap Wood NPC ยายเห็ดหอม MWN k:'mwq' (1340,2060) — new src/js/29b_mushwood_quest.js (after 29_side_chapter). me.mwq={st,day,k,cl,bk}: story MWQS 3 steps (mwcap 20 → mwdust+mwslime 15 → mini kill (bk via mwKill) + mwfur 10 → acc mwamul LUK3 HP3% MDEF2), daily 40 kills of T.mw mobs (+mwbloom), trades MWX. Spore bloom: shared window (min+7)%30<4 (:23–:26, :53–:56) or bottle mwbloom (me.mwb +3 min, cap 10 min, mushwood only) → mwBK(T)=1.3 on EXP (onKill) and drops (rollDrops) for T.mw. HUD #mwT bottom-right (mwHud from the 400 ms fqHud tick), mwBloomFx glow under mobs + spores in mwProps. Saved mwq/mwb, clamped in migrate. Tests tests/t263.py 17/17; fuzz/t260/t261/t262 pass. New tools/ship.sh (HANDOFF line + GitHub push + zip). Artifact 1797652786-64d4
- v0.9.73 (19 ธ.ค.) balance Lv 39–55 (tools/apply_0973.py, sim tools/bal_sim.py: kn/ht/as, level gear, basic attacks, best farm + min/level). Found Snow Spirit Lv46 best from Lv42 to 54; Lv50–55 mobs never worth it; Glowcap Slug/Bear never chosen. Buffs only in mobs.json: Frost Wolf exp 2900, Ice Golem hp 7200(×1.2=8640) exp 6400, Corpse Knight hp 6850 exp 6100, Frost Knight exp 7400, Glow Slug 2600, Shroom Bear 3200 (jx = .8 exp). Now Ice Golem is 89–99% of the best at Lv46–54; min/level unchanged ~3.5–4.4. Note: steeper NXP 40→50 (10.9%/lv) and canyon era 56–64 climbs to ~6 min/lv (not changed). Test t264 8/8; fuzz/t261/t263/t204 pass. Artifact 1797653434-4206
- 19 ธ.ค. tests only (game unchanged): t265 14/14 (see Test tooling notes).
- v0.9.74 (19 ธ.ค.) 3 skins — new src/js/25d_skins3.js (SKN.bmoon โชกุนจันทร์เลือด, SKN.neon ไซเบอร์นีออน wg:1, SKN.void จักรพรรดิดาราอเวจี wg:1; art from tools/skins3_draft.js, mockup mockups/skins3.jpg via tools/skins3_cap.py). Items sk_bmoon/sk_neon/sk_void in items.json group skins (uq, looks only). Drops by boss name: ราชันย์ศพ → bmoon, ลีไวอาธานผู้หลับใหล → void, จอมจักรกลอัสตรา → neon; dr .01, mvp .04 (same as gold skins). Tip: the debug Proxy can run code in the game closure: __g['(()=>{...})()']. Test t266 15/15; fuzz/t258/t263/t265 pass. Artifact 1797657515-167a
- v0.9.75 (19 ธ.ค.) gear gaps (A+B+C+D) — new src/js/25e_gear_tiers.js + items.json groups crag_gear / mushwood_gear. A: cg_sword/cg_mace/cg_staff/cg_dag/cg_bow/cg_kat Lv65 (between the Lv60 and Lv85 pieces) dropped by canyon mobs MT[CY..CY+3] .004, canyon mini 5%, Salamander MT[21]/Fire Imp MT[22] .003, Snow Queen 6%. B: SETS crag (cg_armor/cg_cape/cg_boots: 2 HP+4% FLEE+5 · 3 ATK/MATK+4% AGI+2). D: SETS mwset (mwhat head, art HY.mwhat + HVS; mwcape; mwboots; mwshield, shield look SHV 'N' = SHY.N, SDRE now [wkdA-JKMNS]) from MW0..MW0+3 .008 + mini 6%. C: dragon weapons dsword 200 dbow 168 ddag 150 dkatar 188 lmace 170 istaff 76/104 (were below the abyss Lv85 set). Note: der() caches equip bonus in p._eb — clear it in tests after changing eq. Test t267 11/11; fuzz/t261/t265/t266 pass (t264/t266 version checks now >=). Artifact 1797658864-1fed
- v0.9.76 (19 ธ.ค.) looks = icons (owner ก ข ค) — new src/js/25f_look_fix.js: HY.crown_stone/crown_star/crown_levi (crownC) for tiara/stcrown/lcrown, HY.dhorn for dhelm; sgBall/sgHam/sgHoly signature looks WSX.mace/chain/w4mac/hammer/smace; cg_* Lv65 weapons signature (sgCrys/sgFang/sgKat/sgOrb/sgHam, WSB.cg_bow). 23_item_icons: hat icons for any HVS look are drawn with drawHeadNew (icon = worn art). Check tool tools/eqlook_check.py (renders every eq item on a character vs its icon → /tmp/eqlook.json). Still generic: plain staffs (rod/wand/gstaff/w4stf), plain bows, plain katars jur/w4kat hold like a dagger; armor/garment/shoes/acc never show on the body (by design). Test t268 7/7; fuzz/t258/t262/t266/t267 pass. Artifact 1797661847-6111
- v0.9.77 (19 ธ.ค.) weapon stances — new src/js/25g_stances.js (from tools/stance_draft.js; mockups mockups/stances_elbow.jpg, stance_wizard.jpg, stances.mp4 via tools/stance_cap.py). 13_draw_chars: poseOf→poseOf0, cWeapon→cWeapon0 (wrapped), bow pull reads CPZ.pull (3 places). stOf(o,wt): katar→kat, bow→bow, staff→stf, sword with STW.two (tsword/tsword85/tsword105/lg_great)→two, mace with STW.ham (hammer/gmace/stham/lg_ham/cg_mace)→ham. Both arms drawn over the body with stArm2 (2-bone IK, elbow joint; staff idle arms relaxed, staff arm behind the staff with a thumb over it); 17_outfits skips the hidden back arm while PZ.st (rotating it forward was ~1.4 ms slower on kn/mc outfits). Skipped for dead/sit/hurt/charge/wave emote/legendary float (P.nh). tsword now WSX signature (sgGreat) so remote players get the stance. STOFF=1 turns all stances off. Test t269 9/9; fuzz/t204/t258/t262/t265/t266/t268 pass. Artifact 1797664416-d409
- v0.9.78 (19 ธ.ค.) (1) perf: signature weapon art 0.02–0.05 ms each, whole hero 0.15–0.35 ms; the 1.5–2 ms readings in t269-style loops were GC pauses (a 25-frame block jumps to ~7 ms at random, plain gear too). In-game rAF over 400 frames: median 16.7 ms, p95 19, max 35, none > 50, heap flat. No change. Tools: tools/sig_cost.py, tools/frame_jank.py. (2) canyon mobs EXP +15% (8000/8800/10800/12000, jx .8) → sim min/level 56:4.3 60:5.1 64:5.5 66:5.6. (3) src/js/25h_plain_looks.js: rod/wand/gstaff/w4stf + jur/w4kat hand look = their icon art turned upright (WSX); plain bows coloured by WSP; isSig includes WSP, drawIcon skips iconSig for WSP. Test t270 6/6; fuzz/t261/t264/t267/t268/t269 pass. Artifact 1797665112-c606
- v0.9.79 (19 ธ.ค.) (8) BUG: hit-3 body pose (h3Pose: sword spin, mace hop-smash, katar dash, bow lean, staff lift) never showed — drawPlayer look objects did not carry h3P. Own + remote look objects now pass h3P (27_flight_frame). Katar stance: hit 3 = both fists when o.h3P is fresh, else alternates. (7) cleanup: apply_0975/0977 second steps merged into one pass; HANDOFF correction — poseOf's flying branch is used by the light replay (WFLY=1 with the real mv), kept. (6) tests/t271.py rewrites the last lost tests (hotbar BA + squares, boss #tgF phase marks via spawnMob(XBT), full helmets, STR99, LUK99 ×1.1, damage-number stacking/fade, canyon, summon branch cooldown) + h3P/katar checks: 14/14. fuzz/t204/t258/t262/t269/t270 pass. Artifact 1797665839-1fee
- v0.9.80 (19 ธ.ค.) own names (owner asked after the inspiration question): news history คาฟร่า → ลูมิ (NPC was already ลูมิ), English spell names in Thai news → พายุหิมะ/อสนีถล่มฟ้า/ฝนอุกกาบาต, BUFN labels (ic/thq/impo/kyrie) → Thai skill names, comments (Kafra storage, Baphomet's Horn) reworded. en.json: 27 stale keys dropped, 23 English skill names renamed (Flame/Frost/Spark Arrow, Keen Eye, Far Sight, Swift Step, HP/SP Regeneration, Heavy Lifter, Haggle, Sell High, Weapon Study, Demon Slayer, Guardian Blessing, Steadfast, Power Surge, Twin Strike, Backstrike, Arrow Rain, Holy Ray, Holy Ground, Storm Call, Vanish) + Blade Haste / Flame Ring in text. Ids and saves unchanged. Note apply_0980 edits the news file after done() (srcpatch caches parts). Test t272 5/5 (ban-list scan of dist + online builds); fuzz/t271 pass. Artifact 1797667270-bf0a
- v0.9.81 (19 ธ.ค.) credits for JohSmith1768 — new src/js/25i_credit.js. Visible: title #sxCredit (© 2026 JohSmith1768 · Lumina Tale · สงวนลิขสิทธิ์), ☰ ตั้งค่า 'เกี่ยวกับเกม', meta author/copyright, header comment in 00_core, LICENSE (all rights reserved; ship.sh now copies it). Title tagline 'แบบ RO' → 'MMORPG คลาสสิก'; stale RO-wording translations dropped. Hidden signature: 4×8-byte tables from private/signature.json used by real code — PHX (idPh hash), WSEED (wind phase), GLS (oscillator detune), WMK (wmIcon: 8 alpha-254 pixels per icon). Detector private/check_signature.py (finds 4/4 in dist + online). private/ is NOT pushed (zip only). Credit guard crCheck every 30 s: banner if the title credit is removed/changed or the host is not johsmith-768.github.io / localhost / a claude host. Test t273 9/9; fuzz/t258/t263/t268/t269/t272 pass. Artifact 1797668039-03c5
- v0.9.82 (19 ธ.ค.) painted story murals — new src/js/34b_murals.js (MURW m1..m5 + murPaint). Mural steps take pics:[] aligned to M lines; sqMural puts a canvas above each line and fades them in. Ch3 desert wall = m1–m4 (old fresco, greek-key frame), ch7 abyss = m5 (gilded oil painting). Hidden symbols: claw wall-shadows vs Lumina's tree shadow + feather, 7-finger crack + sinking key shard (Elia), blooming footprints + keys, feather sun + Lumi's tent + statue shadow, plaza statue + sleeping eye + 3 crowns (guardians) — groundwork for the secret Shadow World route (B, designed, not built). Mockups mockups/mural_v2.jpg, shadow_world.jpg. Test t274 10/10, fuzz 0 errors, t273 9/9. Artifact 1797672045-4bae.

## Wishlist (owner said "เก็บไว้ก่อน" — designed, NOT built; wait for owner to pick)
1. Secret story "Shadow World / โลกเงาลูมินา" (kept for later).
   - Unlock: ch.8 done + Lv80 → Lumi odd line 1/30 → 3 shadow shards (Corpse King, Leviathan, Astra) → weaponless 60s under the first tree in Nilwan forest → real 00:00–00:59 at campfire statue SQS, unarmed, holding key → gate (later 18:00–06:00).
   - Contents: shadow rest stop (ghost NPCs), shadow field (Elia citizens, passive), Shadow Lumi counts real kills, 15-min limit, drops = memory shards.
   - Mobs: shadow hunter, faceless, two-tailed cat, bell bearer, wind-up doll, ownerless shadow (mini-boss, hit only under lamp light).
   - Round 2: shadow Elia, boss "past you", ending forgive / not forgive. Lumina = "did wrong out of love" (recommended, owner undecided).
   - Mockups: mockups/shadow_world.jpg, shadow_gate.jpg, shadow_mobs.jpg (+ shadow_mobs_draft.js).
2. Hunter monster "อสนีกาฬ" (black storm predator, lightning aura) — owner liked v2, put on list.
   - Mark (any one; Lv50+, outside town, 1-in-8 roll, 2h cooldown): 300 kills in 1h / refine +9 or hero item / top damage on world boss.
   - Hunt: 10s warning (thunder, blue edge, ⚡ over head) → banner, 3:00 timer, distance bar; follows across maps; party can help. Pounce wind-up 0.5s.
   - Escape: town safe zone, survive 3:00, or kill it (very hard). Caught: buffs cleared, SP 0, shock 5 min −20% move; no item/EXP loss.
   - Win: เขี้ยวอสนี, title ผู้ปราบพายุ, server shout, chance of lightning-aura skin. Lore: hunts the "too strong".
   - Art: mockups/thunder_hunter_v2.jpg, thunder_hunter_v2_ingame.jpg, code mockups/thunder_hunter_v2_draft.js (__beast2).
3. Older open ideas: login calendar / returning bonus, Lv66–72 EXP, bow shapes, visible armor, domain (not bought), server save/anti-cheat (postponed).
4. ดาบแสงลูมินา 3 สี (own design — NOT Jedi/lightsaber; owner asked for Jedi, declined for IP) — owner said keep in list.
   - One-hand sword, jobs sw, Lv90, cs1, s26000. Blue ฟ้าคราม: atk208 el w dex3 hit15 elf10. Green มรกต: atk205 el a agi4 flee10 mvs5. Red โลหิต: atk212 el f str3 crit6 ls2.
   - Get: 'แก่นแสง' 3% from abyss/volcano mini-bosses; craft at crafter: 10 cores + smithc + 200k z, choose colour; recolour 3 cores.
   - Look: blade of light (white core, coloured glow, sparkles), crystal feather guard + gem, silver grip gold bands, feather-tip pommel. Mockup mockups/light_swords.jpg (+ light_swords_draft.html).
5. หมวกจักรกล 3 แบบ (own design — owner sent a Gundam head, declined for IP): mx_brass ผู้พิทักษ์จักรกล (Astra drop / craft), mx_storm อัศวินสายฟ้า (อสนีกาฬ reward), mx_star นักบินดารา (starfall drop). Front-facing HY art ready in mockups/mech_helmets_draft.js (HY.mx_*, HVS push). Mockup mockups/mech_helmets.jpg.
6b. Mech wings: DONE in v0.9.87 (mjwing ปีกไอพ่นสีชาด + musun ปีกสุริยะจักรกล, GM-only, mysterious). Future: source/drop, ทำใหม่ skills 'บูสต์พุ่ง' (jet) + 'รุ่งอรุณ' (sun heal at <20% HP, 3 min) — owner said not yet. Rejected designs: star-drive binders, gravity halo, seraph-mech.
7. ถวายของที่รูปปั้นลูมินา (owner 20 ธ.ค. "เก็บไว้ในรายการ"): at the new statue (SQS, v0.9.88) players offer flowers/rare items → short personal buff; server-wide offering meter → when full, starts an event. Not designed in detail yet.
8. อาชีพใหม่ จอมยุทธ (owner 20 ธ.ค. "เก็บไว้ในรายการ"): 2nd class from นักดาบ (NEXT.sw add 3rd branch, JLv40), 1H sword only, no shield. Core = attack speed (owner: "เน้นการตีเร็วสำคัญที่สุด"). Mechanic จังหวะกระบี่: each hit +1 stack (max 10), +3% atk speed/stack, decays after 3 s idle. Skills: ชำนาญกระบี่ (passive, faster with 1H sword, FLEE if no shield) · กระบี่สายฟ้าแลบ (buff, faster + 2 stacks/hit) · ก้าวเงาวายุ (dash slash, +5 stacks) · ลมปราณคุ้มกาย (parry chance at full stacks) · กระบี่พันกลีบ (ultimate, spends stacks, hits = stacks). Weak: low dmg/hit, low HP, stacks lost on stun. Look: navy long coat gold trim, white inner robe, red sash + headband, topknot, straight sword with red tassel. 3rd class idea ปรมาจารย์กระบี่. Mockup mockups/jomyut_v1.jpg/.html (skills on the image are the older draft).
9. ระบบที่ถูกมองข้าม (owner 20 ธ.ค. "เก็บไว้ในรายการ"): (a) กิลด์ — only name/emblem/online list/'/g' chat; idea guild level, weekly guild quest, guild storage. (b) ลานประลอง PvP — only win/loss count; idea arena points shop, weekly ranking, title for #1. (c) เปิดร้าน — needs buyer+seller online; idea offline consignment board. (d) คอมโบสกิล — hidden in skill window; idea NPC tip at 3rd skill / starter combo. (e) จักรกลจันทรา — owner liked: summon helper that auto-attacks (hybrid: auto by default, 3 skill buttons as commands, optional 'ขึ้นขับ' short full-power mode); easier summon gauge, mech levels/parts/paints, set link with mech wings/helmets.
10. [DONE v0.9.922] สัตว์เลี้ยงหายาก: (1) rare colour forms 1% on catch — ทอง/เงินจันทร์/เรืองแสง, bonus ×1.5, sparkles, own slot in pet book; (2) secret-place pets — ผีเสื้อแสงจันทร์ (night, butterfly garden; SP regen + night glow; MATK+7% INT+3) and จิ้งจอกทรายตะวัน (only while caravan is at the oasis; bite + dig; ATK+7% AGI+3; needs new fox art). Mockups rare_pets_v1/v2.jpg, rarepet2.js.
11. ระบบดาวอุปกรณ์ ★1–5 (owner 20 ธ.ค. "เก็บไว้ในรายการ"): star rolled on gear drop — ★65% / ★★25% +5% main stats +1 extra / ★★★8% +10% +2 / ★★★★1.8% +15% +3 / ★★★★★0.2% +20% +4 extras + glow; extras by slot (weapon ATK%/CRIT/lifesteal/speed, armor HP%/DEF/dmg-reduce, acc stats/EXP%), scale with item Lv. Show: corner stars on icons, name "… ★★★", frame colour grey/green/blue/purple/gold glow, 4–5★ sound, 5★ server shout. Old items = ★1; uq/cards/quest items no stars; no star-upgrade yet. Risks to handle: carry star fields through storage, trade, vending AND mail (test a 5★ through each), power creep (end bosses / arena), refine fail keeps stars (+0 only), NPC sell price + confirm for 4★+, "sell all ★1" button. Mockup mockups/star_gear_v1.jpg, stars.js.
12. Calmer visuals — still open from the owner's 20 ธ.ค. list: โทนแสงตามเวลา (owner: "เอาไว้ก่อน"; mockup mockups/light_tones_v1.jpg, tone.html — morning blue .08 / afternoon gold .11 + sun glow / evening pink→orange, saturate .85–.9, soft vignette, overlay only), ground saturation −10–15% (baked, not done because it is part of the tone look), ambient sounds (need good audio files), hide parts of the HUD when not fighting.
13. ระบบบ้าน / ที่พักของตัวละคร (owner 20 ธ.ค. "เก็บไว้ในรายการ"): หมู่บ้านดอกไม้ in the field SE outside the rest-stop fence (town is {x:1600,y:1600,r:290}; mockup village centre ≈1990,1960, 3 cottages red/blue/green roofs ±145, stone path from the fence, white picket fence, red mailbox = mail point, sign) — tapping any door enters your own instanced room. Room (mockups/home_v1.jpg, home.js): memory wall frames from the journal, window view, trophy shelf for rare items, bed nap buff EXP +10% 30 min once a day, pet basket where pen pets roam, furniture placement mode (bed/chair/plant/frame/lamp/basket/shelf; tap-to-place grid, finger-friendly), furniture from a shop + rare map drops + events/anniversary gifts. Also: menu button 🏡 กลับบ้าน (not in combat), Lumi warp option, exit returns to where you entered. Phases: 1 room + furniture + bed + pet corner + shop; 2 trophy shelf + memory wall + front garden (daily harvest); 3 friends visit (sync layout through rooms) + best-home ranking. Mockups village_v1.jpg, village.js.
6. Collision (small first): solid bases only for placed structures (oasis mural wall, garden arch, statues); slide along edges; trees/rocks stay walk-through. Not started.
- v0.9.83 (19 ธ.ค.) สวนผีเสื้อแสงจันทร์ — new src/js/22c_garden.js. MAPS.forest.garden={x:1200,y:1200,r:210} (ellipse y*.82); genWorld avoid() skips deco/flowers inside (rest of forest unchanged, same seed order). Ground baked once 2x (bfgBake) + sun shafts/pond shimmer (bfgProps, after mwProps); y-sorted stone arch + 9 glass-bell flowers (bfgPush); 24 small butterflies, 1 small gold one at the arch, 40 fireflies (bfgOver after tpOver). bfgRegen in updMe: +2x base HP/SP regen (=x3) when inGarden and 3 s after me.huT, '+N' numbers every 2 s. Badge #bfgB + entry banner (once per 10 min). Host AI bfgPush2(m) keeps mobs out (after the town push). Owner asked: small butterflies, no fence ring. Mockups mockups/butterfly_garden_v2*.jpg. Test t275 11/11, t274 10/10, fuzz 120 steps 0 page errors. Also: Wishlist section added (shadow world, อสนีกาฬ). Artifact 1797685749-9e1c.
- v0.9.84 (19 ธ.ค.) Forest rest Lumi (kOut) + Lumina flag (lfPos = kout x-46) now sit in the Butterfly Garden: kOut uses M.garden → (G.x+90,G.y+62) = (1290,1262), other maps unchanged. Lumi town warp uses MAPS[id].kwa||arrive; MAPS.forest.kwa={x:1200,y:1320} (owner chose ก). Forest entrance/arrive unchanged. Mockup mockups/garden_lumi.jpg. Test t276 7/7, t275 11/11, fuzz 100 steps 0 errors. Artifact 1797691735-9167.
- v0.9.85 (19 ธ.ค.) Garden ↔ murals: garden = where Lumina knelt (mural 4). 22c_garden.js: bfgSeen4() (sqDone or past the 4-pic mural step, ch.3), floating #bfgA 'สังเกตซุ้มหิน' within 80 of the arch (bfgArchBtn from bfgHud), bfgArchUI (plain text before; after: m4 + reveal; petal button), bfgPetal (once, me.cn.fpetal, item fpetal group 'garden' in items.json, nt:1; Object.assign(IT,ITJ.garden)), new painting m6 'ดอกแรก' in 34b_murals.js. npcSay: garden kout uses BFGL lines after mural 4. Shadow-world tie (arch = weapon-down spot) stays in Wishlist. Test t277 11/11, t274/t275/t276 pass, fuzz 100 steps 0 errors. Artifact 1797692431-1b67.
- v0.9.86 (19 ธ.ค.) โอเอซิสสุริยา — new src/js/22d_oasis.js. MAPS.desert.oasis={x:1200,y:1290,r:200,e:.78}, kwa (warp lands in oasis), kpos (Lumi 1250,1400, away from sun basin), owall {1300,1020,214x112}. genWorld avoid() clears oasis + wall front. Ground baked (pond, reeds, key-reed clump, sun basin) + y-sorted palms + wall (4 murals painted from MURW, baked) + camel when caravan in; dragonflies in oasOver. 22c made zone-generic: inGarden/bfgPush2 use MAP.garden||MAP.oasis with G.e; badge/banner text per zone. Chapter-3 mural step moved: P [[1407,1160]] ow:1 (drawSqProps skips old wall prop), text 'ตามแสงไปอ่านภาพบนซากกำแพงที่โอเอซิส'; last pillar line now points to the oasis. Wall button 📜 (oasWallUI completes the step if current, else view) + '🔄 ดูด้านหลังกำแพง' after ch.3 → m35 'ผู้เดินทาง' (me.cn.o35) → reeds button 🔍 → item ckey (group oasis, nt) me.cn.ckey=1 → openNpc stor/kout hook oasKeyTalk → give: ckey=2, STOR.cap+20. Caravan Zahir CVN (k cvan) at 1040,1336: on 2h of every 6h by real clock (window.__cvOn override), NPCS synced each frame, cvStock seeded by 6h slot: 3 cards (60k / 380k for boss cards, +0–60%), smithc or pshard×10, 30% skin ~0.9–1.2M else card; buy once per item per visit (me.cn.cv). No collision for the wall (game has no obstacle system). t276 updated (desert Lumi moved). Test t278 22/22, t274–t277 pass, fuzz 100 0 errors. Artifact 1797695096-0c56.
- v0.9.87 (19 ธ.ค.) Mysterious mech wings — new src/js/25j_mech_wings.js: W3 helpers (beveled plates, hard-light, thrusters), WNG.mxjet (red 4-fin jet, scale .8, single backpack centred on the spine x=-3.75, twin afterburners) + WNG.mxsun (sun disc centred on the back: plasma core, rotating gear, 13 alternating gold/dark rays with molten grooves, outer ring counter-rotating; lower rays shortened to fit the wing box). WEV mj/mu + EVS + WGC. Items group mech_wings: mjwing (STR3 AGI3 DEX2 CRIT4 mvs10 acF5), musun (VIT3 INT3 LUK2 hpP5 aef8 acM2), eye slot, uq, no source yet (GM). Mockups mockups/mech_wings_v6.jpg (+draft). Test t279 8/8, t278 22/22, fuzz 100 0 errors. Artifact 1797697610-634b.
- v0.9.88 (19 ธ.ค.): รูปปั้นลูมินาใหม่ (src/js/35b_statue.js) เทพธิดาหินอ่อน รัศมีทอง มงกุฎใบไม้ ถือขนนก ฐานสลัก+ของถวาย (เทียน พวงมาลัย ผลไม้); ย้าย SQS→(1265,1265) สวนดอกไม้นอกด่านพักมุมซ้ายบน; แปลงดอกไม้ bake (stgBake/stgProps, ground hook field), genWorld avoid M.stg; drawStatue เก่า→drawStatue0; ข้อความ 'ข้างกองไฟ'→'ในสวนดอกไม้นอกด่านพัก'. t280 7/7, t278 22/22, fuzz ok. artifact 1797698826-4890
- v0.9.89 (20 ธ.ค.) สัตว์เลี้ยง 1-2-3 — new src/js/32b_petpen.js (after 32_input_pets_vending). Pen me.pens max 6 (penStore/penSwap, data-pstore/data-ppen in 31 click handler; hunger only ticks for me.pet so pen pets pause). Catching with a pet out pushes the old one into the pen (petLure). Pet book me.pdex (pdexAdd/pdexN, shown in petUI). petUI wrapped (petUI0 + skill line + penHtml). Skill at cl>=900 (petSkOn): PSKD → heal (HP<75% → +4% / 20 s), mana (SP<75% → +6% / 20 s), bite (target me.at within 320, me.atkA<4 s → 20% of max(atk,matk) via dealt / 3.5 s); petSkTick(D) after bfgRegen in updMe; off in arena. 6 new PETS with % stats: hopshr hpP4 vit2, smoth matkP4 dex2, gsprite flee12 agi3, teagle atkP4 crit3, jelly matkP6 mdef6, rdrone atkP6 hit10 (18 species). Save: pens/pdex in builder + sanitizer. Also Wishlist 7 (ถวายของรูปปั้น) + 8 (จอมยุทธ, mockups/jomyut_v1). Test t281 12/12, t280 7/7, fuzz 100 steps 0 page errors. Artifact 1797738853-f4b8
- v0.9.90 (20 ธ.ค.) เซ็ตพรแห่งลูมินา — mysterious unique set, NO source yet (owner: keep origin secret; GM give only). New src/js/35c_lumina_set.js + items.json group lumina_set: lu_crown head hv lucrown (HY.lucrown gold leaf wreath + sky gem, HVS), lu_robe armor, lu_cape garment, lu_boots shoes, lu_feather acc (all Lv120 uq nt). SETS lublss: 2 all stats+3 hpP6 · 3 atkP/matkP6 healP10 · 4 mvs8 ludr5 (hurtMe rd) · 5 lubl → luBless in hurtMe (HP<25%: +30% HP, me.lfInv 2 s, me.luT 3 min). Full set aura luAura (3 gold butterflies + petals) via drawPlayer wrapper; mine → luFull(me), others → net lus (12_net payload, 27 look). Planned sources for later (from mockups/lumina_set_v1): crown=offer at statue after story, robe=all murals, cape=garden, boots=caravan rare, feather=server offering event (Wishlist 7). Test t282 11/11, t281 12/12 (heal read fixed), fuzz 100 steps 0 page errors. Artifact 1797740010-16bb
- v0.9.91 (20 ธ.ค.) HY.lucrown refit (owner: fit the head, band curves with the head): gold band quadratic from (±13.5,-47.5) via control (0,-60.5) so centre sits at about -54 and sides wrap down; 8 leaves (4 each side) on B(x)=-54+x²/182*6.5; gem -61..-53. Mockups crown_fit_v2/v3.jpg + crown_draft.js. t282 11/11. Artifact 1797740499-6097
- v0.9.92 (20 ธ.ค.) ดาบขนนกอรุณ lu_sword — mysterious unique 1H sword, NO source (GM only), jobs sw, Lv120 uq nt: atk290 str/agi/dex4 atkP8 crit5 luas6 lusw8 (items.json group lumina_sword). Owner chose option 1: luas multiplies attack delay (dm ×(1-luas/100) in der); when draw<250 (speed cap) it adds luas to ATK %. luswProc chained after msProc in cardProc: 8% (+4 with lubl full Lumina set) → pushFx lusw (MFX circle + gold/lilac motes) + aoe r120 pd 250% neutral, +2% max HP per monster hit. Art WSX.lu_sword=sgFeather (feather blade, butterfly guard, sun pommel, butterfly sparkles); BK luas/lusw; STK2 labels; news rumor line. Mockups dawn_sword_v1.jpg/.html, dawn_sword_ingame.jpg. Test t283 7/7, t282 11/11, fuzz 100 steps 0 page errors. Artifact 1797742014-b3a2
- v0.9.921 (20 ธ.ค.) pets drawn with an outer black outline only (owner). New src/js/32c_petol.js (after 32b): polRender draws the pet into an offscreen canvas sized to the current transform (≤4×), skipping dark outline strokes (#2a1d1a/#2a2438) and the mob ground shadow fill (rgba 0,0,0,.2x/.3x); silhouette (source-in #1c1416) stamped 12× at 1.5 px, colours on top; rainbow egg filter kept; GFX 0 uses the old plain draw; own small shadow. drawPet reassigned. Monsters unchanged. ~0.8 ms per pet draw. Also Wishlist 10 (rare pets). Test t284 6/6, t281 12/12, fuzz 100 steps 0 page errors. Artifact 1797754140-c00f
- v0.9.922 (20 ธ.ค.) สัตว์เลี้ยงหายาก — new src/js/32d_rarepet.js (after 32c). Rare colour forms: petRareRoll 1% on catch → pet.rc g/s/l (PRC: ทอง/เงินจันทร์/เรืองแสง canvas filters), eqBonus pet bonus ×1.5, drawPet(…,rb,rc) glow + 3 sparkles, book key pdex[d+'*'] (✨ in book + count), UI line, save/pens sanitize rc, net pt[3]. Secret pets as new MT entries with T.pk (pet key; petMT/petLure use T.pk||T.d; art NMOB.mmoth = smoth with hue -60 / PETS.mmoth.flt for the pet render, NMOB.sfox new fox art): ผีเสื้อแสงจันทร์ mmoth Lv32 (PETS c12 matkP7 int3, mana skill, night glow) kept at 2 in MAP.garden only while minute%20>=15 (spNight, same clock as field dusk); จิ้งจอกทรายตะวัน sfox Lv44 (c10 atkP7 agi3, bite skill) kept at 1 in MAP.oasis only while oasCvOn(); host spTick(t) in hostTick (spKeep spawns band -2 every 20 s, deletes when the condition ends). Fox dig: every 45 s while the pet walks, 35% → orange/blue (petSkTick wrapper, me.fdT). 20 species. Test t285 13/13 (t281/t284 made count/version-agnostic: 12/12, 6/6), fuzz 100 steps 0 page errors. Artifact 1797754649-c0f3
- v0.9.923 (20 ธ.ค.) บันทึกการเดินทาง (journal) — new src/js/38b_journal.js (after 38_anticheat_shop). me.jr [{t,k,m,s,n,b}] cap 150, kinds f/b/fr/p/j/s/l/d/x. jrInit on first tick writes 'เริ่มจดบันทึกการเดินทาง' (history before this version unknown; jmp seeded from me.vis so old maps are not re-logged). jrTick every 2 s: new map, job change (tp note), story chapter (me.sq.c vs jsq, SQN), level marks 10/30/50/70/90/99/110/120, first pet / rare form / secret pet / closeness 900, day counter me.jdy (local day) with milestones 7/30/50/100/200/365 → mailAdd keepsake (zeny d×2000 + potions) + entry. Hooks: jrBoss(T) at boss kill (first boss big, each boss once, world boss big), jrDeath() in die() (cnt dth, first death), frAdd wrapper (first friend). UI jrUI: 4 stat tiles, tabs all/first/boss/friend/pet (data-jrt), dashed timeline, next-milestone bar; menu button data-act=jr. Save builder + sanitizer for jr/jdy/jf/jmp/jbs/jc/jsq/jlm. Note: entry text is stored in the player's language at the time. Test t286 14/14, t285 13/13 (version checks now >=), fuzz 100 steps 0 page errors. Artifact 1797757861-a7a2
- v0.9.924 (20 ธ.ค.) calmer, prettier world (owner: everything except light tones). New src/js/22e_ambience.js (after 22d_oasis): ambOver(t) after tpOver in the over pass — stateless world-space pollen motes (field/forest/mushwood/canyon), drifting leaves (forest), slow cloud shadows from one baked canvas (field/forest/canyon/desert, alpha .16), fireflies when field duskK()>.3 or garden spNight(), oasis pool twinkles; counts by GFX (off at GFX 0). AMB {on,shk} in localStorage lumina-amb; settings window section บรรยากาศ (data-amb, data-shk); shake forced 0 when shk off. View mode (menu 🌿, viewMode): body.vmode hides everything but #cv, hint, first tap exits (captured). Log lines fade after 3.5 s (was 5). Cost ~0.06 ms/frame day, ~0.12 ms night. Wishlist 12 records what is left (tones, saturation, sounds, HUD hiding). Test t287 8/8, t286 14/14, fuzz 100 steps 0 page errors. Artifact 1797758915-65b4
- v0.9.925 (20 ธ.ค.) living NPCs, owner picks 4+3. New src/js/38c_npc_talk.js (after 38b_journal). npcMem(n) builds lines from the player's deeds (last boss me.jbs, days me.jdy, pet / rare pet, story done, healer: fall within 10 min via me.dtT and kill count, refine NPC: weapon +7 or unrefined, eqshop weapon, job NPC: class, guild: friends, Lumi: journal ≥10, arena: me.pvk); npcSay reassigned: 40% memory line (same NPCB/mapT0 cooldowns). ntTick every 500 ms: every 25–45 s picks two NPCs within 230 of each other and within 520 of the player that are not already talking, A says line 1, B answers 2.6 s later, they face each other; topics NTKG + ntTopics (caravan via oasCvOn, field night, December, the player's name + boss, rare pet). drawNpcBub reassigned to bubble2: wraps to two lines with Intl.Segmenter (Thai word breaks; fallback keeps combining marks). Test t288 8/8, fuzz 100 steps 0 page errors. Artifact 1797760243-e65e
- v0.9.926 (20 ธ.ค.) bug fix (owner report): a used-up item could not be removed from the hotbar — the only remove button was in the item's inventory window, which disappears at 0. 30_hotkey_exp pointerup: after a long-press drag, dropping anywhere outside #bar (no slot/page target) clears that slot (any slot type) + toast; tooltips and the useItem 'หมด' toast now say 'ลากออกนอกแถบเพื่อเอาออก'. Swap/page moves unchanged. Test t289 7/7, fuzz 100 steps 0 page errors. Artifact 1797780731-8e17
- v0.9.927 (20 ธ.ค.) new safe map ยอดเขาสายลม (peak), owner: nature only (no swing/bench/flags). New src/js/22f_peak.js (after 22e): MAPS.peak ws 1800 theme grass bg #24461f bands [] (no monsters, no boss), peak:1, kpos Lumi rest point, portal back to field; field south portal (1600,3110) → peak; KWIDS/KWMIN/KW warp entry 300z; SONGS.peak calm triangle tune; AMBM.peak pollen+leaves. Plateau ellipse PKM c(900,880) rx720 ry560; pkClamp in updMe keeps me/target inside k .92. pkBakeO (½ scale, once): sky, distant snowy peaks, cloud sea, short south cliff face, waterfall, plateau cut out with grass rim. pkBakeF (.8 scale, once): opaque meadow gradient, flower drifts, wind-bent grass, stream PKSTR to the cliff, sky pond with lilies, mossy boulders. Live: stream shimmer, waterfall, drifting cloud wisps (ground), butterflies pkOver (over). genWorld wrapper keeps only tree/bush/rock deco inside; scnTufts skipped on the peak. ~0.06 ms/frame. Test t290 11/11, t287 8/8, t278 22/22, fuzz 100 steps 0 page errors. Artifact 1797782311-ad24
- v0.9.928 (20 ธ.ค.) ยอดเขาสายลม polish (owner: like the Nilwan butterfly garden, better stream + pond, natural jagged ridge, keep butterflies). 22f_peak.js: pkF(a) edge radius (broad bumps + jags), pkA/pkEdge/pkPath; pkKm now divides by pkF so clamp/deco/flowers follow the ridge; pkBakeO cliff + cut-out + rim use pkPath, 46 rock outcrops along the rim, waterfall at pkEdge(PKWA). Old pkBakeF replaced by lazy 4×4 tiles (TW 360×TH 280 at 1.5×, max one bake per frame, plain fill until baked, cached in PKM.T): global light/shade patches, garden-style flowers (stem + 5 petals + centre) in 7 dense drifts + scatter, V tufts, stream as Catmull-Rom from SP with grass/sand/deep/mid/light bands, pebbles (some mossy), reeds, rocks with foam; pond blob with stone rim, radial depth, sky reflections, lily pads, 2 lotus, reeds. Live: 26 stream highlights, pond ripples, sun shafts (lighter, .045), waterfall; 22 glowing butterflies. ~0.2 ms/frame. Test t290 14/14, t288 8/8, fuzz 100 steps 0 page errors. Artifact 1797783102-0ef7
- v0.9.929 (20 ธ.ค.) fix (owner phone screenshot): thin straight lines on the peak = seams between meadow tiles (edge smoothing showed the dark ground). bake() now renders a 6 px overlap border (PD2) and pkGround draws only the inner part (+0.6 px), fallback/vis margins widened. Checked at DPR 2.75 on a tile corner: no seams. t290 14/14. Artifact 1797783446-c3b7

## Session state (17 ธ.ค. 2026) — start here in a new chat
- Version numbering (owner 20 ธ.ค.): after v0.9.92 the next releases are v0.9.921, v0.9.922, v0.9.923 … (one step per "ทำเลย"). VER is display-only (string compare in tests still works: '0.9.921'>'0.9.92'). Script names tools/apply_09921.py etc.
- Live: v0.9.929, artifact version `1797783446-c3b7`. GitHub Johsmith-768/lumina-tale (push on every "ทำเลย"; repo holds online index.html, src/, tools/, HANDOFF.md).
- Source of truth = `src/` (page/*.html, js/*.js, data/*.json, order.txt). Patches: tools/apply_09XX.py via tools/srcpatch.py (`rep(old,new,n)`, `done()` rebuilds index.html). Never restore src from a snapshot after adding files.
- Online build: copy i18n output to dist.html, then `cd online && python3 build.py` → online/index.html (includes fbshim.js) → GitHub. The artifact gets dist.html (publish_files), not online/index.html.
- NOTE: this HANDOFF was overwritten by a 6-line file during v0.9.59–0.9.64 and restored from the v0.9.58 zip on 17 ธ.ค.; the 6 version lines above cover that gap.
- Owner workflow: "ขอคำแนะนำ/คำถาม/ขอภาพ/ออกแบบ/gif" = advise or mock up with real game code and wait; "ทำเลย/ทำต่อ/เลข" = implement, test, publish, push, HANDOFF line, zip. Short Thai replies for phone. Original designs only.
- Waiting on owner: next map choice — mock-up done for ป่าเห็ดเรืองแสง Lv34–41 (tools/mushwood_draft.js; giant mushrooms must become y-sorted deco, not ground layer); other options หมู่บ้านไผ่ร้าง / บึงพิษ. Designs ready: Muay boxer skin (tools/boxer_draft.js; needs a proper hand-wrap colour hook instead of mutating CSK), Dragon Knight mount (tools/dragonknight_draft.js). Open questions: Saint role (mace melee vs book caster), dragon flight ก/ข, mech merge, link thumbnail (owner must set Share → anyone with link).
