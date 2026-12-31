/* ---------- monster look v2: drawn once to an offscreen canvas, then outlined, shaded and animated ---------- */
const MOC=document.createElement('canvas'),MSIL=document.createElement('canvas'),MOCX=MOC.getContext('2d'),MSILX=MSIL.getContext('2d');let MOB_NOSH=false,mapT0=0;
function drawMob(m,t,bodyOnly){const T=MT[m.t];if(!T)return;const tH=m.hsT&&t-m.hsT>=0&&t-m.hsT<(m.hsD||45)?m.hsT:t;
 if(g!==main){drawMobRaw(m,t,bodyOnly);return}
 const q=Math.floor((((tH/1000*5+(m.ph||0))%6.2832)+6.2832)%6.2832/6.2832*MFR)%MFR,S=mobSprite(T,m.t,q,T.dv==='ancient'&&ancRage(m)?1:0),sc=T.sc||1,boss=T.boss&&!T.minion,mini=!!T.mini;
 /* auras under the feet */
 if(!m.dying&&(boss||mini)){g.save();g.translate(m.rx,m.ry);g.scale(1,.38);const R1=T.r*sc*(boss?1.9:1.5),c=boss?'190,70,255':'255,170,60';g.fillStyle=`rgba(${c},.22)`;g.beginPath();g.arc(0,0,R1*.85,0,7);g.fill();g.rotate(t/(boss?1400:2000));g.strokeStyle=`rgba(${c},.85)`;g.lineWidth=boss?3:2;g.setLineDash(boss?[14,8]:[8,8]);g.beginPath();g.arc(0,0,R1*.78,0,7);g.stroke();g.setLineDash([]);if(boss){g.rotate(-t/700);g.strokeStyle=`rgba(${c},.55)`;g.lineWidth=2;g.beginPath();for(let i=0;i<6;i++){const a=i*Math.PI/3;g.moveTo(Math.cos(a)*R1*.55,Math.sin(a)*R1*.55);g.lineTo(Math.cos(a+2.09)*R1*.55,Math.sin(a+2.09)*R1*.55)}g.stroke()}g.restore()}
 const ex=!!m.ex&&!m.dying,EK=ex?1.22:1,erg=ex?ERGB[T.el]||ERGB.n:'';const UT=!!T.un&&!m.dying&&!m.pet,UM=!!T.umn&&!m.dying,USH=UT&&uShield(m);if(UT&&GFX>0)unUnder(m,T,t,USH);
 if(ex){g.save();g.translate(m.rx,m.ry);g.scale(1,.38);const R1=T.r*sc*1.7;const gr=g.createRadialGradient(0,0,0,0,0,R1);gr.addColorStop(0,`rgba(${erg},.42)`);gr.addColorStop(1,`rgba(${erg},0)`);g.fillStyle=gr;g.beginPath();g.arc(0,0,R1,0,7);g.fill();g.rotate(-t/1600);g.strokeStyle=`rgba(${erg},.8)`;g.lineWidth=2;g.setLineDash([4,6]);g.beginPath();g.arc(0,0,R1*.7,0,7);g.stroke();g.setLineDash([]);g.restore();if(!m._ean){m._ean=1;if(t-mapT0>2500)addFx('txt',m.rx,m.ry-(T.h||40)-34,0,0,1800,{s:'มอนสายพันธุ์พิเศษ!',c:`rgb(${erg})`})}}
 if(m.sm&&!m.dying)smnDraw(m,t);
 g.fillStyle=boss?'rgba(0,0,0,.32)':'rgba(0,0,0,.22)';el(m.rx,m.ry,T.r*1.05*sc*(boss?1.2:1)*EK,T.r*.35*sc*(boss?1.2:1)*EK);
 /* breathing, attack squash + lunge, hit shake */
 const hitP=t-(m.fl||0),hit=hitP>=0&&hitP<150,br=m.dying?0:Math.sin(tH/430+(m.ph||0))*.022,ap=t-(m.atkA||0)<260&&!m.dying?Math.sin((t-m.atkA)/260*Math.PI):0,sx=1-br*.6+ap*.14,sy=1+br-ap*.1,f=m.f<0?-1:1;
 const kbp=m.kbT?(t-m.kbT)/170:1,kb=kbp>=0&&kbp<1?(1-kbp)*(1-kbp)*(boss?4:9):0,hq=hit&&!m.dying?1-hitP/150:0;g.save();g.translate(m.rx+ap*7*f+(hit?(R()-.5)*4:0)+Math.cos(m.kbA||0)*kb,m.ry+Math.sin(m.kbA||0)*kb*.5);g.scale(sx*f*EK*(1+.1*hq),sy*EK*(1-.08*hq));if(UT&&GFX>0)unGlow(S,t);else if(UM&&GFX>0)unGlow(S,t,m.id);if(ex&&GFX>0){const G2=eGlow(S,erg);g.save();g.globalAlpha*=.75+.25*Math.sin(t/260);g.drawImage(G2,S.x-S.egp,S.y-S.egp,S.w+2*S.egp,S.h+2*S.egp);g.restore()}g.drawImage(S.c,S.x,S.y,S.w,S.h);
 if(hq>0){g.globalAlpha*=(boss?.32:.8)*hq;g.drawImage(mobWhite(S),S.x,S.y,S.w,S.h)}else{const fl=m.dying?Math.max(0,.7-m.dying*3):0;if(fl>0){g.globalCompositeOperation='lighter';g.globalAlpha*=fl;g.drawImage(S.c,S.x,S.y,S.w,S.h);g.globalCompositeOperation='source-over'}}
 g.restore();if(UT&&GFX>0)unSpark(m,T,t,USH);
 if(ex&&GFX>0)for(let i=0;i<4;i++){const p=((t/1300)+i/4)%1;g.fillStyle=`rgba(${erg},${.85*(1-p)})`;el(m.rx+Math.sin(i*2.1+t/700)*T.r*sc*.8,m.ry-4-p*(T.h||40)*1.1,1.8*(1-p)+.6,1.8*(1-p)+.6)}
 if(!m.dying&&mini){const cy=m.ry-(T.h||40)-27+Math.sin(t/400)*1.5;g.save();g.translate(m.rx,cy);g.beginPath();g.moveTo(-9,4);g.lineTo(-9,-4);g.lineTo(-4.5,0);g.lineTo(0,-7);g.lineTo(4.5,0);g.lineTo(9,-4);g.lineTo(9,4);g.closePath();shade('#f2c33a',-9,-7,9,4,1.2);g.fillStyle='#e2352f';el(0,0,1.8,1.8);g.restore()}
 if(!m.dying&&boss){for(let i=0;i<5;i++){const p=((t/1600)+i/5)%1,x=m.rx+Math.sin(i*2.3+t/900)*T.r*sc*.9;g.fillStyle=`rgba(80,20,110,${.4*(1-p)})`;el(x,m.ry-p*(T.h||60)*.9,(5+p*9)*(1-p*.4),(4+p*7)*(1-p*.4))}
  if(!m._ent){m._ent=t;if(t-mapT0>2500){shake=Math.max(shake,14);addFx('ring',m.rx,m.ry,0,0,900,{r:T.r*sc*3,c:'#c34cff'});addFx('txt',m.rx,m.ry-(T.h||60)-30,0,0,2400,{s:T.wb?'บอสโลกบุก!':'บอสใหญ่ปรากฏตัว!',c:'#ff6ad5'});sfxAt('mvp',m.rx,m.ry,1)}}}
 if(!bodyOnly)drawMobRaw(m,t,false,true)}
/* each monster type is rendered into MFR animation frames once (outline, shading, glow baked in), then just blitted */
const MFR=10,MSPR=new Map(),GHK=new Set();let msprMap='';/* GHK: art keys of the redrawn monsters (38j…38o): wider mini box, soft core glow. Since v0.9.956 every monster is drawn with fOut's thin outer line; window.__oldln=1 shows the old ring (tests only) */
function solidCv(a,w,h){const c=rcv(w,h),x=c.getContext('2d');x.drawImage(a,0,0);const I=x.getImageData(0,0,w,h),d=I.data;for(let i=3;i<d.length;i+=4)d[i]=d[i]>200?255:0;x.putImageData(I,0,0);return c}
function hueRot(c,w,h,deg){try{const im=c.getImageData(0,0,w,h),d=im.data,a=deg*Math.PI/180,co=Math.cos(a),si=Math.sin(a);
 const m=[.213+co*.787-si*.213,.715-co*.715-si*.715,.072-co*.072+si*.928,.213-co*.213+si*.143,.715+co*.285+si*.140,.072-co*.072-si*.283,.213-co*.213-si*.787,.715-co*.715+si*.715,.072+co*.928+si*.072];
 for(let i=0;i<d.length;i+=4){if(!d[i+3])continue;const r=d[i],g2=d[i+1],b=d[i+2];d[i]=r*m[0]+g2*m[1]+b*m[2];d[i+1]=r*m[3]+g2*m[4]+b*m[5];d[i+2]=r*m[6]+g2*m[7]+b*m[8]}c.putImageData(im,0,0)}catch(e){}}
const BWQ=[],BWS=new Set();let BWM='';
function bWarmTick(){if(!MAP||!me)return;if(BWM!==MAP.id){BWM=MAP.id;BWQ.length=0;BWS.clear()}
 if(ENT.on&&ENT.n===1){const L=[...mobs.values()].map(m=>[Math.hypot(m.rx-me.x,m.ry-me.y),m.t]).sort((a,b)=>a[0]-b[0]);{const d=L.length?9e3:0;for(const b of BANDS||[])for(const q of b.t||[])L.push([d,q[0]])}/* every kind of this map, also those not there yet (they come a moment later) */
  const F1=[],FR=[];for(const[d,ti]of L){if(BWS.has('m'+ti)||!MT[ti])continue;BWS.add('m'+ti);for(let q=0;q<MFR;q++){(q?FR:F1).push(['m',ti,q]);if(d<650)ENT.need++}}{const N=NPCS.map(n=>[Math.hypot(n.x-me.x,n.y-me.y),n]).filter(q=>q[0]<700).sort((a,b)=>a[0]-b[0]);for(const[,n]of N){F1.push(['n',n,0]);ENT.need++}for(const[d,n]of N)if(d<450)for(let i=1;i<=NPCF;i++)FR.push(['n',n,i])}BWQ.push(...F1,...FR);bigHere()/* one picture of every kind first: then nothing has to be made in the middle of a fight */}
 if(!BWQ.some(j=>j[0]!=='b')&&(bWarmTick.n=(bWarmTick.n|0)+1)%30===0){for(const m of mobs.values()){const ti=m.t;if(BWS.has('m'+ti))continue;BWS.add('m'+ti);for(let q=0;q<MFR;q++)BWQ.push(['m',ti,q])}
  const wk=new Set();try{const k=WEV[lookEv(me)];if(k)wk.add(k)}catch(e){}for(const o of others.values()){const k=o.p&&WEV[o.p.ey];if(k)wk.add(k)}for(const k of wk){if(BWS.has('w'+k))continue;BWS.add('w'+k);for(let f=0;f<WNF;f++)for(const far of[0,1])BWQ.push(['w',k,f,far])}bigHere()}
 /* standing about in a town: the monsters of the maps next door, one picture now and then */
 if(TOWN&&!me.mv&&!me.at&&MSPR.size<230&&bWarmTick.n%60===30&&!BWQ.some(j=>!bigFar(j))&&Math.hypot(me.x-TOWN.x,me.y-TOWN.y)<TOWN.r)for(const p of MAP.portals||[]){const M=MAPS[p.to];if(!M||M.tower||M.arena||BWS.has('M'+p.to))continue;BWS.add('M'+p.to);const S=new Set();for(const b of M.bands||[])for(const q of b.t||[])if(MT[q[0]])S.add(q[0]);for(let q=0;q<MFR;q++)for(const ti of S)BWQ.push(['b',ti,q,0,1]);break}
 if(!(bWarmTick.g=((bWarmTick.g|0)+1)%20))pahMobs();
 if(!BWQ.length||document.hidden)return;const t0=performance.now();let n=0;
 const cov=ENT.on;if(!cov&&(SPB<=0||MKN))return;/* this frame already made one */while(BWQ.length&&(cov?performance.now()-t0<(ENT.op?70:ENT.need>0?26:55):n<1)){let ix=BWQ.findIndex(j=>j[0]!=='b');if(ix<0)ix=cov?0:BWQ.findIndex(j=>!bigFar(j));if(ix<0)break;const j=BWQ[ix];n++;if(j[0]==='b'){if(cov&&tnLeft())break;/* the town's buildings first */let d=true;try{SPB=1;d=bigStep(j)}catch(e){BGJ=null}if(d)BWQ.splice(ix,1);continue}BWQ.splice(ix,1);if(cov)ENT.need--;try{if(j[0]==='n'){SPB=1;npcFrame(j[1],j[2])}else if(j[0]==='m'){const T=MT[j[1]];if(T){SPB=1;mobSprite(T,j[1],j[2])}}else{const W=WNG[j[1]];if(W){SFCB=1;wingFrame(j[1],W,j[2]*WPER/WNF+1,!!j[3],sfcKs())}}}catch(e){}}if(!cov)sprRest(performance.now()-t0)}
/* v0.9.9948 outside the cover a picture that took c ms is followed by a pause of 5c, so walking and fighting stay even; another ready frame of the same monster shows meanwhile */
let MSPN=0;const sprRest=c=>{if(!ENT.on&&c>1)MSPN=performance.now()+Math.min(400,c*5)};
/* v0.99603 a big one (boss, mini boss) is made step by step: BGJ = the picture in work. bigAsk puts all its pictures in the queue once */
let BGJ=null;const mobBig=T=>!!(T.mini||T.boss&&!T.minion),bigAsk=(ti,kx)=>{const k='b'+ti+'.'+(kx|0);if(BWS.has(k)||!MT[ti])return;BWS.add(k);for(let q=0;q<MFR;q++)BWQ.push(['b',ti,q,kx|0])};
/* one step; true = this picture is finished (or was there already) */
function bigStep(j){const key=j[1]*16+j[2]+j[3]*1e6;if(MSPR.has(key)){if(BGJ&&BGJ.k===key)BGJ=null;return true}if(!BGJ||BGJ.k!==key)BGJ={k:key,g:mobMake(MT[j[1]],j[1],j[2],j[3],key,1)};const r=BGJ.g.next();MKN=1;if(r.done)BGJ=null;return r.done}
/* the big ones that can turn up on this map: its boss, its mini boss, the world boss, the snow giant */
function bigHere(){if(MAP.boss)bigAsk(MAP.boss.t);if(MINI[MAP.id])bigAsk(MINI[MAP.id].t);if(MAP.id==='field'){if(WBT>=0)bigAsk(WBT);if(XMA)bigAsk(XBT)}/* v0.99644 one picture of each first, so that a cover that ends early still leaves none empty */if(BWQ.some(j=>j[0]==='b'))BWQ.sort((a,b)=>{const v=j=>j[0]!=='b'?0:BGJ&&j[1]*16+j[2]+j[3]*1e6===BGJ.k?1:j[2]?3:2;return v(a)-v(b)})}
/* v0.99644/45 may this picture wait? A kind that is not on the map at all (world boss before its hour): yes, its first picture is enough. One far away: until you stand still. One near you, or a monster of the map behind the gate (j[4]): no */
const bigFar=j=>{if(j[4])return false;let d=1e9;for(const m of mobs.values())if(m.t===j[1])d=Math.min(d,Math.hypot(m.rx-me.x,m.ry-me.y));return d>=1000&&(d>=1e9||!!me.mv||!!me.at||performance.now()-ENT.e<2500)};
function mobSprite(T,ti,q,kx){kx=kx|0;const mk=MAP?MAP.id:'';if(msprMap!==mk){if(MSPR.size>320)MSPR.clear();msprMap=mk}const key=ti*16+q+kx*1e6;let S=MSPR.get(key);if(S)return S;
 if(SPB<9&&(SPB<=0||!ENT.on||mobBig(T)))/* 9 = this very picture, now. v0.99639: outside the cover every monster is made step by step, not only the big ones; another ready frame shows meanwhile */for(let k=1;k<MFR;k++){const f=MSPR.get(ti*16+(q+k)%MFR+kx*1e6);if(f){if(mobBig(T)||!ENT.on)bigAsk(ti,kx);return f}}SPB--;MKN=1;const mt0=performance.now(),it=mobMake(T,ti,q,kx,key);let r;do r=it.next();while(!r.done);sprRest(performance.now()-mt0);return r.value}
