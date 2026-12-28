#!/bin/bash
# usage: bash tools/ship.sh VERSION "commit msg" "HANDOFF line" ARTIFACT_VERSION
# copies the built game + src/tools/tests/HANDOFF.md/handoff/ to the GitHub clone (release line → handoff/history-0.9.83+.md), pushes, and makes the project zip
set -e
P=/home/claude/src/proj; G=/home/claude/lumina-tale; V=$1
cd $P
python3 - "$3" "$4" <<'PY'
import sys
line,av=sys.argv[1],sys.argv[2]
h='handoff/history-0.9.83+.md';t=open(h).read().rstrip('\n')+'\n'+line+'\n';open(h,'w').write(t)
p='HANDOFF.md';L=open(p).read().split('\n')
for k,l in enumerate(L):
    if l.startswith('- Live: v'):L[k]='- Live: v%s, artifact version `%s`. GitHub Johsmith-768/lumina-tale (push on every "ทำเลย"; repo holds online index.html, src/, tools/, tests/, HANDOFF.md, handoff/).'%(line.split()[1].lstrip('v'),av)
open(p,'w').write('\n'.join(L))
PY
cd $G && git pull -q && rm -rf src && cp -r $P/src src && cp -r $P/tools/. tools/ && cp -r $P/tests/. tests/ && cp $P/HANDOFF.md . && rm -rf handoff && cp -r $P/handoff handoff && cp $P/LICENSE . && cp $P/online/index.html index.html && mkdir -p js && cp $P/online/js/*.js js/ && for k in game en; do ls js/$k-*.js | sort -V | head -n -4 | xargs -r rm -f; done && grep -q "js/game-$V.js" index.html && [ -s js/game-$V.js ] && grep -q "VER='$V'" $P/online/sw.js && cp $P/online/sw.js $P/online/manifest.webmanifest . && rm -rf snd map && cp -r $P/online/snd snd && cp -r $P/online/map map && rm -rf icons && cp -r $P/online/icons icons && cp $P/online/database.rules.json database.rules.json && mkdir -p online && cp $P/online/build.py $P/online/fbshim.js $P/online/fakefb.js $P/online/sw.src.js online/
git add -A && git -c user.name=Claude -c user.email=noreply@anthropic.com commit -qm "$2" && git -c push.negotiate=true push -q origin main && git log --oneline -1
cd /home/claude/src && rm -f /home/claude/lumina-tale-v*.zip && zip -qr /home/claude/lumina-tale-v$V.zip proj -x 'proj/node_modules/*' 'proj/mockups/*' && echo zip ok  # pictures of drafts (mockups/, over 300 MB) go in a zip of their own: tools/zip_mockups.sh
