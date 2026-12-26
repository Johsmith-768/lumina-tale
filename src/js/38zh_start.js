/* ===== v0.9.988 start screens: title (moonlit night), new character (dawn), choose character (moon gate), lobby (evening town).
   The scene of a screen is painted once on #sxCv (sxScene), characters and petals live on #sxFx (sxLive, called by drawSlots).
   Everything is laid out in design pixels: SX.w x SX.h (at least 360 x 600), scale SX.k; the sections get the same scale (sxFit). ===== */
const SX={k:1,w:360,h:648,cw:360,key:'',ih:0,q:2,L:null};let W4=360,H4=648,sxMenu=false,sxTab='hs';
const sxTyping=()=>{const a=document.activeElement;return!!(a&&/^(INPUT|TEXTAREA)$/.test(a.tagName)&&a.type!=='hidden'&&$('#start').contains(a))};
function sxFit(){if($('#start').hidden)return;const iw=innerWidth,ih=innerHeight;if(sxTyping()&&ih<SX.ih){sxKb();return}
 const k=Math.max(.45,Math.min(1.7,iw/360,ih/600));SX.k=k;SX.w=iw/k;SX.h=ih/k;SX.ih=ih;SX.cw=Math.min(SX.w,400);const x=(iw-SX.cw*k)/2;
 for(const s of document.querySelectorAll('#start .sx')){s.style.width=SX.cw+'px';s.style.height=SX.h+'px';s.style.transform=`translate(${x}px,0) scale(${k})`;s.style.top='0'}
 SX.q=k*Math.min(devicePixelRatio||1,GFX===0?1.5:3);SX.key='';sxKb()}
