s=open('/tmp/srv/dbg.html').read()
s=s.replace("window.__g={","window.__drop=(id,x,y)=>dropItem(id,x,y);window.__w=()=>[weight(me),der(me).maxw];window.__g={",1)
open('/tmp/srv/dbg.html','w').write(s)
