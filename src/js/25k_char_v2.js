/* ===== v0.9.935 character look v2: coloured inner lines + one dark edge around the whole figure, hair locks, new eyes, Lumi's own outfit.
   V2=1 only while a character is being drawn into the v2 layer (GFX>0): shade() uses hue-shifted shadows and lines in the part's own dark colour, OL strokes are softened by the layer's stroke hook.
   drawChar0 wrapper: draw into layer A at the exact device transform (no resampling), make a hard silhouette B (alpha^8, so glows leave no edge), stamp B around under A, blit once. CPU canvases (rcv sprites) get CPU layers.
   Eye shape is packed into hs: hs = hair style 0–4 + 5 × eye shape (0 round · 1 sharp · 2 gentle · 3 bright), so saves, network and old characters (round eyes) need nothing new.
   GFX 0: no layer, old outline and shading, but the new hair and eyes stay. ===== */
let V2=0,V2T=0;
const vHx=c=>{if(c[0]==='#')return hx3(c);const m=String(c).match(/[\d.]+/g);return m?m.slice(0,3).map(Number):[120,100,100]};
const vMix=(a,b,k)=>{const A=vHx(a),B=vHx(b);return`rgb(${A.map((v,i)=>Math.round(v+(B[i]-v)*k)).join(',')})`};
const vLine=c=>vMix(vMix(c,'#000000',.24),'#4a1f4e',.16);
const shadeV1=shade;
shade=function(col,x0,y0,x1,y1,lw){if(!V2||SHM)return shadeV1(col,x0,y0,x1,y1,lw);const gr=g.createLinearGradient(x0,y0,x1,y1);
 gr.addColorStop(0,vMix(col,'#fff4da',.42));gr.addColorStop(.42,col);const H=vHx(col),lum=H[0]*.3+H[1]*.59+H[2]*.11;gr.addColorStop(1,col==='#ffdcbf'?'#f0b198':lum>195?vMix(col,'#a698cc',.46):vMix(vMix(col,'#000',.2),'#4a2f86',.24));g.fillStyle=gr;g.fill();
 const xa=Math.min(x0,x1),xb=Math.max(x0,x1),ya=Math.min(y0,y1),yb=Math.max(y0,y1),rg=g.createLinearGradient(xb+1,ya-1,xa-1,yb+1);rg.addColorStop(0,'rgba(255,250,228,.75)');rg.addColorStop(.3,'rgba(255,250,228,0)');rg.addColorStop(.7,'rgba(60,30,110,0)');rg.addColorStop(1,col==='#ffdcbf'?'rgba(220,100,90,.22)':'rgba(60,30,110,.28)');g.save();g.clip();g.strokeStyle=rg;g.lineWidth=2.8;g.stroke();g.restore();
 if(lw!==0){g.lineWidth=(lw||1.3)*.72;g.strokeStyle=vLine(col);g.stroke()}};