/* the phone keyboard covers the lower half: lift the screen so the box being typed in stays visible */
function sxKb(){const S=document.querySelector('#start .sx:not([hidden])');if(!S)return;$('#start').scrollTop=0;if(!sxTyping()){S.style.top='0';return}const a=document.activeElement;S.style.top='0';const vh=window.visualViewport?visualViewport.height:innerHeight,o=a.getBoundingClientRect().bottom+18-vh;S.style.top=o>0?-o+'px':'0'}
addEventListener('resize',()=>sxFit());if(window.visualViewport)visualViewport.addEventListener('resize',sxKb);
$('#start').addEventListener('focusin',()=>setTimeout(sxKb,60));$('#start').addEventListener('focusout',()=>setTimeout(()=>{if(!sxTyping())sxFit()},120));
const at4=(x,y,s,fn,sx)=>{g.save();g.translate(x,y);g.scale(s*(sx||1),s);try{fn()}finally{g.restore()}};
const lg4=(x0,y0,x1,y1,...c)=>{const q=g.createLinearGradient(x0,y0,x1,y1);c.forEach((k,i)=>Array.isArray(k)?q.addColorStop(k[0],k[1]):q.addColorStop(i/(c.length-1),k));return q};
const glow4=(x,y,r,c,a)=>{g.save();g.globalCompositeOperation='lighter';g.globalAlpha=a==null?1:a;const q=g.createRadialGradient(x,y,0,x,y,r);q.addColorStop(0,`rgba(${c},.9)`);q.addColorStop(.35,`rgba(${c},.35)`);q.addColorStop(1,`rgba(${c},0)`);g.fillStyle=q;g.fillRect(x-r,y-r,r*2,r*2);g.restore()};
const sky4=(...c)=>{g.fillStyle=lg4(0,0,0,H4,...c);g.fillRect(0,0,W4,H4)};
const rnd4=s=>()=>(s=(s*16807)%2147483647)/2147483647;
const stars4=(n,y1,seed)=>{const r=rnd4(seed||7);for(let i=0;i<n;i++){const x=r()*W4,y=r()*y1,z=.4+r()*.9;g.globalAlpha=(.35+r()*.65)*(1-y/y1*.7);g.fillStyle='#fff';if(i%13===0){g.fillRect(x-z*3.4,y-.35,z*6.8,.7);g.fillRect(x-.35,y-z*3.4,.7,z*6.8)}g.beginPath();g.arc(x,y,z,0,7);g.fill()}g.globalAlpha=1};
const cloud4=(x,y,s,c0,c1,a)=>{g.save();g.globalAlpha=a==null?1:a;g.translate(x,y);g.scale(s,s);g.fillStyle=lg4(0,-26,0,16,c0,c1);g.beginPath();g.moveTo(-58,12);g.bezierCurveTo(-74,10,-68,-8,-48,-6);g.bezierCurveTo(-46,-26,-18,-30,-10,-14);g.bezierCurveTo(-2,-32,28,-28,28,-10);g.bezierCurveTo(44,-18,62,-6,54,4);g.bezierCurveTo(68,8,60,14,50,12);g.closePath();g.fill();g.restore()};
const hill4=(pts,c0,c1,y0,y1)=>{g.fillStyle=lg4(0,y0,0,y1,c0,c1);g.beginPath();g.moveTo(-5,H4+5);g.lineTo(-5,pts[0]);const n=pts.length-1;for(let i=0;i<n;i++){const x0=i/n*(W4+10)-5,x1=(i+1)/n*(W4+10)-5;g.bezierCurveTo((x0+x1)/2,pts[i],(x0+x1)/2,pts[i+1],x1,pts[i+1])}g.lineTo(W4+5,H4+5);g.fill()};
const moon4=(x,y,r)=>{glow4(x,y,r*2.4,'255,236,190',.5);g.fillStyle=(()=>{const q=g.createRadialGradient(x-r*.3,y-r*.3,r*.1,x,y,r);q.addColorStop(0,'#fffdf0');q.addColorStop(.7,'#fdeec0');q.addColorStop(1,'#f1d592');return q})();g.beginPath();g.arc(x,y,r,0,7);g.fill();for(const[a,b,z]of[[-.3,-.1,.2],[.25,.3,.14],[.3,-.35,.11],[-.1,.45,.1],[-.5,.3,.08]]){g.fillStyle='rgba(214,176,110,.28)';g.beginPath();g.arc(x+a*r,y+b*r,z*r,0,7);g.fill()}};
const pr4=(k,v,x,y,s,f)=>at4(x,y,s,()=>SCART[k][v||0](0),f?-1:1);
const sh4=(x,y,s)=>{g.fillStyle='rgba(14,10,40,.32)';g.beginPath();g.ellipse(x,y+1,15*s,4.4*s,0,0,7);g.fill()};
const ch4=(c,x,y,s,o,t,f)=>{sh4(x,y,s);at4(x,y,s,()=>drawChar(c,Object.assign({f:f||1,wk:t/300,mv:false,hair:HAIR[0],hs:1},o||{}),t))};
const shop4=(k,x,y,s)=>at4(x,y,s,()=>{SHM=0;SHD[k][0](700);SHD[k][1]&&SHD[k][1](700)});
const tp4=(p,x,y,s)=>at4(x,y,s,()=>tpDraw(Object.assign({x:0,y:0},p)));
/* marble moon gate used behind the hero */
const gate4=(x,y,R,cin)=>{g.save();g.translate(x,y);g.fillStyle=lg4(0,-R,0,R,...cin);g.beginPath();g.arc(0,0,R,0,7);g.fill();g.save();g.beginPath();g.arc(0,0,R,0,7);g.clip();const r=rnd4(11);for(let i=0;i<46;i++){g.globalAlpha=.3+r()*.7;g.fillStyle='#fff';const z=.4+r()*1.1;g.beginPath();g.arc((r()-.5)*2*R,(r()-.62)*2*R,z,0,7);g.fill()}g.globalAlpha=1;g.restore();
 const w=R*.17;g.beginPath();g.arc(0,0,R+w,0,7);g.arc(0,0,R,0,7,true);g.fillStyle=lg4(-R,-R,R,R,'#ffffff','#e4e7f8','#9aa0cf');g.fill('evenodd');g.strokeStyle='rgba(98,104,150,.5)';g.lineWidth=.9;for(let i=0;i<28;i++){const a=i/28*6.2832;g.beginPath();g.moveTo(Math.cos(a)*(R+2),Math.sin(a)*(R+2));g.lineTo(Math.cos(a)*(R+w-2),Math.sin(a)*(R+w-2));g.stroke()}
 for(const[q,l,c]of[[R+1.6,3.6,'#a9742a'],[R+1.6,2,'#ffe39a'],[R+w-3,1.4,'#e2ae48']]){g.beginPath();g.arc(0,0,q,0,7);g.lineWidth=l;g.strokeStyle=c;g.stroke()}g.beginPath();g.arc(0,0,R+w,0,7);g.lineWidth=1.5;g.strokeStyle='#2b2a4a';g.stroke();g.restore()};
