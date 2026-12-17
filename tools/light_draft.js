// Mock-up only (17 Dec 2026): per-map colour grade + point lights + bloom + vignette, applied after draw0.
// Loaded into the debug page by tools/light_cap.py; reads game state through the __g proxy.
(()=>{
const G=window.__g;
// per-map look: tint (soft-light), amb (multiply, the "darkness"), lights colour, bloom strength, vignette
const LOOK={
 field:{tint:'rgba(255,200,140,.16)',amb:'rgb(244,238,226)',lc:'255,220,160',bloom:.16,vig:.32},
 forest:{tint:'rgba(120,220,170,.22)',amb:'rgb(176,196,186)',lc:'190,255,210',bloom:.36,vig:.5},
 icecastle:{tint:'rgba(110,160,255,.28)',amb:'rgb(172,188,224)',lc:'170,220,255',bloom:.05,vig:.42,pl:.22},
 volcano:{tint:'rgba(255,110,60,.26)',amb:'rgb(150,112,104)',lc:'255,150,70',bloom:.38,vig:.55},
};
const off=document.createElement('canvas'),oc=off.getContext('2d'),lt=document.createElement('canvas'),lc=lt.getContext('2d');
window.__lfxOn=1;
window.__lfx=function(){
 if(!window.__lfxOn)return;const M=G.MAP;if(!M)return;const L=LOOK[M.id]||LOOK.field;
 const ctx=G.main,cv=ctx.canvas,w=cv.width,h=cv.height,D=G.DPR,Z=G.Z,cam=G.cam,W=G.W,H=G.H,t=G.now();
 const sx=x=>(W/2+(x-cam.x)*Z)*D,sy=y=>(H/2+(y-cam.y)*Z)*D,k=Z*D;
 // 1) light map: ambient colour + additive glows, multiplied onto the scene
 if(lt.width!==w||lt.height!==h){lt.width=w;lt.height=h}
 lc.globalCompositeOperation='source-over';lc.fillStyle=L.amb;lc.fillRect(0,0,w,h);lc.globalCompositeOperation='lighter';
 const glow=(x,y,r,c,a)=>{const X=sx(x),Y=sy(y),R=r*k;if(X<-R||Y<-R||X>w+R||Y>h+R)return;const gr=lc.createRadialGradient(X,Y,0,X,Y,R);gr.addColorStop(0,`rgba(${c},${a})`);gr.addColorStop(1,`rgba(${c},0)`);lc.fillStyle=gr;lc.fillRect(X-R,Y-R,2*R,2*R)};
 const me=G.me;if(me)glow(me.x,me.y-30,230,L.lc,L.pl||.35);
 for(const p of M.portals||[])glow(p.x,p.y-10,200,'150,220,255',.75+.1*Math.sin(t/300));
 for(const f of G.flw)if(f.c==='lava')glow(f.x,f.y,120*(f.s||1),'255,140,50',.55+.15*Math.sin(t/500+f.x));
 for(const d of G.deco)if(d.k==='glowshroom')glow(d.x,d.y-14,110,M.id==='icecastle'?'160,220,255':'170,255,200',.5);
 for(const e of G.fxs)if(e.x!=null&&(e.k==='bolt'||e.k==='fire'||e.k==='holy'||e.k==='zone'||e.k==='lvl'))glow(e.x,e.y,160,'255,240,190',.5);
 ctx.save();ctx.setTransform(1,0,0,1,0,0);
 ctx.globalCompositeOperation='multiply';ctx.drawImage(lt,0,0);
 // 2) colour grade
 ctx.globalCompositeOperation='soft-light';ctx.fillStyle=L.tint;ctx.fillRect(0,0,w,h);
 // 3) bloom: quarter-size bright pass, blurred, screened back
 const qw=w>>2,qh=h>>2;if(off.width!==qw||off.height!==qh){off.width=qw;off.height=qh}
 oc.globalCompositeOperation='source-over';oc.filter='brightness(.85) contrast(3.6) saturate(1.5) blur(3px)';oc.clearRect(0,0,qw,qh);oc.drawImage(cv,0,0,qw,qh);oc.filter='none';
 ctx.globalCompositeOperation='screen';ctx.globalAlpha=L.bloom;ctx.drawImage(off,0,0,w,h);ctx.globalAlpha=1;
 // 4) vignette
 ctx.globalCompositeOperation='source-over';const vg=ctx.createRadialGradient(w/2,h*.46,Math.min(w,h)*.35,w/2,h*.46,Math.hypot(w,h)*.62);vg.addColorStop(0,'rgba(10,8,20,0)');vg.addColorStop(1,`rgba(10,8,20,${L.vig})`);ctx.fillStyle=vg;ctx.fillRect(0,0,w,h);
 ctx.restore();
};
const d0=G.draw0;G.draw0=function(){d0.apply(this,arguments);try{window.__lfx()}catch(e){window.__lfxErr=String(e)}};
})();