/* hair */
const vClip=(p,f)=>{g.save();p();g.clip();f();g.restore()};
function vStr(L,col,w){g.strokeStyle=col;g.lineWidth=w;g.lineCap='round';g.beginPath();for(const s of L){g.moveTo(s[0],s[1]);g.quadraticCurveTo(s[2],s[3],s[4],s[5])}g.stroke()}
cHair=function(o,back){const hc=o.hair||'#3a2a20',hs=(o.hs|0)%5,ln=V2?vLine(hc):'rgba(38,26,40,.92)',dk=vMix(vMix(hc,'#000',.18),'#4a2f86',.14),lt=vMix(hc,'#fff0d0',.38),tip=vMix(hc,'#ffb48a',.22),t=V2T,mv=o.mv?1:0,sw=mv?Math.sin(+o.wk||0)*2.2:Math.sin(t/640)*.7;
 const fillH=(p,a,b,ya,yb)=>{p();const gr=g.createLinearGradient(0,ya,0,yb);gr.addColorStop(0,a);gr.addColorStop(.6,a);gr.addColorStop(1,b);g.fillStyle=gr;g.fill();g.strokeStyle=ln;g.lineWidth=V2?.85:1.1;g.stroke()};
 if(back){
  if(hs===1){const p=()=>{g.beginPath();g.moveTo(-11,-51);g.bezierCurveTo(-18,-44,-16,-32,-18-sw,-19);g.quadraticCurveTo(-14-sw,-20,-12.6-sw,-16);g.quadraticCurveTo(-9-sw*.8,-19,-7-sw*.6,-15);g.quadraticCurveTo(-3-sw*.5,-19,0-sw*.4,-15.6);g.quadraticCurveTo(4-sw*.5,-19,7-sw*.6,-15.4);g.quadraticCurveTo(10-sw*.7,-19,14-sw,-18);g.bezierCurveTo(16,-30,16,-44,11,-52);g.closePath()};fillH(p,dk,tip,-52,-15);vClip(p,()=>{vStr([[-13,-44,-15,-30,-13-sw,-18],[-9,-40,-11,-28,-8-sw,-16],[12,-42,13,-30,10-sw,-17],[7,-34,8,-26,5-sw,-16]],ln,.55);vStr([[-15,-42,-16.5,-32,-15.4-sw,-22]],lt,.9)})}
  if(hs===2){const s=sw*1.5,p=()=>{g.beginPath();g.moveTo(-8,-52);g.bezierCurveTo(-20,-56,-23+s*.4,-42,-20+s*.8,-32);g.bezierCurveTo(-19+s,-27,-22+s,-24,-22+s,-19);g.quadraticCurveTo(-17+s,-22,-15+s,-28);g.quadraticCurveTo(-14+s*.7,-24,-15.4+s,-21);g.quadraticCurveTo(-10.5+s*.6,-27,-11.6,-36);g.quadraticCurveTo(-9,-44,-6,-46);g.closePath()};fillH(p,dk,tip,-52,-19);vClip(p,()=>{vStr([[-10,-50,-19,-46,-17+s*.7,-28],[-8,-47,-15,-42,-14+s*.6,-27]],ln,.55);vStr([[-13,-51.5,-20.6,-48,-20+s*.4,-37]],lt,1)});cP(-11.6,-51.4,3.8,5.2,1.6);cF('#d8485a',-12,-51,-8,-46)}
  if(hs===4){const p=()=>{g.beginPath();g.arc(-5,-57,6.2,0,7)};fillH(p,dk,hc,-63,-51);vClip(p,()=>{vStr([[-11,-56,-6,-63,0,-58],[-10,-53,-4,-59,1,-55]],ln,.55);vStr([[-9,-58.6,-7,-62,-3.6,-61.6]],lt,1)});cP(-8.6,-52.8,8,2.4,1.1);cF('#e8c45a',-8,-53,-1,-50)}
  const b=()=>{g.beginPath();g.arc(0,-43,12.4,Math.PI*.86,Math.PI*2.14);g.quadraticCurveTo(13,-35,10.6,-31.6);g.quadraticCurveTo(8,-33.6,6,-32.4);g.lineTo(-6,-32.4);g.quadraticCurveTo(-8,-33.6,-11.6,-30.8);g.quadraticCurveTo(-13.4,-35,-12,-38);g.closePath()};fillH(b,dk,dk,-55,-31);
  if(hs===3){const p=()=>{g.beginPath();g.moveTo(-11,-37);g.quadraticCurveTo(-14,-39,-18-sw*.3,-38.6);g.quadraticCurveTo(-15.4,-42,-15,-44);g.quadraticCurveTo(-18,-46.4,-20-sw*.3,-50);g.quadraticCurveTo(-15.6,-50,-13,-51);g.quadraticCurveTo(-13.6,-56,-15,-60);g.quadraticCurveTo(-9,-58,-6,-55);g.lineTo(-2,-42);g.closePath()};fillH(p,dk,dk,-60,-37)}
  return}
 let p;
 if(hs===3)p=()=>{g.beginPath();g.moveTo(-12.8,-36.6);g.quadraticCurveTo(-14.6,-46,-11,-52);g.quadraticCurveTo(-11.4,-57,-13,-60.4);g.quadraticCurveTo(-7,-59,-4.4,-56.4);g.quadraticCurveTo(-3,-61,.4,-64.6);g.quadraticCurveTo(2,-60,4,-57);g.quadraticCurveTo(8,-60,12,-60.4);g.quadraticCurveTo(10.4,-56,10.8,-53);g.quadraticCurveTo(14,-52.6,16.4,-51.4);g.quadraticCurveTo(13,-47,12.8,-39.6);g.quadraticCurveTo(11.4,-44,8.8,-46.4);g.quadraticCurveTo(8.8,-43.6,7.4,-41.8);g.quadraticCurveTo(5.4,-45,4,-47.4);g.quadraticCurveTo(3.4,-44.6,1.6,-42.6);g.quadraticCurveTo(-.4,-45,-1.6,-47.4);g.quadraticCurveTo(-3,-44.4,-5.4,-42.4);g.quadraticCurveTo(-7,-44.6,-7.6,-46.4);g.quadraticCurveTo(-10,-42.4,-12.8,-36.6);g.closePath()};
 else p=()=>{g.beginPath();g.moveTo(-12.2,-34.4);g.quadraticCurveTo(-15.4,-49,-7.4,-54);g.quadraticCurveTo(-3,-56.8,2,-56.2);g.quadraticCurveTo(13.8,-55,13.2,-37.4);g.quadraticCurveTo(11.4,-42.6,9.4,-45.6);g.quadraticCurveTo(9,-43.4,7.8,-42);g.quadraticCurveTo(5.6,-44.8,4.6,-48);g.quadraticCurveTo(3.6,-44.4,1.2,-42.6);g.quadraticCurveTo(-.4,-45.4,-.6,-48.4);g.quadraticCurveTo(-2.6,-44.2,-6,-42.6);g.quadraticCurveTo(-6.8,-44.4,-6.8,-46.4);g.quadraticCurveTo(-9.4,-42,-9.4,-37.6);g.quadraticCurveTo(-10.4,-35.4,-12.2,-34.4);g.closePath()};
 fillH(p,vMix(hc,'#fff0d0',.1),dk,-57,-38);
 vClip(p,()=>{g.fillStyle='rgba(255,246,225,.16)';g.beginPath();g.ellipse(3,-55,11,5,0,0,7);g.fill();
  const sg=g.createLinearGradient(-10,0,11,0),lc=vHx(lt).join(',');sg.addColorStop(0,`rgba(${lc},0)`);sg.addColorStop(.3,`rgba(${lc},.95)`);sg.addColorStop(.62,`rgba(${lc},.6)`);sg.addColorStop(1,`rgba(${lc},0)`);g.fillStyle=sg;g.beginPath();g.moveTo(-11,-46.6);g.quadraticCurveTo(-7,-53.6,1,-54);g.quadraticCurveTo(9,-53.6,12,-47);g.lineTo(10,-48.6);g.lineTo(8.6,-49.2);g.lineTo(7.4,-48.4);g.lineTo(5.4,-50.8);g.lineTo(3.4,-49.6);g.lineTo(1.6,-51.2);g.lineTo(-.6,-49.8);g.lineTo(-2.6,-51);g.lineTo(-5,-48.8);g.lineTo(-6.8,-49.4);g.lineTo(-8.8,-46.6);g.closePath();g.fill();
  vStr([[3,-56,-2,-52,-5.6,-43.6],[3.4,-56,1.4,-51,1.4,-44],[4,-56,7.4,-52,7.6,-43.4],[1.6,-56,-7.6,-54,-9.8,-41],[6,-55.4,11,-51,11,-43]],vMix(ln,hc,.35),.42)});
 if(hs===1)for(const s of[-1,1]){const q=()=>{g.beginPath();g.moveTo(11.4*s,-47);g.bezierCurveTo(15.6*s,-38,12*s,-31,13.4*s-sw*.6,-22.6);g.quadraticCurveTo(9.4*s-sw*.3,-26,9*s,-31);g.quadraticCurveTo(10.6*s,-38,8.6*s,-44.6);g.closePath()};fillH(q,hc,tip,-46,-23);vClip(q,()=>{vStr([[11.4*s,-44,13*s,-36,11.4*s-sw*.4,-25]],ln,.5);vStr([[12.6*s,-43,13.6*s,-38,12.6*s,-33]],lt,.8)})}};
