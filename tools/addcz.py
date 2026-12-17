s=open('/tmp/srv/dbg.html').read()
s=s.replace("window.__g={","window.__cz=()=>[cam.x,cam.y,Z,W,H];window.__g={",1)
open('/tmp/srv/dbg.html','w').write(s)