function*mobMake(T,ti,q,kx,key,st){
 const sc=T.sc||1,boss=T.boss&&!T.minion,mini=!!T.mini,W=Math.ceil((T.r*1.7+24+(T.bx||(mini&&GHK.has(T.dv)?18:0)))*sc),H=Math.ceil(((T.h||40)*1.3+28)*(mini?1:sc)+(boss?30:0)),B=Math.ceil(T.r*.6*sc+10);
 const RS=Math.min(pxScale(),560/(2*W),560/(H+B)),w=Math.ceil(2*W*RS),h=Math.ceil((H+B)*RS);
 const a=rcv(w,h);const ax=a.getContext('2d');ax.setTransform(RS,0,0,RS,W*RS,H*RS);const sg=g;g=ax;MOB_NOSH=true;
 ANCRG=kx;const shm0=SHM;SHM=2;const GH=!window.__oldln,DR=()=>drawMobRaw({t:ti,rx:0,ry:0,f:1,ph:q/MFR*6.2832,fl:-1e9,atkA:-1e9,hp:T.hp,st:0,id:-2},0,true);try{if(GH&&st){const it=fOutG(DR,0,.9,1);while(!it.next().done){SHM=shm0;ANCRG=0;MOB_NOSH=false;g=sg;yield;g=ax;MOB_NOSH=true;ANCRG=kx;SHM=2}}else if(GH)fOut(DR,0,.9);else DR()}catch(e){}SHM=shm0;ANCRG=0;MOB_NOSH=false;g=sg;if(T.hue)hueRot(ax,w,h,T.hue);
 ax.setTransform(1,0,0,1,0,0);ax.globalCompositeOperation='source-atop';{const gr=ax.createLinearGradient(0,0,w*.4,h);gr.addColorStop(0,'rgba(255,255,255,.16)');gr.addColorStop(.45,'rgba(255,255,255,0)');gr.addColorStop(1,'rgba(20,10,40,.28)');ax.fillStyle=gr;ax.fillRect(0,0,w,h)}ax.globalCompositeOperation='source-over';const fl=c=>c.getImageData(0,0,1,1);/* the browser paints now, not at the next step */
 if(st){fl(ax);yield}
 const sil=rcv(w,h);const sx=sil.getContext('2d'),al=GH&&(boss||mini)?solidCv(a,w,h):a;if(st)yield;
 const out=rcv(w,h);const ox=out.getContext('2d');
 const ring=(col,o)=>{sx.globalCompositeOperation='source-over';sx.clearRect(0,0,w,h);sx.drawImage(al,0,0);sx.globalCompositeOperation='source-in';sx.fillStyle=col;sx.fillRect(0,0,w,h);for(let i=0;i<8;i++){const r=i*Math.PI/4;ox.drawImage(sil,Math.cos(r)*o*RS,Math.sin(r)*o*RS)}};
 if(boss)ring('rgba(200,60,255,.7)',3.2);else if(mini){ring('rgba(255,170,40,.6)',4);if(st){fl(ox);yield}ring('rgba(255,210,90,.9)',2.4)}if(st){fl(ox);yield}
 if(!GH)ring('rgba(30,18,34,.95)',1.4);ox.drawImage(a,0,0);
 const tc=trimCv(out),S={c:tc.c,x:tc.x/RS-W,y:tc.y/RS-H,w:tc.w/RS,h:tc.h/RS};MSPR.set(key,S);return S}
function eGlow(S,rgb){if(S.eg&&S.egc===rgb)return S.eg;const c=S.c,k=c.width/S.w,p=Math.ceil(8*k),sil=document.createElement('canvas');sil.width=c.width;sil.height=c.height;const sx=sil.getContext('2d');sx.drawImage(c,0,0);sx.globalCompositeOperation='source-in';sx.fillStyle=`rgb(${rgb})`;sx.fillRect(0,0,c.width,c.height);
 const o=document.createElement('canvas');o.width=c.width+p*2;o.height=c.height+p*2;const ox=o.getContext('2d');for(const[r,a]of[[7,.09],[4.6,.15],[2.4,.28]])for(let i=0;i<12;i++){const q=i*Math.PI/6;ox.globalAlpha=a;ox.drawImage(sil,p+Math.cos(q)*r*k,p+Math.sin(q)*r*k)}S.eg=o;S.egc=rgb;S.egp=p/k;return o}
/* boss warning circles: filled danger zone, closing ring, rotating ticks */
function drawWarn(v,t){if(BZK[v.k])return bWarn(v,t);const p=cl((t-v.start)/((v.at-v.start)||1),0,1),fi=MT[v.bt]&&MT[v.bt].el==='f',c=fi?'255,110,30':'110,170,255';g.save();g.translate(v.x,v.y);g.scale(1,.42);
 const gr=g.createRadialGradient(0,0,0,0,0,v.r);gr.addColorStop(0,`rgba(${c},${.08+.1*p})`);gr.addColorStop(.8,`rgba(${c},${.18+.18*p})`);gr.addColorStop(1,`rgba(${c},${.35+.3*p})`);g.fillStyle=gr;g.beginPath();g.arc(0,0,v.r,0,7);g.fill();
 g.strokeStyle=`rgba(255,250,240,${.7+.3*Math.sin(t/70)})`;g.lineWidth=4;g.beginPath();g.arc(0,0,v.r,0,7);g.stroke();
 g.strokeStyle=`rgba(${c},.9)`;g.lineWidth=3;g.beginPath();g.arc(0,0,v.r*(1.6-p*.6),0,7);g.stroke();
 g.fillStyle=`rgba(255,240,220,${.25+.25*p})`;g.beginPath();g.arc(0,0,v.r*p,0,7);g.fill();
 g.rotate(t/500);g.strokeStyle=`rgba(255,255,255,.55)`;g.lineWidth=3;for(let i=0;i<12;i++){const a=i*Math.PI/6;g.beginPath();g.moveTo(Math.cos(a)*v.r*.86,Math.sin(a)*v.r*.86);g.lineTo(Math.cos(a)*v.r*.96,Math.sin(a)*v.r*.96);g.stroke()}g.restore();
 if(p>.2){g.fillStyle=`rgba(255,80,60,${.6+.4*Math.sin(t/90)})`;g.font='700 22px Mitr,sans-serif';g.textAlign='center';g.fillText('!',v.x,v.y-v.r*.42-6)}}

/* Lumina Field monsters, redrawn v0.8.12 (sprite frames pass t=0 → use ph-based time, no blink) */
let NLIVE=1;
function nLeaf(x,y,r,a,col){g.save();g.translate(x,y);g.rotate(a);g.beginPath();g.moveTo(0,0);g.quadraticCurveTo(r*.55,-r*.5,0,-r);g.quadraticCurveTo(-r*.55,-r*.5,0,0);g.closePath();cF(col,-r*.5,-r,r*.5,0);g.restore()}
function nEye(x,y,rx,ry,iris,bl,t,k){if(NLIVE&&((t+k)%4200)<130){g.strokeStyle='#1a1414';g.lineWidth=1.1;g.beginPath();g.moveTo(x-rx,y);g.quadraticCurveTo(x,y+ry*.5,x+rx,y);g.stroke();return}
 g.fillStyle='#1a1414';el(x,y,rx,ry);if(iris){g.fillStyle=iris;el(x,y+ry*.35,rx*.7,ry*.45)}g.fillStyle='#fff';el(x+rx*.3,y-ry*.4,rx*.38,ry*.3);el(x-rx*.35,y+ry*.35,rx*.18,ry*.14);if(bl){g.fillStyle='rgba(255,120,140,.45)';el(x-rx*.2,y+ry+2,rx*1.1,ry*.38)}}
function nSlime(t,ph,s){const sq=1+s*.1;g.save();g.scale(sq,2-sq);
 g.beginPath();g.moveTo(-19,0);g.bezierCurveTo(-22,-18,-10,-31,0,-31);g.bezierCurveTo(10,-31,22,-18,19,0);g.quadraticCurveTo(0,3.5,-19,0);g.closePath();
 const gr=g.createRadialGradient(-6,-22,2,0,-10,27);gr.addColorStop(0,'#eafffb');gr.addColorStop(.3,'#5fe2cb');gr.addColorStop(.85,'#1a9a8c');gr.addColorStop(1,'#137a72');g.fillStyle=gr;g.fill();g.lineWidth=1.5;g.strokeStyle=OL;g.stroke();
 g.save();g.clip();g.fillStyle='rgba(10,90,85,.25)';el(0,1,20,6);for(let i=0;i<4;i++){const p=((t/2100)+i/4)%1;g.fillStyle=`rgba(255,255,255,${.5*(1-p)})`;el(-10+i*6.5,-3-p*22,1+(i%2)*.6,1+(i%2)*.6)}g.restore();
 g.fillStyle='rgba(255,255,255,.75)';g.beginPath();g.ellipse(-9,-21,4.6,2.4,-.6,0,7);g.fill();g.fillStyle='rgba(255,255,255,.55)';el(-4,-26,1.4,1);
 g.save();g.translate(1.5,-30.4);g.rotate(Math.sin(t/380)*.22);g.strokeStyle=OL;g.lineWidth=2.2;g.beginPath();g.moveTo(0,0);g.quadraticCurveTo(-.6,-3,0,-5);g.stroke();g.strokeStyle='#4a9a32';g.lineWidth=1.1;g.stroke();nLeaf(0,-5,5.4,-1.05,'#7ccf4a');nLeaf(0,-5,4.2,1.05,'#5fb63c');g.restore();
 nEye(-4.5,-14,2.6,3.6,'#2a6a8a',1,t,0);nEye(6.5,-14,2.6,3.6,'#2a6a8a',1,t,0);g.restore()}
function nShroom(t,ph,s){const hop=Math.abs(s),y=-hop*5,sq=1-(1-hop)*.06;
 for(const[x,k]of[[-5,0],[5,Math.PI]]){const l=Math.sin(ph+k)*1.5;g.beginPath();g.ellipse(x+l,-1.6,3.6,2.2,0,0,7);cF('#e2cfa6',x-4,-4,x+4,0)}
 g.save();g.translate(0,y);g.scale(2-sq,sq);
 cP(-7.5,-17,15,15.5,5.5);cF('#f6ead2',-7.5,-17,7.5,-1.5);g.fillStyle='rgba(200,170,120,.35)';el(0,-3.4,6,1.6);
 g.strokeStyle=OL;g.lineWidth=1.1;g.beginPath();g.moveTo(-5.4,-12.8);g.lineTo(-1.6,-11.6);g.moveTo(5.4,-12.8);g.lineTo(1.6,-11.6);g.stroke();
 nEye(-3.2,-9,1.6,2.4,'#8a2a6a',1,t,700);nEye(3.4,-9,1.6,2.4,'#8a2a6a',1,t,700);
 g.beginPath();g.moveTo(-21,-15);g.quadraticCurveTo(-23,-37,0,-38);g.quadraticCurveTo(23,-37,21,-15);g.quadraticCurveTo(14,-11,7,-14.2);g.quadraticCurveTo(0,-11.2,-7,-14.2);g.quadraticCurveTo(-14,-11,-21,-15);g.closePath();cF('#e24a3e',-21,-38,21,-11);
 g.save();g.clip();g.fillStyle='rgba(120,20,40,.35)';el(0,-13,22,4.5);g.restore();
 for(const[x,yy,r]of[[-9,-25,3.6],[4,-30,3.2],[12,-21,2.6],[-15,-19,2],[-1,-20,2.2],[16,-28,1.6]]){g.beginPath();g.ellipse(x,yy,r,r*.78,0,0,7);g.fillStyle='#fff6ea';g.fill();g.lineWidth=.6;g.strokeStyle='rgba(90,20,20,.6)';g.stroke()}
 g.fillStyle='rgba(255,255,255,.45)';g.beginPath();g.ellipse(-11,-30,5,2,-.5,0,7);g.fill();g.restore();
 for(let i=0;i<3;i++){const p=((t/1300)+i/3)%1;g.fillStyle=`rgba(190,110,230,${.65*(1-p)})`;el(-12+i*12+Math.sin(t/300+i)*3,-36-p*18,1.6+p*2,1.6+p*2)}}
function nBee(t,ph,s){const y=-27+Math.sin(ph*1.6)*4,fl=Math.abs(Math.sin(t/24));
 g.save();for(const[x,a,sc]of[[-3,-.5,1],[3,-.15,.85]]){g.save();g.translate(x,y-7);g.rotate(a);g.scale(sc,.35+.65*fl);g.beginPath();g.ellipse(-2,-9,6.5,10,-.2,0,7);g.fillStyle='rgba(220,240,255,.6)';g.fill();g.lineWidth=.8;g.strokeStyle='rgba(60,90,130,.7)';g.stroke();g.strokeStyle='rgba(120,150,190,.6)';g.lineWidth=.5;g.beginPath();g.moveTo(0,-1);g.lineTo(-3,-14);g.moveTo(-1,-5);g.lineTo(-6,-9);g.stroke();g.restore()}g.restore();
 g.strokeStyle=OL;g.lineWidth=1.3;for(const[x,k]of[[-4,0],[1,1],[6,2]]){g.beginPath();g.moveTo(x,y+8);g.quadraticCurveTo(x-1.5,y+12+Math.sin(t/200+k),x-.5,y+14);g.stroke()}
 g.beginPath();g.moveTo(-14,y-1);g.lineTo(-22,y+2);g.lineTo(-14,y+4);g.closePath();cF('#3a2a1a',-22,y-1,-14,y+4);
 g.beginPath();g.ellipse(-2,y,14,10.5,0,0,7);cF('#f7c63c',-16,y-11,12,y+11);g.save();g.beginPath();g.ellipse(-2,y,14,10.5,0,0,7);g.clip();g.fillStyle='#2e2216';g.beginPath();g.ellipse(-7,y,2.4,12,.12,0,7);g.ellipse(1,y,2.4,12,.12,0,7);g.fill();g.fillStyle='rgba(255,255,255,.35)';el(-3,y-6,7,2.4);g.restore();
 g.fillStyle='#fff3c8';for(let i=0;i<4;i++)el(9+Math.cos(i*1.6)*2.2,y-7+i*3.2,1.6,1.3);
 g.beginPath();g.arc(14,y-3,7.6,0,7);cF('#ffd24a',6,y-11,21,y+5);
 g.strokeStyle=OL;g.lineWidth=1.1;for(const[a,b]of[[12,-1],[16,1]]){g.beginPath();g.moveTo(a,y-9.5);g.quadraticCurveTo(a+b*2,y-16,a+3+b*2,y-17+Math.sin(t/160+a)*.8);g.stroke();g.fillStyle='#2e2216';el(a+3+b*2,y-17+Math.sin(t/160+a)*.8,1.4,1.4)}
 nEye(16.4,y-4,2.2,3,'#5a3a10',1,t,300)}
function nFlame(x,y,h,w,t,k,c1,c2){const f=Math.sin(t/90+k)*.25+Math.sin(t/57+k*2)*.15;g.save();g.translate(x,y);g.beginPath();g.moveTo(-w,0);g.quadraticCurveTo(-w*1.1,-h*.55,f*w*2,-h);g.quadraticCurveTo(w*.9,-h*.5,w,0);g.quadraticCurveTo(0,w*.6,-w,0);g.closePath();const gr=g.createLinearGradient(0,0,0,-h);gr.addColorStop(0,c1);gr.addColorStop(1,c2);g.fillStyle=gr;g.fill();g.restore()}
function wLeg(x,l,c,top){g.beginPath();g.moveTo(x-2.6,top);g.quadraticCurveTo(x-2.4+l*.3,top*.5,x-1.6+l,-1.4);g.lineTo(x+1.8+l,-1.4);g.quadraticCurveTo(x+2.2+l*.3,top*.5,x+2.6,top);g.closePath();cF(c,x-3,top,x+3,0);g.beginPath();g.ellipse(x+l+.6,-1,2.8,1.5,0,0,7);cF('#5a2412',x+l-2.4,-2.6,x+l+3.4,0)}
function nWolf(t,ph,s){const run=ph*1.6,bob=Math.abs(Math.sin(run))*1.6;
 for(const[x,k]of[[-11,0],[9,Math.PI]]){wLeg(x,Math.sin(run+k)*4,'#b04a20',-13)}
 g.save();g.translate(0,-bob);
 g.save();g.translate(-17,-19);g.rotate(-.5+Math.sin(t/200)*.15);g.beginPath();g.moveTo(0,0);g.quadraticCurveTo(-8,-1,-12,-7);g.quadraticCurveTo(-8,-11,-3,-7);g.quadraticCurveTo(0,-4,3,-2);g.closePath();cF('#d85a28',-12,-11,3,0);nFlame(-11,-6,13,4,t,1,'#ff5a1e','rgba(255,214,80,.85)');nFlame(-9,-7,8,2.4,t,2.3,'#ffb43a','rgba(255,246,170,.8)');g.restore();
 g.beginPath();g.ellipse(0,-18,17,9,0,0,7);cF('#e0662e',-17,-27,17,-9);g.beginPath();g.ellipse(3,-12.5,11,3.6,0,0,7);g.fillStyle='#ffd8a0';g.fill();
 for(const[x,k]of[[-6,0],[5,Math.PI]]){wLeg(x,Math.sin(run+k+.6)*4,'#e0662e',-12)}
 for(let i=0;i<4;i++)nFlame(3+i*3.6,-25.5+i*.7,10-i*1.4,2.8,t,i*1.7,'#ff6a24','rgba(255,220,90,.85)');
 g.save();g.translate(18,-25);g.rotate(Math.sin(t/700)*.06);
 for(const x of[-4,2.4]){g.beginPath();g.moveTo(x-2.6,-4);g.lineTo(x,-13);g.lineTo(x+2.6,-4);g.closePath();cF('#d85a28',x-3,-13,x+3,-4);g.beginPath();g.moveTo(x-1.1,-5);g.lineTo(x,-10);g.lineTo(x+1.1,-5);g.closePath();g.fillStyle='#ffd06a';g.fill()}
 g.beginPath();g.ellipse(0,0,9.5,8,0,0,7);cF('#e0662e',-9,-8,9,8);g.beginPath();g.moveTo(3,1);g.quadraticCurveTo(12,0,13,2.6);g.quadraticCurveTo(9,6,2,5);g.closePath();cF('#ffcf98',2,0,13,6);g.fillStyle='#1a1010';el(12.6,2,1.4,1.1);
 g.strokeStyle=OL;g.lineWidth=1;g.beginPath();g.moveTo(1.6,-3.6);g.lineTo(6,-2.4);g.stroke();
 g.fillStyle='#ffde4a';el(4,-.8,2,1.7);g.fillStyle='#3a1a10';el(4.6,-.6,.8,1.4);g.fillStyle='#fff';el(4.2,-1.4,.5,.4);if(GFX>0)cGlow(4,-.8,4,'255,210,80',.45);g.restore();
 g.restore();
 if(GFX>0)for(let i=0;i<3;i++){const p=((t/900)+i/3)%1;g.fillStyle=`rgba(255,${150+i*30},60,${.8*(1-p)})`;el(-14+i*8+Math.sin(t/200+i)*2,-28-p*16,1.4*(1-p)+.4,1.4*(1-p)+.4)}}