/* eyes: o.es 0 round · 1 sharp · 2 gentle · 3 bright */
cFace=function(c,o,t){const L=CLS[c]&&CLS[c].base||c,mask=(c==='th'||c==='as'||c==='gx')&&!skOf(o,c),ir=o.skn&&SKN[o.skn]&&SKN[o.skn].ir||(o.skn!=='job0'&&JIR[c]||(c==='gx'?'#ff3a50':c==='wl'?'#e050ff':c==='rk'?'#e0a030':c==='ab'?'#ffd84a':FIRIS[L]))||'#6a4a30',es=(((o.hs|0)/5)|0)&3,hb=(idPh(o)*7300)%4000,bl=((t+hb)%4200)<130,ink='#33203c',br=vMix(o.hair||'#3a2a20','#2a1630',.5);
 g.save();g.beginPath();g.arc(0,-42,10.6,0,7);g.clip();const fg=g.createLinearGradient(0,-50,0,-42.6);fg.addColorStop(0,'rgba(150,70,90,.42)');fg.addColorStop(1,'rgba(150,70,90,0)');g.fillStyle=fg;g.fillRect(-12,-54,24,12);
 for(const[x,r]of[[8,2.9],[-3.9,2.7]]){const b=g.createRadialGradient(x,-35.6,0,x,-35.6,r);b.addColorStop(0,'rgba(255,105,120,.55)');b.addColorStop(1,'rgba(255,105,120,0)');g.fillStyle=b;g.save();g.translate(0,-35.6);g.scale(1,.66);g.translate(0,35.6);g.fillRect(x-r,-35.6-r,r*2,r*2);g.restore()}g.restore();
 for(const[ex,s]of[[5.4,1],[-1.2,-1]]){const w=es===3?2.5:2.35,h=es===1?2.9:es===3?3.6:3.35,y=-39.7;
  if(bl){g.strokeStyle=ink;g.lineWidth=.95;g.lineCap='round';g.beginPath();g.moveTo(ex-2.3,-39.4);g.quadraticCurveTo(ex,-37.6,ex+2.3,-39.4);g.stroke();continue}
  g.fillStyle='#fff';el(ex,y,w,h);
  g.save();g.beginPath();g.ellipse(ex,y,w,h,0,0,7);g.clip();const ix=ex+.15,gr=g.createLinearGradient(0,y-h,0,y+h);gr.addColorStop(0,vMix(ir,'#180a24',.72));gr.addColorStop(.45,vMix(ir,'#180a24',.2));gr.addColorStop(1,vMix(ir,'#ffffff',.5));g.fillStyle=gr;el(ix,y+.15,w*.86,h*.96);g.fillStyle=vMix(ir,'#12061c',.82);el(ix,y-.2,w*.36,h*.42);g.fillStyle='rgba(40,20,60,.3)';g.fillRect(ex-w,y-h,w*2,h*.55);g.restore();
  g.fillStyle='#fff';el(ex+.7,y-.95,.78,.95);el(ex-.85,y+1.45,.5,.5);if(es===3)el(ex-.6,y-.6,.3,.3);
  g.strokeStyle=ink;g.lineCap='round';g.lineWidth=1.05;g.beginPath();const o1=es===1?-.9:es===2?.9:0;
  g.moveTo(ex-s*2.1,y-h*(es===2?.84:es===1?.6:.74));g.quadraticCurveTo(ex+s*.1,y-h*(es===2?1.14:1.2),ex+s*2.35,y-h*.5+o1);g.stroke();g.lineWidth=.7;g.beginPath();g.moveTo(ex+s*2.2,y-h*.52+o1);g.lineTo(ex+s*3.1,y-h*.72+o1*1.3);g.stroke();
  g.strokeStyle=br;g.lineWidth=.8;g.beginPath();const by=y-h-1.6;if(es===1){g.moveTo(ex-s*1.8,by+.35);g.lineTo(ex+s*2.3,by-.35)}else if(es===2){g.moveTo(ex-s*1.7,by-.2);g.quadraticCurveTo(ex+s*.6,by-.9,ex+s*2.3,by+.6)}else{g.moveTo(ex-s*1.8,by+.2);g.quadraticCurveTo(ex,by-1.1,ex+s*2.1,by+.2)}g.stroke()}
 g.fillStyle='rgba(200,110,95,.5)';el(2.5,-36.4,.5,.32);
 if(mask){g.beginPath();g.moveTo(-11.5,-37.6);g.quadraticCurveTo(1,-35,11.8,-38.1);g.quadraticCurveTo(11,-31,1,-30.6);g.quadraticCurveTo(-9,-31,-11.5,-37.6);g.closePath();cF(c==='th'?'#5a6a5a':c==='as'?'#c8343a':'#2a2236',-12,-39,12,-30)}};