const rose4=(x,y,r,c)=>{g.fillStyle=c;g.beginPath();g.arc(x,y,r,0,7);g.fill();g.strokeStyle='rgba(120,20,60,.4)';g.lineWidth=r*.2;g.beginPath();g.arc(x,y,r*.55,.4,4.6);g.stroke();g.beginPath();g.arc(x+r*.1,y,r*.24,2,6.6);g.stroke();g.fillStyle='rgba(255,255,255,.6)';g.beginPath();g.ellipse(x-r*.36,y-r*.4,r*.26,r*.18,0,0,7);g.fill()};
const vine4=(x,y,R,a0,a1,n)=>{const L=[];for(let i=0;i<n;i++){const a=a0+(a1-a0)*i/(n-1);L.push([x+Math.cos(a)*(R+(i%2?3:-3)),y+Math.sin(a)*(R+(i%2?3:-3)),i])}for(const[a,b,i]of L)for(const k of[-1,1,2.6]){g.save();g.translate(a,b);g.rotate(k+i);g.fillStyle='#4f9a56';g.strokeStyle='#24452f';g.lineWidth=.9;g.beginPath();g.moveTo(0,0);g.quadraticCurveTo(5,-7,0,-15);g.quadraticCurveTo(-5,-7,0,0);g.fill();g.stroke();g.restore()}for(const[a,b,i]of L)rose4(a,b,i%3?6.4:8,['#ff8fb0','#ffd0de','#ffffff','#f7668f'][i%4])};
/* a tree under the night sky */
const ntr4=(x,y,s,f,k)=>{const q=Math.abs(g.getTransform().a),w=150*s,h=150*s,o=document.createElement('canvas');o.width=Math.ceil(w*q);o.height=Math.ceil(h*q);const G=g;g=o.getContext('2d');g.setTransform(q,0,0,q,0,0);pr4(k||'tree',0,w/2,h*.86,s,f);g.globalCompositeOperation='source-atop';g.fillStyle='rgba(34,30,104,.5)';g.fillRect(0,0,w,h);g=G;g.drawImage(o,x-w/2,y-h*.86,w,h)};
/* round marble stage */
const dais4=(x,y,w,n)=>{for(let i=n-1;i>=0;i--){const a=w*(1-i*0+i*.13),b=a*.235,yy=y+i*11;g.fillStyle='rgba(20,16,50,.22)';if(i===n-1){g.beginPath();g.ellipse(x,yy+15,a*1.06,b*1.08,0,0,7);g.fill()}g.beginPath();g.ellipse(x,yy+10,a,b,0,0,Math.PI);g.lineTo(x-a,yy);g.ellipse(x,yy,a,b,0,Math.PI,0,true);g.closePath();g.fillStyle=lg4(x-a,0,x+a,0,'#dfe2f5','#ffffff','#aab0d8');g.fill();g.lineWidth=1.3;g.strokeStyle='#2b2a4a';g.stroke();g.beginPath();g.ellipse(x,yy,a,b,0,0,7);g.fillStyle=lg4(x-a,yy-b,x+a,yy+b,'#ffffff','#eef0fb','#c9cde9');g.fill();g.lineWidth=.8;g.strokeStyle='rgba(98,104,150,.6)';g.stroke();g.beginPath();g.ellipse(x,yy+6.4,a,b,0,.06,Math.PI-.06);g.lineWidth=2.4;g.strokeStyle='#b27a2a';g.stroke();g.lineWidth=1.1;g.strokeStyle='#ffe39a';g.stroke()}
 g.beginPath();g.ellipse(x,y,w*.72,w*.72*.235,0,0,7);g.lineWidth=1.6;g.strokeStyle='#e2ae48';g.stroke()};

