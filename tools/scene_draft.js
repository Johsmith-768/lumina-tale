// Mock-up only (17 Dec 2026), option 2 "scenery": wind sway for trees/bushes, grass tufts that sway,
// drifting cloud shadows (far layer), falling leaves in front (near layer, faster than the camera),
// trees fade when the hero walks behind them. Loaded by tools/scene_cap.py through the __g proxy.
(()=>{
const G=window.__g;window.__scOn=1;
const SWAY={tree:1,ftree:1,snowpine:.7,bush:.55,fern:.8,kelp:1.2,cactus:.15};
const TALL={tree:150,ftree:170,snowpine:150};
const wind=t=>.6+.4*Math.sin(t/3100);              // gusts
const d0=G.drawDeco;
G.drawDeco=function(d){
 const a=window.__scOn&&SWAY[d.k];if(!a)return d0(d);
 const g=G.g,t=G.now(),me=G.me,s=d.s||1;
 const sk=Math.sin(t/820+d.x*.013+d.y*.007)*.055*a*wind(t);
 let al=1;const hh=(TALL[d.k]||0)*s;
 if(hh&&me&&Math.abs(me.x-d.x)<46*s&&me.y<d.y-6&&me.y>d.y-hh)al=.42;
 g.save();if(al<1)g.globalAlpha=al;g.translate(d.x,d.y);g.transform(1,0,sk,1,0,0);g.translate(-d.x,-d.y);
 try{d0(d)}finally{g.restore()}
};
// grass tufts, world space, after the ground layer (before characters)
const h2=(x,y)=>{let n=x*374761393+y*668265263;n=(n^(n>>>13))*1274126177;return((n^(n>>>16))>>>0)/4294967296};
const dg=G.drawGround;
G.drawGround=function(t){dg.apply(this,arguments);if(!window.__scOn)return;const M=G.MAP;if(!M||!(M.id==='field'||M.id==='forest'))return;
 const g=G.g,cam=G.cam,W=G.W,H=G.H,Z=G.Z,S=48,x0=Math.floor((cam.x-W/2/Z-40)/S),x1=Math.ceil((cam.x+W/2/Z+40)/S),y0=Math.floor((cam.y-H/2/Z-40)/S),y1=Math.ceil((cam.y+H/2/Z+40)/S),w=wind(t);
 const dark=M.id==='forest'?['#2f6b3a','#3f8a46','#5aa357']:['#3f8f3a','#5eb04a','#86cc5c'];
 g.lineCap='round';
 for(let gy=y0;gy<=y1;gy++)for(let gx=x0;gx<=x1;gx++){const r=h2(gx,gy);if(r>.42)continue;const x=gx*S+h2(gy,gx)*S,y=gy*S+h2(gx+7,gy)*S;
  if(M.roads&&((y>1560&&y<1640)||(x>1560&&x<1640)))continue;if(G.inTown&&G.inTown(x,y))continue;
  const b=Math.sin(t/700+x*.02+y*.01)*3.2*w,n=3+((r*10)|0)%3;
  for(let i=0;i<n;i++){const ox=(i-(n-1)/2)*3.2,hgt=7+((r*97+i*31)%6);g.strokeStyle=dark[i%3];g.lineWidth=1.8;g.beginPath();g.moveTo(x+ox,y);g.quadraticCurveTo(x+ox+b*.4,y-hgt*.6,x+ox+b+(i-1)*1.2,y-hgt);g.stroke()}}
};
// far layer: cloud shadows drifting; near layer: leaves crossing the screen faster than the camera
const CL=[...Array(5)].map((_,i)=>({x:i*900+h2(i,3)*500,y:h2(3,i)*3200,r:260+h2(i,9)*220}));
const LV=[...Array(18)].map((_,i)=>({x:h2(i,1),y:h2(1,i),s:.6+h2(i,i)*.8,p:h2(i,5)*6.28}));
const D=G.draw0;
G.draw0=function(){D.apply(this,arguments);if(!window.__scOn)return;const M=G.MAP;if(!M||!(M.id==='field'||M.id==='forest'))return;
 const ctx=G.main,cv=ctx.canvas,w=cv.width,h=cv.height,DP=G.DPR,Z=G.Z,cam=G.cam,W=G.W,H=G.H,t=G.now();
 ctx.save();ctx.setTransform(DP*Z,0,0,DP*Z,DP*(W/2-cam.x*Z),DP*(H/2-cam.y*Z));
 for(const c of CL){const x=((c.x+t*.035)%4400)-400,y=c.y;const gr=ctx.createRadialGradient(x,y,0,x,y,c.r);gr.addColorStop(0,'rgba(20,40,60,.16)');gr.addColorStop(.7,'rgba(20,40,60,.08)');gr.addColorStop(1,'rgba(20,40,60,0)');ctx.fillStyle=gr;ctx.save();ctx.translate(x,y);ctx.scale(1.6,1);ctx.translate(-x,-y);ctx.fillRect(x-c.r,y-c.r,2*c.r,2*c.r);ctx.restore()}
 ctx.setTransform(DP,0,0,DP,0,0);
 const px=cam.x*1.35,py=cam.y*1.35,cols=M.id==='forest'?['#5f9a3c','#8db84a','#c9a640']:['#f4a6c0','#ffd27a','#9fd36a'];
 for(const l of LV){const X=(((l.x*(W+80)-px*.25+t*.03*l.s)%(W+80))+W+80)%(W+80)-40,Y=(((l.y*(H+80)-py*.25+t*.045*l.s)%(H+80))+H+80)%(H+80)-40,a=t/600*l.s+l.p;
  ctx.save();ctx.translate(X,Y);ctx.rotate(a);ctx.scale(1,Math.cos(a*1.7));ctx.fillStyle=cols[(l.s*10|0)%3];ctx.globalAlpha=.85;ctx.beginPath();ctx.ellipse(0,0,6*l.s+3,3*l.s+1.5,0,0,7);ctx.fill();ctx.restore()}
 ctx.restore();
};
})();
