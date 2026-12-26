import sys
sys.path.insert(0,'tools')
from srcpatch import rep,done
# --- entering a map: the dark cover opens when the pictures near you are ready (0.2 to 0.8 s), not after a fixed time
rep("async function warp(id,x,y){","""/* v0.9.9933 ENT.on = the cover is closed and pictures are being made as fast as possible (bWarmTick, propWarm); need = jobs of monsters near you still waiting */
const ENT={on:0,t0:0,n:0,need:0};
function entBegin(){ENT.on=1;ENT.t0=performance.now();ENT.n=0;ENT.need=0;const k=ENT.t0;setTimeout(()=>{if(ENT.on&&ENT.t0===k)entEnd()},1600)/* no frames (hidden tab): open anyway */}
function entEnd(){ENT.on=0;fadeEl.style.transition='opacity .25s';fadeEl.style.opacity='0'}
function entTick(){if(!ENT.on)return;const d=performance.now()-ENT.t0;ENT.n++;if(d>800||(d>200&&ENT.n>2&&ENT.need<=0&&!PWQ.length))entEnd()}
async function warp(id,x,y){""")
rep("joinMap();setTimeout(()=>{fadeEl.style.opacity='0'},200)}","joinMap();if(window.__noent)setTimeout(entEnd,200);else entBegin()}")
rep("if(!BWQ.length&&(bWarmTick.n=(bWarmTick.n|0)+1)%30===0){for(const m of mobs.values()){","""if(ENT.on&&ENT.n===1){const L=[...mobs.values()].map(m=>[Math.hypot(m.rx-me.x,m.ry-me.y),m.t]).sort((a,b)=>a[0]-b[0]);if(!L.length)for(const b of BANDS||[])for(const q of b.t||[])L.push([0,q[0]]);/* not the host: the monsters come a moment later */
  for(const[d,ti]of L){if(BWS.has('m'+ti)||!MT[ti])continue;BWS.add('m'+ti);for(let q=0;q<MFR;q++){BWQ.push(['m',ti,q]);if(d<650)ENT.need++}}}
 if(!BWQ.length&&(bWarmTick.n=(bWarmTick.n|0)+1)%30===0){for(const m of mobs.values()){""")
rep("while(BWQ.length&&n<2&&performance.now()-t0<4){const j=BWQ.shift();n++;","const cov=ENT.on;if(!cov&&SPB<=0)return;/* this frame already made one */while(BWQ.length&&(cov?performance.now()-t0<22:n<1)){const j=BWQ.shift();n++;if(cov)ENT.need--;")
rep("while(PWQ.length&&performance.now()-a<3)}","while(PWQ.length&&performance.now()-a<(ENT.on?12:3))}")
rep("try{bWarmTick();propWarm()}catch(e){}","try{bWarmTick();propWarm();entTick()}catch(e){}")
# the ground of the last maps is kept: walking back does not paint it again
rep("let GRDP=null;function grdPat(th){const T=GFX>0?1024:512;if(GRDP&&GRDP.th===th&&GRDP.T===T)return GRDP.p;","let GRDP=null;const GRDS=[],GRDN=(+navigator.deviceMemory||4)>=6?4:2;function grdPat(th){const T=GFX>0?1024:512;if(GRDP&&GRDP.th===th&&GRDP.T===T)return GRDP.p;{const i=GRDS.findIndex(q=>q.th===th&&q.T===T);if(i>=0){GRDP=GRDS[i];GRDS.splice(i,1);GRDS.push(GRDP);return GRDP.p}}")
rep("GRDP={th,T,p};return p}","GRDP={th,T,p};GRDS.push(GRDP);while(GRDS.length>GRDN)GRDS.shift();return p}")
# --- entering the game: the same cover
rep("$('#start').hidden=true;$('#hud').hidden=false;try{if(!localStorage.getItem('lumina-hint-menu'))","$('#start').hidden=true;$('#hud').hidden=false;if(!window.__noent){fadeEl.style.transition='none';fadeEl.style.opacity='1';void fadeEl.offsetWidth;fadeEl.style.transition='opacity .25s';entBegin()}try{if(!localStorage.getItem('lumina-hint-menu'))")
rep("warping=true;fadeEl.style.opacity='1';","warping=true;fadeEl.style.transition='opacity .15s';fadeEl.style.opacity='1';")
# --- new gear, new light: my own pictures are made one at a time, the last one stays up meanwhile
rep("let HTN=0,HWM=0;","let HTN=0,HWM=0,HMF=null,HMK='',HMT=0;/* HMF = my last picture, HMK = its look and kind, HMT = when one was last made */")
rep("return HBLANK}}HLB--}\n","return HBLANK}}HLB--}\n  const mk=mine?key.slice(0,key.length-st.length)+st[0]:'';if(mine){const d=t-HMT;if(!HWM&&HMF&&!HMF.gone&&HMF.S===S&&HMK===mk&&d>=0&&d<(atk||hh?42:o.mv?70:130))return hAu(HMF,o,t,S,mine);if(!HWM)HMT=t}\n")
rep(" if(HWM)return F;\n"," if(HWM){HMT=Math.max(HMT,HWR);return F}if(mine){HMF=F;HMK=key.slice(0,key.length-st.length)+st[0]}\n")
rep("function hWarm(c,o,t,S,id){if(HTN||t-HWT<90&&t>=HWT","let HWR=0;\nfunction hWarm(c,o,t,S,id){HWR=t;if(HTN||t-HWT<110&&t>=HWT||t-HMT<40&&t>=HMT")
rep("VER='0.9.9932',NEWSD='26 ธ.ค.',NEWSN=199;","VER='0.9.9933',NEWSD='26 ธ.ค.',NEWSN=200;")
rep("ลื่นขึ้นตอนคนเยอะและตอนมอนรุม'];","ลื่นขึ้นตอนคนเยอะและตอนมอนรุม','🚪 เข้าแมพใหม่และเปลี่ยนชุดไม่สะดุด ม่านเปิดเมื่อภาพรอบตัวพร้อม'];")
done()