/* where things stand on each screen */
function sxLay(){const h=SX.h,cx=SX.w/2,up=Math.max(0,h-648);return{
 title:()=>{const s=1.06*Math.min(1.32,1+up/648*.8),y=h-174-up*.1;return{cx,sy:y,ss:s,my:y-192*s/1.06,mr:100*s/1.06,hy:h-120-up*.06,logo:Math.max(26,Math.min(42+up*.2,y-292*s/1.06-167))}},
 sel:()=>{const dy=h-268,R=Math.min(150,(dy-58)/2.55,SX.cw/2-30);return{cx,dy,R,gy:dy-R*1.16,s:3.7*R/124}},
 new:()=>{const dy=h-362,f=Math.min(1.35,dy/286);return{cx,dy,s:2.75*f,f}},
 lobby:()=>{const sh=Math.min(312+up*.35,h*.482);return{cx,sh,f:Math.min(1.25,sh/312)}}}}
const SXH=[['rg',{hair:HAIR[1],hs:3},-128,-18,1.18,1],['wl',{hair:HAIR[2],hs:2},-68,-6,1.18,1],['rk',{hair:HAIR[0],hs:0},0,0,1.3,1],['ab',{hair:HAIR[7],hs:1},68,-6,1.18,-1],['sc',{hair:HAIR[5],hs:4},128,-18,1.18,-1]];
const SXS={
title(P){const{cx,sy,ss,my,mr}=P,w=W4,h=H4;sky4('#0f1138','#232463',[.5,'#4b3f94'],[.72,'#a86aa8'],[1,'#f0a98c']);stars4(170,h*.62);glow4(cx,104,190,'120,140,255',.5);moon4(cx,my,mr);
 cloud4(cx-128,my+40,1.15,'rgba(210,190,255,.8)','rgba(150,120,210,.25)',.75);cloud4(cx+138,my+4,1,'rgba(225,205,255,.8)','rgba(150,120,210,.2)',.7);cloud4(cx+120,my+90,.8,'#e9c4e6','rgba(190,120,190,.2)',.7);
 const b=sy-474;hill4([420,404,424,410,428,402,418].map(v=>v+b),'#5d4a9c','#3c3274',400+b,520+b);const r=rnd4(5);for(let i=0;i<46;i++)glow4(r()*w,436+b+r()*34,4+r()*3,'255,200,110',.8);
 hill4([470,452,470,486,474,454,472].map(v=>v+b),'#3f3a7c','#2a2458',450+b,560+b);for(let x=cx-162,i=0;x>-60;x-=62,i++)ntr4(x,490+b-(i%2)*10,i%2?.8:1.05,i%2);for(let x=cx+164,i=0;x<w+60;x+=62,i++)ntr4(x,488+b-(i%2)*10,i%2?.8:1.1,!(i%2));ntr4(cx-118,480+b,.8,1);ntr4(cx+120,478+b,.8,0);
 hill4([500,484,472,468,472,486,502].map(v=>v+b),'#356a5c','#152a3a',470+b,620+b);g.fillStyle='rgba(16,40,50,.4)';g.beginPath();g.ellipse(cx,sy+14,116*ss/1.06,16,0,0,7);g.fill();
 at4(cx,sy,ss,()=>{LSTAT.rim(700,false);LSTAT.all(700,false,31)});for(const[x,y,s]of[[-164,P.hy+18,.9],[164,P.hy+22,.95]])ntr4(cx+x,y,s,0,'bush');
 g.fillStyle=lg4(0,h-90,0,h,'rgba(18,14,50,0)','rgba(18,14,50,.75)');g.fillRect(0,h-90,w,90)},
new(P){const{cx,dy,f}=P,w=W4,b=dy-286;sky4('#8fb8f0','#c9d4fb',[.4,'#ffe2e4'],[.6,'#ffd7b0'],[1,'#ffd7b0']);glow4(cx,dy-46,230,'255,246,214',.9);
 cloud4(cx-120,96,1,'#ffffff','rgba(255,225,235,.6)',.95);cloud4(cx+126,142,1.15,'#ffffff','rgba(255,225,235,.6)',.95);cloud4(cx-160,232+b,.8,'#fff','rgba(255,220,220,.5)',.8);
 hill4([270,256,272,260,276,258,268].map(v=>v+b),'#b9b4e6','#a4c6d8',256+b,340+b);hill4([304,290,306,312,304,288,302].map(v=>v+b),'#a9d6a4','#6fb27e',288+b,420+b);
 for(let x=cx-158;x>-60;x-=80)pr4('tree',0,x,dy+28,.8,0);for(let x=cx+158;x<w+60;x+=80)pr4('tree',0,x,dy+26,.85,1);
 const q=g.getTransform().a,o=document.createElement('canvas');o.width=g.canvas.width;o.height=g.canvas.height;const G=g;g=o.getContext('2d');g.setTransform(q,0,0,q,0,0);[['sw',-142,-40],['mg',-84,-60],['ac',84,-60],['th',142,-40]].forEach(([c,x,y])=>at4(cx+x*Math.min(1.1,f),dy+y*f,1.3*Math.min(1.15,f),()=>drawChar(c,{f:x<0?1:-1,wk:3,mv:false,hair:HAIR[1],hs:2},1400000)));g.globalCompositeOperation='source-atop';g.fillStyle='rgba(140,140,220,.55)';g.fillRect(0,0,W4,H4);g=G;g.save();g.globalAlpha=.62;g.setTransform(1,0,0,1,0,0);g.drawImage(o,0,0);g.restore();
 dais4(cx,dy,84*Math.min(1.2,f),2);glow4(cx,dy-86,120,'255,240,190',.55)},
sel(P){const{cx,dy,R,gy}=P,w=W4,h=H4,b=dy-380,z=R/124;sky4('#11133e','#23235f',[.55,'#3c3580'],[.8,'#2f4a6a'],[1,'#1c2f45']);stars4(150,h*.65,17);cloud4(cx-140,120,1.1,'rgba(170,160,240,.5)','rgba(110,100,190,.1)',.7);cloud4(cx+150,96,1,'rgba(170,160,240,.5)','rgba(110,100,190,.1)',.7);
 hill4([372,360,376,366,380,362,370].map(v=>v+b),'#34336f','#232a55',360+b,460+b);for(let x=cx-168;x>-60;x-=84)ntr4(x,412+b,1.15,0);for(let x=cx+168;x<w+60;x+=84)ntr4(x,412+b,1.15,1);hill4([414,404,398,396,398,404,416].map(v=>v+b),'#2f6058','#1a3040',396+b,648+b);
 gate4(cx,gy,R,['#262a72','#5a55a8','#8f7cc8']);g.save();g.beginPath();g.arc(cx,gy,R,0,7);g.clip();moon4(cx+46*z,gy-60*z,26*z);cloud4(cx-60*z,gy+64*z,1.1,'rgba(230,215,255,.75)','rgba(170,150,220,.1)',.8);cloud4(cx+66*z,gy+86*z,1.1,'rgba(230,215,255,.75)','rgba(170,150,220,.1)',.8);g.restore();
 vine4(cx,gy,R*1.097,2.45,3.75,9);vine4(cx,gy,R*1.097,-.62,.7,9);dais4(cx,dy,112*Math.min(1.15,z),2);glow4(cx,dy-92*z,150,'255,232,170',.4);for(const x of[-146,146]){tp4({k:'lamp'},cx+x,dy+58,1.05);glow4(cx+x,dy-14,52,'255,190,100',.6)}},
lobby(P){const{cx,sh,f}=P,w=W4,h=H4;g.fillStyle=lg4(0,0,0,sh,'#2c2a6e',[.5,'#7a4f9a'],'#e08a86');g.fillRect(0,0,w,h);const o=g.createLinearGradient(0,0,0,sh);stars4(40,sh*.3,5);const X=x=>cx+x*f,Y=y=>sh-(312-y)*f;
 g.fillStyle=lg4(0,Y(60),0,Y(230),'rgba(255,180,140,0)','rgba(255,206,146,1)');g.fillRect(0,Y(60),w,h);glow4(cx,Y(190),200*f,'255,214,150',.6);cloud4(X(-110),Y(66),.9,'rgba(255,200,200,.8)','rgba(200,120,160,.2)',.8);cloud4(X(120),Y(92),1,'rgba(255,200,200,.8)','rgba(200,120,160,.2)',.8);
 hill4([176,164,178,170,182,166,176].map(Y),'#8a5f9c','#b07a86',Y(160),Y(230));if(w>400*f)for(let i=1;i<9;i++)for(const s of[-1,1])pr4('tree',0,X(s*(172+i*64)),Y(222),1.05*f,s>0);tp4({k:'tower'},X(-156),Y(226),.92*f);tp4({k:'tower'},X(156),Y(226),.92*f);g.fillStyle=lg4(0,Y(206),0,h,'#e6bd84','#b98552');g.fillRect(0,Y(210),w,h);
 shop4('shop',X(-88),Y(226),.84*f);shop4('mkt',X(88),Y(226),.84*f);at4(cx,Y(216),.6*f,()=>{LSTAT.rim(700,false);LSTAT.all(700,false,31)});
 at4(cx,Y(0),f,()=>{g.strokeStyle='#5a3a3a';g.lineWidth=1.2;g.beginPath();g.moveTo(-156,116);g.quadraticCurveTo(-80,150,0,98);g.quadraticCurveTo(82,150,156,116);g.stroke();for(let i=1;i<14;i++){const u=i/14,s=u<.5?u*2:u*2-1,y=u<.5?(1-s)*(1-s)*116+2*(1-s)*s*150+s*s*98:(1-s)*(1-s)*98+2*(1-s)*s*150+s*s*116,x=312*u-156;glow4(x,y+5,11,'255,200,110',.8);g.fillStyle=['#ffe08a','#ff9ab8','#9ad8ff'][i%3];g.beginPath();g.ellipse(x,y+5,3,4,0,0,7);g.fill()}})}};