function nGolem(t,ph,s){const sw=Math.sin(ph*.6)*.15,br=Math.sin(t/700)*1.2,ST='#9a9282',ST2='#7a7366',MO='#6aa04a',CY='95,243,255';
 for(const x of[-14,14]){cP(x-8,-26,16,26,6);cF(ST2,x-8,-26,x+8,0);g.fillStyle='rgba(0,0,0,.18)';g.fillRect(x-7,-6,14,2)}
 const arm=(sx,rot)=>{g.save();g.translate(sx*33,-76+br*.4);g.rotate(rot);g.beginPath();g.arc(0,2,11,0,7);cF(ST,-11,-9,11,13);cP(-9.5,4,19,30,8);cF(ST2,-9.5,4,9.5,34);g.beginPath();g.arc(0,42,14,0,7);cF(ST,-14,28,14,56);g.fillStyle=MO;el(-3*sx,-6,7,3);g.strokeStyle=`rgba(${CY},.8)`;g.lineWidth=1.2;g.beginPath();g.moveTo(-5,36);g.lineTo(1,42);g.lineTo(-2,48);g.stroke();g.restore()};
 arm(-1,sw);
 g.save();g.translate(0,br);cP(-31,-82,62,60,16);cF(ST,-31,-82,31,-22);
 g.save();g.clip();g.fillStyle='rgba(0,0,0,.12)';for(const[x,y,r]of[[-18,-40,7],[14,-60,6],[18,-32,5]])el(x,y,r,r*.7);
 g.fillStyle=MO;g.beginPath();g.ellipse(-16,-80,18,7,.1,0,7);g.ellipse(20,-79,12,5,-.2,0,7);g.fill();g.restore();
 for(const[x,y,a,c]of[[-24,-82,-.7,'#8ad05a'],[-12,-85,.3,'#7ccf4a'],[22,-83,.6,'#8ad05a']])nLeaf(x,y,6,a,c);
 for(const[x,y,c]of[[-6,-84,'#ffd6e8'],[14,-84,'#fff6a0']]){g.fillStyle=c;for(let i=0;i<5;i++){const a=i*1.2566;el(x+Math.cos(a)*1.8,y+Math.sin(a)*1.8,1.3,1.3)}g.fillStyle='#f2c33a';el(x,y,1,1)}
 const pu=.6+.4*Math.sin(t/300);if(GFX>0)cGlow(0,-50,20,CY,.35*pu);g.beginPath();g.moveTo(0,-60);g.lineTo(8,-50);g.lineTo(0,-40);g.lineTo(-8,-50);g.closePath();cF('#5fe8ff',-8,-60,8,-40);g.fillStyle=`rgba(255,255,255,${.6*pu})`;el(-2,-53,2,3);
 g.strokeStyle=`rgba(${CY},${.55+.35*pu})`;g.lineWidth=1.5;g.beginPath();g.moveTo(-8,-50);g.lineTo(-17,-46);g.lineTo(-21,-36);g.moveTo(8,-50);g.lineTo(16,-56);g.lineTo(22,-52);g.moveTo(0,-40);g.lineTo(3,-31);g.lineTo(-1,-26);g.stroke();
 g.save();g.translate(0,-100+Math.sin(t/900)*.8);cP(-19,-14,38,30,11);cF(ST,-19,-14,19,16);g.fillStyle='rgba(0,0,0,.25)';g.beginPath();g.ellipse(0,1,14,4.6,0,0,7);g.fill();
 for(const x of[-7,7]){if(GFX>0)cGlow(x,1,6,CY,.6*pu);g.fillStyle='#bffcff';el(x,1,3.2,2.4);g.fillStyle='#fff';el(x+1,.4,1,.8)}
 g.strokeStyle=OL;g.lineWidth=1.6;g.beginPath();g.moveTo(-12,-5.6);g.lineTo(-3,-3.4);g.moveTo(12,-5.6);g.lineTo(3,-3.4);g.stroke();
 g.beginPath();g.moveTo(-15,-12);g.lineTo(-16,-28);g.lineTo(-8,-19);g.lineTo(0,-31);g.lineTo(8,-19);g.lineTo(16,-28);g.lineTo(15,-12);g.closePath();cF('#f2c33a',-16,-31,16,-12);for(const[x,y,c]of[[0,-20,'#e2352f'],[-9,-17,'#3ae0ff'],[9,-17,'#3ae0ff']]){g.beginPath();g.arc(x,y,1.9,0,7);g.fillStyle=c;g.fill();g.lineWidth=.6;g.strokeStyle=OL;g.stroke()}
 g.restore();g.restore();
 arm(1,-sw);
 if(GFX>0)for(let i=0;i<3;i++){const p=((t/2200)+i/3)%1;g.fillStyle=`rgba(${CY},${.6*(1-p)})`;el(-20+i*20,-30-p*50,1.6*(1-p)+.5,1.6*(1-p)+.5)}}
const NMOB={slime:nSlime,shroom:nShroom,bee:nBee,wolf:nWolf,golem:nGolem};

/* Nilwan Forest monsters, redrawn v0.8.13 */
function nEnt(t,ph,s){const sw=Math.sin(ph*.7)*.2,st=Math.sin(ph*.7),br=Math.sin(t/900)*.6;
 for(const[x,k]of[[-8,1],[8,-1]]){const o=st*2.4*k;g.beginPath();g.ellipse(x+o,-2.2,6.4,3,0,0,7);cF('#5a3a1e',x+o-6,-5,x+o+6,0);g.strokeStyle=OL;g.lineWidth=1;g.beginPath();g.moveTo(x+o+4*k,-1);g.quadraticCurveTo(x+o+8*k,-.5,x+o+9*k,1);g.stroke()}
 const arm=(sx,rot)=>{g.save();g.translate(sx*10,-27);g.rotate(rot);g.strokeStyle=OL;g.lineWidth=5.6;g.lineCap='round';g.beginPath();g.moveTo(0,0);g.quadraticCurveTo(sx*9,-1,sx*15,-8);g.moveTo(sx*9,-2);g.lineTo(sx*12,4);g.stroke();g.strokeStyle='#7a5230';g.lineWidth=3.4;g.stroke();
  nLeaf(sx*15,-8,7,sx*.5,'#4fae48');nLeaf(sx*15,-8,6,sx*1.4,'#3d9443');nLeaf(sx*12,4,4.6,sx*2.4,'#4fae48');g.restore()};
 arm(-1,-sw);
 g.save();g.translate(0,br*.3);g.beginPath();g.moveTo(-12,-2);g.quadraticCurveTo(-14.5,-20,-10.5,-40);g.lineTo(10.5,-40);g.quadraticCurveTo(14.5,-20,12,-2);g.quadraticCurveTo(0,1,-12,-2);g.closePath();cF('#8a5e36',-14,-40,14,0);
 g.save();g.clip();g.strokeStyle='rgba(60,35,15,.55)';g.lineWidth=.9;for(const x of[-8,-3.5,4,8.5]){g.beginPath();g.moveTo(x,-38);g.quadraticCurveTo(x+(x>0?1.6:-1.6),-20,x,-3);g.stroke()}g.fillStyle='#6aa04a';g.beginPath();g.ellipse(-10,-36,7,4,.3,0,7);g.fill();g.fillStyle='#5a8f3e';el(9,-8,4,2.4);g.restore();
 g.beginPath();g.ellipse(.6,-23.6,7.6,5,0,0,7);cF('#3a2414',-7,-29,8,-18);const pu=.7+.3*Math.sin(t/500);if(GFX>0)for(const x of[-2.6,3.8])cGlow(x,-24,4.5,'255,200,80',.55*pu);
 if(NLIVE&&((t+900)%5200)<150){g.strokeStyle='#ffd24a';g.lineWidth=1;g.beginPath();g.moveTo(-4.4,-24);g.lineTo(-.8,-24);g.moveTo(2,-24);g.lineTo(5.6,-24);g.stroke()}else{g.fillStyle='#ffd24a';el(-2.6,-24,1.7,2.1);el(3.8,-24,1.7,2.1);g.fillStyle='#fff8d0';el(-2.2,-24.8,.6,.6);el(4.2,-24.8,.6,.6)}
 g.strokeStyle=OL;g.lineWidth=1.2;g.beginPath();g.moveTo(-6,-29.4);g.lineTo(-1,-28.2);g.moveTo(7.4,-29.4);g.lineTo(2.6,-28.2);g.stroke();
 g.save();g.translate(0,-50);g.rotate(Math.sin(t/1300)*.04);
 for(const[x,y,r,c]of[[-13,-2,10,'#24702f'],[13,-3,10,'#24702f'],[0,-14,12,'#2a7a34'],[-9,-12,9.5,'#2f8a3c'],[9,-13,9.5,'#2f8a3c'],[0,-2,12,'#3a9a44'],[-14,-6,7,'#3a9a44'],[14,-7,7,'#3a9a44']]){g.beginPath();g.arc(x,y,r,0,7);cF(c,x-r,y-r,x+r,y+r)}
 g.fillStyle='rgba(255,255,255,.22)';for(const[x,y,r]of[[-6,-17,4],[5,-8,3.4],[-12,-9,2.6]])el(x,y,r,r*.7);
 for(const[x,y,c]of[[-6,-6,'#ffb8d8'],[8,-17,'#fff2a0'],[13,-4,'#ffb8d8']]){g.fillStyle=c;for(let i=0;i<5;i++){const a=i*1.2566;el(x+Math.cos(a)*1.6,y+Math.sin(a)*1.6,1.15,1.15)}g.fillStyle='#e8a020';el(x,y,.9,.9)}
 g.save();g.translate(-3,-5);g.beginPath();g.ellipse(0,0,2.2,2.8,0,0,7);cF('#b8783a',-2.2,-2.8,2.2,2.8);g.beginPath();g.ellipse(0,-2.4,2.6,1.3,0,0,7);cF('#6a4424',-2.6,-3.7,2.6,-1.1);g.restore();
 g.restore();g.restore();
 arm(1,sw);
 if(GFX>0)for(let i=0;i<2;i++){const p=((t/2600)+i/2)%1;g.save();g.globalAlpha=1-p;nLeaf(-10+i*18+Math.sin(t/300+i)*4,-40+p*38,3.6,t/400+i*2,i?'#e8a83a':'#8ac84a');g.restore()}}
function nMoth(t,ph,s){const y=-31+Math.sin(ph*1.4)*5,f=Math.abs(Math.sin(t/60)),fx=.55+.45*f;
 for(const sd of[-1,1]){g.save();g.translate(0,y-3);g.scale(sd*fx*1.25,1.2);
  g.beginPath();g.moveTo(0,1);g.quadraticCurveTo(-13,3,-12.5,13);g.quadraticCurveTo(-5,15,0,5);g.closePath();cF('#7a3ab8',-13,1,0,15);g.fillStyle='#d8a8ff';el(-8.6,9.6,2.2,2.2);
  g.beginPath();g.moveTo(0,-1);g.bezierCurveTo(-3,-19,-19,-23,-21,-10);g.quadraticCurveTo(-20,-1,-9,2);g.quadraticCurveTo(-4,2.5,0,1);g.closePath();cF('#9a5ae0',-21,-22,0,3);
  g.save();g.clip();g.strokeStyle='rgba(240,210,255,.75)';g.lineWidth=2.2;g.beginPath();g.moveTo(-3,-17);g.bezierCurveTo(-8,-21,-19,-21,-20.4,-10);g.stroke();g.restore();
  g.fillStyle='#ffe08a';el(-12.5,-10,4,4);g.fillStyle='#3a1a4a';el(-12.5,-10,2.3,2.3);g.fillStyle='#fff';el(-11.8,-10.8,.8,.8);
  g.fillStyle='#6a2aa0';for(const[x,yy]of[[-6,-4],[-17,-4],[-7,-15]])el(x,yy,1,1);g.restore()}
 g.beginPath();g.ellipse(0,y+4,3.6,8.6,0,0,7);cF('#6a4a7a',-3.6,y-4,3.6,y+13);g.strokeStyle='rgba(30,15,40,.5)';g.lineWidth=.7;for(const k of[1,4,7]){g.beginPath();g.moveTo(-3.2,y+k);g.quadraticCurveTo(0,y+k+1.2,3.2,y+k);g.stroke()}
 g.fillStyle='#fff2ff';for(let i=0;i<5;i++)el(-3+i*1.5,y-4.4+Math.abs(i-2)*.4,1.4,1.2);
 g.beginPath();g.arc(0,y-8.6,4.6,0,7);cF('#8a6a9a',-4.6,y-13,4.6,y-4);
 for(const sd of[-1,1]){g.strokeStyle=OL;g.lineWidth=1;g.beginPath();g.moveTo(sd*1.6,y-12.6);g.quadraticCurveTo(sd*4,y-19,sd*7.6,y-20+Math.sin(t/180+sd)*.8);g.stroke();g.strokeStyle='rgba(60,30,70,.8)';g.lineWidth=.55;for(let i=1;i<5;i++){const q=i/5,ax=sd*(1.6+6*q),ay=y-12.6-7*q;g.beginPath();g.moveTo(ax,ay);g.lineTo(ax+sd*1.6,ay+1.4);g.stroke()}}
 nEye(-1.8,y-8.6,1.35,1.8,'#d080ff',1,t,400);nEye(1.8,y-8.6,1.35,1.8,'#d080ff',1,t,400);
 if(GFX>0)for(let i=0;i<5;i++){const p=((t/1700)+i/5)%1;g.fillStyle=i%2?`rgba(200,120,255,${.75*(1-p)})`:`rgba(150,230,120,${.7*(1-p)})`;el(-14+i*7+Math.sin(t/260+i)*2,y+2+p*26,1.3,1.3)}}
function nBear(t,ph,s){const run=ph*1.2,bob=Math.abs(Math.sin(run))*1.6,FU='#7a5030',FD='#5e3c22',BL='#b8885a';
 const leg=(x,k,c,top)=>{const l=Math.sin(run+k)*4;cP(x-5+l*.4,top,10,-top-1,4);cF(c,x-5,top,x+5,0);g.beginPath();g.ellipse(x+l*.6+.6,-2,6,2.8,0,0,7);cF(c==FU?'#6a4428':'#4a2e1a',x-6,-5,x+7,0);g.strokeStyle='#f2ead2';g.lineWidth=.8;for(const q of[2.6,4.4,6.2]){g.beginPath();g.moveTo(x+l*.6+q,-2.6);g.lineTo(x+l*.6+q+1.2,-.6);g.stroke()}};
 leg(-15,0,FD,-16);leg(9,Math.PI,FD,-16);leg(-9,Math.PI,FU,-15);leg(15,0,FU,-15);
 g.save();g.translate(0,-bob);
 g.beginPath();g.ellipse(-24,-27,4.6,3.8,0,0,7);cF(FU,-29,-31,-19,-23);
 g.beginPath();g.ellipse(0,-25,25,16,0,0,7);cF(FU,-25,-41,25,-9);g.save();g.beginPath();g.ellipse(0,-25,25,16,0,0,7);g.clip();g.fillStyle=BL;g.beginPath();g.ellipse(4,-11,17,7,0,0,7);g.fill();g.fillStyle='rgba(255,255,255,.14)';el(-6,-36,12,4);g.restore();
 g.fillStyle=FU;g.strokeStyle=OL;g.lineWidth=1.1;for(const[x,y,a]of[[-14,-38,-.4],[-6,-41,-.15],[3,-41,.1]]){g.save();g.translate(x,y);g.rotate(a);g.beginPath();g.moveTo(-3,1);g.lineTo(0,-3.6);g.lineTo(3,1);g.closePath();g.fill();g.stroke();g.restore()}
 g.save();g.translate(22,-33+Math.sin(t/800)*.5);
 for(const x of[-6,6]){g.beginPath();g.arc(x,-10,4.8,0,7);cF(FU,x-5,-15,x+5,-5);g.fillStyle='#d89a8a';el(x,-9.6,2.2,2.2)}
 g.beginPath();g.arc(0,0,12.4,0,7);cF(FU,-12,-12,12,12);g.beginPath();g.ellipse(8.6,4,7.6,5.6,0,0,7);cF('#d8b080',1,-1,16,10);g.beginPath();g.ellipse(14.4,1.4,2.8,2.1,0,0,7);g.fillStyle='#1d1414';g.fill();g.fillStyle='rgba(255,255,255,.6)';el(14,.6,.9,.6);
 g.strokeStyle=OL;g.lineWidth=1.3;g.beginPath();g.moveTo(.4,-5.4);g.lineTo(6.4,-3.4);g.stroke();nEye(3.4,-1.6,1.5,2,null,0,t,200);
 nLeaf(-5,-10.4,6.4,-.8,'#6ab04a');g.restore();
 g.restore();
 }
