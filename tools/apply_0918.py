"""v0.9.18 smoothness level 1:
 - frame clock: every frame samples one time — the rAF vsync timestamp — (now() returns it while the frame runs), so motion steps are even;
 - 30 FPS cap on a fixed 33.3 ms grid (resyncs after a dropped frame) instead of 'time since last frame ≥ 29 ms';
 - name labels cached as images (text stroke+fill was redrawn for every name every frame);
 - warm-up: after a map change / new wings in view, monster sprite frames and wing frames are built in small idle slices between frames."""
import sys,os
D=os.path.dirname(os.path.abspath(__file__))
P=sys.argv[1] if len(sys.argv)>1 else os.path.join(D,'..','index.html')
s=open(P).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:100],s.count(a));s=s.replace(a,b)
# 1. frame clock
rep("const now=()=>performance.now(),","let FT=0,FTL=0;const now=()=>FTL?FT:performance.now(),")
rep("function draw(){if(FPM==='auto')fpsAuto(performance.now());if(FPSC){const n=performance.now();if(n-FPL<29){if(FPM==='auto')FPA.n--;requestAnimationFrame(draw);return}FPL=n}const pt0=PERF?performance.now():0;PF.p=pt0;try{draw0()}catch(e){",
    "function draw(ts){const n0=performance.now();if(!(ts>0)||ts>n0+5)ts=n0;if(FPM==='auto')fpsAuto(n0);if(FPSC){if(ts<FPL+29.3){if(FPM==='auto')FPA.n--;requestAnimationFrame(draw);return}FPL=ts-FPL<41?FPL+33.333:ts}FT=Math.max(FT,ts);FTL=1;const pt0=PERF?performance.now():0;PF.p=pt0;try{draw0()}catch(e){")
rep("main.shadowBlur=0;main.filter='none'}catch(_){}}g=main;if(PERF){pfm(4);perfFrame(performance.now()-pt0)}requestAnimationFrame(draw)}",
    "main.shadowBlur=0;main.filter='none'}catch(_){}}FTL=0;g=main;if(PERF){pfm(4);perfFrame(performance.now()-pt0)}try{bWarmTick()}catch(e){}requestAnimationFrame(draw)}")
# 2. label cache
rep("function label(s,x,y,c,sz){g.font=`500 ${sz||12}px Mitr,sans-serif`;g.textAlign='center';g.lineWidth=3;g.strokeStyle='rgba(10,15,30,.85)';g.strokeText(s,x,y);g.fillStyle=c||'#fff';g.fillText(s,x,y)}",
"""const LBC=new Map();let LBCN=0;
function label(s,x,y,c,sz){sz=sz||12;const M=g.getTransform(),ks=Math.min(4,Math.ceil(Math.hypot(M.a,M.b)*2)/2||1);if(window.__lblOff||!(ks>0)){g.font=`500 ${sz}px Mitr,sans-serif`;g.textAlign='center';g.lineWidth=3;g.strokeStyle='rgba(10,15,30,.85)';g.strokeText(s,x,y);g.fillStyle=c||'#fff';g.fillText(s,x,y);return}
 const k=s+'|'+(c||'')+'|'+sz+'|'+ks;let e=LBC.get(k);
 if(!e){if(LBC.size>600){LBC.clear();LBCN=0}const q=document.createElement('canvas').getContext('2d');q.font=`500 ${sz}px Mitr,sans-serif`;const w=Math.ceil(q.measureText(s).width)+8,up=Math.ceil(sz*1.3)+3,dn=Math.ceil(sz*.45)+3;
  q.canvas.width=Math.ceil(w*ks);q.canvas.height=Math.ceil((up+dn)*ks);q.setTransform(ks,0,0,ks,0,0);q.font=`500 ${sz}px Mitr,sans-serif`;q.textAlign='center';q.lineWidth=3;q.lineJoin='round';q.strokeStyle='rgba(10,15,30,.85)';q.strokeText(s,w/2,up);q.fillStyle=c||'#fff';q.fillText(s,w/2,up);
  e={c:q.canvas,w,h:up+dn,up};LBC.set(k,e);LBCN++}
 g.drawImage(e.c,x-e.w/2,y-e.up,e.w,e.h)}""")
