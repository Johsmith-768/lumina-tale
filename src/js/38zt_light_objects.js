/* ===== v0.9.9930 lighter objects: small things that were drawn stroke by stroke in every frame are now ready pictures.
   Shapes, colours and movement stay the same; when a picture is not ready yet the old drawing is used for that frame. ===== */
/* round glow: one picture per colour, made the second time a colour is asked for (rainbow colours change all the time and never fill the store) */
const GLPC=new Map(),GLPQ=new Set();
{const F0=cGlow;cGlow=(x,y,r,rgb,a)=>{if(g!==main)return F0(x,y,r,rgb,a);let c=GLPC.get(rgb);if(!c){if(!GLPQ.has(rgb)||GLPC.size>=48){if(GLPQ.size>400)GLPQ.clear();GLPQ.add(rgb);return F0(x,y,r,rgb,a)}
  c=document.createElement('canvas');c.width=c.height=128;const q=c.getContext('2d'),w=q.createRadialGradient(64,64,0,64,64,64);w.addColorStop(0,`rgba(${rgb},1)`);w.addColorStop(1,`rgba(${rgb},0)`);q.fillStyle=w;q.fillRect(0,0,128,128);GLPC.set(rgb,c)}
 const A=g.globalAlpha;g.globalAlpha=A*Math.min(1,Math.max(0,a||.7));g.drawImage(c,x-r,y-r,r*2,r*2);g.globalAlpha=A}}
/* speech bubbles and the round "!" marks: one picture per text */
const BBC=new Map();
function bbPic(key,w,h,ox,oy,draw){const S=Math.min(3,Math.ceil(DPS*Z*2-.02)/2),k=key+'@'+S;let c=BBC.get(k);if(c)return c;if(BBC.size>=80)BBC.delete(BBC.keys().next().value);c=document.createElement('canvas');c.width=Math.ceil(w*S);c.height=Math.ceil(h*S);const og=g;g=c.getContext('2d');g.setTransform(S,0,0,S,ox*S,oy*S);try{draw()}finally{g=og}BBC.set(k,c);return c}
{const B1=bubble,B2=bubble2,E0=emote;
 bubble=(s,x,y)=>{if(g!==main)return B1(s,x,y);g.drawImage(bbPic('b'+s,200,34,100,26,()=>B1(s,0,0)),x-100,y-26,200,34)};
 bubble2=(s,x,y)=>{if(g!==main)return B2(s,x,y);g.drawImage(bbPic('c'+s,200,50,100,42,()=>B2(s,0,0)),x-100,y-42,200,50)};
 emote=(s,x,y,p)=>{s=String(s);if(g!==main||s.length>4)return E0(s,x,y,p);const c=bbPic('e'+s,72,42,36,18,()=>E0(s,0,0,1)),k=p<.15?.6+p/.15*.4:1;g.drawImage(c,x-36*k,y-18*k,72*k,42*k)}}
