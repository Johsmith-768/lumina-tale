/* ===== v0.9.938 จอมยุทธ (jy): 2nd job of the Swordsman, one-handed sword without a shield. Looks and poses: 25n_jomyut_look.js.
   จังหวะ (stacks) me.jyS 0–10: +1 per normal hit (+2 with jyb), +5 from jyd; after 3 s without a hit they drop one by one, a stun clears them. 2 stacks = 1 light sword (o.jyn, presence `jy`).
   jyDer: each stack = +.3%×jym attack speed; stacks that are not needed to reach the 250 ms cap give +.2%×jym ATK instead. me.jyu = full-power ultimates used (skin ไผ่หยก at 100). ===== */
Object.assign(CLS,{jy:{n:'จอมยุทธ',hp:1.6,sp:1.05,rng:60,d:'กระบี่มือเดียว ตีเร็ว สะสมจังหวะ เรียกกระบี่แสง',base:'sw'}});
NEXT.sw=['kn','jy','tp'];PAL.jy={b:'#34509e',b2:'#1f2f66',tr:'#dfe8fa'};CJ.jy=Object.assign({},CJ.kn,SKN.jA2.p);DEFW.jy='sword';
JB.jy='str agi dex str agi vit str luk agi str dex agi'.split(' ');
Object.assign(SKL,{
 jym:{n:'ชำนาญกระบี่',j:'jy',max:10,pas:1,d:l=>`ดาบมือเดียว ไม่ถือโล่: ATK +${3*l} · FLEE +${2*l} · แต่ละจังหวะตีเร็วขึ้น ${(.3*l).toFixed(1)}% (ตีเร็วสุดแล้ว เปลี่ยนเป็น ATK +${(.2*l).toFixed(1)}%)`},
 jyb:{n:'กระบี่สายฟ้าแลบ',j:'jy',max:10,sp:l=>20+2*l,tg:'self',acd:500,d:l=>`${10+l} วิ ตีเร็วขึ้น ${10+l}% และได้ 2 จังหวะต่อครั้ง`},
 jyd:{n:'ก้าวเงาวายุ',j:'jy',max:10,sp:l=>10+l,tg:'mob',rng:300,acd:450,d:l=>`พุ่งทะลุเป้า ฟัน ${150+30*l}% · ได้ 5 จังหวะ · หลบทุกอย่าง 0.5 วิ · ใช้ซ้ำได้ทุก 4 วิ`},
 jyg:{n:'ลมปราณคุ้มกาย',j:'jy',max:10,pas:1,req:{jym:3},d:l=>`ตอนจังหวะเต็ม 10 มีโอกาส ${(1.5*l).toFixed(1)}% ปัดการโจมตี แล้วสวน ${100+10*l}%`},
 jyp:{n:'กระบี่พันกลีบ',j:'jy',max:10,sp:l=>20+2*l,tg:'mob',rng:240,acd:850,req:{jyd:3},d:l=>`ปล่อยกระบี่แสงทั้งหมด จังหวะละ ${60+9*l}% (เต็ม 10 = ${(600+90*l).toLocaleString()}%) · ต้องมีอย่างน้อย 4 จังหวะ`}});
BUFN.jyb='กระบี่สายฟ้าแลบ';Object.assign(FXN,{b_jyb:'กระบี่สายฟ้าแลบ!!',jyd:'ก้าวเงาวายุ!!',jyp:'กระบี่พันกลีบ!!'});
Object.assign(IT,ITJ.jomyut);
const JYMAX=10,JYN=100,jyJob=c=>c==='jy'||c==='jm',jyMax=p=>JYMAX+(p&&p.c==='jm'?L(p,'jmm')>>1:0),jyArm=p=>{const w=wep(p),W=w&&IT[w.id];return!!W&&W.wt==='sword'&&!W.two&&!(p.eq&&p.eq.shield)},jyOk=p=>!!p&&jyJob(p.c)&&jyArm(p);
/* [speed factor, ATK %, flat ATK, FLEE] for der(); d0 = attack delay without stacks */
function jyDer(p,d0){if(!jyOk(p))return null;const l=L(p,'jym'),b=act(p,'jyb'),f=b?1-(10+b)/100:1,S0=cl(p.jyS|0,0,jyMax(p)),S=Math.min(S0,JYMAX),k=.003*l,d=d0*f,u=k&&d>250?Math.min(S,Math.ceil((1-250/d)/k)):0;return[f*(1-k*u),.2*l*(S-u)+2*(S0-S),3*l+5*L(p,'jmm'),2*l]}
function jyAdd(n){me.jyS=cl((me.jyS|0)+n,0,jyMax(me));me.jyT=now()}
/* after a normal hit that landed */
function jyHit(){if(jyOk(me))jyAdd(act(me,'jyb')?2:1)}
function jyTick(t){if(!me||!jyJob(me.c)){if(me&&me.jyS)me.jyS=0;return}const D=me.jyDs;if(D){const q=Math.min(1,(t-D.t)/130);if(me.dead||q>=1)me.jyDs=null;if(!me.dead){me.x=D.x0+(D.x1-D.x0)*q;me.y=D.y0+(D.y1-D.y0)*q;me.tx=me.x;me.ty=me.y}}
 if(!me.jyS)return;if(me.dead||stunned(t)||!jyArm(me)){me.jyS=0;return}if(t-(me.jyT||0)>3000){me.jyS--;me.jyT=t-2650}}