/* Lumi's own clothes: ivory dress, sky-blue vest, flower in the hair, key ring at the belt */
SKN.lumi={n:'ลูมิ',ir:'#5a86d6',p:{b:'#fbf5ea',b2:'#7fa6dc',tr:'#e0b04a',lg:'#f3e6d8',bt:'#8a5a3a',sl:'#fbf5ea',robe:1},
 back(t){},
 torso(t,J){const s=Math.sin(t/620)*.5,D=()=>{g.beginPath();g.moveTo(-6.6,-19);g.bezierCurveTo(-9,-14,-11.4,-9,-12+s,-4.6);g.quadraticCurveTo(-9+s,-2.6,-6+s,-4);g.quadraticCurveTo(-3+s,-2,0+s,-3.6);g.quadraticCurveTo(3+s,-2,6+s,-4);g.quadraticCurveTo(9+s,-2.6,12+s,-4.6);g.bezierCurveTo(11.4,-9,9,-14,6.6,-19);g.closePath()};
  D();cF('#fbf5ea',-10,-19,12,-2);vClip(D,()=>{vStr([[-3,-18,-6,-10,-6.4+s,-3],[2.6,-18,4,-10,4.4+s,-3],[6,-16,9,-10,9.4+s,-4]],'rgba(130,100,130,.4)',.55);g.strokeStyle='#8fb4e6';g.lineWidth=1.3;g.beginPath();g.moveTo(-12.4+s,-7.2);g.quadraticCurveTo(0+s,-4.2,12.4+s,-7.2);g.stroke()});
  g.beginPath();g.moveTo(-7,-32.4);g.quadraticCurveTo(0,-34.4,7,-32.4);g.lineTo(6.6,-18);g.lineTo(-6.6,-18);g.closePath();cF('#fbf5ea',-7,-34,7,-18);
  for(const k of[-1,1]){g.beginPath();g.moveTo(k*7.2,-32.2);g.quadraticCurveTo(k*3.6,-29,k*1.6,-23.4);g.lineTo(k*1.9,-17.4);g.lineTo(k*7,-17.8);g.closePath();cF('#6f9fdc',-7,-32,7,-17)}
  g.strokeStyle='#e8bc5a';g.lineWidth=.6;g.beginPath();g.moveTo(-1.6,-23.2);g.lineTo(1.6,-21.8);g.moveTo(1.6,-23.2);g.lineTo(-1.6,-21.8);g.moveTo(-1.7,-20.8);g.lineTo(1.7,-19.4);g.moveTo(1.7,-20.8);g.lineTo(-1.7,-19.4);g.stroke();
  g.beginPath();g.moveTo(0,-31.6);g.lineTo(-4.2,-33.6);g.lineTo(-4.4,-29.6);g.closePath();cF('#d8586e',-4,-33,0,-29);g.beginPath();g.moveTo(0,-31.6);g.lineTo(4.2,-33.6);g.lineTo(4.4,-29.6);g.closePath();cF('#d8586e',0,-33,4,-29);g.beginPath();g.arc(0,-31.6,1.2,0,7);cF('#f0c860',-1,-33,1,-30);
  cP(-7.2,-18.8,14.4,2.8,1.2);cF('#a8703e',-7,-19,7,-16);
  g.save();g.translate(-4.6,-15.4);g.rotate(Math.sin(t/480)*.1);g.strokeStyle='#6a4210';g.lineWidth=1.7;g.beginPath();g.arc(0,2,2.6,0,7);g.stroke();g.strokeStyle='#f0c454';g.lineWidth=.95;g.stroke();for(const[a,L]of[[-.5,7],[0,8],[.5,6.6]]){g.save();g.translate(0,4.2);g.rotate(a);for(const[c1,w]of[['#6a4210',1.9],['#f0c454',1.05]]){g.strokeStyle=c1;g.lineWidth=w;g.lineCap='round';g.beginPath();g.moveTo(0,0);g.lineTo(0,L);g.moveTo(0,L-.4);g.lineTo(1.9,L-.4);g.moveTo(0,L-2.2);g.lineTo(1.5,L-2.2);g.stroke()}g.restore()}g.restore();g.save();g.translate(6.8,-30.6);g.rotate(-.1);g.beginPath();g.moveTo(-2.2,-1);g.quadraticCurveTo(0,-2.6,2.4,-1);g.quadraticCurveTo(4.6,3.4,2.8,7.6);g.lineTo(-2.2,7.4);g.quadraticCurveTo(-3.2,3.4,-2.2,-1);g.closePath();cF('#fbf5ea',-3,-2,4,8);cP(-2.6,6,5.6,2,.9);cF('#8fb4e6',-3,6,3,8);g.restore()},
 head(t){for(const[x,y,r,c]of[[-9.4,-51.4,1.7,'#a9c4f4'],[-10.8,-46.8,1.4,'#fff'],[-6.2,-54.2,1.35,'#f6b0c8']]){for(let k=0;k<5;k++){const a=k*1.257-.4;g.beginPath();g.ellipse(x+Math.cos(a)*r*1.05,y+Math.sin(a)*r*1.05,r,r*.72,a,0,7);cF(c,x-r,y-r,x+r,y+r)}g.fillStyle='#f6cf5a';el(x,y,r*.62,r*.62)}}};