NMOB.ent=nEnt;NMOB.moth=nMoth;NMOB.bear=nBear;

/* Sunscorch Desert monsters, redrawn v0.8.14 (desert wind spirit draws via dv:"swisp"; candle ghost keeps the old wisp) */
function nScorp(t,ph,s){const run=ph*1.8,SH='#e05a30',SD='#b83c22';
 const leg=(x,k,c,dy)=>{const w=Math.sin(run+k)*2.2;g.strokeStyle=OL;g.lineWidth=2.8;g.lineCap='round';g.beginPath();g.moveTo(x,-6+dy);g.lineTo(x-4+w*.5,-9.4+dy);g.lineTo(x-7+w,-.6);g.stroke();g.strokeStyle=c;g.lineWidth=1.5;g.stroke()};
 for(let i=0;i<3;i++)leg(-6+i*6,i*1.9,SD,-1.5);
 for(let i=0;i<3;i++)leg(-5+i*6,i*1.9+Math.PI,SH,0);
 for(const[x,y,rx,ry]of[[-8,-8,7,5.4],[-1,-9,7.6,6],[6,-9.4,7,6]]){g.beginPath();g.ellipse(x,y,rx,ry,0,0,7);cF(SH,x-rx,y-ry,x+rx,y+ry);g.fillStyle='rgba(255,220,160,.28)';el(x-1,y-ry*.5,rx*.55,ry*.28)}
 g.beginPath();g.ellipse(11.4,-9,6.2,5,0,0,7);cF(SD,5,-14,17.6,-4);
 const op=.28+.22*Math.sin(t/210);
 for(const[sy,dy]of[[-1,-1.6],[1,1.2]]){g.save();g.translate(14,-8+dy);g.rotate(sy*.15);g.strokeStyle=OL;g.lineWidth=3.4;g.beginPath();g.moveTo(0,0);g.lineTo(6,sy*2);g.stroke();g.strokeStyle=SD;g.lineWidth=2;g.stroke();g.translate(7,sy*2.4);
  g.beginPath();g.ellipse(1.6,0,4,3,0,0,7);cF(SH,-2.4,-3,5.6,3);g.save();g.rotate(-op);g.beginPath();g.moveTo(3,-1.4);g.quadraticCurveTo(8,-4.6,10,-1.6);g.quadraticCurveTo(7,-1.6,4,0);g.closePath();cF(SH,3,-4.6,10,0);g.restore();g.save();g.rotate(op*.7);g.beginPath();g.moveTo(3,1);g.quadraticCurveTo(7.6,3.6,9,1.2);g.quadraticCurveTo(6.4,.8,3.6,.2);g.closePath();cF(SD,3,0,9,3.6);g.restore();g.restore()}
 if(GFX>0)for(const x of[12.6,15])cGlow(x,-11,3,'255,210,80',.6);g.fillStyle='#ffde4a';el(12.6,-11,1.1,1.1);el(15,-11,1,1);g.fillStyle='#3a1a10';el(12.9,-10.8,.45,.6);el(15.2,-10.8,.4,.55);
 const sw=s*1.6,P=[[-13,-10],[-19,-15+sw*.2],[-21,-23+sw*.5],[-17,-30+sw*.8],[-9.6,-34+sw],[-2.6,-31.6+sw]];
 for(let i=0;i<P.length-1;i++){const[x,y]=P[i],r=5.2-i*.42;g.beginPath();g.ellipse(x,y,r,r*.86,0,0,7);cF(i%2?SD:SH,x-r,y-r,x+r,y+r);g.strokeStyle='rgba(60,15,5,.5)';g.lineWidth=.7;g.beginPath();g.arc(x,y,r*.7,-2.4,-.8);g.stroke()}
 const[tx,ty]=P[P.length-1];g.save();g.translate(tx,ty);g.rotate(.5);g.beginPath();g.moveTo(-3,-2.6);g.quadraticCurveTo(4,-3,6,3.2);g.quadraticCurveTo(2.6,1,-3,2.4);g.closePath();cF('#3a1a14',-3,-3,6,3.2);g.restore();
 nFlame(tx+3.4,ty+1,9,2.4,t,1,'#ff5a1e','rgba(255,226,110,.85)');if(GFX>0)cGlow(tx+4,ty-1,6,'255,150,60',.5);
 if(GFX>0)for(let i=0;i<3;i++){const p=((t/1100)+i/3)%1;g.fillStyle=`rgba(255,${140+i*40},60,${.8*(1-p)})`;el(tx+2+Math.sin(t/180+i)*3,ty-4-p*14,1.2*(1-p)+.4,1.2*(1-p)+.4)}}
function nWorm(t,ph,s){const h=Math.sin(ph*.8),SA='#e2c487';
 g.beginPath();g.ellipse(0,-2,31,8.4,0,0,7);cF(SA,-31,-10,31,6);g.strokeStyle='rgba(150,110,50,.55)';g.lineWidth=1;for(const r of[.5,.75]){g.beginPath();g.ellipse(0,-2,31*r,8.4*r,0,3.4,6.0);g.stroke()}
 let hx=0,hy=0;
 for(let i=0;i<7;i++){const yy=-6-i*9.6-h*3*(i/6),xx=Math.sin(ph*.8+i*.55)*2.2*i,r=15.5-i*.9;
  g.beginPath();g.ellipse(xx,yy,r,r*.7,0,0,7);cF(i%2?'#b8844e':'#c99a5e',xx-r,yy-r*.7,xx+r,yy+r*.7);g.fillStyle='rgba(255,236,190,.35)';el(xx+r*.35,yy+r*.15,r*.42,r*.3);
  g.strokeStyle='rgba(80,45,20,.6)';g.lineWidth=1;g.beginPath();g.ellipse(xx,yy-r*.15,r*.9,r*.5,0,3.5,5.9);g.stroke();hx=xx;hy=yy}
 hx+=Math.sin(ph*.8+3.6)*3;hy-=10;
 g.save();g.translate(hx,hy);g.rotate(Math.sin(ph*.8)*.12);
 for(const[x,a]of[[-8,-.5],[-2,-.1],[4,.3]]){g.save();g.translate(x,-9);g.rotate(a);g.beginPath();g.moveTo(-3,2);g.lineTo(0,-6);g.lineTo(3,2);g.closePath();cF('#7a4a28',-3,-6,3,2);g.restore()}
 g.beginPath();g.ellipse(0,0,14,11.6,0,0,7);cF('#a8703e',-14,-12,14,12);g.fillStyle='rgba(255,230,180,.3)';el(-4,-6,6,2.6);
 g.beginPath();g.ellipse(9,2.4,5.4,6.4,0,0,7);cF('#3a1a10',4,-4,14,9);const op=1+.25*Math.sin(t/260);for(const a of[-1.2,0,1.2]){g.save();g.translate(9,2.4);g.rotate(a);g.beginPath();g.moveTo(4.4*op,-1.2);g.lineTo(9*op,0);g.lineTo(4.4*op,1.2);g.closePath();cF('#f2e6c8',4,-1.4,9,1.4);g.restore()}
 for(const x of[-1,4.6]){if(GFX>0)cGlow(x,-4.6,3.4,'255,150,40',.7);g.fillStyle='#ffb43a';el(x,-4.6,1.4,1.2)}
 g.strokeStyle=OL;g.lineWidth=1.2;g.beginPath();g.moveTo(-3.4,-7.6);g.lineTo(1.6,-6.4);g.moveTo(7.4,-7.4);g.lineTo(3.4,-6.2);g.stroke();g.restore();
 if(GFX>0)for(let i=0;i<5;i++){const p=((t/1300)+i/5)%1;g.fillStyle=`rgba(226,196,135,${.9*(1-p)})`;el(-14+i*7+Math.sin(i*2)*3,-20-i*8+p*18,1.3,1.3)}}
function nSwisp(t,ph,s){const y=-32+Math.sin(ph)*4;
 for(let i=0;i<5;i++){const yy=y+9+i*4.4,rx=14-i*2.3,a=t/(160+i*20)+i;g.lineCap='round';g.lineWidth=3.6-i*.4;g.strokeStyle=i%2?'rgba(232,212,160,.9)':'rgba(126,224,240,.9)';g.beginPath();g.ellipse(Math.sin(t/240+i)*1.6,yy,rx,2.6,0,a,a+4.6);g.stroke();g.lineWidth*=.45;g.strokeStyle='rgba(255,255,255,.8)';g.stroke()}
 g.fillStyle='rgba(226,196,135,.45)';el(0,-2,12,3);
 for(let i=0;i<6;i++){const a=t/520+i*1.047,bx=Math.cos(a)*16,by=y+4+Math.sin(a)*5;if(Math.sin(a)<0){g.fillStyle='rgba(210,180,120,.75)';el(bx,by,1.1,1.1)}}
 for(const sd of[-1,1]){g.strokeStyle='rgba(160,240,255,.95)';g.lineWidth=2;g.beginPath();g.moveTo(sd*8,y+2);g.quadraticCurveTo(sd*15,y+1+Math.sin(t/200+sd)*2,sd*14,y-5);g.quadraticCurveTo(sd*12.6,y-8,sd*10.6,y-5.4);g.stroke()}
 g.beginPath();g.arc(0,y,10.4,0,7);const gr=g.createRadialGradient(-3,y-4,1,0,y,11);gr.addColorStop(0,'#ffffff');gr.addColorStop(.5,'#c8f6ff');gr.addColorStop(1,'#6ccfe2');g.fillStyle=gr;g.fill();g.lineWidth=1.3;g.strokeStyle='#2a6a80';g.stroke();
 g.save();g.beginPath();g.arc(0,y,10.4,0,7);g.clip();g.strokeStyle='rgba(255,255,255,.7)';g.lineWidth=1;g.beginPath();g.arc(-2,y+3,7,3.6,5.4);g.stroke();g.beginPath();g.arc(3,y+6,6,3.8,5.2);g.stroke();g.restore();
 const pu=.7+.3*Math.sin(t/300);if(GFX>0)cGlow(0,y-8,6,'95,243,255',.6*pu);g.beginPath();g.moveTo(0,y-12.6);g.lineTo(2.6,y-8.4);g.lineTo(0,y-4.8);g.lineTo(-2.6,y-8.4);g.closePath();cF('#5ff3ff',-2.6,y-12.6,2.6,y-4.8);g.fillStyle='rgba(255,255,255,.8)';el(-.7,y-9.6,.7,1.1);
 nEye(-3.6,y+1,1.6,2.2,'#2a8aa0',1,t,600);nEye(3.8,y+1,1.6,2.2,'#2a8aa0',1,t,600);
 for(let i=0;i<6;i++){const a=t/520+i*1.047,bx=Math.cos(a)*16,by=y+4+Math.sin(a)*5;if(Math.sin(a)>=0){g.fillStyle='rgba(226,196,135,.95)';el(bx,by,1.3,1.3)}}}
NMOB.scorp=nScorp;NMOB.worm=nWorm;NMOB.swisp=nSwisp;
/* ===== v0.8.15: all remaining monsters redrawn (crypt, cathedral, ice castle, volcano, starfall, abyss) ===== */
/* ---- batch A: Sand Crypt + Cathedral (skel, sking, bat, ghost, candle wisp) ---- */
/*REG{"skel":"nSkel","sking":"nSking","bat":"nBat","ghost":"nGhost","wisp":"nCandle"}*/
function nBone(x1,y1,x2,y2,w,c){g.lineCap='round';g.strokeStyle=OL;g.lineWidth=w+1.8;g.beginPath();g.moveTo(x1,y1);g.lineTo(x2,y2);g.stroke();g.strokeStyle=c||'#f1ead8';g.lineWidth=w;g.stroke()}
function nSkelCore(t,ph,s,K){const l=Math.sin(ph*1.4)*3,B='#f1ead8',BD='#cfc4a8';
 if(!K){g.save();g.translate(-2,-30);const w=Math.sin(t/240)*1.6;g.beginPath();g.moveTo(0,0);g.quadraticCurveTo(-8,2+w,-13,7+w);g.lineTo(-10,9+w);g.quadraticCurveTo(-6,4,-1,3);g.closePath();cF('#a8343a',-13,0,0,9);g.restore()}
 nBone(-3,-14,-4+l,-1.6,2.4,B);nBone(3,-14,4-l,-1.6,2.4,B);for(const x of[-4+l,4-l]){g.beginPath();g.ellipse(x+1,-1.2,3,1.4,0,0,7);cF(BD,x-2,-2.6,x+4,0)}
 g.beginPath();g.ellipse(0,-14.6,5.4,2.6,0,0,7);cF(B,-5.4,-17,5.4,-12);
 nBone(-6,-28,-10,-18.6,2,B);
 if(!K){g.beginPath();g.arc(-11,-19,6.2,0,7);cF('#8a5a30',-17,-25,-5,-13);g.lineWidth=1.4;g.strokeStyle='#9aa0aa';g.beginPath();g.arc(-11,-19,5.2,0,7);g.stroke();g.beginPath();g.arc(-11,-19,1.6,0,7);cF('#c8cdd6',-12.6,-20.6,-9.4,-17.4)}
 nBone(0,-30,0,-15,2.2,B);
 for(let i=0;i<3;i++){const y=-27+i*3.6,w=6.4-i*.8;g.lineCap='round';g.strokeStyle=OL;g.lineWidth=3;g.beginPath();g.moveTo(-w,y+1.4);g.quadraticCurveTo(0,y-1.6,w,y+1.4);g.stroke();g.strokeStyle=B;g.lineWidth=1.6;g.stroke()}
 if(K){for(const sd of[-1,1]){g.beginPath();g.ellipse(sd*7,-29,5.4,3.4,sd*.3,0,7);cF('#3a2a44',sd*7-5,-32,sd*7+5,-26);g.strokeStyle='#e8c060';g.lineWidth=.8;g.beginPath();g.ellipse(sd*7,-29,4.4,2.6,sd*.3,3.3,6.1);g.stroke()}}
 g.save();g.translate(0,Math.sin(t/700)*.4);
 g.beginPath();g.arc(0,-38.6,8.8,0,7);cF(B,-8.8,-47.4,8.8,-29.8);cP(-4.6,-32.4,9.6,3.6,1.3);cF(BD,-4.6,-32.4,5,-28.8);g.strokeStyle='rgba(60,45,30,.7)';g.lineWidth=.6;for(const x of[-2.4,0,2.4]){g.beginPath();g.moveTo(x+.4,-32.2);g.lineTo(x+.4,-29.2);g.stroke()}
 g.fillStyle='#2a2028';el(-2.6,-38.4,2.5,3);el(3.8,-38.4,2.5,3);g.beginPath();g.moveTo(.6,-35.6);g.lineTo(-.4,-33.6);g.lineTo(1.6,-33.6);g.closePath();g.fill();
 const ec=K?'255,70,70':'150,240,255',ecs=K?'#ff6a6a':'#bff6ff';if(GFX>0)for(const x of[-2.6,3.8])cGlow(x,-38.2,4,ec,.65);g.fillStyle=ecs;el(-2.4,-38.2,1,1.1);el(4,-38.2,1,1.1);
 g.strokeStyle='rgba(60,45,30,.65)';g.lineWidth=.7;g.beginPath();g.moveTo(-5.6,-44);g.lineTo(-3.4,-42);g.lineTo(-4.4,-40.6);g.stroke();
 if(K){g.beginPath();g.moveTo(-8,-45);g.lineTo(-8.6,-54);g.lineTo(-4,-49);g.lineTo(0,-56);g.lineTo(4,-49);g.lineTo(8.6,-54);g.lineTo(8,-45);g.closePath();cF('#f2c33a',-8.6,-56,8.6,-45);for(const[x,c]of[[0,'#e2352f'],[-5,'#7a3ab8'],[5,'#7a3ab8']]){g.beginPath();g.arc(x,-48.6,1.3,0,7);g.fillStyle=c;g.fill()}}
 else{g.beginPath();g.arc(0,-41,9.4,Math.PI*1.04,Math.PI*1.96);g.closePath();cF('#8e98a8',-9.4,-50.4,9.4,-41);g.fillStyle='#c8cdd6';for(const x of[-6,0,6])el(x,-43.6,.8,.8);g.beginPath();g.moveTo(-1,-50);g.lineTo(0,-54);g.lineTo(1.4,-50);g.closePath();cF('#6a7480',-1,-54,1.4,-50)}
 g.restore();
 nBone(6,-28,11,-20.4,2,B);
 g.save();g.translate(12,-20);g.rotate(K?.42:-.22);if(K){cP(-2.2,-30,4.4,30,1.4);cF('#c8d0dc',-2.2,-30,2.2,0);g.fillStyle='rgba(255,255,255,.5)';g.fillRect(-.4,-28,.8,24);cP(-6,-1.2,12,2.6,1);cF('#e8c060',-6,-1.2,6,1.4);g.beginPath();g.arc(0,.1,1.4,0,7);g.fillStyle='#e2352f';g.fill();cP(-1.2,1.4,2.4,6,1);cF('#4a2a1a',-1.2,1.4,1.2,7.4)}
 else{cP(-1.6,-19,3.2,19,1.2);cF('#b8bcc4',-1.6,-19,1.6,0);g.fillStyle='rgba(140,80,40,.6)';el(.2,-12,1,1.4);el(-.3,-6,.8,1.1);cP(-4.4,-1,8.8,2.2,1);cF('#6a4a2a',-4.4,-1,4.4,1.2);cP(-1,1.2,2,5,1);cF('#4a3020',-1,1.2,1,6.2)}
 g.restore()}