/* skills with their own cooldown: [field on me, ms] */
const JYCD={jyd:['jyC',4000],jmd:['jmC',8000],jmu:['jmU',20000]};
function jyCdW(id,t){const k=JYCD[id],w=k&&me?(me[k[0]]||0)-t:0;return w>0?Math.min(100,w/k[1]*100)+'%':''}
function jyReq(id){const t=now();if(!jyArm(me)){toast(me.eq&&me.eq.shield?`ถอดโล่ก่อน ${CLS[me.c].n}ใช้กระบี่มือเดียว`:'ต้องถือดาบมือเดียว');return false}
 {const k=JYCD[id],w=k?(me[k[0]]||0)-t:0;if(w>0){toast(`${SKL[id].n} พร้อมในอีก ${(w/1000).toFixed(1)} วิ`);return false}}if((id==='jyp'||id==='jmu')&&(me.jyS|0)<4){toast('ต้องมีอย่างน้อย 4 จังหวะ (กระบี่แสง 2 เล่ม)');return false}return true}
const jyCk=k=>k==='jB2'?1:k==='jC2'||k==='jC3'?2:k==='jB3'?3:0,jyCol=()=>jyCk(sknOf(me));
function jyExec(id,m,l,T,tx,ty){const t=now();if(!jyArm(me))return;
 if(id==='jyb'){buffMe('jyb',l,(10+l)*1000);pushFx('b_jyb',me.x,me.y,0,0,0,jyCol());return}
 if(id==='jyd'){const a=Math.atan2(m.ry-me.y,m.rx-me.x),k=T.r+46,nx=cl(m.rx+Math.cos(a)*k,40,WS-40),ny=cl(m.ry+Math.sin(a)*k*.7,40,WS-40),d=pd(m,150+30*l);me.jyC=t+4000;me.jyDg=t+500;pushFx('jyd',me.x,me.y,nx,ny,0,jyCol());pushFx('n',0,0,tx,ty,d,18);me.jyDs={x0:me.x,y0:me.y,x1:nx,y1:ny,t};if(d>0)dealt(m,d);jyAdd(5);return}
 if(id==='jyp'){const S=cl(me.jyS|0,0,jyMax(me));if(S<4)return;let d=0;for(let i=0;i<S;i++)d+=pd(m,60+9*l);me.jyS=0;pushFx('jyp',me.x,me.y,tx,ty,d,jyCol()|S<<3);dealt(m,d);if(S>=JYMAX)jyFull()}}
