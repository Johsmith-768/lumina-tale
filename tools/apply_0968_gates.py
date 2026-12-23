# v0.9.968: moon gates + arena from handoff/drafts/scene3/art3.js
def R(t,a,b,n=1):
    assert t.count(a)==n,(t.count(a),a[:90]);return t.replace(a,b)
a=open('handoff/drafts/scene3/art3.js').read()
a=R(a,"let gateDraw=null,arenaFloor=null,arenaKit=null,arenaSky=null;","let gateDraw=null,gateMake=null,arenaFloor=null,arenaKit=null;\n");a=R(a,"gateDraw=(p,t)=>{","gateMake=p=>gateSpr(p.to,p.cave);\ngateDraw=(p,t)=>{")
open('src/js/38y_gates_arena.js','w').write("/* ===== v0.9.968 moon gates (each shows the place it leads to) and the arena (owner 23 ธ.ค. \"ทำเลย\") */\n"+a)
o=open('src/order.txt').read()
if '38y_' not in o:open('src/order.txt','w').write(o.replace('js/38x_scene_art2.js\n','js/38x_scene_art2.js\njs/38y_gates_arena.js\n'))
f='src/js/27_flight_frame.js';s=open(f).read();i=s.index("for(const p of MAP.portals)if(vis(p.x,p.y)){if(p.cave){");j=s.index("label(p.n,p.x,p.y-52,'#bff0ff',12)}",i)+len("label(p.n,p.x,p.y-52,'#bff0ff',12)}");s=s[:i]+"for(const p of MAP.portals)if(vis(p.x,p.y))gateDraw(p,t);"+s[j:];open(f,'w').write(s)
f='src/js/03_data_extra.js';s=open(f).read();i=s.index("function drawArenaGround(){");j=s.index("g.drawImage(AGC,A.x-W/2,A.y-H/2,W,H)}",i)+len("g.drawImage(AGC,A.x-W/2,A.y-H/2,W,H)}");s=s[:i]+"function drawArenaGround(){arenaFloor()}"+s[j:]
s=R(s,"for(let a=0;a<360;a+=7){if([0,90,180,270]","for(let a=0;a<360;a+=7){if(a>220&&a<320)continue;if([0,90,180,270]")
s=R(s,"x:A.x,y:A.y-A.ry-70});","""x:A.x,y:A.y-A.ry-70});
 /* stands, banners, drums, weapon racks */
 const at=(k,o,d,dx,dy)=>{const r=d*Math.PI/180;TP.push(Object.assign({k,x:A.x+Math.cos(r)*(A.rx+dx),y:A.y+Math.sin(r)*(A.ry+dy)},o))};
 for(let i=0;i<7;i++)if(i!==3)at('crowd',{v:i},-148+i*19.4,66,44);for(const d of[-158,-138.3,-118.9,-99.5,-80,-61,-41.6,-22])at('abanner',{c:d<-90?'r':'b'},d,44,40);
 for(const s of[-1,1]){for(const u of[-78,78])TP.push({k:'abanner',c:s<0?'r':'b',x:A.x+s*(A.rx+26),y:A.y+u});TP.push({k:'rack',x:A.x+s*(A.rx+92),y:A.y-120},{k:'drum',x:A.x+s*70,y:A.y-A.ry-40})}""")
open(f,'w').write(s)
f='src/js/22_scenery.js';s=open(f).read();s=R(s,"else K[p.k]()}catch(e){}","else if(arenaKit[p.k]){const og=g;g=q;try{arenaKit[p.k](p.v!=null?p.v:p.c)}finally{g=og}}else K[p.k]()}catch(e){}");open(f,'w').write(s)
f='src/js/38x_scene_art2.js';s=open(f).read();s=R(s,"arena:{pillar:'pillar_t'","arena:{pillar:'pillar_a'");s=R(s,"if(!MAP.roads)ROADC=CAMPF=null}","if(!MAP.roads)ROADC=CAMPF=null;if(!MAP.arena)AGC=null}");s=R(s,"BIGP.cp('font',0))}return L}","BIGP.cp('font',0))}for(const p of MAP.portals||[])L.push(()=>gateMake(p));return L}");open(f,'w').write(s)
f='src/js/39_start_news.js';s=open(f).read();s=R(s,"VER='0.9.967',NEWSD='23 ธ.ค.',NEWSN=122","VER='0.9.968',NEWSD='23 ธ.ค.',NEWSN=124");i=s.index('];',s.index('const NEWS=['))
N1="ซุ้มวาร์ปใหม่ 15 แบบ มองเห็นแมพปลายทางข้างใน จุดเดินเข้าอยู่ที่เดิม";N2="ลานประลองโฉมใหม่ มีอัฒจันทร์คนดู ธงสองทีม กลองศึก และเส้นเขตต่อสู้สีทอง"
s=s[:i]+",'🌙 "+N1+"','🏟️ "+N2+"'"+s[i:];open(f,'w').write(s)
import json;d=json.load(open('i18n/en.json'));d[N1]="15 new moon gates: look inside to see the map they lead to. The spots to walk into are unchanged";d[N2]="The arena has a new look: stands full of spectators, two team banners, war drums and a golden fighting line";json.dump(d,open('i18n/en.json','w'),indent=1,ensure_ascii=False)
