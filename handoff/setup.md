# Setup, build, test, publish

Artifact, files, source layout, i18n, debug server, tests. (Moved out of HANDOFF.md on 22 ธ.ค. 2026.)

> Note: since v0.9.50 `index.html` is BUILT from `src/` — read "Source layout" at the bottom first; the older "Files" notes still say index.html is the master.
> Release steps today: anthropic-skills:lumina-release skill, or `tools/apply_0XXXX.py` → build/i18n/online build → tests → publish_files → `bash tools/ship.sh VER "msg" "line" ARTIFACT_VER`.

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

## Source layout (from v0.9.50)
- index.html is now BUILT from src/ (44 parts in src/order.txt: page/*.html + js/00_core.js … js/39_start_news.js). Do not hand-edit index.html.
- Build: `python3 tools/build.py` (or `--check` to confirm index.html matches src/).
- Version scripts: `sys.path.insert(0,'tools'); from srcpatch import rep, add, done` → `rep(old,new)` finds the one src file that holds the text; `done()` writes parts and rebuilds. Then i18n/debug/tests/publish exactly as before.
- The split was verified byte-identical to v0.9.49 (tools/split.py, one-time).
- Source split (12 ธ.ค., commit 3685f1b): game file unchanged, not republished.

## Test helpers in a fresh container (22 ธ.ค. 2026)
- `cp tests/h.py tests/fuzz.py tools/fake3.js tools/add*.py /tmp/ && mkdir -p /tmp/srv && cp tools/mkdbg.py /tmp/srv/` then build i18n output (/tmp/i18n/out.html), `cd /tmp/srv && python3 mkdbg.py && for f in adddrop addui adddm addcz addns; do python3 /tmp/$f.py; done; bash tools/up.sh` (check paths inside mkdbg.py / up.sh first).
- Tests: `cp tests/t2*.py /tmp && cd /tmp && python3 t293.py`. Fuzz: `timeout 280 python3 -u fuzz.py SEED 100` → "page errors: 0".
- Proxy eval in tests: `A.evaluate("s=>__g['(('+s+'))']", expr)` avoids quote problems; the test page runs in English, so compare flags, not Thai names.

## Fresh container in short (29 ธ.ค. 2026)
Unzip to /home/claude/src/proj (paths are fixed), then: `mkdir -p /tmp/srv /tmp/i18n /tmp/o; cp tools/up.sh tools/add*.py tools/fake3.js tools/bt.sh tests/*.py tests/*.js /tmp/; cp tools/mkdbg.py tools/mock.js tools/lobby.js /tmp/srv/` and `bash tools/bld.sh`. bt.sh = English + dist.html + online build + debug page. acorn lives in /opt/npm-tools.