/* damage taken: dash dodge, then the parry at full stacks. returns the word to show, or '' */
function jyGuard(T,m){if(!me||!jyJob(me.c))return'';const t=now();if((me.jyDg||0)>t)return'หลบ!';const l=L(me,'jyg');if(!l||(me.jyS|0)<JYMAX||!jyArm(me)||R()*100>=1.5*l)return'';me.jyT=t;const on=m&&mobs.get(m.id)===m;let d=0;if(on&&dist(m.rx,m.ry,me.x,me.y)<260&&!((me.jyGt||0)>t)){me.jyGt=t+400;me.f=m.rx<me.x?-1:1;d=pd(m,100+10*l);if(d>0)dealt(m,d)}pushFx('jyg',me.x,me.y,on?m.rx:me.x+me.f*60,on?m.ry-T.r:me.y-28,d,jyCol());return'ปัด!'}
/* skins: เพลิงชาด = beat อสนีกาฬ yourself as จอมยุทธ · ไผ่หยก = 100 ultimates at full stacks */
const jyHas=id=>me.inv.some(x=>x.id===id)||(STOR&&Array.isArray(STOR.inv)&&STOR.inv.some(x=>x.id===id));
function jySkin(id,w){if(jyHas(id)||!addItem(id,1))return;sfx('mvp');shake=Math.max(shake,4);bBanner('👘 '+IT[id].n,w,'#ffe7b0');logAdd(`<span class="j">👘 ได้ ${esc(IT[id].n)} · ใส่ที่ช่องสกิน</span>`);try{jrAdd('jy',`ได้ ${IT[id].n}`,w,1)}catch(e){}save(true)}
function jyFull(){me.jyu=Math.min(9999,(me.jyu|0)+1);if(me.jyu>=JYN)jySkin('sk_jyc','ใช้กระบี่พันกลีบตอนจังหวะเต็มครบ 100 ครั้ง');else if(me.jyu%25===0)toast(`👘 ฝึกกระบี่พันกลีบ ${me.jyu}/${JYN}`)}
function jyAsani(){if(me&&jyJob(me.c))jySkin('sk_jyb','ล้มอสนีกาฬด้วยตัวเองในฐานะจอมยุทธ')}
/* the two skins grow with the job */
const jySkn=(p,k)=>p.c==='gx'&&k==='asB'?'gxB':p.c==='sc'&&k==='roB'?'scB':p.c==='mt'&&k==='bsB'?'mtB':p.c==='wl'&&k==='wzB'?'wlB':p.c==='rg'&&k==='htB'?'rgB':p.c==='ab'&&k==='prB'?'abB':p.c==='rk'?(k==='knB'?'rkB':k==='knC'?'rkC':k):p.c==='jm'?(k==='jB2'?'jB3':k==='jC2'?'jC3':k):k;
const jyRow=()=>`<div class="req"><div><span>👘 เพลิงชาด · ล้มอสนีกาฬด้วยตัวเอง</span><span class="${jyHas('sk_jyb')?'ok':'no'}">${jyHas('sk_jyb')?'ได้แล้ว':'ยังไม่ได้'}</span></div><div><span>👘 ไผ่หยก · ใช้กระบี่พันกลีบตอนจังหวะเต็ม</span><span class="${jyHas('sk_jyc')?'ok':'no'}">${jyHas('sk_jyc')?'ได้แล้ว':`${Math.min(JYN,me.jyu|0)}/${JYN}`}</span></div></div>`;
/* ---------- light swords ---------- */
const JYP=[{o:'40,120,255',m:'95,195,255',g:['#3f93f4','#a8e4ff'],pt:['#c8f0ff','#ffffff','#ffc4dc']},{o:'255,80,40',m:'255,170,80',g:['#ee4a34','#ffc070'],pt:['#ffd27a','#fff2c0','#ff8a6a']},{o:'20,150,100',m:'90,225,170',g:['#2fae84','#b4f6d6'],pt:['#bff5d6','#ffffff','#8fe0b0']},{o:'110,50,235',m:'190,130,255',g:['#7a3cf0','#d2b0ff'],pt:['#ffe08a','#ffffff','#cfa8ff']}],JYGS={};
function jySpr(k){const S=DPR*Z*1.15,key=k+'|'+S.toFixed(2);if(JYGS[k]&&JYGS[k].key===key)return JYGS[k];const C=JYP[k],c=document.createElement('canvas');c.width=Math.ceil(18*S);c.height=Math.ceil(50*S);const og=g;g=c.getContext('2d');try{g.scale(S,S);g.translate(9,36);g.lineJoin='round';nP(-2,2,[-1.8,-26],[0,-31],[1.8,-26],[2,2]);g.strokeStyle=`rgba(${C.o},.5)`;g.lineWidth=3.6;g.stroke();const q=g.createLinearGradient(0,2,0,-31);q.addColorStop(0,C.g[0]);q.addColorStop(.5,C.g[1]);q.addColorStop(1,'#fff');g.fillStyle=q;g.fill();g.strokeStyle='#fff';g.lineWidth=.6;g.stroke();nP(-5,1,[5,1],[4,3.6],[-4,3.6]);g.fillStyle=C.g[1];g.fill();g.stroke();nP(-1,3.6,[1,3.6],[1,9],[-1,9]);g.fill();g.stroke()}finally{g=og}return JYGS[k]={c,key}}
function jySw(k,x,y,a,s,al){const S=jySpr(k);g.save();g.translate(x,y);g.rotate(a);g.scale(s,s);if(al!=null)g.globalAlpha*=al;g.drawImage(S.c,-9,-36,18,50);g.restore()}
const jyFanP=(n,i)=>{const k=i-(n-1)/2,a=k*(n>5?.4:.42),R0=n>5?33:30;return[Math.sin(a)*R0,-42-Math.cos(a)*(R0-6)+Math.abs(k)*1.4,a,(n>5?.9:.84)-Math.abs(k)*.05]};
function jyFan(n,k,t){for(let i=0;i<n;i++){const p=jyFanP(n,i);jySw(k,p[0],p[1]+Math.sin(t/420+i)*1.4,p[2],p[3])}if(GFX>1&&n>1&&!CROWD){const F=Math.floor(t/90),i=F%(n+3);if(i<n-1){const a=jyFanP(n,i),b=jyFanP(n,i+1),r=vSR(F),e=p=>[p[0]+Math.sin(p[2])*12,p[1]-Math.cos(p[2])*12],P=vJag(...e(a),...e(b),4,2.4,r);vStroke(P,2.6,`rgba(${JYP[k].o},.4)`);vStroke(P,.8,'rgba(255,255,255,.95)')}}}
/* sword trail of a normal hit: tip and mid-blade over the last part of the move, in body coordinates */
const jyPt=(p,d)=>{const hx=7+p.wx+Math.sin(p.ww)*d,hy=-24+p.wy-Math.cos(p.ww)*d,c=Math.cos(p.lean),s=Math.sin(p.lean);return[p.dx+hx*c-hy*s,p.dy+hx*s+hy*c]};
function jyTrail(K,u,k){const N=9,A=[],B=[];for(let i=0;i<=N;i++){const p=jyKf(K,Math.max(0,u-.24*i/N));A.push(jyPt(p,35));B.push(jyPt(p,15))}let L0=0;for(let i=0;i<N;i++)L0+=Math.hypot(A[i+1][0]-A[i][0],A[i+1][1]-A[i][1]);if(L0<12)return;const C=JYP[k];g.lineCap='round';for(let i=0;i<N;i++){const q=1-i/N;g.fillStyle=`rgba(${C.m},${.6*q*q})`;g.beginPath();g.moveTo(...A[i]);g.lineTo(...A[i+1]);g.lineTo(...B[i+1]);g.lineTo(...B[i]);g.closePath();g.fill();g.strokeStyle=`rgba(255,255,255,${.95*q})`;g.lineWidth=1.7*q+.2;g.beginPath();g.moveTo(...A[i]);g.lineTo(...A[i+1]);g.stroke()}}
const jyK=o=>jyCk(o.skn);
{const _d=drawPlayer;drawPlayer=function(o,x,y,t,mine){if(!o||!jyJob(o.c)||o.__w||o.lfk)return _d(o,x,y,t,mine);const src=mine?me:o.lnk,k=jyK(o),n=o.dead?0:mine?(me.jyS|0)>>1:cl((o.jyn|0)&7,0,7),A=src&&src.jyA;if(A)o.jyA=A;o.jh=mine?me.jmh|0:(o.jyn|0)&8?1:0;
 try{if(!o.dead&&GFX>0&&A&&(A.k==='jyd'||A.k==='jmd')&&t-A.t<340){const q=(t-A.t)/340,m=Math.min(1,(t-A.t)/130);for(let i=5;i>0;i--){const u=m-i*.17;if(u<=0)continue;g.save();g.translate(A.x0+(A.x1-A.x0)*u,A.y0+(A.y1-A.y0)*u);g.globalAlpha*=(.42-i*.05)*(1-q);pcDraw(o.c,Object.assign({},o,{mv:true,wk:1.2,atkA:-1e9,huT:0,chT:0,emo:0,jyA:null},o.c==='jm'&&!o.skn&&!o.jh?{hair:JMHAIR}:null),t);g.restore()}}
  if(n){g.save();g.translate(x,y-(WEV[o.ey]?20:0));if(o.sit)g.translate(0,7);jyFan(n,k,t);g.restore()}}catch(e){}
 const r=_d(o,x,y,t,mine);
 try{if(!o.dead&&!o.sit&&GFX>0&&(mine||!CROWD)&&o.wt==='sword'){const M=jyMove(o,t);if(M&&M[0]!=='jyb'&&M[0]!=='jmf'&&!(o.ws&&STW.two.has(o.ws))){g.save();g.translate(x,y);g.scale(o.f||1,1);jyTrail(JYM[M[0]][1],M[1],k);g.restore()}}
  if(mine&&!o.dead&&(me.jyS|0)>0){const s=me.jyS|0,yy=y+31+npRing(o.ar),N=jyMax(me),w=39.5/N;for(let i=0;i<N;i++){g.fillStyle=i<s?(i>=JYMAX?'#ffb0f0':s>=JYMAX?'#ffe07a':'#8fdcff'):'rgba(16,22,44,.55)';g.fillRect(x-19.5+i*w,yy,w-.9,3)}}}catch(e){}return r}}
