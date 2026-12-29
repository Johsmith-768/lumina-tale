cd /home/claude/src/proj; python3 tools/build.py | tail -1; (timeout 170 bash /tmp/bt.sh > /tmp/bt.log 2>&1 < /dev/null); tail -1 /tmp/bt.log; bash tools/up.sh >/dev/null 2>&1
