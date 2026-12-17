#!/bin/sh
curl -s -o /dev/null http://localhost:8765/dbg.html || (cd /tmp/srv && setsid nohup python3 -m http.server 8765 >/dev/null 2>&1 & sleep 1)
