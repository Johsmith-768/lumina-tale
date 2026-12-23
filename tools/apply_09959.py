# v0.9.959 desert monsters redrawn (src/js/38q_desert4.js) + the mana moth card shows a blue moth (CDV).
import os,sys
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');sys.path.insert(0,R+'/tools')
M=(('แมงป่องเพลิง','dsscorp',.82,58,16),('หนอนทรายยักษ์','dsworm',.88,88,12),('ภูตลมทะเลทราย','dswind',.86,56,14),('จิ้งจอกทรายตะวัน','dsfox',.86,58,20))
d=open(R+'/handoff/drafts/desert4_draft.js',encoding='utf-8').read();d=d[d.index('const F8B='):].replace('const F8B=','const DS4=',1)
for n,k,z,h,bx in M:
    a="'"+n+"':";assert d.count(a)==1,n;i=d.index(a)+len(a);j=min(x for x in(d.find(',',i),d.find('}',i)) if x>0);d=d[:i-len(a)]+k+':(t,ph)=>at(0,0,0,%s,%s,()=>%s(t,ph))'%(z,z,d[i:j])+d[j:]
open(R+'/src/js/38q_desert4.js','w',encoding='utf-8').write('''/* ===== v0.9.959 desert monsters redrawn (owner 23 ธ.ค. "ทำเลย"). T.dv: dsscorp dsworm dswind dsfox, set by name; same rules as 38p_first8.js. ===== */
'''+d.rstrip()+'''
Object.assign(NMOB,DS4);for(const k in DS4)GHK.add(k);
Object.assign(XHAT,{dsscorp:[17,-22,12,.1],dsworm:[4,-82,17,.1],dswind:[1,-52,15,-.05],dsfox:[15,-37,11,0]});
for(const[n,k,h,bx]of['''+','.join("['%s','%s',%d,%d]"%(n,k,h,bx) for n,k,z,h,bx in M)+'''])for(const T of MT)if(T.n.startsWith(n)&&!T.mini){T.dv=k;T.h=T.un?Math.round(h*1.75):h;T.bx=bx}
''')
o=R+'/src/order.txt';q=open(o).read()
if '38q_desert4' not in q:open(o,'w').write(q.replace('js/38p_first8.js\n','js/38p_first8.js\njs/38q_desert4.js\n'))
from srcpatch import rep,done
rep("const VER='0.9.958',NEWSD='23 ธ.ค.',NEWSN=113;","const VER='0.9.959',NEWSD='23 ธ.ค.',NEWSN=114;")
rep("ภูตต้นไม้ ผีเสื้อพิษ และหมีป่า'];","ภูตต้นไม้ ผีเสื้อพิษ และหมีป่า','🏜️ มอนทะเลทรายวาดใหม่: แมงป่องเพลิง หนอนทรายยักษ์ ภูตลมทะเลทราย และจิ้งจอกทรายตะวัน · การ์ดผีเสื้อมนตราเป็นผีเสื้อสีฟ้า แยกจากการ์ดผีเสื้อพิษได้ง่ายขึ้น'];")
# blue moth: same drawing, colours turned by TC (ctx.filter does not work on every iPhone)
HD=("const F8A=(()=>{\nconst O='#1e1a2c',","const F8A=(()=>{let TM=0;const tn=(r,v,b)=>[.1*r+.9*v,.75*r+.25*v,Math.min(255,b*1.08+12)].map(Math.round),TC=c=>!TM?c:c[0]==='#'?'rgb('+tn(...[1,3,5].map(i=>parseInt(c.slice(i,i+2),16)))+')':c.replace(/(\\d+),(\\d+),(\\d+)/,(m,a,v,b)=>tn(+a,+v,+b).join());/* TM=1: purple → blue (mana moth card) */\nconst O='#1e1a2c',")
s=open(R+'/src/js/38p_first8.js',encoding='utf-8').read();i=s.index('P=(p,z)=>');j=s.index('/* 1 Gloop')
h=s[i:j]
n=h.replace("q.addColorStop(0,c0);if(m)q.addColorStop(.5,m);q.addColorStop(1,c1)","q.addColorStop(0,TC(c0));if(m)q.addColorStop(.5,TC(m));q.addColorStop(1,TC(c1))").replace("g.lineWidth=w;g.strokeStyle=c;g.stroke()}","g.lineWidth=w;g.strokeStyle=TC(c);g.stroke()}").replace("cGlow(x,y,r,c,a)","cGlow(x,y,r,TC(c),a)").replace("f=c=>{g.fillStyle=c;","f=c=>{g.fillStyle=TC(c);")
assert n.count('TC(')==6 or n.count('TC(')==7,n.count('TC(')
rep(HD[0]+h,HD[1]+n)
rep("return{f8gloop:","return{f8mana:(t,ph)=>{TM=1;try{at(0,0,0,.86,.86,()=>moth(t,ph))}finally{TM=0}},f8gloop:")
D="drawMob({t:ti,rx:0,ry:0,fl:-1e9,atkA:-1e9,f:1,ph:0,hp:1,st:0},0,true)"
rep("const DM=()=>"+D,"const DM=()=>cardDM(id,ti)")
rep("try{"+D+"}finally{g=sg}","try{cardDM(id,ti)}finally{g=sg}")
rep("function iconCard(I,id,col){","/* CDV: cards whose picture differs from their monster (two cards of one monster) */\nconst CDV={c_mmoth:'f8mana',pc_c_mmoth:'f8mana'};function cardDM(id,ti){const T=MT[ti],o=T.dv,k=CDV[id];if(k)T.dv=k;try{"+D+"}finally{if(k)T.dv=o}}\nfunction iconCard(I,id,col){")
done()
