/* ===== v0.9.39 player sprite cache: walking (8 steps) and standing (12 breaths) are drawn once per look and reused.
   Attacks, casting, hits, sitting, death, emotes, wings, stance changes and refine glow (+7) are still drawn live. ===== */
let PCOFF=0,PCB=2,PCBY=0;try{PCOFF=localStorage.getItem('lumina-nopc')==='1'?1:0}catch(e){}
const PC=new Map(),PCMAX=40*1024*1024,PCWF=8,PCIF=12,PCIP=640*Math.PI*2,PCK='\u0001pc';
function pcLook(c,o){return c+'|'+(o.hair||'')+'|'+(o.hs|0)+'|'+(o.hv||'')+'|'+(o.hrf|0)+'|'+(o.wt||'')+'|'+(o.ws||'')+'|'+(o.wr|0)+'|'+(o.we||'')+'|'+(o.sd||'')+'|'+(o.ar|0)+'|'+(o.ey||'')+'|'+(o.mo||'')+'|'+(o.skn||'')+'|'+(o.skh?1:0)+'|'+(Array.isArray(o.ax)?o.ax.join(','):'')+'|'+GFX+'|'+RIMON}
function pcState(c,o,t){if(PCOFF||g!==main||o.dead||o.sit||o.castP!=null||o.__w||WFLY||(WEV[o.ey]))return null;
 if(o.atkA&&t-o.atkA<460)return null;if(o.chT&&t-o.chT<1050)return null;if(o.huT&&t-o.huT<400)return null;if(o.emo&&o.et&&t-o.et<3000)return null;if(chLv(o)>=7)return null;
 if(o.mv){const p=(((+o.wk||0)%6.2832)+6.2832)%6.2832;return{w:1,i:Math.min(PCWF-1,p/6.2832*PCWF|0),st:0}}
 let st=1;if(o.ws&&isSig(o.ws)&&wt0(c,o)!=='none'){const k=sigKey(o);if(SIGT.has(k)){const q=(t-SIGT.get(k)-600)/350;if(q>0&&q<1)return null;st=q>=1?1:0}}
 const p=(((t/640+(o.x||0))%6.2832)+6.2832)%6.2832;return{w:0,i:Math.min(PCIF-1,p/6.2832*PCIF|0),st}}
const wt0=(c,o)=>o.wt||DEFW[c]||'none';
function pcFrame(c,o,s,t){const S=DPR*Z,key=pcLook(c,o)+'|'+S.toFixed(3);let E=PC.get(key);if(!E){E={fr:{},by:0,u:t};PC.set(key,E)}E.u=t;
 const fk=(s.w?'w':'i'+s.st)+s.i;let F=E.fr[fk];if(F)return F;if(PCB<=0)return null;PCB--;
 const W=130,H=150,ox=62,oy=128,cv=rcv(Math.ceil(W*S),Math.ceil(H*S)),q=cv.getContext('2d'),og=g,ph=(s.i+.5)/(s.w?PCWF:PCIF)*6.2832,
  tb=s.w?4e6+s.i*60:4e6*0+PCIP*600+(s.i+.5)/PCIF*PCIP,o2=Object.assign({},o,{f:1,x:0,wk:s.w?ph:0,mv:!!s.w,atkA:-1e9,huT:0,chT:0,emo:0,castP:null,name:PCK,n:PCK,__ln:0});
 SIGT.set(PCK,s.st?tb-1e4:tb);q.setTransform(S,0,0,S,ox*S,oy*S);g=q;const sm=main;
 try{drawChar0(c,o2,tb)}catch(err){g=og;return null}finally{g=og}
 const tc=trimCv(cv);F=E.fr[fk]={c:tc.c,x:tc.x/S-ox,y:tc.y/S-oy,w:tc.w/S,h:tc.h/S};const b=tc.c.width*tc.c.height*4;E.by+=b;PCBY+=b;if(PCBY>PCMAX)pcEvict(t);return F}
function pcEvict(t){const L=[...PC.entries()].sort((a,b)=>a[1].u-b[1].u);for(const[k,E]of L){if(PCBY<=PCMAX*.7)break;if(t-E.u<200)continue;PCBY-=E.by;PC.delete(k)}}
function pcDraw(c,o,t){const s=pcState(c,o,t);if(!s)return false;const F=pcFrame(c,o,s,t);if(!F)return false;g.save();g.scale(o.f||1,1);g.drawImage(F.c,F.x,F.y,F.w,F.h);g.restore();return true}