function nSkel(t,ph,s){nSkelCore(t,ph,s,0)}
function nSking(t,ph,s){g.save();g.scale(2,2);const w=Math.sin(t/300)*1.2;
 g.beginPath();g.moveTo(-6,-31);g.quadraticCurveTo(-13,-16,-17+w,-2);g.lineTo(-6+w*.5,-3.4);g.quadraticCurveTo(-1,-16,5,-31);g.closePath();cF('#6a1a3a',-17,-31,5,-2);g.strokeStyle='#e8c060';g.lineWidth=.9;g.beginPath();g.moveTo(-17+w,-2);g.lineTo(-6+w*.5,-3.4);g.stroke();
 nSkelCore(t,ph,s,1);g.restore();
 if(GFX>0)for(let i=0;i<4;i++){const p=((t/1800)+i/4)%1;g.fillStyle=`rgba(190,90,255,${.6*(1-p)})`;el(-24+i*16+Math.sin(t/300+i)*3,-20-p*70,2*(1-p)+.6,2*(1-p)+.6)}}
function nBat(t,ph,s){const y=-34+Math.sin(ph*1.8)*6,f=Math.sin(t/50);
 for(const sd of[-1,1]){g.save();g.translate(sd*4,y-1);g.scale(sd*1.3,1.3);g.rotate(-f*.28);g.beginPath();g.moveTo(0,-2);g.quadraticCurveTo(-8,-11,-19,-7);g.quadraticCurveTo(-17,-3,-15,0);g.quadraticCurveTo(-12,-2,-10,2);g.quadraticCurveTo(-7,0,-5,4);g.quadraticCurveTo(-2,2,0,3);g.closePath();cF('#4a3260',-19,-11,0,4);
  g.strokeStyle='rgba(30,15,45,.8)';g.lineWidth=.7;g.beginPath();g.moveTo(0,-1);g.lineTo(-15,0);g.moveTo(-4,-4);g.lineTo(-10,2);g.moveTo(-7,-7);g.lineTo(-5,4);g.stroke();g.restore()}
 for(const sd of[-1,1]){g.beginPath();g.moveTo(sd*1.4+1,y-5);g.lineTo(sd*4.6+1,y-12.6);g.lineTo(sd*6+1,y-4);g.closePath();cF('#5a3e72',sd*4,y-13,sd*6,y-4);g.beginPath();g.moveTo(sd*2.8+1,y-6);g.lineTo(sd*4.6+1,y-10.4);g.lineTo(sd*5+1,y-5.6);g.closePath();g.fillStyle='#d88aa8';g.fill()}
 g.beginPath();g.arc(1,y,7.2,0,7);cF('#5a3e72',-6,y-7,8,y+7);g.fillStyle='#8a6aa0';el(1.6,y+3,4,2.6);
 if(GFX>0)cGlow(2,y-1.6,6,'255,80,100',.4);g.fillStyle='#ff5a6a';el(-1,y-1.6,1.5,1.7);el(4.4,y-1.6,1.5,1.7);g.fillStyle='#fff';el(-.6,y-2.2,.5,.5);el(4.8,y-2.2,.5,.5);
 g.fillStyle='#fff';for(const x of[.6,3]){g.beginPath();g.moveTo(x-.8,y+2.6);g.lineTo(x,y+4.6);g.lineTo(x+.8,y+2.6);g.closePath();g.fill()}
 g.strokeStyle=OL;g.lineWidth=1;for(const x of[-1.4,3]){g.beginPath();g.moveTo(x,y+6.4);g.lineTo(x,y+8.6);g.stroke()}}
function nGhost(t,ph,s){const y=-31+Math.sin(ph)*5,w=Math.sin(t/220)*3;g.save();g.globalAlpha=.92;
 g.beginPath();g.moveTo(-12,y+1);g.arc(0,y-6,12,Math.PI*.95,Math.PI*.05,false);g.bezierCurveTo(13,y+4,11,y+11,6,y+14);g.quadraticCurveTo(0,y+16,-6+w*.3,y+15);g.quadraticCurveTo(-13+w,y+18,-18+w,y+22);g.quadraticCurveTo(-14+w,y+12,-12,y+1);g.closePath();
 const gr=g.createLinearGradient(0,y-18,0,y+22);gr.addColorStop(0,'#ffffff');gr.addColorStop(.6,'#cdd8ff');gr.addColorStop(1,'rgba(150,175,255,.35)');g.fillStyle=gr;g.fill();g.lineWidth=1.3;g.strokeStyle='rgba(70,80,140,.85)';g.stroke();g.restore();
 g.fillStyle='rgba(255,255,255,.7)';g.beginPath();g.ellipse(-5,y-13,4,2,-.5,0,7);g.fill();
 for(const[x,a]of[[-11.6,.5],[11,-.6]]){g.save();g.translate(x,y+2);g.rotate(a+Math.sin(t/300)*.2);g.beginPath();g.ellipse(0,0,2.4,3.6,0,0,7);g.fillStyle='#eef2ff';g.fill();g.lineWidth=.9;g.strokeStyle='rgba(70,80,140,.85)';g.stroke();g.restore()}
 nEye(-3.2,y-5,2.4,3.4,'#4a4a8a',1,t,1100);nEye(4.4,y-5,2.4,3.4,'#4a4a8a',1,t,1100);
 if(GFX>0)for(let i=0;i<2;i++){const a=t/700+i*3.14,ox=Math.cos(a)*17,oy=y+Math.sin(a)*5;cGlow(ox,oy,5,'170,210,255',.6);g.fillStyle='#e8f4ff';el(ox,oy,1.4,1.4)}}
function nCandle(t,ph,s){const b=Math.abs(Math.sin(ph))*2;
 g.beginPath();g.ellipse(0,-1.6,11,3.6,0,0,7);cF('#b8863a',-11,-5,11,2);g.strokeStyle=OL;g.lineWidth=1.6;g.beginPath();g.arc(12,-4,3,-.4,4);g.stroke();g.strokeStyle='#d8a84a';g.lineWidth=.8;g.stroke();
 g.save();g.translate(0,-b);
 cP(-7,-26,14,23,3);cF('#f4ead2',-7,-26,7,-3);g.fillStyle='rgba(200,180,150,.35)';g.fillRect(3,-24,2.6,19);
 g.beginPath();g.moveTo(-7,-24);for(const[x,d]of[[-4.6,5],[-2,2],[1,7],[4,3],[7,4]]){g.quadraticCurveTo(x-1.4,-24,x-1.2,-24+d);g.arc(x,-24+d,1.2,Math.PI,0,true)}g.lineTo(7,-26);g.lineTo(-7,-26);g.closePath();g.fillStyle='#fffaf0';g.fill();
 g.strokeStyle=OL;g.lineWidth=1.2;g.beginPath();g.moveTo(0,-26);g.lineTo(0,-29);g.stroke();
 const fy=-28,fl=Math.sin(t/90)*.8+Math.sin(t/57)*.5;if(GFX>0)cGlow(0,fy-8,16,'255,190,90',.45);
 g.beginPath();g.moveTo(-7.4,fy);g.bezierCurveTo(-9,fy-10,-3+fl,fy-16,fl*1.6,fy-25);g.bezierCurveTo(4+fl,fy-16,9.4,fy-9,7.4,fy);g.quadraticCurveTo(0,fy+3.4,-7.4,fy);g.closePath();const gr=g.createLinearGradient(0,fy,0,fy-25);gr.addColorStop(0,'#ff7a2a');gr.addColorStop(.55,'#ffc24a');gr.addColorStop(1,'#fff2b0');g.fillStyle=gr;g.fill();g.lineWidth=1;g.strokeStyle='rgba(160,60,20,.8)';g.stroke();
 g.beginPath();g.moveTo(-3.6,fy-1);g.bezierCurveTo(-4,fy-6,-1,fy-9,0,fy-12);g.bezierCurveTo(1,fy-9,4,fy-6,3.6,fy-1);g.closePath();g.fillStyle='rgba(255,255,220,.85)';g.fill();
 nEye(-2.4,fy-5,1.3,1.8,null,0,t,1500);nEye(2.6,fy-5,1.3,1.8,null,0,t,1500);g.restore();
 if(GFX>0)for(let i=0;i<3;i++){const p=((t/1000)+i/3)%1;g.fillStyle=`rgba(255,${170+i*30},80,${.8*(1-p)})`;el(Math.sin(t/200+i*2)*5,-50-p*16,1.1*(1-p)+.4,1.1*(1-p)+.4)}}

/* ---- batch B: Ice Castle (iwolf, igolem, snowsp, fknight, squeen, shard) ---- */
/*REG{"iwolf":"nIwolf","igolem":"nIgolem","snowsp":"nSnowsp","fknight":"nFknight","squeen":"nSqueen","shard":"nShard"}*/
function nCrys(x,y,w,h,a,c){g.save();g.translate(x,y);g.rotate(a);g.beginPath();g.moveTo(0,-h);g.lineTo(w,-h*.6);g.lineTo(w*.8,0);g.lineTo(-w*.8,0);g.lineTo(-w,-h*.6);g.closePath();cF(c,-w,-h,w,0);g.fillStyle='rgba(255,255,255,.55)';g.beginPath();g.moveTo(0,-h);g.lineTo(-w*.4,-h*.55);g.lineTo(-w*.3,-1);g.lineTo(0,-1);g.closePath();g.fill();g.restore()}
function nFlake(x,y,r,a,col,lw){g.save();g.translate(x,y);g.rotate(a);g.strokeStyle=col;g.lineWidth=lw||1;g.lineCap='round';for(let i=0;i<6;i++){g.rotate(Math.PI/3);g.beginPath();g.moveTo(0,0);g.lineTo(0,-r);g.moveTo(0,-r*.55);g.lineTo(r*.25,-r*.75);g.moveTo(0,-r*.55);g.lineTo(-r*.25,-r*.75);g.stroke()}g.restore()}
function iLeg(x,l,c,top){g.beginPath();g.moveTo(x-2.6,top);g.quadraticCurveTo(x-2.4+l*.3,top*.5,x-1.6+l,-1.4);g.lineTo(x+1.8+l,-1.4);g.quadraticCurveTo(x+2.2+l*.3,top*.5,x+2.6,top);g.closePath();cF(c,x-3,top,x+3,0);g.beginPath();g.ellipse(x+l+.6,-1,2.8,1.5,0,0,7);cF('#6e94c4',x+l-2.4,-2.6,x+l+3.4,0)}
function nIwolf(t,ph,s){const run=ph*1.6,bob=Math.abs(Math.sin(run))*1.6,FU='#d6ecfa',FD='#9ec4e4';
 for(const[x,k]of[[-11,0],[9,Math.PI]])iLeg(x,Math.sin(run+k)*4,FD,-13);
 g.save();g.translate(0,-bob);
 g.save();g.translate(-17,-19);g.rotate(-.5+Math.sin(t/220)*.15);g.beginPath();g.moveTo(0,0);g.quadraticCurveTo(-8,-1,-12,-7);g.quadraticCurveTo(-8,-11,-3,-7);g.quadraticCurveTo(0,-4,3,-2);g.closePath();cF(FU,-12,-11,3,0);nCrys(-11.6,-7,2,6,-.9,'#bff0ff');g.restore();
 g.beginPath();g.ellipse(0,-18,17,9,0,0,7);cF(FU,-17,-27,17,-9);g.beginPath();g.ellipse(3,-12.5,11,3.6,0,0,7);g.fillStyle='#ffffff';g.fill();
 for(const[x,k]of[[-6,0],[5,Math.PI]])iLeg(x,Math.sin(run+k+.6)*4,FU,-12);
 for(let i=0;i<5;i++)nCrys(-8+i*4.4,-25.6+Math.abs(i-3)*.5,2,6.4-Math.abs(i-3)*.9,-.25+i*.08,i%2?'#bff0ff':'#8fdcff');
 g.save();g.translate(18,-25);g.rotate(Math.sin(t/700)*.06);
 for(const x of[-4,2.4]){g.beginPath();g.moveTo(x-2.6,-4);g.lineTo(x,-13);g.lineTo(x+2.6,-4);g.closePath();cF(FU,x-3,-13,x+3,-4);g.beginPath();g.moveTo(x-1.1,-5);g.lineTo(x,-10);g.lineTo(x+1.1,-5);g.closePath();g.fillStyle='#9ec4e4';g.fill()}
 g.beginPath();g.ellipse(0,0,9.5,8,0,0,7);cF(FU,-9,-8,9,8);g.beginPath();g.moveTo(3,1);g.quadraticCurveTo(12,0,13,2.6);g.quadraticCurveTo(9,6,2,5);g.closePath();cF('#ffffff',2,0,13,6);g.fillStyle='#2a3a5a';el(12.6,2,1.4,1.1);
 g.strokeStyle=OL;g.lineWidth=1;g.beginPath();g.moveTo(1.6,-3.6);g.lineTo(6,-2.4);g.stroke();
 g.fillStyle='#5ff3ff';el(4,-.8,2,1.7);g.fillStyle='#0a3a5a';el(4.6,-.6,.8,1.4);g.fillStyle='#fff';el(4.2,-1.4,.5,.4);if(GFX>0)cGlow(4,-.8,4,'95,243,255',.5);g.restore();
 g.restore();
 if(GFX>0)for(let i=0;i<3;i++){const p=((t/1000)+i/3)%1;g.fillStyle=`rgba(235,250,255,${.85*(1-p)})`;el(31+p*9,-23+Math.sin(i*2+t/200)*2-p*3,1.4+p*1.6,1.2+p*1.2)}}
function nIgolem(t,ph,s){const sw=Math.sin(ph*.6)*.15,br=Math.sin(t/700)*1.2,IC='#a8d4f4',ID='#6ea4d4',CY='95,243,255';
 for(const x of[-14,14]){cP(x-8,-26,16,26,4);cF(ID,x-8,-26,x+8,0);g.fillStyle='rgba(255,255,255,.4)';g.fillRect(x-6,-24,3,20)}
 const arm=(sx,rot)=>{g.save();g.translate(sx*33,-76+br*.4);g.rotate(rot);nCrys(0,-6,8,10,0,'#d8f2ff');cP(-9.5,0,19,30,5);cF(ID,-9.5,0,9.5,30);cP(-13,28,26,22,6);cF(IC,-13,28,13,50);g.strokeStyle='rgba(255,255,255,.7)';g.lineWidth=1;g.beginPath();g.moveTo(-8,32);g.lineTo(-2,46);g.stroke();g.restore()};
 arm(-1,sw);
 g.save();g.translate(0,br);g.beginPath();g.moveTo(-28,-82);g.lineTo(28,-82);g.lineTo(33,-50);g.lineTo(24,-22);g.lineTo(-24,-22);g.lineTo(-33,-50);g.closePath();
 const gr=g.createLinearGradient(-30,-82,30,-22);gr.addColorStop(0,'#eefaff');gr.addColorStop(.5,'#a8d4f4');gr.addColorStop(1,'#5a90c8');g.fillStyle=gr;g.fill();g.lineWidth=1.5;g.strokeStyle=OL;g.stroke();
 g.strokeStyle='rgba(255,255,255,.75)';g.lineWidth=1.1;g.beginPath();g.moveTo(-28,-82);g.lineTo(-10,-60);g.lineTo(-33,-50);g.moveTo(28,-82);g.lineTo(12,-62);g.lineTo(33,-50);g.moveTo(-10,-60);g.lineTo(12,-62);g.lineTo(0,-36);g.lineTo(-10,-60);g.moveTo(0,-36);g.lineTo(-24,-22);g.moveTo(0,-36);g.lineTo(24,-22);g.stroke();
 const pu=.6+.4*Math.sin(t/300);if(GFX>0)cGlow(0,-52,18,CY,.4*pu);nFlake(0,-52,8,t/900,'#ffffff',2);nFlake(0,-52,8,t/900,`rgba(95,243,255,${.6+.4*pu})`,1);
 for(const[x,y,r]of[[-20,-84,9],[-6,-86,7],[18,-84,8]]){g.beginPath();g.ellipse(x,y,r,r*.5,0,0,7);cF('#ffffff',x-r,y-r*.5,x+r,y+r*.5)}
 g.save();g.translate(0,-100+Math.sin(t/900)*.8);cP(-17,-14,34,28,7);cF(IC,-17,-14,17,14);g.beginPath();g.ellipse(0,-14,17,5,0,0,7);cF('#ffffff',-17,-19,17,-9);
 for(const x of[-11,-3,6,13])nCrys(x,-17,2.2,7+Math.abs(x)*.2,x*.02,'#d8f2ff');
 g.fillStyle='rgba(20,40,80,.45)';el(0,1.6,12,4.4);for(const x of[-6,6]){if(GFX>0)cGlow(x,1,6,CY,.6*pu);g.fillStyle='#e8ffff';el(x,1,3,2.2)}
 g.restore();g.restore();
 arm(1,-sw);
 if(GFX>0)for(let i=0;i<4;i++){const p=((t/2400)+i/4)%1;g.fillStyle=`rgba(255,255,255,${.8*(1-p)})`;el(-30+i*20+Math.sin(t/400+i)*4,-120+p*100,1.6,1.6)}}