/* ---------- effects. c = colour | stacks<<3 ---------- */
Object.assign(FXA,{b_jyb:'b_end',jyd:'dil',jyp:'cxi',jyg:'bash'});
Object.assign(MFX,{
 b_jyb(x1,y1,x2,y2,c,t){VFX('lbolt',x1,y1-46,0,0,420,{h:260,w:.55,br:2});VFX('glow',x1,y1-40,0,0,500,{r:60,rgb:JYP[c&7]?JYP[c&7].m:'95,195,255',a:.6});VFX('arcs',x1,y1,0,0,520,{r:44,n:6});return null},
 jyd(x1,y1,x2,y2,c,t){VFX('jyline',x1,y1-26,x2,y2-26,420,{jc:c&7});VFX('dust',x1,y1+2,0,0,500,{r:34,n:7});return null},
 jyg(x1,y1,x2,y2,c,t){VFX('jyshield',x1,y1-30,x2,y2,460,{jc:c&7});return 220},
 jyp(x1,y1,x2,y2,c,t){VFX('jysw',x1,y1,x2,y2,1180,{jc:c&7,n:Math.max(2,Math.min(7,(c>>3)/2|0))});VFX('circle',x1,y1,0,0,900,{r:46,rgb:(JYP[c&7]||JYP[0]).m});SHK(x2,y2,4,760);return 690}});