/* refine sparks fly free of the body: they are drawn after the edge is added, so they get no dark rim */
let CV2Q=null;
const rbSparksV1=rbSparks;rbSparks=function(...a){if(V2&&CV2Q){CV2Q.push([rbSparksV1,a,g.getTransform()]);return}rbSparksV1(...a)};
const hatSparksV1=hatSparks;hatSparks=function(...a){if(V2&&CV2Q){CV2Q.push([hatSparksV1,a,g.getTransform()]);return}hatSparksV1(...a)};
/* the layer */
const CV2={};
function cv2C(k,w,h){let e=CV2[k];if(!e||e.c.width<w||e.c.height<h){const W=Math.max(w,e?e.c.width:0),H=Math.max(h,e?e.c.height:0),c=k[0]==='c'?rcv(W,H):document.createElement('canvas');if(k[0]!=='c'){c.width=W;c.height=H}
  const x=c.getContext('2d');if(k[1]==='A')x.stroke=function(){const s=this.strokeStyle;if(s==='rgba(38, 26, 40, 0.92)'){const l=this.lineWidth;this.strokeStyle='rgba(74,42,66,.34)';this.lineWidth=l>2?l*.86:l*.72;CanvasRenderingContext2D.prototype.stroke.apply(this,arguments);this.strokeStyle=s;this.lineWidth=l}else CanvasRenderingContext2D.prototype.stroke.apply(this,arguments)};
  e=CV2[k]={c,x}}return e}
