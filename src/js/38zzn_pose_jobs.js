/* ===== v0.99648 a pose of the character or of a townsperson is painted over several frames =====
   Phone log 1 Jan: after putting on another outfit every pose is new, about 180 of me and 77 of the townspeople in the first minute, and each was drawn whole in one frame (50-100 ms): the town ran at 41-47 frames.
   Now the drawing is written down as a list of strokes (pahRec, 38zzl), painted on a canvas of the processor a few ms a frame, then gets its edge, then goes to the shelf; until then the last ready picture stays. Same pixels as drawChar0 (25k).
   PJ.J = the job in hand. Used by hStore (16) for my own pictures, except swings and hits that are needed now, and by npcFrame (22). window.__nojob = the old way, for comparing. */
const PJ={J:null,n:0,mx:0,dy:0},pjOn=()=>!window.__nojob&&GFX>0&&!ENT.on&&!!me&&!PW.busy;/* the character list and the cover make theirs at once (38zz) */
/* strokes are kept back by the browser until somebody reads the canvas: reading one pixel makes it paint now, so the time is really spent here */
const pjFl=q=>q.getImageData(0,0,1,1);
/* W,H = the picture's box in px, tx,ty = where 0,0 of the figure is in it. done(paint, em): paint(q) puts the finished figure on q */
function pjMake(key,c,o,t,S,W,H,tx,ty,done){const x0=Math.floor(-75*S+tx),y0=Math.floor(-142*S+ty),w=Math.ceil(75*S+tx-x0),h=Math.ceil(42*S+ty-y0),A=cv2C('cAj',w,h),a=A.x,ops=[],fq=[],og=g,oe=EMLG,ex=EMX,ey=EMY,n0=EMQ.length,lk=LK,v0=V2T,f0=o.f;
 let bad=0,em=[];const r=pahRec(ops,A.c);PAHD++;LK=LK||1e-9;o.f=1;try{r.setTransform(S,0,0,S,tx-x0,ty-y0);g=r;EMLG=r;EMX=x0;EMY=y0;V2=1;V2T=t||0;CV2Q=fq;drawChar0(c,o,t)/* V2 is on: no layer of its own, but the hooks of later files (25v) */}catch(e){bad=1}finally{V2=0;V2T=v0;CV2Q=null;g=og;EMLG=oe;EMX=ex;EMY=ey;LK=lk;PAHD--;o.f=f0}
 const I={a:1/S,b:0,c:0,d:1/S,e:-tx/S,f:-ty/S};em=EMQ.splice(n0).map(e=>{const z=Object.assign({},e);z.M=mMul(I,e.M);return z});if(bad)return null;
 return PJ.J={key,ops,i:0,st:0,a,A,x0,y0,w,h,S,tx,ty,fq,em,W,H,done}}
/* false = not ready yet */
function pjRun(until){const J=PJ.J;if(!J)return true;const a=J.a,L=J.ops,n=L?L.length:0;
 if(J.st===0){if(PJ.dy)J.A.c.width=J.A.c.width;/* the last job was dropped half way: its clips and saves go */PJ.dy=1;a.save();a.setTransform(1,0,0,1,0,0);a.clearRect(0,0,J.w+1,J.h+1);J.st=1}
 if(J.st===1){let i=J.i;while(i<n){const o=L[i++];if(o[2])a[o[0]]=o[1];else a[o[0]](...o[1]);if((i&63)===0){pjFl(a);if(performance.now()>until)break}}J.i=i;if(i<n)return false;a.restore();PJ.dy=0;pjFl(a);J.ops=null;J.st=2;if(performance.now()>until-1.5)return false}
 const{S,tx,ty,x0,y0,w,h}=J,bx=Math.max(0,Math.floor(-60*S+tx-x0)),bw=Math.min(w-bx,Math.ceil(120*S)),by=Math.max(0,Math.floor(-104*S+ty-y0)),bh=Math.min(h-by,Math.ceil(120*S)),B=cv2C('cBj',bw,bh);
 if(J.st===2){edgeNum(a,B.x,bx,by,bw,bh,Math.max(1,Math.round(Math.max(.9,.85*S)*.8)));a.save();a.setTransform(1,0,0,1,0,0);a.globalCompositeOperation='destination-over';a.drawImage(B.c,0,0,bw,bh,bx,by,bw,bh);a.restore();pjFl(a);J.st=3;if(performance.now()>until-1.5)return false}
 PJ.J=null;PJ.n++;J.done(q=>{q.save();q.setTransform(1,0,0,1,0,0);q.drawImage(J.A.c,0,0,w,h,x0,y0,w,h);q.restore();const og=g;g=q;try{for(const[f,z,T]of J.fq){q.save();q.setTransform(T.a,T.b,T.c,T.d,T.e+x0,T.f+y0);try{f(...z)}finally{q.restore()}}}finally{g=og}},J.em);return true}
/* 4 ms a frame; less in a frame that is already full */
/* the townspeople before you get to the town: their first pictures, then the rest; when my own list is done */
let NPA=0;function pjTown(){const t=now();if(!pjOn()||t<NPA||!MAP||MAP.id==='field'||MAP.tower||GRDN<=2||me.dead||t-mapT0<3000||PWQ.length||mobs.size&&HWI<HWJ.length)return;for(const i of[0,1,2,3,4,5,6])for(const n of NPC){const E=npcSprite(n);if(!E.fr[i]&&!(n.skn==='lumi'&&ssRoot())){NPA=t+60;pjNpc(n,i,E);return}}NPA=t+5000}
function pjTick(){if(!PJ.J)pjTown();if(!PJ.J)return;if(!me||ENT.on){PJ.J=null;return}const a=performance.now();try{pjRun(a+(a-PF.f0>11?2:arCalm()?2.5:4))}catch(e){PJ.J=null}const d=performance.now()-a;if(d>PJ.mx)PJ.mx=d}
/* a townsperson's frame: true = being made */
function pjNpc(n,i,E){if(!pjOn()||SPB>=9||n.skn==='lumi'&&ssRoot()||!(E.S>=.8&&E.S<4))return false;const k='n'+n.k+i+E.key;if(PJ.J)return true;const S=E.S,W=Math.ceil(112*S),H=Math.ceil(148*S),rp=RIMON;RIMON=NORIM?0:1;
 try{return!!pjMake(k,n.c,{f:1,wk:0,mv:false,hair:n.hair,hs:n.hs|0,skn:n.skn,wt:n.wt,atkA:-1e9,x:0,hv:n.hv,mo:n.mo},i<NPCF?NPCT[i]:4220,S,W,H,56*S,124*S,put=>{const c=rcv(W,H);put(c.getContext('2d'));const tc=trimCv(c);E.fr[i]={c:tc.c,x:tc.x/S-56,y:tc.y/S-124,w:tc.w/S,h:tc.h/S}})}finally{RIMON=rp}}