function nSnowsp(t,ph,s){const y=-30+Math.sin(ph)*4;
 for(let i=0;i<5;i++){const a=t/800+i*1.256,bx=Math.cos(a)*16,by=y+Math.sin(a)*5;if(Math.sin(a)<0)nFlake(bx,by,2.2,a*2,'rgba(220,240,255,.9)',.7)}
 for(const sd of[-1,1]){g.save();g.translate(sd*9,y+3);g.rotate(sd*(.9+Math.sin(t/300+sd)*.2));nCrys(0,0,1.6,7,0,'#cfeeff');g.restore()}
 for(const[x,yy,r]of[[0,y+6,9],[-6,y-1,7],[6,y-1,7],[0,y-4,9]]){g.beginPath();g.arc(x,yy,r,0,7);cF('#f8fcff',x-r,yy-r,x+r,yy+r)}
 g.fillStyle='rgba(150,190,230,.35)';el(0,y+11,8,2.4);
 g.beginPath();g.moveTo(-7,y+4);g.quadraticCurveTo(0,y+7,7,y+4);g.lineTo(7.4,y+6.6);g.quadraticCurveTo(0,y+9.6,-7.4,y+6.6);g.closePath();cF('#3a7ad8',-7,y+4,7,y+9);g.beginPath();g.moveTo(-5,y+7);g.lineTo(-7,y+14+Math.sin(t/250));g.lineTo(-3.6,y+13.6);g.lineTo(-2.6,y+7.6);g.closePath();cF('#3a7ad8',-7,y+7,-2.6,y+14);
 nFlake(0,y-15,5.6,t/1200,OL,2.4);nFlake(0,y-15,5.6,t/1200,'#bff0ff',1.1);if(GFX>0)cGlow(0,y-15,6,'190,240,255',.6);
 nEye(-3,y-3,1.8,2.4,'#3a7ad8',1,t,800);nEye(3.6,y-3,1.8,2.4,'#3a7ad8',1,t,800);
 for(let i=0;i<5;i++){const a=t/800+i*1.256,bx=Math.cos(a)*16,by=y+Math.sin(a)*5;if(Math.sin(a)>=0)nFlake(bx,by,2.6,a*2,'#ffffff',.9)}}
function nFknight(t,ph,s){const l=Math.sin(ph*1.4)*3.4,AR='#a4c4e6',AD='#5a7aa8',w=Math.sin(t/300)*1.4;
 g.beginPath();g.moveTo(-7,-36);g.quadraticCurveTo(-13,-20,-16+w,-3);g.lineTo(-4+w*.5,-4);g.quadraticCurveTo(-1,-20,4,-36);g.closePath();cF('#2a4a8a',-16,-36,4,-3);
 for(const[x,k]of[[-3.6,1],[3.6,-1]]){const o=l*k;cP(x-2.8+o*.5,-18,5.6,15,2);cF(AD,x-3,-18,x+3,-3);g.beginPath();g.ellipse(x+o+.8,-2,4,2,0,0,7);cF('#4a6a98',x+o-3.2,-4,x+o+4.8,0)}
 g.save();g.translate(-9,-26);g.rotate(.15);g.beginPath();g.moveTo(-6,-8);g.lineTo(6,-8);g.lineTo(6,2);g.quadraticCurveTo(0,12,-6,2);g.closePath();cF('#3a5a9a',-6,-8,6,10);g.strokeStyle='#e8c060';g.lineWidth=1;g.stroke();nFlake(0,-1,3.6,0,'#dff4ff',1);g.restore();
 cP(-8.6,-37,17.2,21,5);cF(AR,-8.6,-37,8.6,-16);g.strokeStyle='#e8c060';g.lineWidth=1;g.beginPath();g.moveTo(0,-36);g.lineTo(0,-18);g.stroke();cP(-9,-19.6,18,3.4,1.2);cF('#4a3424',-9,-19.6,9,-16.2);g.beginPath();g.arc(0,-17.9,1.5,0,7);g.fillStyle='#e8c060';g.fill();
 for(const sd of[-1,1]){g.beginPath();g.ellipse(sd*8.4,-34.6,5,3.4,sd*.25,0,7);cF(AR,sd*8.4-5,-38,sd*8.4+5,-31)}
 g.save();g.translate(0,-46+Math.sin(t/900)*.3);g.beginPath();g.arc(0,0,9.6,0,7);cF(AR,-9.6,-9.6,9.6,9.6);g.fillStyle='#1a2238';cP(-1.2,-3,11,3.2,1.2);g.fill();cP(3,-3,2.6,9,1);g.fill();
 if(GFX>0)cGlow(5,-1.4,6,'95,243,255',.6);g.fillStyle='#bff6ff';el(4,-1.4,3,.9);g.strokeStyle='#e8c060';g.lineWidth=1;g.beginPath();g.arc(0,0,9.6,3.6,5.9);g.stroke();
 g.beginPath();g.moveTo(-2,-9);g.quadraticCurveTo(-10,-18,-18,-12+Math.sin(t/240)*1.5);g.quadraticCurveTo(-10,-12,-4,-6);g.closePath();cF('#5ff3ff',-18,-18,-2,-6);g.restore();
 g.save();g.translate(10,-24);g.rotate(-.35);cP(-1.3,-3,2.6,8,1);cF('#4a3020',-1.3,-3,1.3,5);cP(-4.6,-4.6,9.2,2.4,1);cF('#e8c060',-4.6,-4.6,4.6,-2.2);g.beginPath();g.moveTo(-2.6,-4.6);g.lineTo(-2.2,-27);g.lineTo(0,-31);g.lineTo(2.2,-27);g.lineTo(2.6,-4.6);g.closePath();
 const bg=g.createLinearGradient(-2.6,0,2.6,0);bg.addColorStop(0,'#bfefff');bg.addColorStop(.5,'#ffffff');bg.addColorStop(1,'#7cc8f0');g.fillStyle=bg;g.fill();g.lineWidth=1.1;g.strokeStyle=OL;g.stroke();if(GFX>0)cGlow(0,-18,7,'150,230,255',.35);g.restore()}
function nSqueen(t,ph,s){const sw=Math.sin(t/600)*1.4,SK='#ffe6dc';
 g.beginPath();g.moveTo(-6,-118);g.quadraticCurveTo(-26,-96,-30+sw,-58);g.quadraticCurveTo(-18,-62,-10,-80);g.closePath();cF('#cfe8ff',-30,-118,-6,-58);
 g.beginPath();g.moveTo(-9,-78);g.quadraticCurveTo(-24,-40,-32,-2);g.lineTo(32,-2);g.quadraticCurveTo(24,-40,9,-78);g.closePath();const gr=g.createLinearGradient(0,-80,0,0);gr.addColorStop(0,'#ffffff');gr.addColorStop(.6,'#bfe2fa');gr.addColorStop(1,'#6ea8e0');g.fillStyle=gr;g.fill();g.lineWidth=1.5;g.strokeStyle=OL;g.stroke();
 g.save();g.clip();for(let i=0;i<7;i++)nFlake(-24+i*8,-6+(i%2)*3,3,i,'rgba(255,255,255,.85)',.8);g.strokeStyle='rgba(255,255,255,.55)';g.lineWidth=1;for(const x of[-10,0,10]){g.beginPath();g.moveTo(x*.4,-76);g.quadraticCurveTo(x,-40,x*1.6,-2);g.stroke()}g.restore();
 g.beginPath();g.moveTo(-32,-2);for(let i=0;i<8;i++){const x0=-32+i*8;g.quadraticCurveTo(x0+4,3,x0+8,-2)}g.lineTo(32,-4);g.lineTo(-32,-4);g.closePath();cF('#e8f6ff',-32,-4,32,3);
 cP(-9,-96,18,20,6);cF('#dff2ff',-9,-96,9,-76);g.strokeStyle='#7ab4e0';g.lineWidth=1;g.beginPath();g.moveTo(-6,-92);g.lineTo(0,-84);g.lineTo(6,-92);g.stroke();
 g.save();g.translate(-9,-92);g.rotate(.25+Math.sin(t/700)*.05);cP(-2.4,0,4.8,20,2.4);cF('#dff2ff',-2.4,0,2.4,20);g.beginPath();g.arc(0,21,2.6,0,7);cF(SK,-2.6,18,2.6,24);g.restore();
 g.save();g.translate(0,-108+Math.sin(t/900)*.4);g.beginPath();g.moveTo(-11,-6);g.quadraticCurveTo(-15,8,-12,22);g.lineTo(-4,10);g.closePath();cF('#eaf6ff',-15,-6,-4,22);
 g.beginPath();g.arc(0,0,11,0,7);cF(SK,-11,-11,11,11);nEye(1.6,1,1.9,2.6,'#3a8ad8',0,t,2000);nEye(7.2,1,1.6,2.4,'#3a8ad8',0,t,2000);g.fillStyle='rgba(255,140,160,.35)';el(1,5.4,2.4,1);el(8,5.4,2,1);
 g.beginPath();g.arc(-1,-2,11.6,Math.PI*.95,Math.PI*1.95);g.quadraticCurveTo(4,-6,-3,-4);g.quadraticCurveTo(-8,-1,-12,6);g.closePath();cF('#eaf6ff',-12,-14,10,6);
 for(const[x,h]of[[-7,8],[-3.5,11],[0,15],[3.5,11],[7,8]])nCrys(x,-9,1.8,h,x*.03,'#bff0ff');if(GFX>0)cGlow(0,-18,10,'150,230,255',.45);
 g.restore();
 g.save();g.translate(19,-70);g.rotate(.1);cP(-1.2,-26,2.4,46,1);cF('#c8d8ec',-1.2,-26,1.2,20);g.beginPath();g.arc(-2,-2,3,0,7);cF(SK,-5,-5,1,1);const pu=.7+.3*Math.sin(t/260);if(GFX>0)cGlow(0,-30,11,'95,243,255',.7*pu);g.beginPath();g.arc(0,-30,5.4,0,7);cF('#bff6ff',-5.4,-35,5.4,-25);nFlake(0,-30,8,t/700,'#ffffff',1.2);g.restore();
 for(let i=0;i<3;i++){const a=t/900+i*2.094,x=Math.cos(a)*34,y=-70+Math.sin(a)*10;nCrys(x,y,3,10,a,'#cfeeff')}
 if(GFX>0)for(let i=0;i<5;i++){const p=((t/2600)+i/5)%1;nFlake(-30+i*15,-130+p*120,2.4,t/500+i,`rgba(255,255,255,${.85*(1-p)})`,.8)}}
function nShard(t,ph,s){const y=-30+Math.sin(ph)*5,a=Math.sin(t/600)*.2,pu=.7+.3*Math.sin(t/250);
 if(GFX>0)cGlow(0,y,18,'150,230,255',.45*pu);
 nCrys(-7,y+9,4,15,-.45+a,'#a8dcff');nCrys(7,y+9,4,14,.45+a,'#a8dcff');nCrys(0,y+11,6,24,a*.5,'#d4f0ff');
 g.fillStyle='rgba(255,255,255,.9)';for(let i=0;i<3;i++){const q=(Math.sin(t/180+i*2)+1)/2,x=-8+i*8,yy=y-8+i*5,r=1+q*2;g.beginPath();g.moveTo(x,yy-r*1.6);g.lineTo(x+r*.35,yy);g.lineTo(x,yy+r*1.6);g.lineTo(x-r*.35,yy);g.closePath();g.fill();g.beginPath();g.moveTo(x-r*1.6,yy);g.lineTo(x,yy+r*.35);g.lineTo(x+r*1.6,yy);g.lineTo(x,yy-r*.35);g.closePath();g.fill()}}

/* ---- batch C: Volcano (salam, imp, lgolem, drake, fdragon) ---- */
/*REG{"salam":"nSalam","imp":"nImp","lgolem":"nLgolem","drake":"nDrake","fdragon":"nFdragon"}*/
function nSalam(t,ph,s){const run=ph*1.7,SC='#e8642a',SD='#b8401e';
 const leg=(x,k,c,sd)=>{const l=Math.sin(run+k)*3;g.strokeStyle=OL;g.lineWidth=4.4;g.lineCap='round';g.beginPath();g.moveTo(x,-9);g.lineTo(x+l*.4,-5+sd);g.lineTo(x+l+2,-1);g.stroke();g.strokeStyle=c;g.lineWidth=2.8;g.stroke();g.fillStyle=c;for(const q of[-1.4,0,1.4])el(x+l+2+q*1.2,-.8,1,.8)};
 leg(-9,0,SD,-1);leg(8,Math.PI,SD,-1);
 const tw=Math.sin(t/260)*3;g.beginPath();g.moveTo(-14,-11);g.quadraticCurveTo(-26,-12+tw*.4,-31,-20+tw);g.quadraticCurveTo(-25,-8+tw*.3,-13,-5);g.closePath();cF(SC,-31,-20,-13,-5);
 nFlame(-31,-19+tw,10,2.6,t,2,'#ff5a1e','rgba(255,226,110,.85)');
 g.beginPath();g.ellipse(0,-10,15,6.4,0,0,7);cF(SC,-15,-17,15,-3);g.fillStyle='#ffc07a';el(1,-6,11,2.4);g.fillStyle='#4a1a10';for(const[x,y,r]of[[-8,-13,1.6],[-2,-14.4,1.3],[4,-13.4,1.5],[-5,-10,1]])el(x,y,r,r*.8);
 for(let i=0;i<5;i++)nFlame(-9+i*4,-15.4+Math.abs(i-2)*.4,7-Math.abs(i-2)*1.2,2,t,i*1.6,'#ff6a24','rgba(255,220,90,.85)');
 leg(-6,Math.PI,SC,0);leg(10,0,SC,0);
 g.save();g.translate(15,-11);g.rotate(Math.sin(t/600)*.06);g.beginPath();g.ellipse(2,0,8,5.6,0,0,7);cF(SC,-6,-6,10,6);g.fillStyle='#ffc07a';el(4,2.6,5,1.6);g.fillStyle='#2a1010';el(9.4,-.4,.7,.5);
 nEye(3.4,-3.2,1.8,2.2,'#e8a020',1,t,300);g.restore();
 if(GFX>0)for(let i=0;i<3;i++){const p=((t/1100)+i/3)%1;g.fillStyle=`rgba(255,${150+i*30},60,${.8*(1-p)})`;el(-6+i*6+Math.sin(t/200+i)*2,-20-p*14,1.1*(1-p)+.4,1.1*(1-p)+.4)}}
