import re,sys
sys.path.insert(0,'tools')
# ---- new file: the art and the light of the golden guardians (from the draft, without its picture helper)
s=open('handoff/drafts/guard3_draft.js',encoding='utf8').read()
i=s.index('/* light around them: drawn under');j=s.index('/* ---------------- the aura: thin');s=s[:i]+s[j:]
s=s.replace('/* the three golden guardians, new look (draft; nothing here is in the game). GD3.draw(k,t) with feet at 0,0, about 125 units high; k = a sun fortress, b golden wing, c morning star */',
 '/* ===== v0.9.9935 the three golden guardians: art and light. GD3.img(k) = the outlined body, painted once (feet at 115,165 of 230x190 units); auraBack / auraFront = thin light, brighter for a moment on a hit; k = a sun fortress, b golden wing, c morning star. Used by ahOver in 38d_asani.js ===== */')
s=s.replace("return{draw,pic,auraBack,auraFront,bolt}})();window.__gd3=GD3;","""const IM={},img=k=>{const q=Math.max(1,Math.min(3,DPS*Z*GDZ*1.15));let c=IM[k];if(!c||c.q<q*.8){c=IM[k]=document.createElement('canvas');c.q=q;c.width=Math.ceil(230*q);c.height=Math.ceil(190*q);const G=g;g=c.getContext('2d');g.setTransform(q,0,0,q,115*q,165*q);try{fOut(()=>D[k](300),0,.9)}finally{g=G}}return c},
/* make everything one guardian needs before he comes (one step a call, true when done) */
warm=(k,n)=>{[()=>img(k),()=>soft(k),()=>wall(k),()=>{if(k==='a'){sun();star()}else if(k==='b')fea();else star()}][n]();return n>=3};
return{img,warm,auraBack,auraFront,bolt}})();""")
s=s.replace("const GD3=(()=>{","const GDZ=.7;/* size of a guardian in the world */\nconst GD3=(()=>{",1)
s=s.replace("const draw=(k,t)=>D[k](t||0);\n","")
assert 'GD3.img' in s and 'IM={}' in s and 'pic(' not in s
open('src/js/38d2_guard_art.js','w',encoding='utf8').write(s.rstrip()+'\n')
o=open('src/order.txt').read()
if '38d2_guard_art' not in o:open('src/order.txt','w').write(o.replace('js/38d_asani.js\n','js/38d_asani.js\njs/38d2_guard_art.js\n'))
# ---- the old drawing goes
p='src/js/38d_asani.js';t=open(p,encoding='utf8').read()
i=t.index('function ahGuardBake');j=t.index('/* ---------- state ---------- */');t=t[:i]+t[j:]
i=t.index('function ahGuardImg');j=t.index('function ahOver');t=t[:i]+t[j:]
def r(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a[:80]);t=t.replace(a,b)
r('leaves scorch + ขนนกทอง (walk over to take). Journal lines ⚡/🛡️. Art: mockups/thunder_hunter_v2_draft.js, gold_armor_v2, shield_emblem_v1. ===== */','''leaves scorch + ขนนกทอง (walk over to take). Journal lines ⚡/🛡️.
   v0.9.9935: new look and light (38d2_guard_art.js); each helps in his own way (AHG); the chance adds up over the hunts, 40% > 70% > sure (me.ah.gs = misses), and a hunt without a roll gets one at the moment of being caught. ===== */''')
