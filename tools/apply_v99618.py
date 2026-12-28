import sys,os;sys.path.insert(0,os.path.dirname(__file__))
from srcpatch import rep,done,D
o=D+'/order.txt';t=open(o).read()
if '38zzi' not in t:open(o,'w').write(t.replace('js/39_start_news.js','js/38zzi_world_map.js\njs/39_start_news.js'))
import importlib,srcpatch
srcpatch.O[:]=[l.strip() for l in open(o) if l.strip()];srcpatch.F.update({f:open(D+'/'+f,newline='').read() for f in srcpatch.O if f not in srcpatch.F})
rep("jbs:me.jbs||[],","jbs:me.jbs||[],wm:me.wm||null,")
rep(" {const d=s.jdy;"," {const w=s.wm,f=a=>Array.isArray(a)?a.filter(x=>typeof x==='string').slice(0,40).map(x=>x.slice(0,16)):[];s.wm=w&&typeof w==='object'?{o:f(w.o),s:f(w.s)}:null}\n {const d=s.jdy;")
rep("[['sq','🌙','ตามหาลูมินา'],","[['map','🧭','แผนที่','N'],['sq','🌙','ตามหาลูมินา'],")
rep("me.tx=me.x;me.ty=me.y}}\n","me.tx=me.x;me.ty=me.y}setTimeout(()=>toast('🏮 แสงพาคุณกลับมา'),MAP.id!=='field'?1500:200)}\n") if 0 else None
# icons stay on the device until a picture really changes
S=open(D+'/js/27d_icon_store.js').read();n=S.count("VER+'|")+S.count("VER.length");print('VER in icon store',n)
S=S.replace("VER+'|","ICH+'|").replace("VER.length","ICH.length").replace("const ICS={","/* v0.99618: the key was the game version, so every release threw all pictures away (30 of 151 hitches in the owner's log). Now a number made by tools/build.py from the files that draw them */\nconst ICH='@ICH@';\nconst ICS={",1).replace("once per game version","once per change of the drawings").replace("(key: version|item)","(key: drawings|item)")
open(D+'/js/27d_icon_store.js','w').write(S)
srcpatch.F['js/27d_icon_store.js']=S
done()
