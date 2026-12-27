{
/* Lumina Tale — © 2026 JohSmith1768. All rights reserved. Original game: https://johsmith-768.github.io/lumina-tale/ */
const $=s=>document.querySelector(s);
let cv=$('#cv'),main=cv.getContext('2d');let g=main;const CVL=[];/* finger events of the screen, for a new canvas (33b) */const cvOn=(k,f)=>{CVL.push([k,f]);cv.addEventListener(k,f)};try{localStorage.removeItem('lumina-cvop')}catch(e){}
let W=0,H=0,DPR=1,Z=1,GFX=2,CROWD=0,NORIM=0,DRS=1,DRSP=0,/* scale for prepared pictures: does not follow DRS, or every step would repaint them all (v0.9.9927) */DPS=1;try{const v=localStorage.getItem('lumina-gfx');if(v!==null&&[0,1,2].includes(+v))GFX=+v}catch(e){}
let GPLR=0;
function resize(){DPR=Math.min(GFX===2&&CROWD?1.5:[1,1.5,2][GFX],devicePixelRatio||1);DPS=DPR;DPR=Math.max(Math.min(1,DPR),DPR*DRS);if(GPLR)DPR=Math.min(DPS,GPLR);W=innerWidth;H=innerHeight;cv.width=W*DPR|0;cv.height=H*DPR|0;Z=Math.max(.72,Math.min(1.3,Math.min(W,H)/600))}
addEventListener('resize',resize);resize();
let FT=0,FTL=0;const now=()=>FTL?FT:performance.now(),R=Math.random,cl=(v,a,b)=>v<a?a:v>b?b:v,dist=(a,b,c,d)=>Math.hypot(a-c,b-d);
const esc=s=>String(s==null?'':s).replace(/[<>&"']/g,c=>({'<':'&lt;','>':'&gt;','&':'&amp;','"':'&quot;',"'":'&#39;'}[c]));
const clip=(s,n)=>String(s==null?'':s).replace(/[\u0000-\u001f​-‏‪-‮]/g,'').slice(0,n);
function rr(x,y,w,h,r){g.beginPath();if(g.roundRect)g.roundRect(x,y,w,h,r);else g.rect(x,y,w,h);g.fill()}
function el(x,y,a,b){g.beginPath();g.ellipse(x,y,Math.abs(a),Math.abs(b),0,0,7);g.fill()}