r("g:null,fe:null,gf:0,ef:0,fr:[],gc:[null,null,null]};","g:null,gk:0,gr:0,fe:null,gf:0,ef:0,fr:[]};\n/* how each guardian helps: hold = ms without damage and the hunter held, spd / run = speed and ms, sp = part of the max SP given back */\nconst AHG=[{k:'a',hold:9000,spd:1.4,run:9000,sp:0,s:'🛡 ใครบางคนยืนขวางไว้ ไม่ถอยสักก้าว… หนีไป!'},{k:'b',hold:6000,spd:1.6,run:12000,sp:0,s:'🛡 ใครบางคนรับสายฟ้าแทนคุณ ลมพัดส่งหลังคุณ… วิ่ง!'},{k:'c',hold:6000,spd:1.4,run:8000,sp:.5,s:'🛡 ใครบางคนรับสายฟ้าแทนคุณ ตามดาวบนพื้นไป!'}],AHGP=[.4,.7,1];\nconst ahWay=()=>{const p=MAP.id==='field'?TOWN:sqWay('field');return p?Math.atan2(p.y-me.y,p.x-me.x):0};")
r("function ahStart(){AH.s=2;AH.rd=0;","function ahStart(){AH.s=2;AH.rd=0;AH.gr=0;AH.gk=(R()*3)|0;if(ahMe().gd!==new Date().toDateString()||AH.gf){const k=AHG[AH.gk].k;let n=0;const f=()=>{try{if(!GD3.warm(k,n++))setTimeout(f,350)}catch(e){}};setTimeout(f,1200)}")
r("if(me.hp<=D.mhp*.25){ahCaught();return}","if(me.hp<=D.mhp*.25){if(!AH.gr&&ahGuardTry(m))return;ahCaught();return}")
i=t.index("function ahGuardTry(m){");j=t.index("/* ---------- tick ---------- */")
t=t[:i]+'''function ahGuardTry(m){const A=ahMe(),dk=new Date().toDateString();if(A.gd===dk&&!AH.gf)return false;AH.gr=1;if(!(AH.gf||R()<AHGP[Math.min(2,A.gs|0)])){A.gs=Math.min(2,(A.gs|0)+1);save();return false}A.gd=dk;A.gs=0;AH.gf=0;
 const t=now(),K=AHG[AH.gk],dx=m.x-me.x,dy=m.y-me.y,d=Math.hypot(dx,dy)||1,gx=me.x+dx/d*Math.min(d*.6,90),gy=me.y+dy/d*Math.min(d*.6,90)+8;
 AH.g={x:gx,y:gy,t0:t,until:t+K.hold,k:AH.gk,side:dx<0?-1:1,hit:t,safe:ahWay(),say:AHSAY[(R()*AHSAY.length)|0],out:0};
 m.fz=t+K.hold;m.pz=0;m.x=gx+dx/d*130;m.y=gy+dy/d*60;m.cd2=t+K.hold+1500;
 me.ahInv=t+K.hold;me.ahSpd=t+K.run;me.ahSpk=K.spd;if(K.sp)me.sp=Math.min(der(me).msp,me.sp+Math.round(der(me).msp*K.sp));AH.fe={x:gx,y:gy+4,map:MAP.id,until:t+180000};
 ahBolt(gx,gy,0);sfx('zap');sfx('buff');shake=Math.max(shake,7);toast(K.s);
 jrAdd('gd','มีใครบางคนยืนรับสายฟ้าแทนฉัน','พอหันกลับไปก็ไม่เห็นแล้ว… เหลือแค่ขนนกสีทอง',1);save();return true}

'''+t[j:]
r("if(AH.g){const G=AH.g;if(!G.out&&(t>G.until","if(AH.g){const G=AH.g;if(!G.out&&t-G.hit>1500&&AH.m){G.hit=t;sfx('zap');shake=Math.max(shake,3)}if(!G.out&&(t>G.until")
i=t.index(" if(AH.g){const G=AH.g,img=ahGuardImg(G.k)");j=t.index(" for(let i=AH.fr.length-1;")
t=t[:i]+''' if(AH.g&&MAP.id===AH.mapId){const G=AH.g,k=AHG[G.k].k,s=G.side,a=G.out?Math.max(0,1-(t-G.out)/600):Math.min(1,(t-G.t0)/250),hit=G.out?0:Math.max(0,1-(t-G.hit)/520),O={side:s,safe:G.safe,lo:!(GFX>0)},m=AH.m;
  g.save();g.globalAlpha=a;g.save();g.translate(G.x,G.y);g.scale(GDZ,GDZ);GD3.auraBack(k,t,hit,O);g.fillStyle='rgba(0,0,0,.28)';g.beginPath();g.ellipse(0,2,44,9,0,0,7);g.fill();
  g.save();if((k==='b')===(s<0))g.scale(-1,1);g.drawImage(GD3.img(k),-115,-165,230,190);g.restore();GD3.auraFront(k,t,hit,O);g.restore();
  if(hit>.35&&m&&!G.out){const x1=G.x+s*36,y1=G.y-38,q=(G.hit|0)%9973+1;GD3.bolt(m.rx-s*18,m.ry-96,x1,y1,q,2.4);GD3.bolt(m.rx-s*24,m.ry-40,x1,y1+16,q+77,1.6)}
  if(t-G.t0<2600&&!G.out){g.font='bold 15px sans-serif';const w=g.measureText(G.say).width+20,bx=G.x,by=G.y-122;g.fillStyle='rgba(255,252,236,.96)';g.strokeStyle='#c9952a';g.lineWidth=1.5;g.beginPath();g.roundRect?g.roundRect(bx-w/2,by-24,w,28,10):g.rect(bx-w/2,by-24,w,28);g.fill();g.stroke();g.fillStyle='#3a2a10';g.textAlign='center';g.fillText(G.say,bx,by-5)}
  g.restore()}
'''+t[j:]
open(p,'w',encoding='utf8').write(t)
from srcpatch import rep,done
rep("(me.ahSpd>t?1.4:1)","(me.ahSpd>t?me.ahSpk||1.4:1)")
rep("h:me.ah.h|0}:{},jc:","h:me.ah.h|0,gs:Math.max(0,Math.min(2,me.ah.gs|0))}:{},jc:")
rep("VER='0.9.9934',NEWSD='26 ธ.ค.',NEWSN=201;","VER='0.9.9935',NEWSD='26 ธ.ค.',NEWSN=203;")
rep("Lumina Tale เรื่องราวที่สูญหาย'];","Lumina Tale เรื่องราวที่สูญหาย','🛡️ ผู้พิทักษ์ทองคำโฉมใหม่ทั้งสามคน มีแสงประจำตัว และช่วยไม่เหมือนกัน','⚡ โดนอสนีกาฬไล่จนเกือบหมดแรงแล้วไม่มีใครมาช่วย ครั้งต่อไปโอกาสที่จะมีคนมาช่วยจะสูงขึ้น'];")
done()
# after this script: ahWay steers around the hunter and the stars start at the player (edited in src/js/38d_asani.js and 38d2_guard_art.js directly)