# 3. warm-up of sprite caches between frames
rep("function mobSprite(T,ti,q){","""const BWQ=[],BWS=new Set();let BWM='';
function bWarmTick(){if(!MAP||!me)return;if(BWM!==MAP.id){BWM=MAP.id;BWQ.length=0;BWS.clear()}
 if(!BWQ.length&&(bWarmTick.n=(bWarmTick.n|0)+1)%30===0){for(const m of mobs.values()){const ti=m.t;if(BWS.has('m'+ti))continue;BWS.add('m'+ti);for(let q=0;q<MFR;q++)BWQ.push(['m',ti,q])}
  const wk=new Set();try{const k=WEV[lookEv(me)];if(k)wk.add(k)}catch(e){}for(const o of others.values()){const k=o.p&&WEV[o.p.ey];if(k)wk.add(k)}for(const k of wk){if(BWS.has('w'+k))continue;BWS.add('w'+k);for(let f=0;f<WNF;f++)for(const far of[0,1])BWQ.push(['w',k,f,far])}}
 if(!BWQ.length||document.hidden)return;const t0=performance.now();let n=0;
 while(BWQ.length&&n<2&&performance.now()-t0<4){const j=BWQ.shift();n++;try{if(j[0]==='m'){const T=MT[j[1]];if(T){SPB=1;mobSprite(T,j[1],j[2])}}else{const W=WNG[j[1]];if(W){SFCB=1;wingFrame(j[1],W,j[2]*WPER/WNF+1,!!j[3],sfcKs())}}}catch(e){}}}
function mobSprite(T,ti,q){""")

rep("g.fillStyle=n.k==='job'?'rgba(150,80,210,.9)':'rgba(60,110,220,.85)';g.font='500 12px Mitr';const w=g.measureText(n.n).width+12;rr(n.x-w/2,n.y+8,w,17,8);g.fillStyle='#fff';g.textAlign='center';g.fillText(n.n,n.x,n.y+21);",
    "npcTag(n);")
rep("const LBC=new Map();let LBCN=0;","""const LBC=new Map();let LBCN=0;
function npcTag(n){const bg=n.k==='job'?'rgba(150,80,210,.9)':'rgba(60,110,220,.85)',M=g.getTransform(),ks=Math.min(4,Math.ceil(Math.hypot(M.a,M.b)*2)/2||1);
 if(window.__lblOff||!(ks>0)){g.fillStyle=bg;g.font='500 12px Mitr';const w=g.measureText(n.n).width+12;rr(n.x-w/2,n.y+8,w,17,8);g.fillStyle='#fff';g.textAlign='center';g.fillText(n.n,n.x,n.y+21);return}
 const k='\u0001'+n.n+'|'+bg+'|'+ks;let e=LBC.get(k);
 if(!e){if(LBC.size>600){LBC.clear();LBCN=0}const q=document.createElement('canvas').getContext('2d');q.font='500 12px Mitr';const w=Math.ceil(q.measureText(n.n).width+12),h=17;q.canvas.width=Math.ceil((w+2)*ks);q.canvas.height=Math.ceil((h+2)*ks);q.setTransform(ks,0,0,ks,ks,ks);
  const og=g;g=q;try{g.fillStyle=bg;rr(0,0,w,h,8)}finally{g=og}q.fillStyle='#fff';q.font='500 12px Mitr';q.textAlign='center';q.fillText(n.n,w/2,13);e={c:q.canvas,w:w+2,h:h+2};LBC.set(k,e);LBCN++}
 g.drawImage(e.c,n.x-e.w/2,n.y+7,e.w,e.h)}""")
rep("const VER='0.9.17',NEWSD='10 ธ.ค.',NEWSN=6;","const VER='0.9.18',NEWSD='10 ธ.ค.',NEWSN=7;")
i=s.find("const NEWS=[");j=s.find("];",i)
s=s[:j]+",'ลื่นขึ้น: จังหวะเฟรมนิ่งขึ้น (แก้ตัวละครลอยกระตุก) · ป้ายชื่อวาดเร็วขึ้น · เตรียมภาพมอนและปีกไว้ก่อน ลดอาการสะดุดตอนเข้าแผนที่ใหม่'"+s[j:]
open(P,'w').write(s)
print('ok v0.9.18')
