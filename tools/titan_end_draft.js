window.__rbEnd=(cv,F,f)=>{const x=cv.getContext('2d'),W=420,S=2.4,GY=360;const pg=g;g=x;
const rnd=s=>{s=Math.sin(s*127.1)*43758.5;return s-Math.floor(s)};
const bg=x.createRadialGradient(630,250,40,630,250,800);bg.addColorStop(0,'#2a2438');bg.addColorStop(1,'#08070c');x.fillStyle=bg;x.fillRect(0,0,1260,440);x.fillStyle='rgba(255,255,255,.04)';x.fillRect(0,GY,1260,80);
const u=f/F,t=1300+f*70;
const ME=(k,ox,sc,clipY,al,sx,sy)=>{x.save();x.globalAlpha=al==null?1:al;x.translate(ox+(sx||0),GY+(sy||0));x.scale(sc,sc);if(clipY!=null){x.beginPath();x.rect(-200,-300,400,300+clipY);x.clip()}x.lineJoin='round';RBF[k](t);x.restore()};
const PL=(ox,oy,al)=>{x.save();x.globalAlpha=al;x.translate(ox,GY+oy);x.scale(2.2,2.2);drawChar0('mt',{c:'mt',f:1,wk:0,mv:false,hair:'#6a3a22',hs:1,ax:[],atkA:-1e9,name:'x'},t);x.restore()};
const TX=(s,X,Y,c,sz,al)=>{x.save();x.globalAlpha=al==null?1:al;x.font=`800 ${sz}px sans-serif`;x.textAlign='center';x.lineWidth=5;x.strokeStyle='rgba(0,0,0,.7)';x.strokeText(s,X,Y);x.fillStyle=c;x.fillText(s,X,Y);x.restore()};
const ST=(X,Y,r,c)=>{x.beginPath();for(let i=0;i<8;i++){const q=i*Math.PI/4,rr=i%2?r*.28:r;x.lineTo(X+Math.cos(q)*rr,Y+Math.sin(q)*rr)}x.closePath();x.fillStyle=c;x.fill()};
const GL=(X,Y,r,c,a)=>{const gr=x.createRadialGradient(X,Y,0,X,Y,r);gr.addColorStop(0,`rgba(${c},${a})`);gr.addColorStop(1,`rgba(${c},0)`);x.fillStyle=gr;x.fillRect(X-r,Y-r,r*2,r*2)};
// panel 1 timeout knight
{const ox=210;if(u<.3){ME('knight',ox,S);const n=3-Math.floor(u/.1);TX(n,ox,GY-255,'#bff4ff',44);if(Math.floor(f/2)%2){x.save();x.globalCompositeOperation='lighter';GL(ox,GY-66*S,50,'140,230,255',.9);x.restore()}}
 else if(u<.75){const v=(u-.3)/.45,cy=-v*110;ME('knight',ox,S,cy);x.save();x.globalCompositeOperation='lighter';for(let i=0;i<26;i++){const px=ox+(rnd(i+f*.37)-.5)*70*S/2.4*1.6,py=GY+cy*S-rnd(i*3+f)*60;ST(px,py,3+rnd(i)*5,`rgba(${i%3?'140,230,255':'255,225,140'},${.9*rnd(i+5)})`)}GL(ox,GY+cy*S,90,'140,230,255',.45);x.restore();PL(ox,-60*(1-v),Math.min(1,v*1.6))}
 else{const v=(u-.75)/.25;PL(ox,0,1);x.save();x.globalCompositeOperation='lighter';x.globalAlpha=1-v;GL(ox,GY-120,40,'255,230,160',.8);x.beginPath();x.arc(ox,GY-125,14,0,7);x.arc(ox+5,GY-129,12,0,7,true);x.fillStyle='rgba(255,240,200,.9)';x.fill('evenodd');for(let i=0;i<10;i++)ST(ox+(rnd(i)-.5)*120,GY-150-v*120-rnd(i+2)*80,3+rnd(i)*4,'rgba(170,230,255,.8)');x.restore()}
 TX('⏳ หมดเวลา · กลับคืนสู่จันทรา',ox,40,'#ffe9a8',22)}
// panel 2 destroyed strider
{const ox=630;if(u<.3){const sh=(rnd(f)-.5)*8;ME('strider',ox,S*.92,null,1,sh,0);x.save();x.globalCompositeOperation='lighter';if(f%2)GL(ox,GY-140,120,'255,40,30',.35);for(let i=0;i<8;i++){const a=rnd(i+f)*6.28,r=30+rnd(i*2+f)*70;ST(ox+Math.cos(a)*r,GY-130+Math.sin(a)*r,3+rnd(i)*4,'rgba(255,190,80,.95)')}x.restore();for(let i=0;i<4;i++){const k=((u/.3)+i/4)%1;x.fillStyle=`rgba(50,48,52,${.6*(1-k)})`;x.beginPath();x.arc(ox-40+i*25,GY-200-k*80,10+k*20,0,7);x.fill()}TX('⚠',ox,GY-275,'#ff5040',40,f%2?1:.4)}
 else{const v=(u-.3)/.7;if(v<.35){const e=v/.35;x.save();x.globalCompositeOperation='lighter';GL(ox,GY-130,60+e*260,'255,170,60',.9*(1-e));x.strokeStyle=`rgba(255,230,160,${1-e})`;x.lineWidth=8*(1-e)+1;x.beginPath();x.arc(ox,GY-130,30+e*200,0,7);x.stroke();x.restore()}
  for(let i=0;i<14;i++){const a=rnd(i)*6.28,sp=120+rnd(i+1)*160,tt=v*1.4,px=ox+Math.cos(a)*sp*tt,py=GY-130+Math.sin(a)*sp*tt*.6+300*tt*tt;if(py>GY+10)continue;x.save();x.globalAlpha=Math.max(0,1-v*1.2);x.translate(px,py);x.rotate(tt*8*(rnd(i+3)-.5));x.fillStyle=i%3?'#5e6e40':'#34362f';x.strokeStyle='#1a1a1a';x.lineWidth=2;x.fillRect(-8,-5,16,10);x.strokeRect(-8,-5,16,10);x.restore()}
  const jt=Math.min(1,v/.55),py=-140*Math.sin(jt*Math.PI)*(1-jt*.15),px=ox+jt*60;const blink=v>.55&&Math.floor(f/2)%2;PL(px,v<.55?py-40*(1-jt):0,blink?.35:1);if(v>.55){x.save();x.globalCompositeOperation='lighter';GL(px,GY-55,60,'255,230,150',.35);x.restore();TX('🛡 อมตะ 2 วิ',px,GY-150,'#ffd86a',20)}}
 TX('💥 หุ่นพัง · ดีดตัวฉุกเฉิน',ox,40,'#ffe9a8',22)}
// panel 3 dismiss rig
{const ox=1050;if(u<.25){ME('rig',ox,S*.92)}
 else if(u<.45){const v=(u-.25)/.2;x.save();x.translate(0,0);ME('rig',ox,S*.92,null,1,0,0);x.restore();x.save();x.globalCompositeOperation='lighter';GL(ox,GY-76*S*.92,70*v,'200,240,255',.9*v);x.restore();TX('กดลง',ox,GY-260,'#bfe8ff',22,1)}
 else{const v=(u-.45)/.55;x.save();x.globalAlpha=Math.max(0,1-v*1.6);ME('rig',ox,S*.92,null,Math.max(0,1-v*1.6),0,v*14);x.restore();x.save();x.globalCompositeOperation='lighter';for(let i=0;i<20;i++){const L=(v*1.2+rnd(i))%1;ST(ox+(rnd(i+7)-.5)*160,GY-40-L*260,2+rnd(i)*5,`rgba(255,235,160,${(1-L)*Math.max(0,1-v)})`)}x.restore();
  const jt=Math.min(1,v/.5),px=ox+jt*85,py=-(76*S*.92)*(1-jt)-60*Math.sin(jt*Math.PI);PL(px,jt<1?py:0,1);if(v>.45)TX('+½ แกนจันทรา',ox+85,GY-150-(v-.45)*80,'#ffd86a',22,Math.min(1,(1-v)*3))}
 TX('🚪 กดลงเอง · ปลดผนึก',ox,40,'#ffe9a8',22)}
x.fillStyle='rgba(255,255,255,.08)';x.fillRect(419,0,2,440);x.fillRect(839,0,2,440);g=pg};