/* paint the scene of the open screen once; again only after a change of size */
function sxScene(){const key=sxScr+'|'+SX.w.toFixed(1)+'|'+SX.h.toFixed(1)+'|'+SX.q.toFixed(2);if(SX.key===key)return;SX.key=key;const c=$('#sxCv'),f=$('#sxFx'),q=SX.q;c.width=Math.ceil(SX.w*q);c.height=Math.ceil(SX.h*q);f.width=c.width;f.height=c.height;W4=SX.w;H4=SX.h;const o=g;g=c.getContext('2d');g.setTransform(q,0,0,q,0,0);try{SXS[sxScr](SX.L=sxLay()[sxScr]())}catch(e){console.warn('start scene',e)}finally{g=o;SHM=0}
 const L=SX.L;if(sxScr==='title')$('#sxLogo').style.top=L.logo+'px',$('#sxSub').style.top=L.logo+139+'px';if(sxScr==='sel')for(const b of document.querySelectorAll('.xar'))b.style.top=L.gy+10+'px';if(sxScr==='lobby')$('#lbSh').style.height=SX.h-L.sh+'px'}
const lookO=lk=>({hair:lk.hair,hs:lk.hs,wr:lk.wr,wt:lk.wt,hv:lk.hv,ey:lk.ey,gy:lk.gy,mo:lk.mo,sd:lk.sd,we:lk.we,ar:lk.ar,ws:lk.ws,ax:lk.ax,skn:lk.skn});
/* a small head-and-shoulders picture for a button */
function sxPor(cv,c,o,w,h,x,y,s){const q=Math.min(4,SX.q*1.05);cv.width=Math.ceil(w*q);cv.height=Math.ceil(h*q);const G=g;g=cv.getContext('2d');g.setTransform(q,0,0,q,0,0);try{at4(x,y,s,()=>drawChar(c,Object.assign({f:1,wk:3,mv:false},o),1400000))}catch(e){}finally{g=G}}
function sxTag(s,x,y){g.font='500 11.5px Mitr,sans-serif';g.textAlign='center';g.lineJoin='round';g.lineWidth=3.4;g.strokeStyle='rgba(58,28,48,.9)';g.strokeText(s,x,y);g.fillStyle='#fff';g.fillText(s,x,y)}
function sxPet(t,n,y0,y1){const r=rnd4(9),C=['#ffb3cd','#fff0a8','#ffffff','#cbb4ff'],H=y1-y0;for(let i=0;i<n;i++){const v=.012+r()*.014,x=(r()*W4+Math.sin(t/1700+i)*16+t*.006)%(W4+20)-10,y=y0+(r()*H+t*v)%H,s=.6+r()*.9,e=Math.min(1,(y-y0)/40,(y1-y)/40);g.save();g.translate(x,y);g.rotate(t/1400+i);g.globalAlpha=.85*Math.max(0,e);g.fillStyle=C[i%4];g.beginPath();g.ellipse(0,0,4.2*s,2*s,0,0,7);g.fill();g.restore()}}
/* the living part: heroes, my character, people in the lobby, petals */
function sxLive(t){const c=$('#sxFx'),x=c.getContext('2d'),q=SX.q,P=SX.L;if(!P)return;x.setTransform(1,0,0,1,0,0);x.clearRect(0,0,c.width,c.height);x.setTransform(q,0,0,q,0,0);g=x;const cx=P.cx,N=GFX>0?1:0;
 if(sxScr==='title'){for(const[k,o,dx,dy,s,f]of SXH)ch4(k,cx+dx,P.hy+dy,s,o,t+dx*9,f);if(N)sxPet(t,16,P.my-60,P.hy+20)}
 else if(sxScr==='sel'){const lk=looks[selSlot];if(lk)ch4(lk.c,cx,P.dy+1,P.s,Object.assign(lookO(lk),{atkA:Math.floor(t/2400)*2400}),t);if(N)sxPet(t,10,P.gy-60,P.dy+30)}
 else if(sxScr==='new'){ch4('nv',cx,P.dy+2,P.s,{hair:HAIR[hr],hs:hsel},t);if(N)sxPet(t,12,70,P.dy+50)}
 else if(sxScr==='lobby'){const s=lbChar(),f=P.f,Y=y=>P.sh-(312-y)*f;let i=0;for(const p of globPeers.values()){if(p.st===1||i>1)continue;const d=i?1:-1;i++;const nm=clip(p.n,14);ch4(CLS[p.c]?p.c:'nv',cx+d*118*f,Y(284),1.1*f,{hair:HAIR[lbHash(nm).charCodeAt(0)%HAIR.length],hs:nm.length%5},t+i*700,-d);sxTag(nm,cx+d*118*f,Y(284)+13)}
  if(s){const lk=lookOf(s)||{c:s.c,hair:HAIR[s.hr|0],hs:s.hs|0};ch4(lk.c,cx,Y(288),1.18*f,lookO(lk),t);sxTag(clip(s.n,14),cx,Y(288)+16)}}
 g=main}