const cpuCx=new WeakMap(),isCpu=q=>{let v=cpuCx.get(q);if(v===undefined){v=0;try{v=q.getContextAttributes().willReadFrequently?1:0}catch(e){}cpuCx.set(q,v)}return v};
/* v0.9.9960 the edge below scale 4, by numbers. Phone tests: at 1x (where no edge is made) a fight had 30-60 long frames a minute, from 1.2x up 100-250, however many pixels: every new pose sent three layers to and fro on the graphics chip about 20 times.
   Now the body is drawn by the processor and its alpha is read once: hardened (a^8, so soft glows get no edge), widened by q to the sides, then up and down, as the layers did it. Same picture */
const EDL=new Uint8Array(256);for(let i=0;i<256;i++){let v=i;for(let k=0;k<7;k++)v=Math.round(v*i/255);EDL[i]=v}
let HGPU=0,HPM=0;/* HGPU 1 = poses are drawn by the graphics chip (chosen by pahPose, 38zzl); HPM = one was made in this frame */let EDO=0;/* 1 = the old way with layers, for the test in the owner's menu */
const EDB={n:0,h:null,v:null,im:null};
function edgeNum(a,b,bx,by,w,h,q){const s=a.getImageData(bx,by,w,h).data,n=w*h;if(EDB.n<n){EDB.n=n;EDB.h=new Uint8Array(n);EDB.v=new Uint8Array(n)}if(!EDB.im||EDB.im.width!==w||EDB.im.height!==h)EDB.im=b.createImageData(w,h);
 const H=EDB.h,V=EDB.v,I=new Uint32Array(EDB.im.data.buffer),mix=(m,l,r)=>{const x=255-m;return 255-Math.round(x*x*(255-l)*(255-r)/16581375)};
 for(let i=0,j=3;i<n;i++,j+=4){const x=s[j];H[i]=x===255?255:x<90?0:EDL[x]}
 for(let y=0;y<h;y++){const o=y*w;for(let x=0;x<w;x++){const m=H[o+x];if(m===255){V[o+x]=255;continue}const l=x>=q?H[o+x-q]:0,r=x+q<w?H[o+x+q]:0;V[o+x]=m|l|r?l===255||r===255?255:mix(m,l,r):0}}
 for(let y=0;y<h;y++){const o=y*w,U=y>=q?-q*w:0,D=y+q<h?q*w:0;for(let x=0;x<w;x++){const i=o+x,m=V[i];let c=m;if(m!==255){const u=U?V[i+U]:0,d=D?V[i+D]:0;c=m|u|d?u===255||d===255?255:mix(m,u,d):0}I[i]=c?(c<<24|0x1a0c0a)>>>0:0}}
 b.putImageData(EDB.im,0,0)}