function nImp(t,ph,s){const y=-40+Math.sin(ph*1.5)*4,f=Math.sin(t/70),R='#d8342a',RD='#9a2018';
 for(const sd of[-1,1]){g.save();g.translate(sd*4,y-4);g.scale(sd*1.45,1.45);g.rotate(-.2-f*.3);g.beginPath();g.moveTo(0,0);g.quadraticCurveTo(-7,-9,-15,-8);g.quadraticCurveTo(-13,-4,-12,-1);g.quadraticCurveTo(-9,-3,-8,1);g.quadraticCurveTo(-5,-1,-3,3);g.closePath();cF('#5a1a2a',-15,-9,0,3);g.restore()}
 const tw=Math.sin(t/220)*3;g.strokeStyle=OL;g.lineWidth=2.6;g.lineCap='round';g.beginPath();g.moveTo(-3,y+8);g.quadraticCurveTo(-12,y+16,-10+tw,y+22);g.stroke();g.strokeStyle=RD;g.lineWidth=1.4;g.stroke();g.beginPath();g.moveTo(-10+tw,y+20);g.lineTo(-13+tw,y+25);g.lineTo(-7+tw,y+24);g.closePath();cF(RD,-13+tw,y+20,-7+tw,y+25);
 for(const[x,k]of[[-2.6,0],[2.6,1]]){g.strokeStyle=OL;g.lineWidth=3.6;g.beginPath();g.moveTo(x,y+8);g.lineTo(x+Math.sin(t/300+k)*1.4,y+16);g.stroke();g.strokeStyle=RD;g.lineWidth=2.2;g.stroke()}
 g.beginPath();g.ellipse(0,y+3,7,8,0,0,7);cF(R,-7,y-5,7,y+11);g.fillStyle='#ffb08a';el(.6,y+5,4,4);
 g.beginPath();g.arc(1,y-7,7.6,0,7);cF(R,-7,y-15,9,y+1);
 for(const sd of[-1,1]){g.beginPath();g.moveTo(1+sd*3,y-13);g.quadraticCurveTo(1+sd*6,y-18,1+sd*5,y-22);g.quadraticCurveTo(1+sd*7.4,y-17,1+sd*6.4,y-12);g.closePath();cF('#2a1a1a',1+sd*3,y-22,1+sd*7,y-12)}
 g.strokeStyle=OL;g.lineWidth=1.1;g.beginPath();g.moveTo(-3,-10.6+y);g.lineTo(.4,-9+y);g.moveTo(6.6,-10.6+y);g.lineTo(3,-9+y);g.stroke();
 if(GFX>0)cGlow(2,y-7,5,'255,220,80',.35);g.fillStyle='#ffde4a';el(-.8,y-7,1.6,1.9);el(4.6,y-7,1.6,1.9);g.fillStyle='#2a0a0a';el(-.4,y-6.8,.6,1.2);el(5,y-6.8,.6,1.2);
 g.strokeStyle=OL;g.lineWidth=2.6;g.beginPath();g.moveTo(5,y+1);g.lineTo(10,y-2);g.stroke();g.strokeStyle=R;g.lineWidth=1.6;g.stroke();
 if(GFX>0)cGlow(12,y-6,7,'255,140,40',.55);nFlame(12,y-2,10,3.2,t,3,'#ff5a1e','rgba(255,240,140,.9)')}
function nLgolem(t,ph,s){const sw=Math.sin(ph*.6)*.15,br=Math.sin(t/700)*1.2,RK='#4a3a3a',RD='#2e2424',MG='255,120,30',pu=.6+.4*Math.sin(t/260);
 const crack=(pts,w)=>{g.strokeStyle=`rgba(255,${150+60*pu},60,1)`;g.lineWidth=w;g.lineCap='round';g.beginPath();pts.forEach(([x,y],i)=>i?g.lineTo(x,y):g.moveTo(x,y));g.stroke()};
 for(const x of[-14,14]){cP(x-8,-24,16,24,5);cF(RD,x-8,-24,x+8,0);crack([[x-3,-20],[x+1,-12],[x-2,-5]],1.2)}
 const arm=(sx,rot)=>{g.save();g.translate(sx*31,-66+br*.4);g.rotate(rot);g.beginPath();g.arc(0,2,10,0,7);cF(RK,-10,-8,10,12);cP(-9,4,18,26,7);cF(RD,-9,4,9,30);g.beginPath();g.arc(0,38,13,0,7);cF(RK,-13,25,13,51);crack([[-6,32],[0,38],[-3,46]],1.3);
  if(GFX>0){const p=((t/900)+(sx>0?.5:0))%1;g.fillStyle=`rgba(255,${120+80*(1-p)},40,${1-p})`;el(2,50+p*8,1.8*(1-p)+.6,2.4*(1-p)+.6)}g.restore()};
 arm(-1,sw);
 g.save();g.translate(0,br);cP(-30,-74,60,52,14);cF(RK,-30,-74,30,-22);
 g.save();g.clip();g.fillStyle='rgba(0,0,0,.2)';for(const[x,y,r]of[[-18,-36,7],[16,-58,6],[20,-30,5]])el(x,y,r,r*.7);g.restore();
 if(GFX>0)cGlow(0,-48,20,MG,.45*pu);crack([[-8,-48],[-18,-44],[-24,-32]],1.8);crack([[8,-48],[17,-56],[24,-52]],1.8);crack([[0,-38],[3,-30],[-1,-24]],1.6);
 g.beginPath();g.arc(0,-48,8,0,7);const cg=g.createRadialGradient(-2,-50,1,0,-48,8);cg.addColorStop(0,'#fff6c0');cg.addColorStop(.4,'#ffb030');cg.addColorStop(1,'#e8401a');g.fillStyle=cg;g.fill();g.lineWidth=1.4;g.strokeStyle=OL;g.stroke();
 for(const[x,y,a]of[[-22,-76,-.4],[-8,-79,-.1],[10,-79,.15],[23,-75,.4]]){g.save();g.translate(x,y);g.rotate(a);g.beginPath();g.moveTo(-4,3);g.lineTo(0,-6);g.lineTo(4,3);g.closePath();cF(RK,-4,-6,4,3);g.restore()}
 g.save();g.translate(0,-88+Math.sin(t/900)*.8);cP(-15,-12,30,24,8);cF(RK,-15,-12,15,12);g.fillStyle='rgba(0,0,0,.35)';el(0,1,11,4);for(const x of[-5.4,5.4]){if(GFX>0)cGlow(x,1,5,MG,.7*pu);g.fillStyle='#ffd24a';el(x,1,2.6,1.8)}
 g.strokeStyle=OL;g.lineWidth=1.5;g.beginPath();g.moveTo(-10,-4.6);g.lineTo(-2.6,-2.6);g.moveTo(10,-4.6);g.lineTo(2.6,-2.6);g.stroke();crack([[-8,-10],[-4,-6]],1);g.restore();
 g.restore();arm(1,-sw);
 if(GFX>0)for(let i=0;i<3;i++){const p=((t/1600)+i/3)%1;g.fillStyle=`rgba(90,80,80,${.45*(1-p)})`;el(-14+i*14,-100-p*24,3+p*5,2.4+p*4)}}
function nDragonCore(t,ph,s,K){const run=ph*1.3,B=K?'#c8241e':'#d8442a',BD=K?'#8a1414':'#a82a1a',BL='#ffc07a',wf=Math.sin(t/(K?260:200));
 const leg=(x,k,c)=>{const l=Math.sin(run+k)*3;cP(x-3.4+l*.4,-16,6.8,15,3);cF(c,x-3.4,-16,x+3.4,-1);g.beginPath();g.ellipse(x+l*.6+1,-1.4,4.4,2,0,0,7);cF('#4a1a10',x-3.4,-3.4,x+5.4,0);g.strokeStyle='#f2ead2';g.lineWidth=.8;for(const q of[2.6,4.2]){g.beginPath();g.moveTo(x+l*.6+q,-2);g.lineTo(x+l*.6+q+1.2,0);g.stroke()}};
 leg(-12,0,BD);leg(8,Math.PI,BD);
 g.save();g.translate(-4,-28);g.scale(1.5,1.5);g.rotate(-.2+wf*.25);g.beginPath();g.moveTo(0,0);g.lineTo(-10,-26);g.lineTo(-4,-30);g.quadraticCurveTo(4,-22,10,-12);g.closePath();cF(BD,-10,-30,10,0);g.beginPath();g.moveTo(-10,-26);g.quadraticCurveTo(-24,-22,-30,-6);g.quadraticCurveTo(-22,-10,-18,-4);g.quadraticCurveTo(-14,-10,-8,-2);g.quadraticCurveTo(-4,-6,0,0);g.closePath();cF(K?'#5a0c14':'#7a1a1a',-30,-26,0,0);g.strokeStyle='rgba(30,5,5,.7)';g.lineWidth=.8;g.beginPath();g.moveTo(-10,-26);g.lineTo(-18,-4);g.moveTo(-10,-26);g.lineTo(-8,-2);g.stroke();g.restore();
 const tw=Math.sin(t/300)*3;g.beginPath();g.moveTo(-14,-22);g.quadraticCurveTo(-30,-22+tw*.3,-38,-12+tw);g.quadraticCurveTo(-28,-12,-14,-12);g.closePath();cF(B,-38,-24,-14,-10);g.beginPath();g.moveTo(-38,-12+tw);g.lineTo(-44,-18+tw);g.lineTo(-41,-9+tw);g.closePath();cF(BD,-44,-18+tw,-38,-9+tw);
 leg(-8,Math.PI,B);leg(12,0,B);g.beginPath();g.ellipse(-1,-20,18,10.6,-.08,0,7);cF(B,-19,-31,17,-9);g.save();g.beginPath();g.ellipse(-1,-20,18,10.6,-.08,0,7);g.clip();g.fillStyle=BL;g.beginPath();g.ellipse(3,-11,13,5,0,0,7);g.fill();g.strokeStyle='rgba(160,80,30,.6)';g.lineWidth=.7;for(const x of[-6,-1,4,9]){g.beginPath();g.moveTo(x,-15);g.lineTo(x+1,-7);g.stroke()}g.restore();
 for(let i=0;i<5;i++){g.save();g.translate(-12+i*4.6,-29.4+Math.abs(i-2)*.6);g.beginPath();g.moveTo(-2,1);g.lineTo(0,-4);g.lineTo(2,1);g.closePath();cF('#f2c33a',-2,-4,2,1);g.restore()}
 {const nk=()=>{g.beginPath();g.moveTo(5,-29);g.quadraticCurveTo(9,-38,14,-44);g.lineTo(23,-38);g.quadraticCurveTo(16,-30,15,-18)};nk();g.closePath();if(SHM===1)cF(B,5,-44,23,-18);else{const sm=SHM;SHM=2;cF(B,5,-44,23,-18);SHM=sm;nk();g.lineWidth=1.1;g.strokeStyle=OL;g.stroke()}}g.fillStyle=BL;g.beginPath();g.moveTo(15,-19);g.quadraticCurveTo(16,-29,21,-36);g.lineTo(22.6,-35);g.quadraticCurveTo(18,-28,17.6,-18);g.closePath();g.fill();
 g.save();g.translate(20,-43+Math.sin(t/700)*.6);
 for(const[x,h]of K?[[-3,14],[2,12],[6,8]]:[[-3,9],[2,7]]){g.beginPath();g.moveTo(x-2,-3);g.quadraticCurveTo(x-5,-h*.6,x-8,-h);g.quadraticCurveTo(x-2,-h*.6,x+2,-3);g.closePath();cF('#f2e6c8',x-8,-h,x+2,-3)}
 g.beginPath();g.ellipse(0,0,8.6,7,0,0,7);cF(B,-8.6,-7,8.6,7);g.beginPath();g.moveTo(3,-1);g.quadraticCurveTo(13,-1,15,2.4);g.quadraticCurveTo(12,6,3,5);g.closePath();cF(B,3,-2,15,6);g.fillStyle=BL;g.beginPath();g.moveTo(4,3.6);g.quadraticCurveTo(10,5.6,14,3);g.lineTo(13,4.8);g.quadraticCurveTo(9,6.6,4,5);g.closePath();g.fill();g.fillStyle='#2a0a0a';el(13,0,.9,.7);
 g.strokeStyle=OL;g.lineWidth=1.2;g.beginPath();g.moveTo(.4,-4.6);g.lineTo(6,-3);g.stroke();if(GFX>0)cGlow(3.4,-1.4,4,'255,210,80',.6);g.fillStyle='#ffde4a';el(3.4,-1.4,1.9,1.6);g.fillStyle='#2a0a0a';el(3.9,-1.3,.6,1.3);
 if(K){g.beginPath();g.moveTo(-6,-6);g.lineTo(-7,-13);g.lineTo(-3,-9);g.lineTo(0,-14);g.lineTo(2,-8);g.lineTo(5,-11);g.lineTo(4,-5);g.closePath();cF('#f2c33a',-7,-14,5,-5)}
 const fb=((t/1400)%1);if(fb<.45&&GFX>0){const q=fb/.45;g.globalAlpha=1-q;nFlame(16+q*10,3,6+q*6,2.6+q*2,t,5,'#ff5a1e','rgba(255,240,140,.9)');g.globalAlpha=1}
 g.restore()}
function nDrake(t,ph,s){nDragonCore(t,ph,s,0)}
function nFdragon(t,ph,s){g.save();g.scale(1.75,1.75);nDragonCore(t,ph,s,1);g.restore();
 if(GFX>0)for(let i=0;i<5;i++){const p=((t/1500)+i/5)%1;g.fillStyle=`rgba(255,${130+i*20},50,${.75*(1-p)})`;el(-40+i*20+Math.sin(t/250+i)*4,-30-p*90,2*(1-p)+.6,2*(1-p)+.6)}}

/* ---- batch D: Abyss Ruins (merman, crab, jelly, siren, levi) ---- */
/*REG{"merman":"nMerman","crab":"nCrab","jelly":"nJelly","siren":"nSiren","levi":"nLevi"}*/
function nFin(x,y,w,h,a,c){g.save();g.translate(x,y);g.rotate(a);g.beginPath();g.moveTo(0,0);g.quadraticCurveTo(-w*.3,-h,-w,-h*.8);g.quadraticCurveTo(-w*.7,-h*.35,-w*.9,0);g.closePath();cF(c,-w,-h,0,0);g.strokeStyle='rgba(20,60,70,.55)';g.lineWidth=.6;for(const q of[.35,.65]){g.beginPath();g.moveTo(-w*.1,-1);g.lineTo(-w*q,-h*.8*q-1);g.stroke()}g.restore()}
function nMerman(t,ph,s,T){const l=Math.sin(ph*1.4)*3,AL=T&&T.alt,SC=AL?'#3a6aa8':'#2f9a8a',SD=AL?'#244a80':'#1f6a64',BL=AL?'#bfe0ff':'#bff0dc';
 for(const[x,k]of[[-4,1],[4,-1]]){const o=l*k;cP(x-2.6+o*.5,-22,5.2,20,2.4);cF(SD,x-2.6,-22,x+2.6,-2);nFin(x+o+4.4,-.6,8,5,0,'#5ad0c0')}
 nFin(-8,-40,10,12,-.5,'#5ad0c0');
 g.beginPath();g.ellipse(0,-34,10,14,0,0,7);cF(SC,-10,-48,10,-20);g.save();g.beginPath();g.ellipse(0,-34,10,14,0,0,7);g.clip();g.fillStyle=BL;g.beginPath();g.ellipse(3,-30,6,11,0,0,7);g.fill();g.strokeStyle='rgba(20,80,80,.45)';g.lineWidth=.7;for(let i=0;i<4;i++){g.beginPath();g.arc(-5,-42+i*5,2.4,0,Math.PI);g.stroke();g.beginPath();g.arc(-1,-40+i*5,2.4,0,Math.PI);g.stroke()}g.restore();
 cP(-10.6,-24,21.2,3.6,1.4);cF('#8a5a30',-10.6,-24,10.6,-20.4);g.beginPath();g.arc(0,-22.2,2,0,7);cF('#f2c33a',-2,-24.2,2,-20.2);
 g.beginPath();g.ellipse(-6,-45,6,4,-.3,0,7);cF('#f2a8b8',-12,-49,0,-41);g.strokeStyle='rgba(150,60,80,.6)';g.lineWidth=.6;for(const a of[-.8,-.3,.2]){g.beginPath();g.moveTo(-6,-45);g.lineTo(-6+Math.cos(a-1.6)*6,-45+Math.sin(a-1.6)*4);g.stroke()}
 g.save();g.translate(3,-56+Math.sin(t/800)*.5);nFin(-6,-6,9,10,-.4,'#5ad0c0');g.beginPath();g.ellipse(0,0,9.6,8.6,0,0,7);cF(SC,-9.6,-8.6,9.6,8.6);g.beginPath();g.ellipse(5,3,6,4,0,0,7);g.fillStyle=BL;g.fill();
 nFin(-6,2,7,6,-1.9,'#5ad0c0');nEye(3,-1.6,2.6,3,'#e8c040',0,t,700);g.strokeStyle=OL;g.lineWidth=1;g.beginPath();g.moveTo(9,4.2);g.quadraticCurveTo(10.4,5,11.2,4.2);g.stroke();g.restore();
 g.save();g.translate(11,-34);g.rotate(.06);cP(-1.1,-30,2.2,52,1);cF('#c8a040',-1.1,-30,1.1,22);g.beginPath();g.moveTo(-6,-30);g.lineTo(-6,-38);g.moveTo(0,-30);g.lineTo(0,-42);g.moveTo(6,-30);g.lineTo(6,-38);g.moveTo(-6,-30);g.lineTo(6,-30);g.strokeStyle=OL;g.lineWidth=3;g.stroke();g.strokeStyle='#f2c33a';g.lineWidth=1.6;g.stroke();g.beginPath();g.arc(-2,0,3,0,7);cF(SC,-5,-3,1,3);g.restore();
 if(GFX>0)for(let i=0;i<3;i++){const p=((t/1700)+i/3)%1;g.strokeStyle=`rgba(220,250,255,${.8*(1-p)})`;g.lineWidth=.8;g.beginPath();g.arc(12+i*3,-70-p*16,1.2+i*.4,0,7);g.stroke()}}
