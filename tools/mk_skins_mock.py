s=open('/tmp/srv/dbg.html').read()
def rep(a,b,n=1):
    global s;c=s.count(a);assert c==n,(a[:60],c);s=s.replace(a,b)
rep("function drawChar0(c,o,t){const J=CJ[c]||CJ.nv,P=J,",open('/tmp/skn/skn.js').read()+"\nfunction drawChar0(c,o,t){const SK=o.skn&&SKN[o.skn],J=SK?Object.assign({},CJ[c]||CJ.nv,SK.p):(CJ[c]||CJ.nv),P=J,")
rep(" cBack(c,o,t);\n cHair(o,true);"," if(SK)SK.back(t);else cBack(c,o,t);\n if(!(SK&&SK.full))cHair(o,true);")
rep(" cTorso(c,o,t,J);if(LC[c]){"," if(SK)SK.torso(t,J);else cTorso(c,o,t,J);if(!SK&&LC[c]){")
rep(" if(c!=='as'&&c!=='gx'){cFace(c,o,t)}"," if(!(SK&&SK.full)&&c!=='as'&&c!=='gx'){cFace(c,o,t)}")
a=" const hood=c==='as'||c==='gx'||c==='rg'"
i=s.find(a);j=s.find("else cHat(c,o,t,J);",i)+len("else cHat(c,o,t,J);")
s=s[:i]+" if(SK){if(!SK.full)cHair(o,false);SK.head(t)}else{"+s[i:j]+"}"+s[j:]
rep(" if(!o.dead)cExtra(c,o,t);"," if(!o.dead&&!SK)cExtra(c,o,t);")
open('/tmp/srv/skn.html','w').write(s)