const jyPet=(x,y,r,n,q,C,s)=>{for(let i=0;i<n;i++){const a=i*2.4+s+q*2.6,d=r*(.3+.7*((i*.618)%1))*(.45+q*.75);g.save();g.globalAlpha*=1-q*q;g.translate(x+Math.cos(a)*d,y+Math.sin(a)*d*.7-q*12);g.rotate(a*2+i);nP(0,-4,[3,0,0,4],[-3,0,0,-4]);g.fillStyle=C.pt[i%3];g.fill();g.restore()}};
Object.assign(NFX,{
 jyline(e,p,t){const C=JYP[e.jc]||JYP[0],w=1-p,a=Math.atan2(e.y2-e.y,e.x2-e.x),D=Math.hypot(e.x2-e.x,e.y2-e.y)*Math.min(1,p*3.2+.12);g.save();g.translate(e.x,e.y);g.rotate(a);for(const[y,k]of e.q?[[0,1],[-11,.55],[10,.55]]:[[0,1]]){nP(-14,y,[D,y-4.4*w*k,D+22,y],[D,y+4.4*w*k,-14,y]);g.fillStyle=`rgba(245,253,255,${w})`;g.fill();g.strokeStyle=`rgba(${C.m},${.85*w})`;g.lineWidth=2;g.stroke()}if(e.q&&p<.7){const P=vJag(0,0,D,0,9,9,vSR(e.s+Math.floor(t/50)));vStroke(P,5,`rgba(${C.o},${.35*w})`);vStroke(P,1.6,`rgba(255,255,255,${w})`)}g.restore()},
 jyshield(e,p,t){const C=JYP[e.jc]||JYP[0],f=e.x2<e.x?-1:1,al=p<.55?1:(1-p)/.45;g.save();g.translate(e.x,e.y);g.scale(f,1);g.save();g.translate(27,0);g.scale(.42,1);g.globalAlpha=al;const q=g.createRadialGradient(0,0,6,0,0,38);q.addColorStop(0,`rgba(${C.m},.15)`);q.addColorStop(.8,`rgba(${C.m},.6)`);q.addColorStop(1,'rgba(240,252,255,.95)');g.fillStyle=q;g.beginPath();g.arc(0,0,38,0,7);g.fill();g.strokeStyle='#fff';for(const[r,w]of[[38,2],[28,.9],[15,.9]]){g.lineWidth=w;g.beginPath();g.arc(0,0,r,0,7);g.stroke()}g.rotate(t/500);for(let i=0;i<8;i++){g.rotate(.7854);g.beginPath();g.moveTo(0,-17);g.lineTo(0,-27);g.stroke()}g.restore();
  const D=Math.hypot(e.x2-e.x,e.y2-e.y),u=jyC(.35,.8,p);if(u>0&&u<1&&D>20){g.translate(30+u*Math.max(20,D-20),(e.y2-e.y)*u);g.scale(1+u*.3,1+u*.3);g.globalAlpha=Math.min(1,(1-u)*3);nP(-10,-28,[14,-17,14,0],[14,17,-10,28],[5,14,5,0],[5,-14,-10,-28]);g.fillStyle='#f4fdff';g.fill();g.strokeStyle=`rgba(${C.m},.9)`;g.lineWidth=2.4;g.stroke()}g.restore()},
 jysw(e,p,t){const C=JYP[e.jc]||JYP[0],n=e.n||5,sp=.34/n;g.save();
  for(let i=0;i<n;i++){const a0=.3+i*sp,q=jyC(a0,a0+.075,p);if(p<a0){const s=jyC(0,.1,p),A=p*15+i*6.283/n,z=Math.sin(A);jySw(e.jc,e.x+Math.cos(A)*(12+22*s),e.y-22+z*9,Math.cos(A)*.16,.84+z*.13,s);continue}
   const x0=e.x,y0=e.y-54+i*9,ang=Math.atan2(e.y2-y0,e.x2-x0)+1.5708;if(q<1){const x=x0+(e.x2-x0)*q,y=y0+(e.y2-y0)*q;g.strokeStyle=`rgba(${C.m},.7)`;g.lineWidth=4;g.lineCap='round';g.beginPath();g.moveTo(x0+(e.x2-x0)*Math.max(0,q-.45),y0+(e.y2-y0)*Math.max(0,q-.45));g.lineTo(x,y);g.stroke();jySw(e.jc,x,y,ang,1)}
   else{const h=(p-a0-.075)/.1;if(h<1){const R0=26*(.4+h*.8);g.save();g.globalAlpha=1-h;g.strokeStyle='#fff';g.lineCap='round';for(let j=0;j<8;j++){const b=j*.785+i;g.lineWidth=(j%2?1.4:2.8)*(1-h*.6);g.beginPath();g.moveTo(e.x2+Math.cos(b)*R0*.4,e.y2+Math.sin(b)*R0*.4);g.lineTo(e.x2+Math.cos(b)*R0,e.y2+Math.sin(b)*R0);g.stroke()}g.restore()}if(p<.74)jySw(e.jc,e.x2+(i-(n-1)/2)*8-Math.sin(ang)*16,e.y2+(i%3-1)*10+Math.cos(ang)*16,ang+(i-(n-1)/2)*.2,.86)}}
  if(p>.7){const q=(p-.7)/.3;if(!e.bz){e.bz=1;VFX('lbolt',e.x2,e.y2+12,0,0,330,{h:320,w:.8,br:2});VFX('glow',e.x2,e.y2,0,0,420,{r:74,rgb:C.m,a:.85});if(e.q)VFX('shards',e.x2,e.y2,0,0,520,{r:60,n:10,rgb:'235,250,255',sz:4,lift:20})}g.save();g.translate(e.x2,e.y2+16);g.scale(1,.4);g.strokeStyle=`rgba(${C.m},${1-q})`;g.lineWidth=5*(1-q)+1;g.beginPath();g.arc(0,0,14+q*62,0,7);g.stroke();g.restore();if(e.q)jyPet(e.x2,e.y2,64,e.q===2?22:10,q,C,e.s%6)}g.restore()}});
/* playFx: remember who started which move, so the pose and the after-images follow */
{const _f=playFx;playFx=function(e,o){const k=e[1],w=o||me;if(w&&(k==='b_jyb'||k==='jyd'||k==='jyg'||k==='jyp'||k==='b_jmf'||k==='jmd'||k==='jmu'))w.jyA={k:k==='b_jyb'?'jyb':k==='b_jmf'?'jmf':k,t:now(),x0:+e[2]||0,y0:+e[3]||0,x1:+e[4]||0,y1:+e[5]||0};return _f(e,o)}}
