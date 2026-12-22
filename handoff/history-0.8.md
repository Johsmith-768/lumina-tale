# Version history v0.8.x

Shipped notes, oldest first.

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