const drawCharBase=drawChar0;
drawChar0=function(c,o,t){const t0=V2T;V2T=t||0;if(V2||SHM||!(GFX>0)){try{return drawCharBase(c,o,t)}finally{V2T=t0}}
 const og=g,M=og.getTransform(),S=Math.hypot(M.a,M.b);let x0=1e9,y0=1e9,x1=-1e9,y1=-1e9;for(const[x,y]of[[-75,-142],[75,-142],[-75,42],[75,42]]){const X=M.a*x+M.c*y+M.e,Y=M.b*x+M.d*y+M.f;x0=Math.min(x0,X);y0=Math.min(y0,Y);x1=Math.max(x1,X);y1=Math.max(y1,Y)}
 x0=Math.floor(x0);y0=Math.floor(y0);const w=Math.ceil(x1-x0),h=Math.ceil(y1-y0);if(!(S>=.8)||w>1500||h>1800){try{return drawCharBase(c,o,t)}finally{V2T=t0}}
 const cp=S<4&&!EDO&&!HGPU||isCpu(og)?'c':S>=4?'p':'g',kx=w>320||h>400?'x':'',A=cv2C(cp+'A'+kx,w,h),a=A.x,oe=EMLG,ex=EMX,ey=EMY;
 a.save();a.setTransform(1,0,0,1,0,0);a.clearRect(0,0,w+1,h+1);a.setTransform(M.a,M.b,M.c,M.d,M.e-x0,M.f-y0);
 if(og===main){EMLG=a;EMX=x0;EMY=y0}else if(og===EMLG){EMLG=a;EMX=ex+x0;EMY=ey+y0}
 const fq=CV2Q=[];g=a;V2=1;let bad=null;try{drawCharBase(c,o,t)}catch(e){bad=e}finally{V2=0;CV2Q=null;V2T=t0;g=og;EMLG=oe;EMX=ex;EMY=ey}
 a.restore();if(bad)throw bad;
 /* edge: only the box the body can fill (the wide margins hold glows, which get no edge) */
 let bx=0,by=0,bw=w,bh=h;if(!o.dead&&!M.b&&!M.c){const X=[M.a*-60+M.e-x0,M.a*60+M.e-x0];bx=Math.max(0,Math.floor(Math.min(X[0],X[1])));bw=Math.min(w-bx,Math.ceil(120*S));by=Math.max(0,Math.floor(M.d*-104+M.f-y0));bh=Math.min(h-by,Math.ceil(120*S))}
 /* v0.9.971: same pixels as before, but no canvas is ever drawn onto itself (each of those made the browser copy the whole canvas) */
 const r=Math.max(.9,S<4?.85*S:3.4+(S-4)*.55),B=cv2C(cp+'B'+kx,bw,bh),b=B.x;
 if(S<4&&cp==='c'){if(bw>0&&bh>0){edgeNum(a,b,bx,by,bw,bh,Math.max(1,Math.round(r*.8)));a.save();a.setTransform(1,0,0,1,0,0);a.globalCompositeOperation='destination-over';a.drawImage(B.c,0,0,bw,bh,bx,by,bw,bh);a.restore()}}else{
 b.save();b.setTransform(1,0,0,1,0,0);b.beginPath();b.rect(0,0,bw,bh);b.clip();b.globalCompositeOperation='copy';b.drawImage(A.c,bx,by,bw,bh,0,0,bw,bh);b.globalCompositeOperation='destination-in';for(let i=0;i<7;i++)b.drawImage(A.c,bx,by,bw,bh,0,0,bw,bh);b.globalCompositeOperation='source-in';b.fillStyle='#0a0c1a';b.fillRect(0,0,bw,bh);b.globalCompositeOperation='source-over';
 a.save();a.setTransform(1,0,0,1,0,0);a.globalCompositeOperation='destination-over';
 if(S<4){const q=Math.max(1,Math.round(r*.8));const D=cv2C(cp+'D',bw,bh),d=D.x;d.save();d.setTransform(1,0,0,1,0,0);d.beginPath();d.rect(0,0,bw,bh);d.clip();d.clearRect(0,0,bw,bh);for(const u of[0,0,q,-q])d.drawImage(B.c,0,0,bw,bh,u,0,bw,bh);d.restore();a.beginPath();a.rect(bx,by,bw,bh);a.clip();for(const u of[0,0,q,-q])a.drawImage(D.c,0,0,bw,bh,bx,by+u,bw,bh)}
 else{const n=Math.ceil(r*2.6);for(let i=0;i<n;i++){const q=i/n*6.283;a.drawImage(B.c,0,0,bw,bh,bx+Math.round(Math.cos(q)*r),by+Math.round(Math.sin(q)*r),bw,bh)}}a.restore();b.restore();}
 og.save();og.setTransform(1,0,0,1,0,0);og.shadowBlur=0;og.shadowColor='transparent';og.drawImage(A.c,0,0,w,h,x0,y0,w,h);og.restore();
 for(const[f,q,T]of fq){og.save();og.setTransform(T.a,T.b,T.c,T.d,T.e+x0,T.f+y0);try{f(...q)}finally{og.restore()}}};
/* NPC looks: Lumi's own outfit everywhere she stands, eye shapes for the others */
const EYN=['กลม','คม','อ่อนโยน','สดใส'];
{const E={heal:10,refine:5,shop:15,eqshop:0,quest:5,guild:5,craft:15,job:10,hair:19,tower:10};for(const L of[NPC,ARN])for(const n of L){if(n.k==='stor'||n.k==='kout'){n.skn='lumi';n.hs=11;n.wt='none';n.hair='#8a4232'}else if(E[n.k]!=null)n.hs=E[n.k]}}