function nCrab(t,ph,s){const run=ph*1.8,SH='#e0603e',SD='#b03a24';
 for(let i=0;i<3;i++)for(const sd of[-1,1]){const w=Math.sin(run+i*1.9+(sd>0?Math.PI:0))*2.4,x=sd*(10+i*5);g.strokeStyle=OL;g.lineWidth=3.6;g.lineCap='round';g.beginPath();g.moveTo(sd*(6+i*4),-12);g.lineTo(x+sd*3,-16+w*.3);g.lineTo(x+sd*6+w,-1);g.stroke();g.strokeStyle=SD;g.lineWidth=2;g.stroke()}
 g.beginPath();g.ellipse(0,-18,24,12,0,0,7);cF(SH,-24,-30,24,-6);g.fillStyle='rgba(255,220,190,.45)';el(-4,-24,12,3.4);g.fillStyle='#f6c8a8';el(0,-9.4,16,3.2);
 for(const[x,y,r]of[[-14,-22,2.4],[-8,-27,1.8],[12,-25,2.2]]){g.beginPath();g.arc(x,y,r,0,7);cF('#e8e0d0',x-r,y-r,x+r,y+r);g.fillStyle='#8a7a6a';el(x,y-r*.2,r*.4,r*.4)}
 g.lineCap='round';for(const[x,a,h]of[[-4,-.2,14],[1,.15,12],[6,-.05,9]]){g.save();g.translate(x,-28);g.rotate(a);g.strokeStyle=OL;g.lineWidth=3.6;g.beginPath();g.moveTo(0,0);g.lineTo(0,-h);g.moveTo(0,-h*.55);g.lineTo(-4,-h*.85);g.moveTo(0,-h*.4);g.lineTo(4,-h*.7);g.stroke();g.strokeStyle='#ff8ab0';g.lineWidth=2;g.stroke();g.fillStyle='#ffb8d0';el(0,-h,1.6,1.6);el(-4,-h*.85,1.3,1.3);el(4,-h*.7,1.3,1.3);g.restore()}
 for(const[x,h]of[[13,10],[18,9]]){g.strokeStyle=OL;g.lineWidth=2.4;g.beginPath();g.moveTo(x,-24);g.lineTo(x+1,-24-h);g.stroke();g.strokeStyle=SD;g.lineWidth=1.2;g.stroke();g.beginPath();g.arc(x+1,-25-h,2.6,0,7);cF('#fff6ea',x-1.6,-27.6-h,x+3.6,-22.4-h);g.fillStyle='#1a1414';el(x+1.8,-25-h,1.1,1.4);g.fillStyle='#fff';el(x+2.1,-25.6-h,.4,.4)}
 const op=.3+.25*Math.sin(t/240);
 for(const[sd,S]of[[-1,.8],[1,1.15]]){g.save();g.translate(sd*20,-16);g.scale(S,S);g.strokeStyle=OL;g.lineWidth=4;g.beginPath();g.moveTo(0,0);g.lineTo(sd*7,-6);g.stroke();g.strokeStyle=SD;g.lineWidth=2.4;g.stroke();g.translate(sd*9,-8);
  g.beginPath();g.ellipse(sd*2,0,6.4,5,0,0,7);cF(SH,sd*2-6.4,-5,sd*2+6.4,5);g.save();g.scale(sd,1);g.save();g.rotate(-op);g.beginPath();g.moveTo(5,-2);g.quadraticCurveTo(12,-7,14,-2);g.quadraticCurveTo(10,-2.6,6,0);g.closePath();cF(SH,5,-7,14,0);g.restore();g.save();g.rotate(op*.6);g.beginPath();g.moveTo(5,1.4);g.quadraticCurveTo(11,4.6,12.6,1.4);g.quadraticCurveTo(9.4,1,6,.4);g.closePath();cF(SD,5,0,12.6,4.6);g.restore();g.restore();g.restore()}
 if(GFX>0)for(let i=0;i<3;i++){const p=((t/1500)+i/3)%1;g.strokeStyle=`rgba(220,250,255,${.8*(1-p)})`;g.lineWidth=.8;g.beginPath();g.arc(18+i*2,-48-p*16,1.1+i*.4,0,7);g.stroke()}}
function nJelly(t,ph,s){const y=-40+Math.sin(ph)*5,pu=Math.sin(t/300),sq=1+pu*.06;
 for(let i=0;i<6;i++){const x0=-8+i*3.2,ph2=t/260+i;g.strokeStyle=i%2?'rgba(255,170,220,.85)':'rgba(170,220,255,.85)';g.lineWidth=1.6;g.lineCap='round';g.beginPath();g.moveTo(x0,y+4);g.bezierCurveTo(x0+Math.sin(ph2)*4,y+12,x0-Math.sin(ph2+1)*4,y+20,x0+Math.sin(ph2+2)*3,y+28+i%2*3);g.stroke()}
 for(let i=0;i<3;i++){const x0=-4+i*4;g.strokeStyle='rgba(255,255,255,.9)';g.lineWidth=2.6;g.beginPath();g.moveTo(x0,y+4);g.quadraticCurveTo(x0+Math.sin(t/300+i)*3,y+10,x0,y+15);g.stroke()}
 if(GFX>0)cGlow(0,y-4,18,'200,170,255',.4);
 g.save();g.translate(0,y);g.scale(2-sq,sq);g.beginPath();g.moveTo(-14,4);g.bezierCurveTo(-16,-14,14,-14,14,4);for(let i=0;i<6;i++){const x0=14-i*28/6;g.quadraticCurveTo(x0-28/12,7.4,x0-28/6,4)}g.closePath();
 const gr=g.createRadialGradient(-3,-6,1,0,-2,16);gr.addColorStop(0,'rgba(255,255,255,.95)');gr.addColorStop(.5,'rgba(220,190,255,.85)');gr.addColorStop(1,'rgba(150,170,255,.75)');g.fillStyle=gr;g.fill();g.lineWidth=1.3;g.strokeStyle='rgba(80,70,160,.9)';g.stroke();
 g.fillStyle='rgba(255,150,210,.5)';el(0,-2,7,4);g.fillStyle='rgba(255,255,255,.7)';g.beginPath();g.ellipse(-6,-6,3.4,1.8,-.5,0,7);g.fill();
 for(const[x,yy]of[[-9,0],[8,-3],[-2,-8]]){g.fillStyle='rgba(255,255,255,.9)';el(x,yy,.8,.8)}g.restore();
 nEye(-3.4,y,1.6,2.2,'#7a5ad8',1,t,500);nEye(3.6,y,1.6,2.2,'#7a5ad8',1,t,500)}
function nSiren(t,ph,s){const sw=Math.sin(t/500),SK='#ffe6dc',TL='#2fb8a8';
 g.beginPath();g.ellipse(0,-2,13,3.4,0,0,7);cF('#8a9aa8',-13,-5,13,1);
 g.beginPath();g.moveTo(-6,-30);g.quadraticCurveTo(-12,-14,-6,-6);g.quadraticCurveTo(2,0,12,-4);g.quadraticCurveTo(4,-8,4,-30);g.closePath();cF(TL,-12,-30,12,-2);g.save();g.clip();g.strokeStyle='rgba(20,90,90,.5)';g.lineWidth=.7;for(let i=0;i<5;i++)for(let j=0;j<3;j++){g.beginPath();g.arc(-6+j*4+(i%2)*2,-26+i*4.6,2,0,Math.PI);g.stroke()}g.restore();
 g.save();g.translate(12,-4);g.rotate(-.6+sw*.15);g.beginPath();g.moveTo(0,0);g.quadraticCurveTo(6,-8,12,-7);g.quadraticCurveTo(8,-2,10,4);g.quadraticCurveTo(4,1,0,0);g.closePath();cF('#5ad8c8',0,-8,12,4);g.restore();
 g.beginPath();g.moveTo(-3,-62);g.quadraticCurveTo(-16,-50,-14+sw*1.4,-26);g.quadraticCurveTo(-8,-34,-4,-46);g.closePath();cF('#8a4ad8',-16,-62,-3,-26);
 cP(-6,-46,12,17,5);cF(SK,-6,-46,6,-29);for(const sd of[-1,1]){g.beginPath();g.ellipse(sd*2.8,-41,3.2,2.6,0,0,7);cF('#ff9ab8',sd*2.8-3.2,-43.6,sd*2.8+3.2,-38.4)}g.fillStyle='rgba(255,255,255,.6)';el(-3.6,-42,.8,.6);el(2,-42,.8,.6);
 g.save();g.translate(-5,-44);g.rotate(.35);cP(-1.8,0,3.6,14,1.8);cF(SK,-1.8,0,1.8,14);g.restore();
 g.save();g.translate(0,-55+Math.sin(t/900)*.4);g.beginPath();g.arc(0,0,9.4,0,7);cF(SK,-9.4,-9.4,9.4,9.4);nEye(1.2,1,1.7,2.4,'#2fb8a8',0,t,1300);nEye(6,1,1.4,2.2,'#2fb8a8',0,t,1300);g.fillStyle='rgba(255,140,160,.35)';el(.6,5,2,1);el(6.6,5,1.6,1);
 g.beginPath();g.arc(-1,-2,10,Math.PI*.95,Math.PI*1.95);g.quadraticCurveTo(4,-6,-2,-4);g.quadraticCurveTo(-7,-1,-10,6);g.closePath();cF('#8a4ad8',-11,-12,9,6);nFin(-6,-7,5,6,-.9,'#5ad8c8');g.beginPath();g.arc(-4,-9,1.6,0,7);g.fillStyle='#fff6ea';g.fill();g.restore();
 g.save();g.translate(10,-38);g.rotate(.1);g.beginPath();g.moveTo(0,10);g.quadraticCurveTo(-2,-6,4,-14);g.quadraticCurveTo(10,-6,8,10);g.strokeStyle=OL;g.lineWidth=3.2;g.stroke();g.strokeStyle='#f2c33a';g.lineWidth=1.8;g.stroke();g.strokeStyle='rgba(255,255,255,.85)';g.lineWidth=.5;for(const x of[1.6,3.4,5.2,7]){g.beginPath();g.moveTo(x,8);g.lineTo(x,-8+Math.abs(x-4));g.stroke()}g.beginPath();g.arc(-3,2,2.4,0,7);cF(SK,-5.4,-.4,-.6,4.4);g.restore();
 if(GFX>0)for(let i=0;i<3;i++){const p=((t/1800)+i/3)%1,x=16+i*5+Math.sin(t/300+i)*3,y=-50-p*26;g.globalAlpha=1-p;g.fillStyle=['#ff9ab8','#5ad8c8','#c8a0ff'][i];el(x,y,1.8,1.4);g.fillRect(x+1.2,y-6,.8,6);if(i%2)g.fillRect(x+1.2,y-6,3,.8);g.globalAlpha=1}}
function nLevi(t,ph,s){const sw=Math.sin(ph*.5),SC='#1f6a8a',SD='#124a64',BL='#9ae8e0',pu=.6+.4*Math.sin(t/300);
 g.beginPath();g.ellipse(0,-2,52,12,0,0,7);g.fillStyle='rgba(40,140,180,.55)';g.fill();g.strokeStyle='rgba(220,250,255,.9)';g.lineWidth=1.4;for(const r of[.55,.8,1]){g.beginPath();g.ellipse(0,-2,52*r,12*r,0,3.3,6.1);g.stroke()}
 for(const[x,r]of[[-30,14],[28,12]]){g.beginPath();g.arc(x,-4,r,Math.PI,0);g.closePath();cF(SC,x-r,-4-r,x+r,-4);g.fillStyle=BL;g.beginPath();g.arc(x,-4,r*.55,Math.PI,0);g.fill();for(let i=0;i<3;i++){g.save();g.translate(x-r*.6+i*r*.6,-4-r*Math.sin(Math.acos(Math.min(1,Math.abs(-r*.6+i*r*.6)/r)))+1);g.beginPath();g.moveTo(-3,2);g.lineTo(0,-6);g.lineTo(3,2);g.closePath();cF('#3ae0c8',-3,-6,3,2);g.restore()}}
 const N=14,P=[];for(let i=0;i<=N;i++){const q=i/N;P.push([-6+Math.sin(q*4.2+sw)*16*(1-q*.35)+q*12,-4-q*104])}
 const R=i=>17-9*(i/N),L=[],Rt=[];for(let i=0;i<=N;i++){const a=P[Math.max(0,i-1)],b=P[Math.min(N,i+1)],dx=b[0]-a[0],dy=b[1]-a[1],d=Math.hypot(dx,dy)||1,nx=-dy/d,ny=dx/d;L.push([P[i][0]+nx*R(i),P[i][1]+ny*R(i)]);Rt.push([P[i][0]-nx*R(i),P[i][1]-ny*R(i)])}
 for(let i=1;i<N;i+=2){const[x,y]=Rt[i];g.save();g.translate(x,y);g.rotate(Math.atan2(P[i+1][1]-P[i][1],P[i+1][0]-P[i][0])-Math.PI/2+Math.PI);g.beginPath();g.moveTo(-3.4,0);g.lineTo(0,-9+i*.25);g.lineTo(3.4,0);g.closePath();cF('#3ae0c8',-3.4,-9,3.4,0);g.restore()}
 g.beginPath();L.forEach(([x,y],i)=>i?g.lineTo(x,y):g.moveTo(x,y));for(let i=N;i>=0;i--)g.lineTo(Rt[i][0],Rt[i][1]);g.closePath();cF(SC,-30,-110,30,0);
 g.save();g.clip();g.beginPath();L.forEach(([x,y],i)=>{const m=[(x+P[i][0])/2,(y+P[i][1])/2];i?g.lineTo(m[0],m[1]):g.moveTo(m[0],m[1])});for(let i=N;i>=0;i--)g.lineTo(L[i][0],L[i][1]);g.closePath();g.fillStyle=BL;g.fill();
 g.strokeStyle='rgba(10,50,70,.45)';g.lineWidth=.8;for(let i=1;i<N;i++){g.beginPath();g.moveTo(L[i][0],L[i][1]);g.lineTo(Rt[i][0],Rt[i][1]);g.stroke()}g.restore();
 const[hx,hy]=P[N];g.save();g.translate(hx+4,hy-4);g.scale(1.6,1.6);g.rotate(Math.sin(t/900)*.06);
 for(const[x,h]of[[-6,16],[0,12]]){g.beginPath();g.moveTo(x-2,-6);g.quadraticCurveTo(x-6,-h*.6,x-12,-h);g.quadraticCurveTo(x-2,-h*.5,x+3,-6);g.closePath();cF('#e8e0c8',x-12,-h,x+3,-6)}
 nFin(-8,2,12,10,-1.2,'#3ae0c8');
 g.beginPath();g.ellipse(0,0,13,10.6,0,0,7);cF(SC,-13,-10.6,13,10.6);g.beginPath();g.moveTo(5,-2);g.quadraticCurveTo(20,-3,23,2);g.quadraticCurveTo(18,9,5,8);g.closePath();cF(SC,5,-3,23,9);g.fillStyle=BL;g.beginPath();g.moveTo(6,5);g.quadraticCurveTo(15,8,22,3.4);g.lineTo(21,5.6);g.quadraticCurveTo(14,10,6,7.6);g.closePath();g.fill();g.fillStyle='#0a2a3a';el(21,0,1.1,.8);
 g.strokeStyle=OL;g.lineWidth=1.5;g.beginPath();g.moveTo(1,-6.6);g.lineTo(9,-4.4);g.stroke();if(GFX>0)cGlow(5,-2,6,'255,220,90',.7*pu);g.fillStyle='#ffde4a';el(5,-2,2.8,2.2);g.fillStyle='#0a1a2a';el(5.8,-1.8,.8,1.9);g.fillStyle='#fff';el(5,-2.8,.6,.5);
 g.restore();
 if(GFX>0)for(let i=0;i<6;i++){const p=((t/1300)+i/6)%1,a=i*1.05;g.fillStyle=`rgba(220,250,255,${.85*(1-p)})`;el(Math.cos(a)*(30+p*14),-8-Math.sin(Math.PI*p)*16,1.6*(1-p)+.5,1.6*(1-p)+.5)}}

NMOB.skel=nSkel;NMOB.sking=nSking;Object.assign(NMOB,{rdrone:t=>RBM.drone(t),rsold:t=>RBM.soldier(t),rspider:t=>RBM.spider(t),rgolem:t=>RBM.golem(t),rboss:t=>RBM.boss(t)});NMOB.bat=nBat;NMOB.ghost=nGhost;NMOB.wisp=nCandle;NMOB.iwolf=nIwolf;NMOB.igolem=nIgolem;NMOB.snowsp=nSnowsp;NMOB.fknight=nFknight;NMOB.squeen=nSqueen;NMOB.shard=nShard;NMOB.salam=nSalam;NMOB.imp=nImp;NMOB.lgolem=nLgolem;NMOB.drake=nDrake;NMOB.fdragon=nFdragon;NMOB.merman=nMerman;NMOB.crab=nCrab;NMOB.jelly=nJelly;NMOB.siren=nSiren;NMOB.levi=nLevi;
