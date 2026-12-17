s=open('/tmp/srv/dbg.html').read()
s=s.replace("window.__g={","window.__dm=(c,m,t)=>{const og=g;g=c;try{drawMob(m,t)}catch(e){console.log('dm',e&&e.message)}g=og};window.__g={",1)
open('/tmp/srv/dbg.html','w').write(s)