/* torch flames: the shape never changes, only its height */
{const F0=tpFlame;tpFlame=(x,y,s,t,ph)=>{const e=g===main&&tsBake('tpflame',-12,-36,24,38,()=>F0(0,0,1,0,0));if(!e)return F0(x,y,s,t,ph);const f=(1+.12*Math.sin(t/90+ph)+.08*Math.sin(t/37+ph*2));g.drawImage(e.c,x+e.x*s,y+e.y*s*f,e.w*s,e.h*s*f)}}
/* moving parts of the shops */
{const L0={...TSL},sp=(e,x,y,a)=>{g.save();g.translate(x,y);g.rotate(a);tsImg(e,0,0);g.restore()},flat=(k,x,y,w,h,f)=>tsBake('tl_'+k,x,y,w,h,()=>{SHM=2;f()});
 TSL.craft=t=>{const a=flat('g1',-9,-9,18,18,()=>nGear(0,0,7,'#e8b84a',0)),b=flat('g2',-9,-9,18,18,()=>nGear(0,0,6,'#5ab0b8',0)),c=flat('g3',-9,-9,18,18,()=>nGear(0,0,6.4,'#d8784a',0));if(!a||!b||!c)return L0.craft(t);sp(a,-12,-15,t/2200);sp(b,1,-16.6,-t/1900+.3);sp(c,13,-14,t/2000)};
 TSL.stor=t=>{const w=flat('wheel',-26,-26,52,52,()=>{for(let i=0;i<4;i++){const a=i*1.5708;nL('#e8c05a',2.6,[[Math.cos(a)*11,Math.sin(a)*11,Math.cos(a)*20,Math.sin(a)*20]]);nC('#ffe9a0',Math.cos(a)*21,Math.sin(a)*21,2.7)}});if(!w)return L0.stor(t);sp(w,0,-31,Math.sin(t/1500)*.5);vcGlow(0,-31,30,'150,180,255',.22+.08*Math.sin(t/700))};
 TSL.heal=t=>{const p=flat('h1',-5,-5,10,10,()=>nHeart(0,0,.3,'#ffb0c8')),q=flat('h2',-5,-5,10,10,()=>nHeart(0,0,.3,'#b0ffe0'));if(!p||!q)return L0.heal(t);
  g.strokeStyle='rgba(255,255,255,.7)';g.lineWidth=1.3;for(let i=0;i<3;i++){const u=(t/2200+i/3)%1;g.globalAlpha=1-u;g.beginPath();g.ellipse(0,-13,8+u*28,2+u*7,0,0,3.1416);g.stroke()}g.globalAlpha=1;vcGlow(0,-50,32,'140,255,220',.32+.1*Math.sin(t/600));
  for(let i=0;i<5;i++){const u=(t/2400+i/5)%1,e=i%2?p:q,k=2/3;g.globalAlpha=(1-u)*.9;g.drawImage(e.c,-26+i*13+Math.sin(u*6+i)*3+e.x*k,-18-u*44+e.y*k,e.w*k,e.h*k)}g.globalAlpha=1};
 TSL.refine=t=>{const a=flat('f1',-44,-40,30,34,()=>nF('#ff7a2a',-41,-8.6,[-40,-24],[-36,-18],[-33,-36],[-28,-22],[-24,-33],[-20,-18],[-18,-24],[-17,-8.6])),b=flat('f2',-40,-30,24,24,()=>nF('#ffd84a',-37,-8.6,[-35,-17],[-31,-12],[-28,-25],[-24,-13],[-21,-17],[-20,-8.6])),c=flat('f3',-48,-10,38,8,()=>{cP(-46,-8,34,4,1);cF('#5a4a4a',-46,-8,-12,-4)});if(!a||!b||!c)return L0.refine(t);
  const f=.75+.25*Math.sin(t/130)+.08*Math.sin(t/57),put=(e,top)=>{const k=(top*f-8.6)/(top-8.6);g.drawImage(e.c,e.x,-8.6+(e.y+8.6)*k,e.w,e.h*k)};put(a,36);put(b,25);if(GFX>0){g.globalCompositeOperation='lighter';cGlow(-29,-20,34*f,'255,140,50',.55);g.globalCompositeOperation='source-over'}
  g.fillStyle='#e8e2ea';for(let i=0;i<3;i++){const u=(t/2600+i/3)%1;g.globalAlpha=(1-u)*.38;el(-36+Math.sin(u*5+i)*4+u*8,-136-u*30,5+u*8,4+u*6)}g.globalAlpha=1;tsImg(c,0,0)}}
/* stars in the moon gate and the two candle flames of the statue */
function stStar(x,y,r){const e=g===main&&tsBake('ststar',-9,-9,18,18,()=>MK.S(0,0,8,'#fffbe2',0));if(!e)return MK.S(x,y,r,'#fffbe2',0);const k=r/8;g.drawImage(e.c,x+e.x*k,y+e.y*k,e.w*k,e.h*k)}
function stCandle(x,y,t,done,live){const N=12,P=6.2832*160,i=Math.floor(t/P*N)%N,e=tsBake('lcan'+i,-84,-24,168,28,()=>{g.scale(LSK,LSK);LSTAT.all(i/N*P,done,8)});if(e)tsImg(e,x,y);else live(8)}
/* v0.9.9931: the small icons over the chosen monster: one picture per kind; the tap area (TGR) moves with it */
{const F0=tgIcons,TA=new Map();tgIcons=(T,ti,x,y)=>{if(g!==main)return F0(T,ti,x,y);const I=tgInfo(T),k='t'+ti+'|'+(I.el||'')+'|'+kTxt(I.k),c=bbPic(k,190,26,95,13,()=>{F0(T,ti,0,0);TA.set(k,TGR)}),a=TA.get(k);g.drawImage(c,x-95,y-13,190,26);if(a)TGR={x0:a.x0+x,x1:a.x1+x,y0:a.y0+y,y1:a.y1+y,ti}}}
