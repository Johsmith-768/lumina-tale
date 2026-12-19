/* ===== v0.9.82: painted story murals (old-fresco style) — drawn by code, shown in the mural dialog. Hidden symbols foreshadow the secret story. ===== */
const MURW=(()=>{
const MC={plas:'#e9d6aa',plas2:'#d9bf8a',ink:'#2e1c10',gold:'#d9a93a',gold2:'#f6dc84',red:'#9c3a26',ochre:'#c4842e',teal:'#2d6f6c',blue:'#3a5a8c',sky:'#a9c7c2',skin:'#e0b48a',skin2:'#b9855c',hair:'#7a2e3a',white:'#f5ecd6',leaf:'#5a7d34',night:'#1d2440'};
function mR(s){return()=>(s=(s*16807)%2147483647)/2147483647}
function sh(hex,a){const n=parseInt(hex.slice(1),16);let r=n>>16,g=n>>8&255,b=n&255;const f=a<0?0:255,t=Math.abs(a);r=Math.round(r+(f-r)*t);g=Math.round(g+(f-g)*t);b=Math.round(b+(f-b)*t);return`rgb(${r},${g},${b})`}
/* ---------- surface ---------- */
function plaster(c,w,h,seed,top,bot){const r=mR(seed);const g=c.createLinearGradient(0,0,0,h);g.addColorStop(0,top||MC.plas);g.addColorStop(1,bot||MC.plas2);c.fillStyle=g;c.fillRect(0,0,w,h);
 for(let i=0;i<1600;i++){c.fillStyle=`rgba(${r()<.5?'80,50,20':'255,246,225'},${r()*.06})`;c.save();c.translate(r()*w,r()*h);c.rotate(r()*3);c.fillRect(0,0,2+r()*6,1+r()*1.5);c.restore()}}
function age(c,w,h,seed){const r=mR(seed+3);
 // paint loss patches
 for(let k=0;k<5;k++){const e=k%3,x=e===0?14+r()*18:16+r()*(w-32),y=e===0?20+r()*(h-40):e===1?16+r()*10:h-16-r()*8,R=4+r()*7;c.beginPath();for(let a=0;a<6.3;a+=.7){const q=R*(.6+r()*.6);c.lineTo(x+Math.cos(a)*q,y+Math.sin(a)*q)}c.closePath();c.fillStyle='rgba(236,222,190,.9)';c.fill();c.strokeStyle='rgba(90,60,30,.35)';c.lineWidth=.8;c.stroke()}
 // hairline cracks
 c.strokeStyle='rgba(60,38,18,.38)';c.lineWidth=.7;for(let k=0;k<5;k++){let x=r()*w,y=r()*h*.35;c.beginPath();c.moveTo(x,y);for(let j=0;j<5;j++){x+=(r()-.5)*30;y+=(r()-.45)*16;c.lineTo(x,y);if(r()<.3){c.moveTo(x,y);}}c.stroke()}
 // soot vignette + warm light from top-left
 const v=c.createRadialGradient(w*.4,h*.35,Math.min(w,h)*.2,w*.5,h*.5,Math.max(w,h)*.78);v.addColorStop(0,'rgba(255,235,190,.10)');v.addColorStop(1,'rgba(50,28,10,.55)');c.fillStyle=v;c.fillRect(0,0,w,h)}
function frame(c,w,h,dark){const b=12;c.save();
 c.fillStyle=dark?'#3a2a4a':MC.red;c.fillRect(0,0,w,b);c.fillRect(0,h-b,w,b);c.fillRect(0,0,b,h);c.fillRect(w-b,0,b,h);
 // meander (greek key) in gold
 c.strokeStyle=MC.gold;c.lineWidth=1.3;const k=(x,y,s)=>{c.beginPath();c.moveTo(x,y+s);c.lineTo(x,y);c.lineTo(x+s,y);c.lineTo(x+s,y+s*.66);c.lineTo(x+s*.33,y+s*.66);c.lineTo(x+s*.33,y+s*.33);c.stroke()};
 for(let x=3;x<w-8;x+=9){k(x,3,6);k(x,h-9,6)}for(let y=12;y<h-18;y+=9){k(3,y,6);k(w-9,y,6)}
 c.strokeStyle='rgba(30,15,5,.7)';c.lineWidth=1.5;c.strokeRect(b-.5,b-.5,w-2*b+1,h-2*b+1);c.strokeStyle='rgba(246,220,132,.6)';c.lineWidth=.8;c.strokeRect(b+1.5,b+1.5,w-2*b-3,h-2*b-3);
 // inner shadow = depth
 const s=c.createLinearGradient(0,b,0,b+10);s.addColorStop(0,'rgba(30,15,5,.35)');s.addColorStop(1,'rgba(30,15,5,0)');c.fillStyle=s;c.fillRect(b,b,w-2*b,10);c.restore()}
/* ---------- figures ---------- */
function halo(c,x,y,R){const g=c.createRadialGradient(x-R*.3,y-R*.3,1,x,y,R);g.addColorStop(0,MC.gold2);g.addColorStop(.7,MC.gold);g.addColorStop(1,'#a87a22');c.fillStyle=g;c.beginPath();c.arc(x,y,R,0,7);c.fill();
 c.strokeStyle='rgba(120,80,20,.8)';c.lineWidth=.8;c.beginPath();c.arc(x,y,R*.82,0,7);c.stroke();c.fillStyle='rgba(120,80,20,.7)';for(let a=0;a<6.28;a+=.45){c.beginPath();c.arc(x+Math.cos(a)*R*.91,y+Math.sin(a)*R*.91,.55,0,7);c.fill()}}
function emblem(c,x,y,k){c.save();c.translate(x,y);c.lineWidth=1.1;c.strokeStyle=MC.ink;
 if(k==='fire'){c.fillStyle='#e0602a';c.beginPath();c.moveTo(0,-5);c.quadraticCurveTo(4,-1,2,3);c.quadraticCurveTo(0,1,-2,3);c.quadraticCurveTo(-4,-1,0,-5);c.fill()}
 else if(k==='frost'){c.strokeStyle='#e8f4ff';c.lineWidth=1.3;for(let i=0;i<3;i++){c.rotate(1.047);c.beginPath();c.moveTo(-4.5,0);c.lineTo(4.5,0);c.stroke()}}
 else if(k==='death'){c.fillStyle='#e8e0d0';c.beginPath();c.arc(0,-1,3.4,0,7);c.fill();c.fillStyle=MC.ink;c.fillRect(-2,-2,1.3,1.3);c.fillRect(.7,-2,1.3,1.3)}
 else if(k==='star'){c.fillStyle='#fff2a8';c.beginPath();for(let i=0;i<10;i++){const r=i%2?1.8:4.5,a=i*.628-1.57;c.lineTo(Math.cos(a)*r,Math.sin(a)*r)}c.fill()}
 else if(k==='wave'){c.strokeStyle='#bfe6ff';c.lineWidth=1.4;c.beginPath();c.moveTo(-5,1);c.quadraticCurveTo(-2.5,-3,0,1);c.quadraticCurveTo(2.5,5,5,1);c.stroke()}
 else if(k==='sun'){c.fillStyle='#ffd24a';c.beginPath();c.arc(0,0,2.6,0,7);c.fill();c.strokeStyle='#ffd24a';for(let i=0;i<8;i++){c.rotate(.785);c.beginPath();c.moveTo(3.6,0);c.lineTo(5,0);c.stroke()}}
 else if(k==='eye'){c.fillStyle='#e8e0d0';c.beginPath();c.ellipse(0,0,5,2.6,0,0,7);c.fill();c.fillStyle='#3a5a8c';c.beginPath();c.arc(0,0,1.6,0,7);c.fill()}
 c.restore()}
/* person: feet at (0,0), ~100 units tall. o:{robe,mantle,dir,pose,hair,crown,gcrown,halo,emb,smile,eyesClosed,keys,shadowTree,look} */
function person(c,x,y,s,o){c.save();c.translate(x,y);c.scale(s*(o.dir||1),s);c.lineJoin='round';c.lineCap='round';const I=MC.ink,p=o.pose||'stand',kn=p==='kneel';
 const hy=kn?-58:-80; // head center y
 if(!o.noShadow){c.fillStyle='rgba(40,22,8,.28)';c.beginPath();c.ellipse(kn?6:0,1,kn?26:19,3.2,0,0,7);c.fill()}
 if(o.halo)halo(c,0,hy-1,14);
 // back hair (long)
 if(o.hair){c.fillStyle=o.hair;c.beginPath();c.moveTo(-6,hy-6);c.bezierCurveTo(-16,hy+8,-12,hy+26,-6,hy+36);c.bezierCurveTo(-2,hy+30,-4,hy+14,2,hy-4);c.fill()}
 // robe body
 const top=hy+10,R=o.robe;const gr=c.createLinearGradient(-16,0,16,0);gr.addColorStop(0,sh(R,.22));gr.addColorStop(.55,R);gr.addColorStop(1,sh(R,-.35));c.fillStyle=gr;c.strokeStyle=I;c.lineWidth=1.5;c.beginPath();
 if(kn){c.moveTo(-8,top);c.lineTo(8,top);c.bezierCurveTo(12,top+20,14,top+30,24,top+44);c.lineTo(24,-2);c.lineTo(-14,0);c.bezierCurveTo(-14,top+30,-12,top+16,-8,top)}
 else if(p==='walk'){c.moveTo(-8,top);c.lineTo(8,top);c.bezierCurveTo(12,top+30,14,-24,20,0);c.lineTo(6,0);c.lineTo(1,-20);c.lineTo(-6,0);c.lineTo(-20,0);c.bezierCurveTo(-14,-24,-12,top+30,-8,top)}
 else{c.moveTo(-8,top);c.lineTo(8,top);c.bezierCurveTo(12,top+30,14,-30,17,0);c.quadraticCurveTo(0,4,-17,0);c.bezierCurveTo(-14,-30,-12,top+30,-8,top)}
 c.closePath();c.fill();c.stroke();
 // folds
 c.strokeStyle=sh(R,-.45);c.lineWidth=1;c.beginPath();
 if(!kn){c.moveTo(-2,top+8);c.quadraticCurveTo(-5,-30,-7,-2);c.moveTo(4,top+10);c.quadraticCurveTo(5,-30,9,-2);c.moveTo(1,top+30);c.lineTo(1,-4)}else{c.moveTo(0,top+8);c.quadraticCurveTo(4,top+30,14,top+42)}
 c.stroke();
 // mantle / sash
 if(o.mantle){c.fillStyle=o.mantle;c.strokeStyle=I;c.lineWidth=1.2;c.beginPath();c.moveTo(-9,top+1);c.quadraticCurveTo(2,top+18,10,top+34);c.lineTo(12,top+26);c.quadraticCurveTo(4,top+10,8,top);c.closePath();c.fill();c.stroke()}
 // belt + keys
 const by=kn?top+20:top+26;c.fillStyle=sh(R,-.25);c.fillRect(-9,by,18,3);
 if(o.keys){c.strokeStyle=MC.gold;c.lineWidth=1.3;c.beginPath();c.arc(7,by+6,3,0,7);c.stroke();for(let k=0;k<3;k++){c.beginPath();c.moveTo(6+k*1.5,by+9);c.lineTo(5+k*2.6,by+16);c.lineTo(7+k*2.6,by+16);c.stroke()}}
 // neck + head
 c.fillStyle=MC.skin2;c.fillRect(-2.5,hy+5,5,7);
 const hg=c.createRadialGradient(-2,hy-3,1,0,hy,10);hg.addColorStop(0,'#f0caa0');hg.addColorStop(1,MC.skin2);c.fillStyle=hg;c.strokeStyle=I;c.lineWidth=1.4;c.beginPath();c.ellipse(0,hy,7.5,8.6,0,0,7);c.fill();c.stroke();
 // profile nose
 c.beginPath();c.moveTo(7,hy-2);c.lineTo(9.2,hy+2);c.lineTo(7,hy+3);c.fillStyle=hg;c.fill();c.stroke();
 // front hair cap
 if(o.hair){c.fillStyle=o.hair;c.beginPath();c.ellipse(-1,hy-4,8,6.5,-.2,Math.PI*.9,Math.PI*2.05);c.quadraticCurveTo(2,hy-6,-6,hy+4);c.closePath();c.fill()}
 else{c.fillStyle=o.hairc||'#3a2a1a';c.beginPath();c.ellipse(-1,hy-4,8,6,-.2,Math.PI*.9,Math.PI*2.0);c.closePath();c.fill()}
 // face
 c.strokeStyle=I;c.lineWidth=1;if(o.eyesClosed){c.beginPath();c.arc(3.6,hy-1,1.6,.2,2.9);c.stroke()}else{c.fillStyle='#fff';c.beginPath();c.ellipse(3.8,hy-1.2,1.9,1.1,0,0,7);c.fill();c.fillStyle=I;c.beginPath();c.arc(4.4,hy-1.2,.9,0,7);c.fill()}
 c.beginPath();c.moveTo(2,hy-3.8);c.quadraticCurveTo(4,hy-4.8,6,hy-3.6);c.stroke();
 c.beginPath();if(o.smile)c.arc(4.6,hy+3.4,1.8,.25,Math.PI-.7);else{c.moveTo(3.4,hy+4.4);c.lineTo(6,hy+4.2)}c.stroke();
 if(o.crown){c.fillStyle=o.crown;for(let i=-2;i<=2;i++){c.beginPath();c.ellipse(i*3.3,hy-9-(2-Math.abs(i))*.8,1.8,3.6,i*.45,0,7);c.fill()}}
 if(o.gcrown){c.fillStyle=MC.gold;c.strokeStyle=I;c.lineWidth=.8;c.beginPath();c.moveTo(-6,hy-7);c.lineTo(-6,hy-13);c.lineTo(-3,hy-10);c.lineTo(0,hy-15);c.lineTo(3,hy-10);c.lineTo(6,hy-13);c.lineTo(6,hy-7);c.closePath();c.fill();c.stroke()}
 // arm (sleeve + hand)
 const sx=1,sy=top+3;let hx,hyy,ex,ey;
 if(p==='point'){ex=10;ey=sy+8;hx=24;hyy=sy+5}else if(p==='heart'){ex=6;ey=sy+14;hx=1;hyy=sy+8}else if(p==='up'){ex=10;ey=sy-4;hx=14;hyy=sy-18}else if(kn){ex=10;ey=sy+12;hx=20;hyy=-2}else if(p==='give'){ex=9;ey=sy+12;hx=20;hyy=sy+10}else{ex=4;ey=sy+16;hx=5;hyy=sy+30}
 c.strokeStyle=I;c.lineWidth=7.5;c.beginPath();c.moveTo(sx,sy);c.quadraticCurveTo(ex,ey,hx,hyy);c.stroke();c.strokeStyle=sh(R,-.1);c.lineWidth=5;c.stroke();
 c.fillStyle=MC.skin;c.strokeStyle=I;c.lineWidth=1;c.beginPath();c.arc(hx,hyy,2.6,0,7);c.fill();c.stroke();
 if(o.emb)emblem(c,1,top+12,o.emb);
 c.restore()}
/* cast shadow on wall behind figure, with optional shape */
function wallShadow(c,x,y,s,kind,len,dir){c.save();c.translate(x,y);c.fillStyle='rgba(40,20,10,.22)';
 if(kind==='claw'){c.beginPath();c.moveTo(-8*s,0);c.lineTo(8*s,0);c.lineTo((dir*len+6)*s,-60*s);for(let i=0;i<4;i++){c.lineTo((dir*(len+10+i*5))*s,(-74+i*3)*s);c.lineTo((dir*(len+4+i*5))*s,(-62+i*2)*s)}c.closePath();c.fill()}
 else if(kind==='tree'){c.fillRect(-2*s,-60*s,4*s,60*s);c.beginPath();c.arc(0,-74*s,20*s,0,7);c.arc(-14*s,-62*s,12*s,0,7);c.arc(14*s,-62*s,12*s,0,7);c.fill()}
 c.restore()}
function flower(c,x,y,s,col){c.strokeStyle=MC.leaf;c.lineWidth=1;c.beginPath();c.moveTo(x,y);c.quadraticCurveTo(x-1,y-s,x,y-s*2.2);c.stroke();c.fillStyle=col;for(let i=0;i<5;i++){const a=i*1.256;c.beginPath();c.ellipse(x+Math.cos(a)*s*.6,y-s*2.2+Math.sin(a)*s*.6,s*.5,s*.32,a,0,7);c.fill()}c.fillStyle=MC.gold2;c.beginPath();c.arc(x,y-s*2.2,s*.3,0,7);c.fill()}
function feather(c,x,y,s,a){c.save();c.translate(x,y);c.rotate(a||0);c.scale(s,s);const g=c.createLinearGradient(0,-10,0,10);g.addColorStop(0,MC.gold2);g.addColorStop(1,MC.gold);c.fillStyle=g;c.beginPath();c.moveTo(0,-11);c.quadraticCurveTo(6,-3,1,10);c.quadraticCurveTo(-6,-2,0,-11);c.fill();c.strokeStyle='#8a6018';c.lineWidth=.6;c.beginPath();c.moveTo(0,-10);c.lineTo(.6,12);c.stroke();c.restore()}
/* ---------- scenes ---------- */
const MURAL2={
 /* 1 · Council of gods. Hidden: their shadows are claws reaching for the land; hers is a tree; a gold feather lies at her feet; she alone does not point. */
 m1(c,w,h){plaster(c,w,h,11);const fy=h*.8;
  // architecture: colonnade for depth
  for(let i=0;i<6;i++){const x=24+i*(w-48)/5;c.fillStyle='rgba(150,110,60,.25)';c.fillRect(x-6,22,12,fy-22);c.fillStyle='rgba(255,240,210,.25)';c.fillRect(x-6,22,3,fy-22);c.fillStyle='rgba(120,80,40,.3)';c.fillRect(x-9,20,18,5)}
  c.fillStyle='rgba(120,80,40,.18)';c.fillRect(12,fy,w-24,h-fy-12);
  const gods=[['#9c3a26','fire'],['#3f6f9c','frost'],['#4a4458','death'],['#6a4a8a','star'],['#2d6f6c','wave'],['#c4842e','sun'],['#5a3a2a','eye']];
  const xs=gods.map((g,i)=>w*.13+i*w*.095);
  gods.forEach((g,i)=>wallShadow(c,xs[i]+6,fy-24,.7,'claw',i<4?18:-18,i<4?1:-1));
  wallShadow(c,w*.9+10,fy-10,.8,'tree');
  gods.forEach((g,i)=>person(c,xs[i],fy-4,.66,{robe:g[0],dir:i<4?1:-1,pose:i===3?'up':'point',gcrown:true,halo:true,emb:g[1],hairc:'#2a1c12',noShadow:true}));
  // table + map
  const ty=fy-30;c.fillStyle='#6a3e1e';c.fillRect(w*.1,ty+8,w*.74,6);c.fillStyle=MC.ochre;c.strokeStyle=MC.ink;c.lineWidth=1.4;c.beginPath();c.moveTo(w*.07,ty);c.lineTo(w*.8,ty);c.lineTo(w*.78,ty+10);c.lineTo(w*.09,ty+10);c.closePath();c.fill();c.stroke();c.fillStyle='#7a4a22';c.fillRect(w*.09,ty+10,w*.69,18);c.strokeRect(w*.09,ty+10,w*.69,18);c.fillStyle='rgba(255,230,170,.25)';for(let i=0;i<7;i++)c.fillRect(w*.11+i*w*.097,ty+13,w*.07,12);
  c.fillStyle=MC.sky;c.beginPath();c.ellipse(w*.47,ty+3,30,4,0,0,7);c.fill();c.fillStyle=MC.leaf;c.beginPath();c.ellipse(w*.47,ty+3,14,2.4,.1,0,7);c.fill();
  person(c,w*.9,fy+6,.74,{robe:MC.white,mantle:'#c9b48a',dir:-1,pose:'heart',hair:MC.hair,crown:MC.leaf,halo:true,eyesClosed:true});
  feather(c,w*.83,fy+3,.6,1.3);
  frame(c,w,h);age(c,w,h,11)},
 /* 2 · The land breaks. Hidden: the cracks are seven fingers; one shard with a key-shaped gate sinks into the sea; a child looks back. */
 m2(c,w,h){plaster(c,w,h,23,'#b9d0c8','#e0cf9e');const sea=h*.62;
  const sg=c.createLinearGradient(0,sea,0,h);sg.addColorStop(0,'#5d8f96');sg.addColorStop(1,'#2e5560');c.fillStyle=sg;c.fillRect(12,sea,w-24,h-sea-12);
  c.strokeStyle='rgba(230,240,240,.5)';c.lineWidth=1;for(let y=sea+6;y<h-14;y+=7){c.beginPath();for(let x=14;x<w-14;x+=10)c.quadraticCurveTo(x+2.5,y-2,x+5,y),c.quadraticCurveTo(x+7.5,y+2,x+10,y);c.stroke()}
  c.fillStyle='#c9a46a';c.beginPath();c.moveTo(12,sea-4);c.lineTo(w*.32,sea-4);c.quadraticCurveTo(w*.36,sea+10,w*.3,h-12);c.lineTo(12,h-12);c.fill();c.beginPath();c.moveTo(w-12,sea-4);c.lineTo(w*.66,sea-4);c.quadraticCurveTo(w*.62,sea+10,w*.7,h-12);c.lineTo(w-12,h-12);c.fill();
  // land shards (3D slabs)
  const cx=w*.5,cy=h*.42;const shard=(dx,dy,a,sc,sink)=>{c.save();c.translate(cx+dx,cy+dy);c.rotate(a);c.scale(sc,sc);c.fillStyle='#7a5a34';c.beginPath();c.moveTo(-24,4);c.lineTo(20,0);c.lineTo(18,10);c.lineTo(-22,14);c.closePath();c.fill();c.fillStyle=MC.leaf;c.strokeStyle=MC.ink;c.lineWidth=1.2;c.beginPath();c.moveTo(-26,-6);c.lineTo(18,-10);c.lineTo(22,0);c.lineTo(-24,4);c.closePath();c.fill();c.stroke();
   c.fillStyle='#e8dcc0';c.fillRect(-8,-18,10,9);c.fillStyle=MC.red;c.beginPath();c.moveTo(-10,-18);c.lineTo(-3,-25);c.lineTo(4,-18);c.fill();if(sink){c.strokeStyle=MC.gold;c.lineWidth=1.4;c.beginPath();c.arc(10,-12,2.6,0,7);c.moveTo(10,-9.4);c.lineTo(10,-4);c.lineTo(12,-4);c.stroke()}c.restore()};
  shard(-92,-6,-.18,.9);shard(-40,-30,.06,1);shard(18,-22,-.08,.95);shard(70,-4,.16,.9);shard(-60,30,.1,.85);shard(40,26,-.12,.9);
  // sinking shard (Elia) half in water
  c.save();c.beginPath();c.rect(0,0,w,sea+14);c.clip();shard(w*.36-cx,sea-cy+6,.35,.8,true);c.restore();
  
  // seven-finger cracks radiating from a palm
  c.strokeStyle='rgba(46,28,16,.85)';c.lineWidth=1.8;for(let i=0;i<7;i++){const a=-2.6+i*.37;c.beginPath();c.moveTo(cx,cy+4);let x=cx,y=cy+4;for(let j=1;j<=4;j++){x=cx+Math.cos(a)*j*20+(j%2?3:-3);y=cy+4+Math.sin(a)*j*12;c.lineTo(x,y)}c.stroke()}
  // refugees on shore
  const ppl=[[.1,1],[.16,1],[.22,1],[.7,-1],[.77,-1],[.83,-1]];ppl.forEach(([fx,d],i)=>person(c,w*fx,sea+26+(i%3)*6,.42,{robe:[MC.red,MC.teal,MC.ochre][i%3],dir:d<0?1:-1,pose:'walk',hairc:'#2a1c12'}));
  person(c,w*.28,sea+34,.28,{robe:MC.white,dir:1,pose:'stand',hairc:'#2a1c12'}); // child looking back
  frame(c,w,h);age(c,w,h,23)},
 /* 3 · She leaves. Hidden: her footprints bloom; keys at her belt; the gods turn their faces away; the empty chair casts the only light. */
 m3(c,w,h){plaster(c,w,h,37);const fy=h*.8;
  for(let i=0;i<4;i++){const x=34+i*52;c.fillStyle='rgba(150,110,60,.25)';c.fillRect(x-7,22,14,fy-22);c.fillStyle='rgba(255,240,210,.22)';c.fillRect(x-7,22,3,fy-22)}
  c.fillStyle='#8a2c20';c.beginPath();c.moveTo(12,12);c.lineTo(w*.62,12);for(let i=6;i>=0;i--){const x=12+i*(w*.62-12)/6;c.quadraticCurveTo(x+(w*.62-12)/12,40,x,24)}c.closePath();c.fill();c.strokeStyle=MC.gold;c.lineWidth=1;c.stroke();
  // light through a door on the right
  const dg=c.createLinearGradient(w*.7,0,w,0);dg.addColorStop(0,'rgba(255,240,200,0)');dg.addColorStop(1,'rgba(255,240,200,.55)');c.fillStyle=dg;c.beginPath();c.moveTo(w*.64,fy);c.lineTo(w-12,22);c.lineTo(w-12,fy);c.fill();
  c.fillStyle='#3a2410';c.beginPath();c.moveTo(w*.86,fy);c.lineTo(w*.86,fy-64);c.quadraticCurveTo(w*.92,fy-80,w*.98,fy-64);c.lineTo(w*.98,fy);c.fill();
  const lg=c.createLinearGradient(0,fy-70,0,fy);lg.addColorStop(0,'#fff6d8');lg.addColorStop(1,'#f0d890');c.fillStyle=lg;c.beginPath();c.moveTo(w*.875,fy);c.lineTo(w*.875,fy-60);c.quadraticCurveTo(w*.92,fy-74,w*.965,fy-60);c.lineTo(w*.965,fy);c.fill();
  // table, gods turned away
  const ty=fy-26;c.fillStyle=MC.ochre;c.strokeStyle=MC.ink;c.lineWidth=1.4;c.beginPath();c.moveTo(14,ty);c.lineTo(w*.52,ty);c.lineTo(w*.51,ty+8);c.lineTo(14,ty+8);c.closePath();c.fill();c.stroke();
  [['#9c3a26','fire'],['#3f6f9c','frost'],['#4a4458','death'],['#6a4a8a','star']].forEach((g,i)=>person(c,32+i*38,fy+6,.7,{robe:g[0],dir:-1,pose:'point',gcrown:true,halo:true,emb:g[1],hairc:'#2a1c12'}));
  // the crown left on the table, softly lit
  const cg=c.createRadialGradient(w*.47,ty-3,0,w*.47,ty-3,16);cg.addColorStop(0,'rgba(255,240,170,.75)');cg.addColorStop(1,'rgba(255,240,170,0)');c.fillStyle=cg;c.beginPath();c.arc(w*.47,ty-3,16,0,7);c.fill();
  c.fillStyle=MC.leaf;for(let i=0;i<9;i++){const a=Math.PI*.95+i*.16;c.beginPath();c.ellipse(w*.47+Math.cos(a)*9,ty-1+Math.sin(a)*4,1.6,3.4,a+1.5,0,7);c.fill()}
  // footprints that bloom
  const cols=['#e88ab0','#f4f0e0','#f0c040'];for(let i=0;i<5;i++){const x=w*.53+i*15,y=fy+4-(i%2)*3;c.fillStyle='rgba(60,36,18,.35)';c.beginPath();c.ellipse(x,y,3.2,1.6,0,0,7);c.fill();flower(c,x+2,y-1,1.6+i*.25,cols[i%3])}
  person(c,w*.8,fy+8,.8,{robe:MC.white,mantle:'#c9b48a',dir:1,pose:'walk',hair:MC.hair,halo:true,keys:true});
  frame(c,w,h);age(c,w,h,37)},
 /* 4 · The edge of the world. Hidden: the rising sun is a feather; a tiny tent (Lumi's storage tent) waits on the horizon; her shadow forms the outline of the campfire statue. */
 m4(c,w,h){plaster(c,w,h,41,'#d8b47a','#ecd6a2');const gy=h*.6;
  {const sk=c.createLinearGradient(0,12,0,gy);sk.addColorStop(0,'#c08a5a');sk.addColorStop(.5,'#e4b47a');sk.addColorStop(1,'#f2d8a0');c.fillStyle=sk;c.fillRect(12,12,w-24,gy);c.strokeStyle='rgba(46,28,16,.6)';c.lineWidth=1;for(let i=0;i<5;i++){const bx=w*.2+i*22,by=34+(i%2)*8;c.beginPath();c.moveTo(bx-4,by);c.quadraticCurveTo(bx-2,by-3,bx,by);c.quadraticCurveTo(bx+2,by-3,bx+4,by);c.stroke()}c.fillStyle='rgba(255,240,210,.35)';for(let i=0;i<3;i++){c.beginPath();c.ellipse(w*.25+i*70,44+i*10,26,5,0,0,7);c.fill()}}
  // layered hills = depth
  const hill=(y,col,amp,ph)=>{c.fillStyle=col;c.beginPath();c.moveTo(12,h);for(let x=12;x<=w-12;x+=6)c.lineTo(x,y+Math.sin(x*.03+ph)*amp);c.lineTo(w-12,h);c.fill()};
  // feather sun
  const sx=w*.7,sy=gy-16;const sg=c.createRadialGradient(sx,sy,2,sx,sy,48);sg.addColorStop(0,'rgba(255,236,150,.9)');sg.addColorStop(1,'rgba(255,236,150,0)');c.fillStyle=sg;c.beginPath();c.arc(sx,sy,48,0,7);c.fill();
  c.save();c.beginPath();c.rect(0,0,w,gy);c.clip();feather(c,sx,sy-2,3.2,.5);c.restore();
  hill(gy-6,'rgba(150,120,90,.45)',5,1);hill(gy+4,'#b99a6a',4,3);
  // tiny tent on horizon
  c.fillStyle='#e9e1cc';c.strokeStyle=MC.ink;c.lineWidth=.8;c.beginPath();c.moveTo(w*.9,gy+2);c.lineTo(w*.92,gy-8);c.lineTo(w*.94,gy+2);c.closePath();c.fill();c.stroke();c.fillStyle='#3a5a8c';c.fillRect(w*.915,gy-4,3,6);
  hill(gy+18,'#8fa060',3,5);
  // her shadow = statue silhouette (long, toward viewer)
  c.fillStyle='rgba(40,25,10,.28)';c.beginPath();c.moveTo(w*.33,h*.86);c.lineTo(w*.2,h*.95);c.lineTo(w*.12,h*.95);c.lineTo(w*.15,h*.9);c.lineTo(w*.1,h*.9);c.lineTo(w*.22,h*.85);c.fill();
  person(c,w*.34,h*.9,.95,{robe:MC.white,mantle:'#c9b48a',dir:1,pose:'kneel',hair:MC.hair,halo:true,eyesClosed:true,keys:true});
  const r=mR(9),cols=['#d9534a','#f0c040','#f6f0e0','#8a6ad0','#e88ab0'];
  for(let i=0;i<70;i++){const a=r()*6.28,R=8+r()*70;const x=w*.42+Math.cos(a)*R*1.9,y=h*.86+Math.sin(a)*R*.22;if(y<gy+24||y>h-16||x<18||x>w-18)continue;flower(c,x,y,1.6+r()*1.8,cols[i%5])}
  frame(c,w,h);age(c,w,h,41)},
 /* 5 · Oil painting under the sea. Hidden: the plaza statue is the campfire statue; in the harbour a great sleeping eye (Leviathan) guards; three windows show three crowns (Corpse King, Astra, Leviathan were Elia's guardians). */
 m5(c,w,h){const r=mR(77);const sky=c.createLinearGradient(0,0,0,h);sky.addColorStop(0,'#7fb0c6');sky.addColorStop(.6,'#e8d8aa');c.fillStyle=sky;c.fillRect(0,0,w,h);
  // far city (atmospheric)
  for(let i=0;i<12;i++){const x=16+i*(w-32)/11,hh=30+r()*40;c.fillStyle='rgba(160,175,185,.7)';c.fillRect(x-9,h*.6-hh,18,hh);c.beginPath();c.moveTo(x-11,h*.6-hh);c.lineTo(x,h*.6-hh-10);c.lineTo(x+11,h*.6-hh);c.fill()}
  // harbour + sleeping eye
  c.fillStyle='#4f8090';c.fillRect(12,h*.58,w*.3,h*.1);c.strokeStyle='rgba(20,40,60,.8)';c.lineWidth=1.4;c.beginPath();c.arc(w*.16,h*.63,9,.25,Math.PI-.25);c.stroke();for(let i=0;i<5;i++){c.beginPath();c.moveTo(w*.16-6+i*3,h*.63+7);c.lineTo(w*.16-7+i*3.5,h*.63+10);c.stroke()}
  // near buildings
  const crowns=[3,6,9];for(let i=0;i<11;i++){const x=12+i*(w-24)/10,hh=50+r()*45,ww=26;c.fillStyle=['#e2cfaa','#d4b88c','#eadbb8'][i%3];c.fillRect(x-ww/2,h*.78-hh,ww,hh);c.fillStyle='rgba(0,0,0,.12)';c.fillRect(x+ww/2-6,h*.78-hh,6,hh);
   c.fillStyle=MC.red;c.beginPath();c.moveTo(x-ww/2-3,h*.78-hh);c.lineTo(x,h*.78-hh-15);c.lineTo(x+ww/2+3,h*.78-hh);c.fill();
   for(let k=0;k<2;k++){const wx=x-6,wy=h*.78-hh+10+k*18;c.fillStyle='#ffe7a8';c.fillRect(wx,wy,7,9);if(k===0&&crowns.includes(i)){c.fillStyle=i===3?'#d8d0c0':i===6?'#7ad0ff':'#3aa6a0';c.beginPath();c.moveTo(wx+.5,wy+7);c.lineTo(wx+.5,wy+3);c.lineTo(wx+2,wy+5);c.lineTo(wx+3.5,wy+2);c.lineTo(wx+5,wy+5);c.lineTo(wx+6.5,wy+3);c.lineTo(wx+6.5,wy+7);c.fill()}}}
  // plaza
  const pg=c.createLinearGradient(0,h*.78,0,h);pg.addColorStop(0,'#c8ab7a');pg.addColorStop(1,'#8f7550');c.fillStyle=pg;c.fillRect(0,h*.78,w,h);
  // statue on plinth (same as campfire statue)
  c.fillStyle='#9a9a92';c.fillRect(w*.8-8,h*.8-6,16,8);person(c,w*.8,h*.8-6,.32,{robe:'#b8b8b0',dir:-1,pose:'heart',hairc:'#9a9a92',eyesClosed:true});
  for(let i=0;i<8;i++)person(c,20+r()*(w-40),h*.88+r()*8,.26,{robe:[MC.red,MC.teal,MC.ochre,MC.blue][i%4],dir:r()<.5?1:-1,pose:r()<.5?'walk':'stand',hairc:'#2a1c12'});
  // the keeper — warm rim light
  const x=w*.46,y=h*.97;const lg=c.createRadialGradient(x,y-70,4,x,y-60,80);lg.addColorStop(0,'rgba(255,236,170,.55)');lg.addColorStop(1,'rgba(255,236,170,0)');c.fillStyle=lg;c.fillRect(0,0,w,h);
  person(c,x,y,1.05,{robe:MC.white,mantle:'#c9b48a',dir:1,pose:'give',hair:MC.hair,halo:true,smile:true,keys:true});
  c.strokeStyle=MC.gold;c.lineWidth=1.6;c.beginPath();c.arc(x+22,y-56,3.5,0,7);c.stroke();for(let k=0;k<3;k++){c.beginPath();c.moveTo(x+20+k*2,y-53);c.lineTo(x+19+k*3.2,y-44);c.lineTo(x+21.5+k*3.2,y-44);c.stroke()}
  // oil texture + sea damage
  for(let i=0;i<2200;i++){c.fillStyle=`rgba(${r()<.5?'0,0,0':'255,255,255'},${r()*.05})`;c.save();c.translate(r()*w,r()*h);c.rotate(r()*.6-.3);c.fillRect(0,0,3+r()*4,1.2);c.restore()}
  const wd=c.createLinearGradient(0,0,0,h);wd.addColorStop(0,'rgba(20,70,90,.4)');wd.addColorStop(.25,'rgba(20,70,90,0)');wd.addColorStop(.85,'rgba(20,70,90,0)');wd.addColorStop(1,'rgba(20,70,90,.45)');c.fillStyle=wd;c.fillRect(0,0,w,h);
  for(let i=0;i<22;i++){c.fillStyle=`rgba(40,110,100,${.18+r()*.25})`;c.beginPath();c.arc(r()<.5?8+r()*26:w-8-r()*26,r()*h,2+r()*6,0,7);c.fill()}
  c.fillStyle='rgba(240,240,230,.75)';for(let i=0;i<10;i++){c.beginPath();c.arc(w-14-r()*20,8+r()*30,1+r()*1.5,0,7);c.fill()}
  // gilded frame
  const fb=10;const fg=c.createLinearGradient(0,0,w,h);fg.addColorStop(0,'#f2d27a');fg.addColorStop(.5,'#a87a22');fg.addColorStop(1,'#e8c060');c.strokeStyle=fg;c.lineWidth=fb;c.strokeRect(fb/2,fb/2,w-fb,h-fb);c.strokeStyle='rgba(60,30,10,.7)';c.lineWidth=1.2;c.strokeRect(fb,fb,w-fb*2,h-fb*2);c.strokeRect(1,1,w-2,h-2)},
 /* 6 · The first bloom (garden). Lumina kneels by the stone arch; the first flowers and butterflies rise from her hand. Hidden: one gold butterfly on the feather carving. */
 m6(c,w,h){plaster(c,w,h,61,'#cfe0b8','#e6d6a4');const gy=h*.62;
  // forest edge (layers)
  const tr=(x,y,s,col)=>{c.fillStyle='#5a3e22';c.fillRect(x-2*s,y-14*s,4*s,14*s);c.fillStyle=col;c.beginPath();c.arc(x,y-20*s,12*s,0,7);c.arc(x-8*s,y-14*s,8*s,0,7);c.arc(x+8*s,y-14*s,8*s,0,7);c.fill()};
  for(let i=0;i<9;i++)tr(18+i*(w-36)/8,gy-4,.9,'rgba(70,110,70,.55)');for(let i=0;i<6;i++)tr(24+i*(w-48)/5+12,gy+6,1.15,'#4f7f40');
  // clearing ground
  const gg=c.createRadialGradient(w*.5,h*.86,10,w*.5,h*.86,w*.6);gg.addColorStop(0,'#9cc878');gg.addColorStop(1,'#78a85a');c.fillStyle=gg;c.beginPath();c.ellipse(w*.5,h*.88,w*.48,h*.3,0,0,7);c.fill();
  // pond
  c.fillStyle='#6fb6cc';c.strokeStyle=MC.ink;c.lineWidth=1.2;c.beginPath();c.ellipse(w*.76,h*.84,34,10,0,0,7);c.fill();c.stroke();c.fillStyle='#3e8a4a';c.beginPath();c.arc(w*.72,h*.84,4,.3,6);c.fill();c.fillStyle='#f0b8d0';c.beginPath();c.arc(w*.8,h*.83,3,0,7);c.fill();
  // stone arch
  const ax=w*.3,ay=h*.86;c.fillStyle='#b4b0a0';c.strokeStyle=MC.ink;c.lineWidth=1.5;c.fillRect(ax-26,ay-62,11,62);c.strokeRect(ax-26,ay-62,11,62);c.fillRect(ax+15,ay-62,11,62);c.strokeRect(ax+15,ay-62,11,62);
  c.beginPath();c.moveTo(ax-29,ay-62);c.quadraticCurveTo(ax,ay-92,ax+29,ay-62);c.lineTo(ax+29,ay-54);c.quadraticCurveTo(ax,ay-80,ax-29,ay-54);c.closePath();c.fill();c.stroke();
  c.strokeStyle=MC.leaf;c.lineWidth=1.6;c.beginPath();c.moveTo(ax-22,ay);c.quadraticCurveTo(ax-32,ay-30,ax-18,ay-70);c.stroke();
  feather(c,ax,ay-80,.42,0);
  // Lumina kneeling, hand on the ground
  person(c,w*.5,h*.92,.72,{robe:MC.white,mantle:'#c9b48a',dir:1,pose:'kneel',hair:MC.hair,halo:true,eyesClosed:true,keys:true});
  // first flowers spreading from her hand
  const r=mR(66),cols=['#e05a7a','#f0c040','#f6f0e0','#8a6ad0','#6ac8e8'];
  for(let i=0;i<60;i++){const a=r()*6.28,R=6+r()*90,x=w*.6+Math.cos(a)*R*1.5,y=h*.9+Math.sin(a)*R*.16;if(y<h*.74||y>h-16||x<18||x>w-18)continue;flower(c,x,y,1.4+(1-R/96)*1.8,cols[i%5])}
  const gl=c.createRadialGradient(w*.6,h*.9,2,w*.6,h*.9,40);gl.addColorStop(0,'rgba(255,245,190,.7)');gl.addColorStop(1,'rgba(255,245,190,0)');c.fillStyle=gl;c.beginPath();c.arc(w*.6,h*.9,40,0,7);c.fill();
  // butterflies rising
  const bf=(x,y,s,col)=>{c.fillStyle=col;c.strokeStyle=MC.ink;c.lineWidth=.6;c.beginPath();c.ellipse(x-3*s,y-2*s,3.4*s,2.8*s,-.5,0,7);c.ellipse(x+3*s,y-2*s,3.4*s,2.8*s,.5,0,7);c.fill();c.stroke();c.beginPath();c.ellipse(x-2.4*s,y+2*s,2.2*s,1.8*s,.4,0,7);c.ellipse(x+2.4*s,y+2*s,2.2*s,1.8*s,-.4,0,7);c.fill();c.fillStyle=MC.ink;c.fillRect(x-.5,y-3*s,1,6*s)};
  const bc=['#8fe0f0','#f0a8d8','#f6e47a','#b8a0f0','#8af0c0'];for(let i=0;i<9;i++)bf(w*.6+Math.sin(i*1.7)*40+i*6,h*.8-i*9-r()*8,1.1,bc[i%5]);
  bf(ax+6,ay-86,1.2,'#f0c840');
  frame(c,w,h);age(c,w,h,61)},
 /* 3½ · The traveller (back of the oasis wall). Lumina kneels at the oasis and drinks; keys in her other hand; one key falls into the reeds. */
 m35(c,w,h){plaster(c,w,h,35,'#e8c890','#d8b47a');const gy=h*.6;
  const sk=c.createLinearGradient(0,12,0,gy);sk.addColorStop(0,'#e0a860');sk.addColorStop(1,'#f4dca0');c.fillStyle=sk;c.fillRect(12,12,w-24,gy-12);
  c.fillStyle='#ffe9a0';c.beginPath();c.arc(w*.82,gy*.42,16,0,7);c.fill();c.strokeStyle='rgba(255,230,150,.6)';c.lineWidth=1.5;for(let i=0;i<12;i++){const a=i*.52;c.beginPath();c.moveTo(w*.82+Math.cos(a)*20,gy*.42+Math.sin(a)*20);c.lineTo(w*.82+Math.cos(a)*27,gy*.42+Math.sin(a)*27);c.stroke()}
  const dune=(y,col,amp,ph)=>{c.fillStyle=col;c.beginPath();c.moveTo(12,h-12);for(let x=12;x<=w-12;x+=6)c.lineTo(x,y+Math.sin(x*.02+ph)*amp);c.lineTo(w-12,h-12);c.fill()};
  dune(gy-6,'#d9b070',6,1);dune(gy+6,'#cda060',5,3);
  // footprints across the desert
  c.fillStyle='rgba(120,80,30,.45)';for(let i=0;i<8;i++){c.beginPath();c.ellipse(w-30-i*18,gy+10+i*3+(i%2)*3,2.6,1.3,0,0,7);c.fill()}
  // oasis: water + palms
  c.fillStyle='#4aa8c0';c.strokeStyle=MC.ink;c.lineWidth=1.2;c.beginPath();c.ellipse(w*.42,h*.82,64,14,0,0,7);c.fill();c.stroke();
  c.fillStyle='rgba(255,255,255,.5)';c.beginPath();c.ellipse(w*.36,h*.8,16,2.5,0,0,7);c.fill();
  const palm=(x,y,hh,ln)=>{c.strokeStyle='#6a4a22';c.lineWidth=4;c.beginPath();c.moveTo(x,y);c.quadraticCurveTo(x+ln*.5,y-hh*.5,x+ln,y-hh);c.stroke();for(let k=0;k<6;k++){const a=-Math.PI/2+(k-2.5)*.6;c.strokeStyle=k%2?'#4a7a34':'#5f9040';c.lineWidth=3;c.beginPath();c.moveTo(x+ln,y-hh);c.quadraticCurveTo(x+ln+Math.cos(a)*16,y-hh+Math.sin(a)*12-6,x+ln+Math.cos(a)*28,y-hh+Math.sin(a)*14+10);c.stroke()}};
  palm(w*.16,h*.84,62,8);palm(w*.7,h*.8,54,-8);palm(w*.24,h*.86,44,10);
  // reeds with a falling key
  for(let k=0;k<8;k++){c.strokeStyle=k%2?'#3e7a30':'#5a9a44';c.lineWidth=1.6;c.beginPath();c.moveTo(w*.6+k*3,h*.86);c.quadraticCurveTo(w*.6+k*3-2,h*.8,w*.6+k*3.4,h*.72-(k%3)*4);c.stroke()}
  c.save();c.translate(w*.62,h*.74);c.rotate(.7);c.strokeStyle='#c07a3a';c.lineWidth=1.6;c.beginPath();c.arc(0,-4,2.6,0,7);c.moveTo(0,-1.4);c.lineTo(0,6);c.lineTo(2.4,6);c.stroke();c.restore();
  c.strokeStyle='rgba(192,122,58,.55)';c.setLineDash([2,3]);c.beginPath();c.moveTo(w*.54,h*.7);c.quadraticCurveTo(w*.6,h*.66,w*.62,h*.73);c.stroke();c.setLineDash([]);
  // Lumina kneeling, cupping water
  person(c,w*.47,h*.86,.7,{robe:MC.white,mantle:'#c9b48a',dir:1,pose:'kneel',hair:MC.hair,halo:true,eyesClosed:true,keys:true});
  frame(c,w,h);age(c,w,h,35)}
};

return MURAL2})();
function murPaint(root){const L=[...(root||document).querySelectorAll('canvas[data-mur]')];L.forEach((cv,i)=>{const k=cv.dataset.mur,f=MURW[k];if(!f)return;const W=Math.max(200,Math.round(cv.clientWidth||300)),H=Math.round(W*(k==='m5'?.69:.58)),d=Math.min(2,window.devicePixelRatio||1);cv.width=W*d;cv.height=H*d;cv.style.height=H+'px';const c=cv.getContext('2d');c.setTransform(d,0,0,d,0,0);try{f(c,W,H)}catch(e){}setTimeout(()=>{cv.style.opacity=1},120+i*450)})}
