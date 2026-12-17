s=open('/tmp/srv/dbg.html').read()
s=s.replace("window.__g={","window.__ui=id=>useItem(id);window.__g={",1)
open('/tmp/srv/dbg.html','w').write(s)
