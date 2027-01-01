/* ---------- v0.9.65 living scenery: wind sway, tree fade, grass tufts (cached sprites), cloud shadows, falling leaves ---------- */
const SCN=(()=>{const o={on:1,lf:1};try{Object.assign(o,JSON.parse(localStorage.getItem('lumina-scn')||'{}'))}catch(e){}return o})();
function scnSave(){try{localStorage.setItem('lumina-scn',JSON.stringify(SCN))}catch(e){}}
const scnOn=()=>!!(SCN.on&&GFX>0&&MAP&&!MAP.arena);
const scnGrassy=()=>!!MAP&&(MAP.theme==='grass'||MAP.theme==='forest');
const WSEED=[162,136,37,86,56,31,177,57],WPH=WSEED.reduce((a,b)=>a+b,0)/255,scnWind=t=>.6+.4*Math.sin(t/3100+WPH);
const scH=(x,y)=>{let n=(x*374761393+y*668265263)|0;n=Math.imul(n^(n>>>13),1274126177);return((n^(n>>>16))>>>0)/4294967296};
const SWAY={tree:1,ftree:1,snowpine:.7,bush:.55,fern:.8,kelp:1.2,mush:.25,coral2:.35};
const TALL={tree:150,ftree:170,snowpine:150};
/* trees and bushes bend with the wind; a tall tree turns see-through while the hero stands behind it (always on, it helps play) */
function drawDeco(d){const t=now(),s=d.s||1,a=SWAY[d.k];let sk=0,al=1;
 if(a&&scnOn())sk=Math.sin(t/820+d.x*.013+d.y*.007)*.055*a*scnWind(t);
 const hh=(TALL[d.k]||0)*s;if(hh&&me&&!me.dead&&Math.abs(me.x-d.x)<46*s&&me.y<d.y-6&&me.y>d.y-hh)al=.42;
 if(!sk&&al===1){drawDeco0(d);return}
 g.save();try{if(al<1)g.globalAlpha*=al;if(sk){g.translate(d.x,d.y);g.transform(1,0,sk,1,0,0);g.translate(-d.x,-d.y)}drawDeco0(d)}finally{g.restore()}}
/* grass tufts: 4 shapes x 7 bend steps drawn once per theme, then stamped (no per-frame stroking) */
const TUFT={th:'',sp:null},TPH=7,TVAR=4;
function tuftSprites(th){if(TUFT.th===th&&TUFT.sp)return TUFT.sp;const cols=th==='forest'?['#2f6b3a','#3f8a46','#5aa357']:['#3f8f3a','#5eb04a','#86cc5c'],sp=[];
 for(let v=0;v<TVAR;v++){const row=[],n=3+v%3;for(let p=0;p<TPH;p++){const b=(p/(TPH-1)*2-1)*3.4,c=document.createElement('canvas');c.width=64;c.height=40;const x=c.getContext('2d');x.scale(2,2);x.lineCap='round';x.lineWidth=1.8;
  for(let i=0;i<n;i++){const ox=16+(i-(n-1)/2)*3.2,h=7+((v*31+i*17)%6);x.strokeStyle=cols[(i+v)%3];x.beginPath();x.moveTo(ox,18);x.quadraticCurveTo(ox+b*.4,18-h*.6,ox+b+(i-1)*1.2,18-h);x.stroke()}row.push(c)}sp.push(row)}
 TUFT.th=th;TUFT.sp=sp;return sp}
function scnTufts(t){if(!scnOn()||!scnGrassy())return;const M=MAP,sp=tuftSprites(M.theme),S=48,WS=M.ws,w=scnWind(t),hw=W/Z/2+40,hh=H/Z/2+40;
 const x0=Math.max(0,Math.floor((cam.x-hw)/S)),x1=Math.min(Math.floor(WS/S),Math.ceil((cam.x+hw)/S)),y0=Math.max(0,Math.floor((cam.y-hh)/S)),y1=Math.min(Math.floor(WS/S),Math.ceil((cam.y+hh)/S));
 for(let gy=y0;gy<=y1;gy++)for(let gx=x0;gx<=x1;gx++){const r=scH(gx,gy);if(r>.42)continue;const x=gx*S+scH(gy,gx)*S,y=gy*S+scH(gx+7,gy)*S;
  if(TOWN&&(inSq(TOWN,x,y,30)||M.id==='field'&&vlBusy(x,y,4)))continue;if(M.roads&&(Math.abs(x-1600)<44||Math.abs(y-1600)<44))continue;if(M.portals.some(p=>Math.abs(p.x-x)<90&&Math.abs(p.y-y)<70))continue;
  const b=Math.sin(t/700+x*.02+y*.01)*w;g.drawImage(sp[(r*1000|0)%TVAR][Math.round((b+1)/2*(TPH-1))],x-16,y-18,32,20)}}
/* cloud shadows drift over the ground (one cached soft blob, stretched) */
let CLD=null;const SCL=[0,1,2,3,4].map(i=>({x:i*900+scH(i,3)*500,y:scH(3,i),r:260+scH(i,9)*220}));
function scnClouds(t){if(!scnOn()||!scnGrassy())return;if(!CLD){CLD=document.createElement('canvas');CLD.width=CLD.height=128;const x=CLD.getContext('2d'),gr=x.createRadialGradient(64,64,0,64,64,64);gr.addColorStop(0,'rgba(20,40,60,.16)');gr.addColorStop(.7,'rgba(20,40,60,.08)');gr.addColorStop(1,'rgba(20,40,60,0)');x.fillStyle=gr;x.fillRect(0,0,128,128)}
 const WS=MAP.ws;for(const c of SCL){const x=((c.x+t*.035)%(WS+800))-400,y=c.y*WS,rx=c.r*1.6;if(Math.abs(x-cam.x)>W/Z/2+rx||Math.abs(y-cam.y)>H/Z/2+c.r)continue;g.drawImage(CLD,x-rx,y-c.r,2*rx,2*c.r)}}
/* falling leaves / petals in front of everything, moving faster than the camera (high graphics only) */
const SLV=[...Array(16)].map((_,i)=>({x:scH(i,1),y:scH(1,i),s:.6+scH(i,i)*.8,p:scH(i,5)*6.28}));
function scnLeaves(){if(!scnOn()||!SCN.lf||GFX<2||!scnGrassy()||!me)return;const t=now(),cols=MAP.theme==='forest'?['#5f9a3c','#8db84a','#c9a640']:['#f4a6c0','#ffd27a','#9fd36a'],px=cam.x*.34,py=cam.y*.34,WW=W+80,HH=H+80;
 const c=main;c.save();c.setTransform(DPR,0,0,DPR,0,0);c.globalAlpha=.8;
 for(const l of SLV){const X=(((l.x*WW-px+t*.03*l.s)%WW)+WW)%WW-40,Y=(((l.y*HH-py+t*.045*l.s)%HH)+HH)%HH-40,a=t/600*l.s+l.p;
  c.setTransform(DPR,0,0,DPR,DPR*X,DPR*Y);c.rotate(a);c.scale(1,Math.cos(a*1.7)||.05);c.fillStyle=cols[(l.s*10|0)%3];c.beginPath();c.ellipse(0,0,6*l.s+3,3*l.s+1.5,0,0,7);c.fill()}
 c.restore()}
