/* ---------- drawing ---------- */
const lookHv=p=>{const u=p.eq&&p.eq.head,x=u&&p.inv.find(y=>y.u===u);return x&&IT[x.id]&&IT[x.id].hv||''};
const DEFW={nv:'dagger',sw:'sword',mg:'staff',ar:'bow',ac:'mace',kn:'sword',wz:'staff',ht:'bow',pr:'mace',rk:'sword',wl:'staff',rg:'bow',ab:'mace',th:'dagger',as:'katar',gx:'katar',ro:'dagger',sc:'dagger',mc:'mace',bs:'mace',mt:'mace'};const ROBE={mg:1,ac:1,wz:1,pr:1};
/* ---------- characters v2: outlined + shaded, one distinct outfit per job ---------- */
const CSK='#ffdcbf';
function cP(x,y,w,h,r){g.beginPath();if(g.roundRect)g.roundRect(x,y,w,h,r);else g.rect(x,y,w,h)}
function cF(col,x0,y0,x1,y1){shade(col,x0,y0,x1,y1,1.1)}
function cGlow(x,y,r,rgb,a){const gr=g.createRadialGradient(x,y,0,x,y,r);gr.addColorStop(0,`rgba(${rgb},${a||.7})`);gr.addColorStop(1,`rgba(${rgb},0)`);g.fillStyle=gr;g.fillRect(x-r,y-r,r*2,r*2)}
function cStar(x,y,r,col){g.fillStyle=col;g.beginPath();for(let i=0;i<10;i++){const a=i*Math.PI/5-Math.PI/2,q=i%2?r*.42:r;g.lineTo(x+Math.cos(a)*q,y+Math.sin(a)*q)}g.closePath();g.fill();g.lineWidth=.8;g.strokeStyle=OL;g.stroke()}
function cCross(x,y,s,col){g.beginPath();g.rect(x-s*.22,y-s,s*.44,s*2);g.rect(x-s*.7,y-s*.45,s*1.4,s*.44);g.fillStyle=col;g.fill()}
function cScarf(x,y,len,col,t,w){const wv=Math.sin(t/180)*2.5,wv2=Math.sin(t/180+1.3)*3;g.beginPath();g.moveTo(x,y-w/2);g.bezierCurveTo(x-len*.35,y-w/2+wv,x-len*.7,y+wv2-2,x-len,y+wv2);g.lineTo(x-len+1,y+wv2+w*.8);g.bezierCurveTo(x-len*.65,y+wv2+w*.6,x-len*.3,y+w/2+wv,x,y+w/2);g.closePath();cF(col,x-len,y-w,x,y+w)}
function cPauld(x,y,rx,ry,col,spike){g.beginPath();g.ellipse(x,y,rx,ry,0,Math.PI*1.05,Math.PI*1.95+.9);g.closePath();cF(col,x-rx,y-ry,x+rx,y+ry);if(spike){g.beginPath();g.moveTo(x-2,y-ry+1);g.lineTo(x-1,y-ry-5);g.lineTo(x+2,y-ry+1);g.closePath();cF('#e8c45a',x-2,y-ry-5,x+2,y-ry)}}
/* per-job palette + parts. b body, b2 dark, tr trim, lg legs, bt boots, sl sleeve, robe = long robe */
const CJ={
 nv:{b:'#b4875a',b2:'#7a5a3a',tr:'#e8d2a6',lg:'#5a4632',bt:'#4a3424'},
 sw:{b:'#4d78c8',b2:'#2f4f8f',tr:'#e2c35a',lg:'#3a3a4a',bt:'#5a3a22',sl:'#3f64a8'},
 kn:{b:'#34466e',b2:'#1e2a46',tr:'#d8b44a',lg:'#2a3346',bt:'#8e98a8',sl:'#8e98a8',arm:'#b9c3d3'},
 rk:{b:'#5a1c2c',b2:'#2a0c16',tr:'#e8c060',lg:'#2a1a22',bt:'#5a5f6e',sl:'#5a5f6e',arm:'#6e7486'},
 mg:{b:'#6b3fa6',b2:'#3f2168',tr:'#f0c94a',lg:'#3f2168',bt:'#3a2a1a',robe:1},
 wz:{b:'#24347e',b2:'#141c4a',tr:'#f2c33a',lg:'#141c4a',bt:'#2a1a12',robe:1},
 wl:{b:'#3e1660',b2:'#1a0830',tr:'#ff5ac8',lg:'#1a0830',bt:'#1a0830',robe:1},
 ar:{b:'#3d8b4f',b2:'#25603a',tr:'#c79b5a',lg:'#4a3a2a',bt:'#6b4423'},
 ht:{b:'#5a6a3a',b2:'#3a4622',tr:'#c8343a',lg:'#3a3a2a',bt:'#6b4423',sl:'#6b4423'},
 rg:{b:'#2a4a36',b2:'#14261c',tr:'#e8e0c8',lg:'#22301f',bt:'#4a3424',sl:'#3a5a44'},
 ac:{b:'#f4f1ea',b2:'#cfc7b6',tr:'#c8343a',lg:'#cfc7b6',bt:'#6b4423',robe:1},
 pr:{b:'#f6f2e8',b2:'#2f4f8f',tr:'#d8b44a',lg:'#2f4f8f',bt:'#3a2a1a',robe:1},
 ab:{b:'#fbf8f0',b2:'#7a2a8a',tr:'#ffd84a',lg:'#e8e0d0',bt:'#c9a24a',robe:1},
 th:{b:'#4a5a4a',b2:'#2a3328',tr:'#c8a040',lg:'#3a3328',bt:'#2a2018',sl:'#5a6a5a'},
 as:{b:'#3a2a4a',b2:'#1a1226',tr:'#c8343a',lg:'#221a2e',bt:'#1a1226'},
 gx:{b:'#24163a',b2:'#0e0818',tr:'#c8202a',lg:'#181024',bt:'#0e0818',sl:'#2e2048'},
 ro:{b:'#6a3a2a',b2:'#3a1e14',tr:'#d8b44a',lg:'#3a2a22',bt:'#2a1a12',sl:'#7a4a32'},
 sc:{b:'#22222a',b2:'#0c0c10',tr:'#c8343a',lg:'#18181e',bt:'#0c0c10',sl:'#2c2c36'}};
Object.assign(CJ,{mc:{b:'#c88a3a',b2:'#7a4a1a',tr:'#e8c45a',lg:'#5a4632',bt:'#4a3424',sl:'#d8a060'},bs:{b:'#5a3a22',b2:'#2a1a10',tr:'#ff8a3a',lg:'#3a2a20',bt:'#2a1a10',sl:'#e8b890'},mt:{b:'#4a5a6a',b2:'#22303a',tr:'#ffb43a',lg:'#3a4450',bt:'#6a7a8a',sl:'#7a8a9a'}});
function cHair(o,back){const hc=o.hair||'#3a2a20',hs=o.hs|0,dk=shd(hc,-.12);
 if(back){
  if(hs===1){g.beginPath();g.moveTo(-12,-50);g.quadraticCurveTo(-17,-36,-15,-21);g.quadraticCurveTo(-6,-17,0,-20);g.quadraticCurveTo(8,-18,14,-22);g.quadraticCurveTo(15,-40,11,-52);g.closePath();cF(dk,-17,-52,15,-18)}
  if(hs===2){const sw=Math.sin(now()/260)*2;g.beginPath();g.moveTo(-9,-50);g.bezierCurveTo(-22,-52,-20+sw,-36,-17+sw,-24);g.quadraticCurveTo(-13+sw,-30,-11,-36);g.quadraticCurveTo(-8,-44,-6,-46);g.closePath();cF(dk,-22,-52,-6,-24);cP(-12,-50,4,5,1.5);cF('#c8343a',-12,-50,-8,-45)}
  if(hs===4){g.beginPath();g.arc(-5,-56,6,0,7);cF(dk,-11,-62,1,-50);g.strokeStyle='rgba(255,255,255,.35)';g.lineWidth=1;g.beginPath();g.arc(-6,-57,3,3.4,4.8);g.stroke();cP(-8,-52.5,7,2.4,1);cF('#e8c45a',-8,-53,-1,-50)}
  g.beginPath();g.arc(0,-43,12.2,Math.PI*.8,Math.PI*2.2);g.lineTo(11,-33);g.lineTo(-11,-33);g.closePath();cF(dk,-12,-55,12,-33);
  if(hs===3){g.beginPath();g.moveTo(-12,-40);g.lineTo(-17,-46);g.lineTo(-12,-48);g.lineTo(-16,-55);g.lineTo(-8,-54);g.lineTo(-9,-60);g.lineTo(-2,-55);g.closePath();cF(dk,-17,-60,-2,-40)}
  return}
 g.beginPath();
 if(hs===3){g.moveTo(-12.4,-38);g.lineTo(-13.5,-49);g.lineTo(-9,-53);g.lineTo(-8,-60);g.lineTo(-3,-55);g.lineTo(1,-62);g.lineTo(4,-55.5);g.lineTo(10,-59);g.lineTo(10,-53);g.lineTo(15,-51);g.lineTo(12.6,-41);g.lineTo(9,-46);g.lineTo(7,-42);g.lineTo(4,-47);g.lineTo(1,-43);g.lineTo(-2,-47.5);g.lineTo(-5,-43);g.lineTo(-7.5,-46.5);g.lineTo(-10,-41)}
 else{g.moveTo(-12.4,-38);g.quadraticCurveTo(-13.4,-55,0,-55.2);g.quadraticCurveTo(13,-55,12.6,-41);g.quadraticCurveTo(9,-46,6,-44.5);g.quadraticCurveTo(3,-48,-1,-45.5);g.quadraticCurveTo(-5,-48.5,-7.5,-44.5);g.quadraticCurveTo(-10,-44,-12.4,-38)}
 g.closePath();cF(hc,-12,-55,12,-38);
 if(hs===1){for(const s of[-1,1]){g.beginPath();g.moveTo(11*s,-46);g.quadraticCurveTo(14.5*s,-35,12*s,-25);g.lineTo(8.5*s,-28);g.quadraticCurveTo(10.5*s,-37,8*s,-44);g.closePath();cF(hc,8*s,-46,14*s,-25)}}
 g.strokeStyle='rgba(255,255,255,.4)';g.lineWidth=1.1;g.beginPath();g.arc(-2,-48,5,3.7,4.7);g.stroke()}
const FIRIS={sw:'#3a78e0',mg:'#9a52e8',ar:'#2fa05a',ac:'#d09a28',th:'#d83a4a',mc:'#a0652a',nv:'#6a4a30'};
function cFace(c,o,t){const L=CLS[c]&&CLS[c].base||c,mask=c==='th'||c==='as'||c==='gx',ir=c==='gx'?'#ff3a50':c==='wl'?'#e050ff':c==='rk'?'#3ae0ff':c==='ab'?'#ffd84a':FIRIS[L]||'#5a4030';
 const hb=(idPh(o)*7300)%4000,bl=((t+hb)%4200)<130;
 for(const ex of[5.2,-.8]){if(bl){g.strokeStyle='#2a2238';g.lineWidth=1.1;g.beginPath();g.moveTo(ex-2,-39.6);g.quadraticCurveTo(ex,-38.4,ex+2,-39.6);g.stroke();continue}
  g.fillStyle='#2a2238';el(ex,-40,2.15,3.1);const gr=g.createLinearGradient(0,-41.5,0,-37.2);gr.addColorStop(0,'rgba(0,0,0,0)');gr.addColorStop(1,ir);g.fillStyle=gr;el(ex,-39.3,1.75,2.2);
  g.fillStyle='#fff';el(ex+.6,-41.3,.85,1.05);el(ex-.75,-38.4,.42,.42)}
 g.strokeStyle='#2a2238';g.lineCap='round';g.lineWidth=.95;g.beginPath();
 if(L==='sw'||c==='rk'||c==='kn'){g.moveTo(-3.1,-44.8);g.lineTo(1.2,-43.6);g.moveTo(3.2,-43.6);g.lineTo(7.6,-44.8)}
 else if(L==='mg'){g.moveTo(-2.8,-44.3);g.quadraticCurveTo(-.8,-45.6,1.2,-44.6);g.moveTo(3.4,-44.6);g.quadraticCurveTo(5.4,-45.6,7.4,-44.3)}
 else if(L==='ar'){g.moveTo(-2.8,-44.2);g.quadraticCurveTo(-.8,-45,1.2,-44.4);g.moveTo(3.4,-45.2);g.quadraticCurveTo(5.4,-46.4,7.4,-45.4)}
 else if(L==='ac'){g.moveTo(-2.8,-44.4);g.quadraticCurveTo(-.8,-45.2,1.2,-44.9);g.moveTo(3.2,-44.9);g.quadraticCurveTo(5.2,-45.2,7.2,-44.4)}
 else if(L==='th'){g.moveTo(-3.2,-45);g.lineTo(1.3,-43.4);g.moveTo(3.1,-43.4);g.lineTo(7.8,-45)}
 else if(L==='mc'){g.moveTo(-2.8,-45);g.quadraticCurveTo(-.8,-46.4,1.2,-45.2);g.moveTo(3.4,-45.2);g.quadraticCurveTo(5.4,-46.4,7.4,-45)}
 else{g.moveTo(-2.6,-44.4);g.quadraticCurveTo(-.8,-45.2,1,-44.6);g.moveTo(3.4,-44.6);g.quadraticCurveTo(5.2,-45.2,7,-44.4)}g.stroke();
 if(mask){g.beginPath();g.moveTo(-11.5,-38.5);g.quadraticCurveTo(1,-36,11.8,-39);g.quadraticCurveTo(11,-31,1,-30.6);g.quadraticCurveTo(-9,-31,-11.5,-38.5);g.closePath();cF(c==='th'?'#5a6a5a':c==='as'?'#c8343a':'#2a2236',-12,-39,12,-30);if(c==='gx'){g.save();g.globalCompositeOperation='lighter';cGlow(5.2,-39.6,4,'255,40,70',.5);cGlow(-.8,-39.6,4,'255,40,70',.5);g.restore()}return}
 g.fillStyle='rgba(255,120,130,.42)';el(7.6,-36,2.5,1.4);el(-3.3,-36,2.3,1.4);g.fillStyle='rgba(255,255,255,.5)';el(8.2,-36.4,.5,.3);el(-2.7,-36.4,.5,.3);
 if(c==='ro'){g.strokeStyle=OL;g.lineWidth=1;g.beginPath();g.moveTo(-6,-46);g.lineTo(9,-37);g.stroke();g.fillStyle='#1a1212';el(5.2,-40,2.6,2.4)}}
/* things worn on the back: drawn before the body */

/* archer-line outfit v0.8.12: leaf cloak + leaf mantle/clasp + leather bracer */
const LC={ar:{L:21,c:'#3f9a52',c2:'#2a7040',lf:'#8fd36a',ve:'#1f5530',br:'#8a5a2b',st:'#e8d3a0',cl:'#e8c45a',n:6},
 ht:{L:27,c:'#6a7a3c',c2:'#4a5a28',lf:'#a8b860',ve:'#2f3a18',br:'#5a3a1b',st:'#c8343a',cl:'#c8343a',n:7},
 rg:{L:30,c:'#2f6e58',c2:'#1f4a3c',lf:'#e6f2ea',ve:'#7ee0f0',br:'#2a2a30',st:'#7ee0f0',cl:'#7ee0f0',n:8,gl:1}};
function leafAt(x,y,r,a,col,ve){g.save();g.translate(x,y);g.rotate(a);g.beginPath();g.moveTo(0,-r);g.quadraticCurveTo(r*.62,0,0,r);g.quadraticCurveTo(-r*.62,0,0,-r);g.closePath();g.fillStyle=col;g.fill();if(ve){g.strokeStyle=ve;g.lineWidth=.45;g.beginPath();g.moveTo(0,-r*.8);g.lineTo(0,r*.8);g.stroke()}g.restore()}
function leafCloak(c,o,t){const P=LC[c];if(!P)return;const mv=o.mv,w=Math.sin(t/(mv?150:460))*(mv?2.6:1.1),w2=Math.sin(t/(mv?150:460)+1.2)*(mv?2:.8),L=P.L,bx=-20-(mv?5:0)-w,by=-33+L;
 g.beginPath();g.moveTo(5,-33.5);g.quadraticCurveTo(-1,-35,-8.5,-33);g.quadraticCurveTo(-17,-24,bx,by-1+w2*.3);
 const n=P.n,x0=bx,x1=1.5;for(let i=0;i<n;i++){const xa=x0+(x1-x0)*i/n,xb=x0+(x1-x0)*(i+1)/n,ya=by+(i/n)*1.5+w2*.3*(1-i/n),yb=by+((i+1)/n)*1.5;g.quadraticCurveTo((xa+xb)/2,Math.max(ya,yb)+3.2,xb,yb)}
 g.quadraticCurveTo(3,-20,5,-33.5);g.closePath();cF(P.c,bx,-35,5,by+3);
 g.save();g.clip();for(let i=0;i<9;i++){const fx=-12+((i*5.3)%15)-w*.4*(i/9),fy=-29+((i*7.1)%(L-4));leafAt(fx,fy,2.1+(i%3)*.5,.6+i*.7,P.c2,null)}
 g.fillStyle='rgba(0,0,0,.14)';g.fillRect(bx-2,-24,30,L)
 g.restore();
 for(let i=0;i<n;i++){const xb=x0+(x1-x0)*(i+.5)/n,yb=by+(i+.5)/n*1.5+2.2;leafAt(xb,yb-.6,1.9,Math.PI/2+.25+Math.sin(t/300+i)*.12*(mv?2:1),P.lf,P.ve)}
 if(P.gl&&GFX>0){g.save();g.globalCompositeOperation='lighter';for(let i=0;i<3;i++){const p=((t/1600)+i/3)%1;g.fillStyle=`rgba(126,224,240,${.55*(1-p)})`;leafAt(bx+4+i*5,by-p*14,1.3,t/500+i,`rgba(126,224,240,${.6*(1-p)})`,null)}g.restore()}}

function leafMantle(c,o,t){const P=LC[c];if(!P)return;const n=5,yh=-26.2;g.beginPath();g.moveTo(-9.8,-34.6);g.quadraticCurveTo(0,-37.4,9.8,-34.6);g.quadraticCurveTo(10.8,-31,10.6,yh);
 for(let i=0;i<n;i++){const xa=10.6-21.2*i/n,xb=10.6-21.2*(i+1)/n;g.quadraticCurveTo((xa+xb)/2,yh+3.4-(i%2)*.6,xb,yh)}g.quadraticCurveTo(-10.8,-31,-9.8,-34.6);g.closePath();cF(P.c,-11,-37,11,-23);
 g.save();g.clip();for(let i=0;i<6;i++)leafAt(-8+i*3.3,-31.5+(i%2)*2.6,1.7,.7+i*.9,P.c2,null);g.restore();
 for(let i=0;i<n;i++){const xm=10.6-21.2*(i+.5)/n;leafAt(xm,yh+2.4,1.5,Math.PI/2+(i-2)*.12,P.lf,P.ve)}
 g.strokeStyle='rgba(0,0,0,.18)';g.lineWidth=.6;g.beginPath();g.moveTo(-6,-33.6);g.quadraticCurveTo(0,-35.4,6,-33.6);g.stroke()}
function bracer(c){const P=LC[c];if(!P)return;cP(-2.9,6.6,5.8,5.4,1.4);cF(P.br,-3,6.6,3,12);g.strokeStyle=P.st;g.lineWidth=.6;g.beginPath();g.moveTo(-2.4,8.4);g.lineTo(2.4,8.4);g.moveTo(-2.4,10.4);g.lineTo(2.4,10.4);g.stroke();if(P.gl){g.fillStyle='#bff6ff';el(0,9.4,.7,.7)}}
function leafClasp(c,t){const P=LC[c];if(!P)return;leafAt(1.6,-30.6,2.4,.9,P.lf,P.ve);g.beginPath();g.arc(.4,-31.2,1.25,0,7);g.fillStyle=P.cl;g.fill();g.lineWidth=.5;g.strokeStyle=OL;g.stroke();if(P.gl&&GFX>0)cGlow(.4,-31.2,4,'126,224,240',.5+.2*Math.sin(t/300))}
function cBack(c,o,t){if(c==='santa')xmSack(t);if(LC[c])leafCloak(c,o,t);
 if(c==='mc'){g.beginPath();g.moveTo(-10,-18);g.lineTo(-15,-24);g.strokeStyle=OL;g.lineWidth=3;g.stroke();g.strokeStyle='#8a6038';g.lineWidth=1.6;g.stroke();cP(-38,-22,24,14,2);cF('#a87a48',-38,-22,-14,-8);for(const[x,w,cc]of[[-36,7,'#c8343a'],[-28,6,'#3d7bff'],[-21,6,'#e8c45a']]){cP(x,-29,w,7,1);cF(cc,x,-29,x+w,-22)}g.beginPath();g.arc(-31,-5,5,0,7);cF('#5a4632',-36,-10,-26,0);g.fillStyle='#c9a070';el(-31,-5,1.6,1.6)}
 else if(c==='bs'){g.save();g.translate(-6,-24);g.rotate(-.6);cP(-1.5,-14,3,28,1.2);cF('#6b4423',-2,-14,2,14);cP(-6,-20,12,8,1.5);cF('#8e98a8',-6,-20,6,-12);g.restore()}
 else if(c==='mt'){cP(-17,-34,12,24,3);cF('#5a6a7a',-17,-34,-5,-10);for(const y of[-30,-22])cP(-21,y,4,6,1),cF('#3a4450',-21,y,-17,y+6);g.beginPath();g.arc(-11,-24,3,0,7);cF('#ffb43a',-14,-27,-8,-21);cGlow(-11,-24,7,'255,180,60',.5);for(let i=0;i<3;i++){const p=((t/900)+i/3)%1;g.fillStyle=`rgba(140,140,150,${.45*(1-p)})`;el(-19-p*6,-36-p*16,2.5+p*4,2+p*3)}}
 if(c==='nv'){cP(-14,-31,7,14,3);cF('#8a6a48',-14,-31,-7,-17);g.fillStyle='#5a4632';g.fillRect(-14,-26,7,2)}
 else if(c==='sw'){g.beginPath();g.moveTo(-7,-31);g.lineTo(-13,-12);g.lineTo(-3,-14);g.lineTo(2,-31);g.closePath();cF('#b8333a',-13,-31,2,-12)}
 else if(c==='kn'||c==='rk'){const rk=c==='rk',w=Math.sin(t/260)*1.5;g.beginPath();g.moveTo(-8,-32);g.lineTo(8,-32);g.quadraticCurveTo(11,-16,13+w,-2);
  if(rk){for(let i=0;i<5;i++){const x=13+w-i*6.5;g.lineTo(x-3,i%2?-5:1);g.lineTo(x-6.5,-2)}}else g.lineTo(-15+w,-2);
  g.quadraticCurveTo(-12,-16,-8,-32);g.closePath();cF(rk?'#2a0c16':'#8a1f2a',-15,-32,13,0);if(rk){g.strokeStyle='#e8c060';g.lineWidth=1;g.beginPath();g.moveTo(-8,-31);g.quadraticCurveTo(-12,-16,-14+w,-3);g.stroke()}}
 else if(c==='ar'||c==='ht'||c==='rg'){g.save();g.translate(-9,-30);g.rotate(-.35);cP(-3.5,0,7,18,2);cF(c==='rg'?'#3a2a1a':'#7a4f2a',-3.5,0,3.5,18);const fc=c==='rg'?'#7ee0f0':'#e9e2d0';for(let i=0;i<3;i++){g.beginPath();g.moveTo(-2.4+i*2.4,0);g.lineTo(-3.4+i*2.4,-6);g.lineTo(-1.4+i*2.4,-6);g.closePath();g.fillStyle=fc;g.fill()}if(c==='rg')cGlow(0,-4,6,'126,224,240',.6);g.restore()}

 if(c==='ab'){const f=Math.sin(t/400)*2;for(const s of[1,.7]){g.save();g.translate(-4,-28);g.scale(s,s);g.beginPath();g.moveTo(0,0);g.quadraticCurveTo(-14,-12-f,-22,-6-f);g.quadraticCurveTo(-18,-2,-20,2);g.quadraticCurveTo(-14,1,-15,6);g.quadraticCurveTo(-8,4,0,6);g.closePath();cF('#fffaf0',-22,-14,0,6);g.restore()}}
 else if(c==='as'||c==='gx'){const L=c==='gx'?24:17;cScarf(-6,-33,L,c==='gx'?'#c8202a':'#a82a3a',t,5);if(c==='gx')cScarf(-6,-30,L-5,'#8a1420',t+400,4)}
 else if(c==='sc'){const w=Math.sin(t/300)*1.5;g.beginPath();g.moveTo(-8,-30);g.quadraticCurveTo(-12,-14,-14+w,-1);g.lineTo(-4,-3);g.lineTo(-2,-30);g.closePath();cF('#7a1420',-14,-30,-2,-1)}
 else if(c==='wl'){const by=-40+Math.sin(t/500)*2.5;cGlow(-19,by,11,'192,80,255',.55);g.save();g.translate(-19,by);g.rotate(-.15);cP(-6,-4.5,12,9,1.5);cF('#6a2a8a',-6,-4.5,6,4.5);g.fillStyle='#fff3d8';g.fillRect(-5,-3.6,4.6,7.2);g.fillRect(.4,-3.6,4.6,7.2);g.strokeStyle='#c050ff';g.lineWidth=.7;for(let i=0;i<3;i++){g.beginPath();g.moveTo(-4.2,-2+i*2.2);g.lineTo(-1.2,-2+i*2.2);g.moveTo(1.2,-2+i*2.2);g.lineTo(4.2,-2+i*2.2);g.stroke()}g.restore()}
 else if(c==='wz'){const oy=-50+Math.sin(t/450)*2;cGlow(-17,oy,8,'120,170,255',.6);orb(-17,oy,3.2,'#8fb8ff')}}
/* ===== v0.9.36 outfit polish for every other job: flared robes that sway with the walk, hem folds, tunic flaps / tassets under the belt, light from the upper left ===== */
const TFLC={kn:'#a8b0bc',rk:'#5a5e6c',mt:'#6a7a8a',bs:'#6a4a2a'},TNOFL={sc:1};
function swOf(o,t,k){return o&&o.mv?Math.sin((+o.wk||0)+(k||0))*1.5:Math.sin(t/650+(k||0))*.3}
function robeP(sw){g.beginPath();g.moveTo(-8,-32.5);g.quadraticCurveTo(0,-34,8,-32.5);g.quadraticCurveTo(10.5,-18,12.5+sw,-4.5);g.quadraticCurveTo(0,-2.4+Math.abs(sw)*.3,-12.5+sw*.7,-4.5);g.quadraticCurveTo(-10.5,-18,-8,-32.5);g.closePath()}
function tunicP(){g.beginPath();g.moveTo(-8,-32.5);g.quadraticCurveTo(0,-34,8,-32.5);g.lineTo(8.6,-12);g.lineTo(-8.6,-12);g.closePath()}
function tBase(c,o,t,J){const sw=swOf(o,t);
 if(J.robe){robeP(sw);cF(J.b,-12.5,-34,12.5,-3);g.strokeStyle='rgba(0,0,0,.16)';g.lineWidth=.7;g.beginPath();g.moveTo(-5,-18);g.quadraticCurveTo(-6+sw*.3,-10,-7+sw*.6,-4.4);g.moveTo(5,-18);g.quadraticCurveTo(6+sw*.3,-10,7.4+sw*.8,-4.4);g.stroke();
  g.save();robeP(sw);g.clip();g.fillStyle=J.b2;g.beginPath();g.moveTo(-14,-7.6);g.quadraticCurveTo(0,-5.6,14,-7.6);g.lineTo(14,0);g.lineTo(-14,0);g.closePath();g.fill();g.restore()}
 else{if(!TNOFL[c]){const fc=TFLC[c]||J.b;for(const s of[-1,1]){g.beginPath();g.moveTo(s*.8,-14);g.lineTo(s*8.4,-14);g.lineTo(s*8.8+sw*.6,-6.2);g.quadraticCurveTo(s*5+sw*.8,-5.2,s*1.4+sw*.5,-6.6);g.closePath();cF(fc,-9,-14,9,-5);if(s<0){g.fillStyle='rgba(0,0,0,.14)';g.fill()}}}
  tunicP();cF(J.b,-8,-34,8,-12)}}
function tShade(c,o,t,J){sh2(J.robe?()=>robeP(swOf(o,t)):tunicP);g.fillStyle='rgba(0,0,0,.14)';g.beginPath();g.ellipse(0,-32.6,6,1.6,0,0,7);g.fill()}

function cTorso(c,o,t,J){
 tBase(c,o,t,J);
 switch(c){
 case'mc':cP(-8.5,-15,17,3,1);cF('#6b4423',-8,-15,8,-12);g.fillStyle=J.b2;g.beginPath();g.moveTo(-8,-32);g.lineTo(-3,-15);g.lineTo(-8,-13);g.fill();g.beginPath();g.moveTo(8,-32);g.lineTo(3,-15);g.lineTo(8,-13);g.fill();g.beginPath();g.arc(5,-11,3.4,0,7);cF('#e8c45a',2,-14,9,-8);g.fillStyle='#8a5a10';g.font='600 4px sans-serif';g.textAlign='center';g.fillText('z',5,-9.5);break;
 case'bs':{g.beginPath();g.moveTo(-6.5,-26);g.lineTo(6.5,-26);g.lineTo(8,-9);g.lineTo(-8,-9);g.closePath();cF('#7a5030',-8,-26,8,-9);g.strokeStyle='#4a2a14';g.lineWidth=1;g.beginPath();g.moveTo(-6,-26);g.lineTo(-7,-32);g.moveTo(6,-26);g.lineTo(7,-32);g.stroke();cP(-8.5,-16,17,2.6,1);cF('#3a2412',-8,-16,8,-13);gold(-1.6,-16.2,3.2,3,.6);break}
 case'mt':{g.beginPath();g.moveTo(-7.5,-32);g.lineTo(7.5,-32);g.lineTo(7,-17);g.quadraticCurveTo(0,-13,-7,-17);g.closePath();cF('#8a9aaa',-7.5,-32,7.5,-13);g.strokeStyle='#ffb43a';g.lineWidth=1;g.stroke();g.beginPath();g.arc(0,-24,3.4,0,7);cF('#ffb43a',-3,-27,3,-21);cGlow(0,-24,8,'255,180,60',.45+.2*Math.sin(t/250));cP(-9,-15,18,3.2,1);cF('#3a4450',-9,-15,9,-12);cPauld(-8.5,-30,6.5,4.6,'#6a7a8a');cPauld(8.5,-30,6.5,4.6,'#6a7a8a');break}
 case'nv':cP(-8.5,-16,17,3,1);cF('#5a4632',-8,-16,8,-13);gold(-1.6,-16.2,3.2,3.4,.8);break;
 case'sw':g.strokeStyle=OL;g.lineWidth=3.4;g.beginPath();g.moveTo(-7,-32);g.lineTo(7,-14);g.stroke();g.strokeStyle='#6b4423';g.lineWidth=2;g.stroke();cP(-8.5,-15,17,3,1);cF('#6b4423',-8,-15,8,-12);cPauld(7,-30,5,4,'#c9d1dd');break;
 case'kn':{g.beginPath();g.moveTo(-7,-31);g.lineTo(7,-31);g.lineTo(6,-17);g.quadraticCurveTo(0,-14,-6,-17);g.closePath();cF('#b9c3d3',-7,-31,7,-14);cCross(0,-24,4,'#d8b44a');cP(-8.5,-15,17,3,1);cF('#d8b44a',-8,-15,8,-12);cPauld(-8,-30,6,4.4,'#c9d1dd');cPauld(8,-30,6,4.4,'#c9d1dd');break}
 case'rk':{g.beginPath();g.moveTo(-7.5,-32);g.lineTo(7.5,-32);g.lineTo(7,-16);g.quadraticCurveTo(0,-12,-7,-16);g.closePath();cF('#6e7486',-7.5,-32,7.5,-13);g.strokeStyle='#e8c060';g.lineWidth=1;g.stroke();const p=.6+.4*Math.sin(t/260);cGlow(0,-24,9,'95,243,255',.55*p+.2);g.strokeStyle=`rgba(190,252,255,${.7+.3*p})`;g.lineWidth=1.4;g.beginPath();g.moveTo(0,-29);g.lineTo(0,-19);g.moveTo(-3.5,-26);g.lineTo(0,-23);g.lineTo(3.5,-26);g.stroke();cP(-9,-15,18,3.2,1);cF('#e8c060',-9,-15,9,-12);cPauld(-8.5,-30,7,5,'#4a4e5c',1);cPauld(8.5,-30,7,5,'#4a4e5c',1);break}
 case'mg':cP(-7,-33.5,14,4,2);cF(J.tr,-7,-34,7,-29);g.fillStyle=J.b2;g.fillRect(-1,-30,2,22);break;
 case'wz':{g.beginPath();g.moveTo(-9,-31);g.lineTo(-11,-38);g.lineTo(0,-33);g.lineTo(11,-38);g.lineTo(9,-31);g.closePath();cF(J.b2,-11,-38,11,-31);g.strokeStyle=J.tr;g.lineWidth=1.4;g.beginPath();g.moveTo(0,-32);g.lineTo(0,-8);g.moveTo(-12,-6.5);g.lineTo(12,-6.5);g.stroke();cStar(0,-25,2.6,J.tr);break}
 case'wl':{g.strokeStyle=J.tr;g.lineWidth=1.4;g.beginPath();g.moveTo(0,-32);g.lineTo(0,-8);g.moveTo(-12,-6.5);g.lineTo(12,-6.5);g.stroke();cP(-8,-20,16,2.8,1);cF('#c9a24a',-8,-20,8,-17);orb(0,-27,2.2,'#ff5ac8');g.strokeStyle='rgba(201,162,74,.9)';g.lineWidth=.9;g.beginPath();for(let i=0;i<4;i++){g.moveTo(-6+i*1.9,-17);g.arc(-6+i*1.9,-15.5+i*.6,1,0,7)}g.stroke();break}
 case'ar':g.strokeStyle=OL;g.lineWidth=3.2;g.beginPath();g.moveTo(7,-32);g.lineTo(-7,-14);g.stroke();g.strokeStyle='#7a4f2a';g.lineWidth=1.8;g.stroke();cP(-8.5,-15,17,3,1);cF('#7a4f2a',-8,-15,8,-12);break;
 case'ht':cP(-8.5,-15,17,3,1);cF('#7a5030',-8,-15,8,-12);cP(-8,-31.5,16,3,1);cF('#7a5030',-8,-32,8,-28);cPauld(-8,-30,5,4,'#7a5030');break;
 case'rg':{g.beginPath();g.moveTo(-9,-33);g.quadraticCurveTo(0,-29,9,-33);g.lineTo(10,-27);g.quadraticCurveTo(0,-23,-10,-27);g.closePath();cF('#a8a8ac',-10,-33,10,-23);g.fillStyle='rgba(255,255,255,.4)';for(let x=-7;x<8;x+=3.5)el(x,-27.5,1.6,1);cP(-8.5,-15,17,3,1);cF('#4a3424',-8,-15,8,-12);orb(0,-13.5,1.6,'#7ee0f0');break}
 case'ac':cCross(0,-22,6,J.tr);break;
 case'pr':g.fillStyle=J.b2;g.fillRect(-5,-32,3,26);g.fillRect(2,-32,3,26);g.fillStyle=J.tr;g.fillRect(-5,-9,3,2);g.fillRect(2,-9,3,2);cCross(0,-23,4,J.tr);break;
 case'ab':{g.beginPath();g.moveTo(-6,-32);g.lineTo(-4,-6);g.lineTo(-1,-6);g.lineTo(-1,-32);g.moveTo(6,-32);g.lineTo(4,-6);g.lineTo(1,-6);g.lineTo(1,-32);g.fillStyle=J.b2;g.fill();g.strokeStyle=J.tr;g.lineWidth=.9;g.stroke();g.beginPath();g.ellipse(0,-31,10,4,0,0,Math.PI);cF(J.tr,-10,-31,10,-27);cCross(0,-20,4.4,J.tr);cGlow(0,-20,7,'255,240,160',.4);break}
 case'th':cP(-8.5,-15,17,3,1);cF('#5a4632',-8,-15,8,-12);g.fillStyle=J.b2;g.beginPath();g.moveTo(-8,-32);g.lineTo(0,-20);g.lineTo(8,-32);g.fill();break;
 case'as':{cP(-8.5,-15,17,3,1);cF('#1a1226',-8,-15,8,-12);g.beginPath();g.moveTo(0,-29);g.lineTo(5,-21);g.lineTo(0,-13);g.lineTo(-5,-21);g.closePath();cF('#a82a3a',-5,-29,5,-13);break}
 case'gx':{cP(-9,-15,18,3,1);cF('#3a2e52',-9,-15,9,-12);g.beginPath();const cy=-23;g.moveTo(0,cy-7);g.lineTo(1.8,cy-1.8);g.lineTo(7,cy);g.lineTo(1.8,cy+1.8);g.lineTo(0,cy+7);g.lineTo(-1.8,cy+1.8);g.lineTo(-7,cy);g.lineTo(-1.8,cy-1.8);g.closePath();cF('#c8202a',-7,cy-7,7,cy+7);cGlow(0,cy,8,'200,32,42',.35);cPauld(-8.5,-30,5.5,4,'#3a2e52',1);cPauld(8.5,-30,5.5,4,'#3a2e52',1);break}
 case'ro':g.fillStyle=J.b2;g.beginPath();g.moveTo(-8,-32);g.lineTo(-2,-14);g.lineTo(-8,-12);g.fill();g.beginPath();g.moveTo(8,-32);g.lineTo(2,-14);g.lineTo(8,-12);g.fill();cP(-8.5,-15,17,3,1);cF('#2a1a12',-8,-15,8,-12);gold(-1.8,-15.4,3.6,3.6,.8);break;
 case'sc':{g.beginPath();g.moveTo(-8.5,-14);g.lineTo(-11,-3);g.lineTo(-3,-3);g.lineTo(-1,-14);g.moveTo(8.5,-14);g.lineTo(11,-3);g.lineTo(3,-3);g.lineTo(1,-14);cF(J.b,-11,-14,11,-3);g.fillStyle='#7a1420';g.fillRect(-10,-5,6,1.6);g.fillRect(4,-5,6,1.6);g.strokeStyle=J.tr;g.lineWidth=1.2;g.beginPath();g.moveTo(-4,-32);g.lineTo(-1,-14);g.moveTo(4,-32);g.lineTo(1,-14);g.stroke();cP(-8.5,-15,17,3,1);cF('#3a1e14',-8,-15,8,-12);break}}tShade(c,o,t,J)}
/* class hats, drawn after the hair */
/* assassin / guillotine cross wearing a hat: keep the eye band + face mask, drop the hood */
function cMaskAs(c,J){const gx=c==='gx';g.save();g.beginPath();g.rect(-14,-48,28,10);g.clip();g.beginPath();g.ellipse(2,-41.5,9.2,4.8,0,0,7);g.fillStyle=CSK;g.fill();g.restore();
  g.fillStyle='#2a2238';el(5.2,-41,1.9,2.6);el(-.8,-41,1.9,2.6);if(gx){g.fillStyle='rgba(255,60,80,.95)';el(5.2,-40.6,1.1,1.4);el(-.8,-40.6,1.1,1.4);cGlow(2,-41,7,'200,40,60',.35)}else{g.fillStyle='#fff';el(5.7,-42,.7,.9);el(-.3,-42,.7,.9)}
  g.strokeStyle=OL;g.lineWidth=1;g.beginPath();g.moveTo(-3,-44.4);g.lineTo(1.2,-43.6);g.moveTo(3.4,-43.6);g.lineTo(7.6,-44.4);g.stroke();
  g.beginPath();g.moveTo(-12,-39);g.quadraticCurveTo(2,-36,12.4,-39);g.quadraticCurveTo(11.4,-31,1,-30.4);g.quadraticCurveTo(-9.5,-31,-12,-39);g.closePath();cF(gx?'#1a1428':'#c8343a',-12,-39,12,-30);if(gx){g.strokeStyle='#c8202a';g.lineWidth=1;g.beginPath();g.moveTo(-10,-37.6);g.quadraticCurveTo(2,-35,11,-37.6);g.stroke()}}
function cHat(c,o,t,J){switch(c){
 case'mc':g.beginPath();g.ellipse(0,-50,17,4.5,0,0,7);cF('#7a5030',-17,-55,17,-45);g.beginPath();g.moveTo(-9.5,-51);g.quadraticCurveTo(-9,-62,0,-62);g.quadraticCurveTo(9,-62,9.5,-51);g.closePath();cF('#a87a48',-9,-62,9,-51);cP(-9.5,-54,19,2.6,1);g.fillStyle='#c8343a';g.fill();break;
 case'bs':cP(-12.5,-48,25,4,1.5);cF('#3a2412',-12,-48,12,-44);for(const x of[-4,4]){g.beginPath();g.arc(x+1.5,-48.5,3.6,0,7);cF('#c9a070',x-2,-52,x+5,-45);g.beginPath();g.arc(x+1.5,-48.5,2.3,0,7);g.fillStyle='rgba(120,200,255,.85)';g.fill()}break;
 case'mt':{g.beginPath();g.arc(0,-46,12.6,Math.PI*1.02,Math.PI*1.98);g.closePath();cF('#7a8a9a',-13,-59,13,-46);cP(-12.8,-47.5,25.6,3,1);cF('#4a5a6a',-12,-48,12,-44);for(const x of[-4,4]){g.beginPath();g.arc(x+1.5,-51,3.4,0,7);cF('#4a5a6a',x-2,-55,x+5,-47);g.beginPath();g.arc(x+1.5,-51,2.2,0,7);g.fillStyle=`rgba(255,180,60,${.75+.25*Math.sin(t/200)})`;g.fill()}g.strokeStyle=OL;g.lineWidth=2.4;g.beginPath();g.moveTo(8,-56);g.lineTo(12,-66);g.stroke();g.strokeStyle='#8a9aaa';g.lineWidth=1.2;g.stroke();g.fillStyle='#ff5a3a';el(12,-66,1.8,1.8);break}
 case'sw':g.beginPath();g.arc(0,-46,12.2,Math.PI*1.02,Math.PI*1.98);g.closePath();cF('#c9d1dd',-12,-58,12,-46);cP(-12.6,-47.5,25.2,3,1);cF('#8e98a8',-12,-48,12,-44);cP(-1.6,-59,3.2,10,1);cF('#e8c45a',-2,-59,2,-49);break;
 case'kn':case'rk':{const rk=c==='rk';g.beginPath();g.moveTo(-12.8,-38);g.quadraticCurveTo(-13.6,-57,0,-57.6);g.quadraticCurveTo(13.6,-57,12.8,-38);g.lineTo(9.5,-38);g.lineTo(9.5,-44);g.lineTo(-4,-44);g.lineTo(-4,-38);g.closePath();cF(rk?'#4a4e5c':'#b9c3d3',-13,-58,13,-38);g.fillStyle=OL;g.fillRect(-3,-44.4,13,1.4);
  if(rk){g.strokeStyle='#e8c060';g.lineWidth=1.1;g.beginPath();g.moveTo(-12,-46);g.quadraticCurveTo(0,-50,12,-46);g.stroke();for(const s of[-1,1]){g.beginPath();g.moveTo(9*s,-52);g.quadraticCurveTo(20*s,-56,18*s,-70);g.quadraticCurveTo(15*s,-60,7*s,-56);g.closePath();cF('#efe6d0',7*s,-70,20*s,-52)}const p=.6+.4*Math.sin(t/260);cGlow(0,-50,5,'95,243,255',.6*p);g.fillStyle='#bffcff';el(0,-50,1.4,1.4)}
  else{cP(-1.4,-58,2.8,11,1);cF('#d8b44a',-2,-58,2,-47);g.beginPath();g.moveTo(-1,-56);g.quadraticCurveTo(-14,-72,-24,-55);g.quadraticCurveTo(-13,-62,-1,-52);g.closePath();cF('#c8343a',-24,-70,0,-52)}break}
 case'mg':g.beginPath();g.ellipse(0,-50,16,4.5,0,0,7);cF(J.b2,-16,-55,16,-46);g.beginPath();g.moveTo(-9,-51);g.quadraticCurveTo(-2,-66,-10,-76);g.quadraticCurveTo(6,-68,9,-51);g.closePath();cF(J.b,-10,-76,9,-51);cP(-9,-54.5,18,3,1);cF(J.tr,-9,-55,9,-51);break;
 case'wz':g.beginPath();g.ellipse(0,-50,19,5.5,0,0,7);cF(J.b2,-19,-56,19,-45);g.beginPath();g.moveTo(-10,-52);g.quadraticCurveTo(-4,-72,-16,-84);g.quadraticCurveTo(8,-74,10,-52);g.closePath();cF(J.b,-16,-84,10,-52);cP(-10,-55.5,20,3,1);cF(J.tr,-10,-56,10,-52);cStar(-3,-66,4.2,J.tr);cStar(-15,-83,2.2,'#fff6c8');break;
 case'wl':{g.beginPath();g.ellipse(0,-50,20,5.5,0,0,7);cF('#1a0830',-20,-56,20,-45);g.beginPath();g.moveTo(-10,-52);g.quadraticCurveTo(-6,-70,2,-80);g.quadraticCurveTo(14,-86,18,-76);g.quadraticCurveTo(10,-78,8,-70);g.quadraticCurveTo(9,-60,10,-52);g.closePath();cF(J.b,-10,-86,18,-52);cP(-10,-55.5,20,3,1);cF(J.tr,-10,-56,10,-52);g.strokeStyle='#c9a24a';g.lineWidth=1;g.beginPath();for(let i=0;i<5;i++){g.moveTo(1+i*2.3,-53);g.arc(1+i*2.3,-51+i*.9,1.1,0,7)}g.stroke();const p=.5+.5*Math.sin(t/300);cGlow(18,-77,6,'255,90,200',.5+.3*p);cStar(18,-77,3,'#ffe58a');break}
 case'ar':g.beginPath();g.arc(0,-48,11.5,Math.PI,0);g.closePath();cF('#2f6e3c',-12,-60,12,-48);g.strokeStyle=OL;g.lineWidth=3.4;g.beginPath();g.moveTo(-4,-55);g.quadraticCurveTo(-14,-65,-21,-58);g.stroke();g.strokeStyle='#d8433a';g.lineWidth=2;g.stroke();break;
 case'ht':g.beginPath();g.ellipse(0,-49,16.5,4,0,0,7);cF('#3a4622',-16,-53,16,-45);g.beginPath();g.arc(0,-50,10.4,Math.PI,0);g.closePath();cF('#5a6a3a',-10,-61,10,-50);cP(-10,-52.5,20,2.4,1);g.fillStyle='#c8343a';g.fill();g.strokeStyle=OL;g.lineWidth=3.6;g.beginPath();g.moveTo(-6,-56);g.quadraticCurveTo(-18,-70,-25,-62);g.stroke();g.strokeStyle='#e9e2d0';g.lineWidth=2.2;g.stroke();break;
 case'rg':{g.beginPath();g.moveTo(-13,-36);g.quadraticCurveTo(-15,-58,0,-58.5);g.quadraticCurveTo(15,-58,13.5,-38);g.quadraticCurveTo(9,-50,0,-50.5);g.quadraticCurveTo(-9,-50,-13,-36);g.closePath();cF('#8a8a8e',-15,-59,14,-36);for(const s of[-1,1]){g.beginPath();g.moveTo(5*s-4,-56);g.lineTo(5*s+1*s,-67);g.lineTo(5*s+4,-55);g.closePath();cF('#7a7a80',5*s-4,-67,5*s+4,-55);g.fillStyle='#d8a8a8';g.beginPath();g.moveTo(5*s-1.6,-57);g.lineTo(5*s+.6*s,-63);g.lineTo(5*s+1.8,-57);g.fill()}g.beginPath();g.moveTo(4,-52);g.quadraticCurveTo(13,-53,15,-48);g.lineTo(10,-46);g.closePath();cF('#9a9aa0',4,-54,15,-46);g.fillStyle='#ffe58a';el(7,-53.5,1.2,.9);break}
 case'ac':cP(-9,-57,18,9,3);cF('#fff',-9,-57,9,-48);cCross(0,-52.5,3.6,J.tr);break;
 case'pr':g.beginPath();g.moveTo(-10,-49);g.lineTo(-9,-60);g.quadraticCurveTo(0,-66,9,-60);g.lineTo(10,-49);g.closePath();cF(J.b2,-10,-66,10,-49);cP(-10,-52,20,2.6,1);cF(J.tr,-10,-52,10,-49);cCross(0,-58,3,J.tr);break;
 case'ab':{const hy=-66+Math.sin(t/500)*1.2;cGlow(0,hy,10,'255,240,160',.5);g.strokeStyle=OL;g.lineWidth=3;g.beginPath();g.ellipse(0,hy,9,2.6,0,0,7);g.stroke();g.strokeStyle='#ffe58a';g.lineWidth=1.8;g.stroke();
  g.beginPath();g.moveTo(-9,-49);g.lineTo(-8,-58);g.lineTo(0,-67);g.lineTo(8,-58);g.lineTo(9,-49);g.closePath();cF('#fffaf0',-9,-67,9,-49);g.strokeStyle=J.tr;g.lineWidth=1.3;g.beginPath();g.moveTo(-8,-58);g.lineTo(0,-67);g.lineTo(8,-58);g.stroke();cP(-9.5,-52,19,3,1);cF(J.tr,-9,-52,9,-49);cCross(0,-58.5,3.2,J.b2);break}
 case'th':g.beginPath();g.arc(0,-45,12.8,Math.PI*.95,Math.PI*2.05);g.closePath();cF(J.b2,-13,-58,13,-45);g.beginPath();g.moveTo(-11,-46);g.lineTo(-19,-40+Math.sin(t/200)*2);g.lineTo(-11,-43);g.closePath();cF(J.b2,-19,-46,-11,-40);break;
 case'as':case'gx':{const gx=c==='gx';g.beginPath();g.arc(0,-45,13,Math.PI*.92,Math.PI*2.08);g.lineTo(12.6,-38);g.lineTo(-12.6,-38);g.closePath();cF(gx?'#2e2048':J.b2,-13,-58,13,-38);g.save();g.beginPath();g.rect(-14,-48,28,10);g.clip();g.beginPath();g.ellipse(2,-41.5,9.2,4.8,0,0,7);g.fillStyle=CSK;g.fill();g.restore();
  g.fillStyle='#2a2238';el(5.2,-41,1.9,2.6);el(-.8,-41,1.9,2.6);if(gx){g.fillStyle='rgba(255,60,80,.95)';el(5.2,-40.6,1.1,1.4);el(-.8,-40.6,1.1,1.4);cGlow(2,-41,7,'200,40,60',.35)}else{g.fillStyle='#fff';el(5.7,-42,.7,.9);el(-.3,-42,.7,.9)}
  g.strokeStyle=OL;g.lineWidth=1;g.beginPath();g.moveTo(-3,-44.4);g.lineTo(1.2,-43.6);g.moveTo(3.4,-43.6);g.lineTo(7.6,-44.4);g.stroke();
  g.beginPath();g.moveTo(-12,-39);g.quadraticCurveTo(2,-36,12.4,-39);g.quadraticCurveTo(11.4,-31,1,-30.4);g.quadraticCurveTo(-9.5,-31,-12,-39);g.closePath();cF(gx?'#1a1428':'#c8343a',-12,-39,12,-30);if(gx){g.strokeStyle='#c8202a';g.lineWidth=1;g.beginPath();g.moveTo(-10,-37.6);g.quadraticCurveTo(2,-35,11,-37.6);g.stroke()}break}
 case'ro':g.beginPath();g.arc(0,-46,12.6,Math.PI*1.02,Math.PI*1.98);g.closePath();cF('#8a2a1a',-13,-58,13,-46);g.beginPath();g.moveTo(-11,-47);g.lineTo(-20,-42+Math.sin(t/220)*2);g.lineTo(-18,-38);g.lineTo(-11,-44);g.closePath();cF('#8a2a1a',-20,-47,-11,-38);g.fillStyle='rgba(255,255,255,.75)';for(const x of[-5,1,7])el(x,-51,1.2,1.2);break;
 case'sc':{g.beginPath();g.ellipse(0,-50,18,4.6,-.08,0,7);cF('#18181e',-18,-55,18,-45);g.beginPath();g.moveTo(-9.5,-51);g.lineTo(-8.5,-61);g.quadraticCurveTo(0,-64,8.5,-61);g.lineTo(9.5,-51);g.closePath();cF('#22222a',-9,-64,9,-51);cP(-9.5,-54,19,2.6,1);g.fillStyle=J.tr;g.fill();g.strokeStyle=OL;g.lineWidth=3.4;g.beginPath();g.moveTo(-7,-57);g.quadraticCurveTo(-18,-70,-24,-61);g.stroke();g.strokeStyle='#c8343a';g.lineWidth=2;g.stroke();break}}}
/* animated extras in front of everything */
/* archer-line pets (v0.8.11) */
function pBlink(t,k){return((t+k)%3900)<140}
function petFox(t,mv,k){const run=mv?Math.sin(t/90):0,hop=mv?Math.abs(Math.sin(t/90))*2:Math.max(0,Math.sin(t/260+k))*0,br=Math.sin(t/500+k)*.4;g.save();g.translate(-21,-hop);
 g.fillStyle='rgba(0,0,0,.2)';el(0,1+hop,8.5,2.2);
 // tail
 const sw=Math.sin(t/(mv?140:420)+k)*.35;g.save();g.translate(-6,-5);g.rotate(-.6+sw);g.beginPath();g.moveTo(0,0);g.quadraticCurveTo(-5,-2,-9,-7);g.quadraticCurveTo(-6,-10,-3,-8);g.quadraticCurveTo(-1,-4,2,-2);g.closePath();cF('#f08a3a',-9,-10,2,0);g.beginPath();g.moveTo(-9,-7);g.quadraticCurveTo(-7.5,-9.6,-5.6,-9);g.quadraticCurveTo(-7,-7.4,-7.8,-6);g.closePath();g.fillStyle='#fff6ea';g.fill();g.restore();
 // legs
 const rp=RIMON;RIMON=0;for(const[x,ph]of[[-4,0],[3,Math.PI]]){const l=mv?Math.sin(t/90+ph)*2:0;cP(x-1.1+l,-4,2.2,4.4,1);cF('#c25a22',x-1,-4,x+1,0);g.fillStyle='#3a2420';g.fillRect(x-1.1+l,-.9,2.2,.9)}RIMON=rp;
 // body
 g.beginPath();g.ellipse(-.5,-6.4+br*.3,7.2,4.4+br*.2,0,0,7);cF('#f08a3a',-7,-11,7,-2);g.beginPath();g.ellipse(2.5,-5,3,2.4,0,0,7);g.fillStyle='#fff6ea';g.fill();
 // head
 const ht=Math.sin(t/1700+k)*.12;g.save();g.translate(6,-10.5+br*.3);g.rotate(ht);
 RIMON=0;for(const[ex,tw]of[[-2.4,Math.sin(t/180+k)>.96?.3:0],[2.2,0]]){g.save();g.translate(ex,-3);g.rotate(tw);g.beginPath();g.moveTo(-1.8,0);g.lineTo(0,-4.6);g.lineTo(1.8,0);g.closePath();cF('#e0742a',-2,-5,2,0);g.beginPath();g.moveTo(-.9,-.3);g.lineTo(0,-3);g.lineTo(.9,-.3);g.closePath();g.fillStyle='#3a2420';g.fill();g.restore()}RIMON=rp;
 g.beginPath();g.ellipse(0,0,4.6,3.8,0,0,7);cF('#f08a3a',-4.6,-4,4.6,4);g.beginPath();g.moveTo(1.2,.6);g.quadraticCurveTo(5.8,.4,6.6,1.6);g.quadraticCurveTo(4,3.4,.6,3);g.closePath();g.fillStyle='#fff6ea';g.fill();g.lineWidth=.6;g.strokeStyle=OL;g.stroke();g.fillStyle='#2a1a1a';el(6.4,1.4,.8,.6);
 if(pBlink(t,k)){g.strokeStyle='#2a1a1a';g.lineWidth=.7;g.beginPath();g.moveTo(1,-.6);g.lineTo(3.2,-.6);g.stroke()}else{g.fillStyle='#2a1a1a';el(2.2,-.6,1.1,1.4);g.fillStyle='#fff';el(2.6,-1.1,.45,.5)}
 g.fillStyle='rgba(255,120,130,.45)';el(-.6,1.4,1.2,.7);g.restore();g.restore()}
function petFalcon(t,k){const fl=((t+k)%5200)<900,fp=fl?Math.sin((t+k)/55):0,ht=Math.sin(t/1300+k)>.4?.25:-.05;g.save();g.translate(-13,-33+Math.sin(t/300)*.6);
 g.save();g.translate(-1,1);g.rotate(-.25);g.beginPath();g.moveTo(-3,0);g.lineTo(-9,3);g.lineTo(-8.4,4.4);g.lineTo(-2,2);g.closePath();cF('#6a4424',-9,0,-2,4);g.restore();
 g.beginPath();g.ellipse(0,0,5.2,6.4,-.2,0,7);cF('#8a5a30',-5,-6,5,6);g.beginPath();g.ellipse(1.6,.8,3,4.4,-.2,0,7);g.fillStyle='#f3e6c8';g.fill();g.fillStyle='#8a5a30';for(const[x,y]of[[1,-.6],[2.4,1],[.8,2.4],[2,3.6]])el(x,y,.5,.35);
 g.save();g.translate(-2,-2);g.rotate(fl?-.9-fp*.8:.15);g.beginPath();g.moveTo(0,0);g.quadraticCurveTo(-4,-1,-9,4);g.lineTo(-6,4.6);g.lineTo(-7,6.2);g.quadraticCurveTo(-3,5,0,3);g.closePath();cF('#7a4c26',-9,-1,0,6);g.strokeStyle='rgba(40,20,10,.6)';g.lineWidth=.5;for(const q of[-3,-5,-7]){g.beginPath();g.moveTo(q,1.5+(q+3)*-.3);g.lineTo(q+1,3.6);g.stroke()}g.restore();
 g.fillStyle='#e8b830';for(const x of[-1.2,1.4]){g.fillRect(x-.5,5.6,1,1.6)}
 g.save();g.translate(1.6,-6.4);g.rotate(ht);g.beginPath();g.arc(0,0,3.4,0,7);cF('#8a5a30',-3.4,-3.4,3.4,3.4);g.beginPath();g.arc(.8,.6,2.2,0,7);g.fillStyle='#f3e6c8';g.fill();g.beginPath();g.moveTo(2.8,-.4);g.quadraticCurveTo(5.2,0,4.6,1.8);g.lineTo(2.8,1);g.closePath();g.fillStyle='#f2c33a';g.fill();g.lineWidth=.5;g.strokeStyle=OL;g.stroke();
 if(pBlink(t,k)){g.strokeStyle='#1a1212';g.lineWidth=.6;g.beginPath();g.moveTo(.8,-.7);g.lineTo(2.4,-.7);g.stroke()}else{g.fillStyle='#ffd84a';el(1.6,-.7,1,1);g.fillStyle='#1a1212';el(1.8,-.7,.55,.6);g.fillStyle='#fff';el(2,-1,.25,.25)}
 g.fillStyle='#4a2a14';g.beginPath();g.moveTo(1,-.2);g.lineTo(-.4,1.8);g.lineTo(.6,1.6);g.closePath();g.fill();g.restore();g.restore()}
function petWolf(t,mv,k){const run=mv?t/95:0,bob=mv?Math.abs(Math.sin(run))*1.4:Math.sin(t/600+k)*.35,sit=!mv;g.save();g.translate(-23,-bob);g.scale(1.2,1.2);
 g.fillStyle='rgba(0,0,0,.2)';el(0,1+bob,10,2.4);if(GFX>0){g.save();g.globalCompositeOperation='lighter';cGlow(0,-8,13,'110,230,255',.18+.06*Math.sin(t/400));g.restore()}
 for(const pass of[1,2]){SHM=pass;const wg=Math.sin(t/(mv?120:230)+k)*.45;g.save();g.translate(-7,-8);g.rotate(-.3+wg);g.beginPath();g.moveTo(0,0);g.quadraticCurveTo(-6,-1,-9,-6);g.quadraticCurveTo(-5,-8,-2,-5);g.quadraticCurveTo(1,-3,2,-1);g.closePath();cF('#e6ecf4',-9,-8,2,0);g.strokeStyle='rgba(110,230,255,.9)';g.lineWidth=.6;g.beginPath();g.moveTo(-7.5,-5.5);g.quadraticCurveTo(-5,-6.4,-3,-4.6);g.stroke();g.restore();
 const rp=RIMON;RIMON=0;for(const[x,ph]of[[-5,0],[-2.5,Math.PI],[3,Math.PI],[5.2,0]]){const l=mv?Math.sin(run+ph)*2.2:0;cP(x-1.1+l,-5.5,2.2,5.6,1);cF('#c6ceda',x-1,-5.5,x+1,0)}RIMON=rp;
 g.beginPath();g.ellipse(0,-8,8.4,4.8,0,0,7);cF('#e6ecf4',-8,-13,8,-3);g.strokeStyle='rgba(110,230,255,.85)';g.lineWidth=.7;for(const x of[-3,0,3]){g.beginPath();g.moveTo(x,-12.2);g.lineTo(x-1,-9.6);g.stroke()}
 g.beginPath();g.moveTo(2,-11);g.quadraticCurveTo(6,-15,9.5,-14);g.lineTo(9,-7);g.quadraticCurveTo(6,-5,2.5,-6);g.closePath();cF('#eef2f8',2,-15,9.5,-5);for(const y of[-9.5,-7.6]){g.strokeStyle='rgba(170,190,210,.8)';g.lineWidth=.5;g.beginPath();g.moveTo(5,y);g.lineTo(6.2,y+1);g.lineTo(7.4,y);g.stroke()}
 const hy=sit?-15.5:-13.5,tl=Math.sin(t/1500+k)>.6?-.18:0;g.save();g.translate(8,hy);g.rotate(tl);
 RIMON=0;for(const[ex,tw]of[[-2.2,Math.sin(t/200+k)>.97?.35:0],[1.4,0]]){g.save();g.translate(ex,-3);g.rotate(tw);g.beginPath();g.moveTo(-1.9,0);g.lineTo(-.2,-6.6);g.lineTo(1.9,0);g.closePath();cF('#d6dce8',-2,-6.6,2,0);g.beginPath();g.moveTo(-.8,-.3);g.lineTo(-.2,-4.6);g.lineTo(.8,-.3);g.closePath();g.fillStyle='#8ab8d8';g.fill();g.restore()}RIMON=rp;
 g.beginPath();g.ellipse(0,0,4.6,3.8,0,0,7);cF('#e6ecf4',-4.6,-4,4.6,4);g.beginPath();g.moveTo(1.6,.4);g.quadraticCurveTo(6.2,.2,7,1.6);g.quadraticCurveTo(4.4,3.4,1,3);g.closePath();cF('#f4f7fb',1,0,7,3.4);g.fillStyle='#2a2238';el(6.8,1.5,.8,.65);
 if(pBlink(t,k)){g.strokeStyle='#2a2238';g.lineWidth=.7;g.beginPath();g.moveTo(1,-.7);g.lineTo(3.2,-.7);g.stroke()}else{g.fillStyle='#3ae0ff';el(2.2,-.7,1.05,1.2);g.fillStyle='#0a3a5a';el(2.4,-.6,.5,.75);g.fillStyle='#fff';el(2.6,-1.1,.35,.35)}
 g.strokeStyle='rgba(110,230,255,.9)';g.lineWidth=.55;g.beginPath();g.moveTo(-1.6,-2.4);g.lineTo(.2,-1.4);g.stroke();g.restore();}SHM=0;
 if(GFX>0)for(let i=0;i<3;i++){const p=((t/1300)+i/3)%1;g.fillStyle=`rgba(170,240,255,${.6*(1-p)})`;el(-6+i*6,-4-p*12,1*(1-p)+.3,1*(1-p)+.3)}
 g.restore()}
function cExtra(c,o,t){
 if(c==='ar'&&!o.sit&&!o.dead)petFox(t,o.mv,idPh(o)*3);
 if(c==='rk'){for(let i=0;i<3;i++){const a=t/700+i*2.09,x=Math.cos(a)*17,y=-26+Math.sin(a)*5,fr=Math.sin(a)>0;if(!fr)continue;cGlow(x,y,5,'95,243,255',.6);g.save();g.translate(x,y);g.rotate(.785);cP(-2.4,-2.4,4.8,4.8,1);cF('#3a4458',-3,-3,3,3);g.restore();g.strokeStyle='#bffcff';g.lineWidth=.9;g.beginPath();g.moveTo(x,y-1.8);g.lineTo(x,y+1.8);g.stroke()}}
 else if(c==='wl'){for(let i=0;i<4;i++){const a=t/900+i*1.57,x=Math.cos(a)*15,y=-14+Math.sin(a)*4;if(Math.sin(a)<0)continue;g.fillStyle=`rgba(220,120,255,${.5+.3*Math.sin(t/200+i)})`;g.font='600 6px sans-serif';g.textAlign='center';g.fillText(['ᚠ','ᚱ','ᛟ','ᛉ'][i],x,y)}}
 else if(c==='gx'){for(let i=0;i<3;i++){const p=((t/900+i/3)%1);g.fillStyle=`rgba(150,60,220,${.5*(1-p)})`;el(10+Math.sin(i*2)*3,-22-p*16,1.6*(1-p)+.5,1.6*(1-p)+.5)}}
 else if(c==='sc'){for(let i=0;i<4;i++){const p=((t/1100+i/4)%1);g.fillStyle=`rgba(20,10,30,${.45*(1-p)})`;el(-8+i*5,-2-p*12,3*(1-p)+1,2*(1-p)+.8)}}
 else if(c==='ab'){for(let i=0;i<3;i++){const p=((t/1400+i/3)%1);g.fillStyle=`rgba(255,240,160,${.8*(1-p)})`;spark(-10+i*10,-10-p*30,1.8*(1-p)+.4,`rgba(255,240,160,${.85*(1-p)})`)}}
 else if(c==='rg'&&!o.sit&&!o.dead)petWolf(t,o.mv,idPh(o)*3);}
const WEP={f:{b:'#ff8a4a',h:'#fff0b0',gl:'255,120,40'},w:{b:'#6ec3ff',h:'#e6f7ff',gl:'70,170,255'},a:{b:'#6be8b8',h:'#eafff6',gl:'80,230,170'},e:{b:'#c99a52',h:'#ffe6b0',gl:'200,150,70'},h:{b:'#ffe27a',h:'#fffbe6',gl:'255,225,110'},u:{b:'#9a78d8',h:'#e9ddff',gl:'150,100,230'}};
function weFx(we,len,t){const P=WEP[we];if(!P)return;g.save();cGlow(0,-len/2,len*.45,P.gl,.32);
 if(we==='f'){for(let i=0;i<4;i++){const q=((t/520)+i/4)%1,y=-len*(.2+.75*((i*.37)%1))-q*8,x=Math.sin(i*2.1+t/120)*2.2;g.globalAlpha=(1-q)*.9;g.fillStyle=i%2?'#ffd25a':'#ff6a2a';g.beginPath();g.moveTo(x,y-5+q*2);g.quadraticCurveTo(x+2.6,y,x,y+2);g.quadraticCurveTo(x-2.6,y,x,y-5+q*2);g.fill()}}
 else if(we==='w'){for(let i=0;i<3;i++){const q=((t/900)+i/3)%1,x=(i-1)*2.4,y=-len*(.3+.2*i)+q*14;g.globalAlpha=1-q;g.fillStyle='#bfe8ff';g.strokeStyle='#2a7ac0';g.lineWidth=.5;g.beginPath();g.moveTo(x,y-2.6);g.quadraticCurveTo(x+1.7,y,x,y+1.2);g.quadraticCurveTo(x-1.7,y,x,y-2.6);g.fill();g.stroke()}g.globalAlpha=.7;g.strokeStyle='#e6f7ff';g.lineWidth=.8;const s=((t/400)%1)*len;g.beginPath();g.moveTo(-1.5,-s);g.lineTo(1.5,-s-3);g.stroke()}
 else if(we==='a'){g.strokeStyle='rgba(120,255,200,.85)';g.lineWidth=1;for(let i=0;i<2;i++){const r=5+i*2.5,a=t/240+i*Math.PI;g.beginPath();g.ellipse(0,-len*(.35+.3*i),r,2.2,0,a,a+3.6);g.stroke()}for(let i=0;i<3;i++){const q=((t/700)+i/3)%1;g.globalAlpha=1-q;g.fillStyle='#8affd0';g.save();g.translate(Math.sin(i*2+t/200)*6,-len*q);g.rotate(t/150+i);g.beginPath();g.ellipse(0,0,2,.8,0,0,7);g.fill();g.restore()}}
 else if(we==='e'){for(let i=0;i<3;i++){const a=t/600+i*2.09,x=Math.cos(a)*6,y=-len*.3+Math.sin(a)*2.5;g.fillStyle=i%2?'#a77a3a':'#d8b070';g.strokeStyle=OL;g.lineWidth=.5;g.beginPath();g.moveTo(x-1.6,y);g.lineTo(x-.4,y-1.8);g.lineTo(x+1.6,y-.8);g.lineTo(x+1,y+1.4);g.lineTo(x-1,y+1.3);g.closePath();g.fill();g.stroke()}g.strokeStyle='rgba(90,55,20,.75)';g.lineWidth=.6;g.beginPath();g.moveTo(0,-len*.25);g.lineTo(-1,-len*.4);g.lineTo(.8,-len*.5);g.lineTo(-.5,-len*.65);g.stroke()}
 else if(we==='h'){for(let i=0;i<4;i++){const ph=i*1.7,a=.5+.5*Math.sin(t/220+ph),x=Math.sin(ph*3)*4.5,y=-len*(.2+.22*i),r=1.6+a*1.6;g.globalAlpha=a;g.fillStyle='#fff';g.beginPath();g.moveTo(x,y-r);g.lineTo(x+r*.25,y);g.lineTo(x,y+r);g.lineTo(x-r*.25,y);g.closePath();g.fill();g.beginPath();g.moveTo(x-r,y);g.lineTo(x,y+r*.25);g.lineTo(x+r,y);g.lineTo(x,y-r*.25);g.closePath();g.fill()}}
 else if(we==='u'){for(let i=0;i<4;i++){const q=((t/1100)+i/4)%1,x=Math.sin(i*2.3+t/400)*3,y=-len*(.25+.5*((i*.41)%1))-q*10;g.globalAlpha=(1-q)*.55;g.fillStyle=i%2?'#5a3a8a':'#2a1a40';g.beginPath();g.arc(x,y,2+q*3,0,7);g.fill()}}
 g.restore()}

const RFC=l=>l>=10?null:l>=9?[255,206,84]:l>=8?[110,240,160]:[120,200,255];
function hsl2(h,sat,li){const a=sat*Math.min(li,1-li),f=n=>{const k=(n+h/30)%12;return Math.round(255*(li-a*Math.max(-1,Math.min(k-3,9-k,1))))};return[f(0),f(8),f(4)]}
function groundAura(l,t){if(!(l>=7))return;emiPush({k:'aura',l});const p=.78+.22*Math.sin(t/520),R=l>=10?36:l>=9?28:l>=8?26:24;g.save();g.globalCompositeOperation='lighter';
 g.save();g.scale(1,.36);
 if(l>=10){const cg=g.createConicGradient(t/1400,0,0);for(let i=0;i<=6;i++){const [r,g2,b]=hsl2(i*60,1,.6);cg.addColorStop(i/6,`rgba(${r},${g2},${b},${.85*p})`)}
  const m=g.createRadialGradient(0,0,R*.2,0,0,R*1.3);m.addColorStop(0,'rgba(255,250,230,.35)');m.addColorStop(.5,'rgba(255,250,230,.12)');m.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=m;g.beginPath();g.arc(0,0,R*1.3,0,7);g.fill();
  g.strokeStyle=cg;for(const[lw,al]of[[R*.5,.22],[R*.3,.4]]){g.globalAlpha=al;g.lineWidth=lw;g.beginPath();g.arc(0,0,R*.85,0,7);g.stroke()}g.globalAlpha=1;
  g.lineWidth=1.6;g.globalAlpha=.9;g.beginPath();g.arc(0,0,R*.85,0,7);g.stroke();g.lineWidth=1;g.globalAlpha=.55;g.beginPath();g.arc(0,0,R*1.12,t/700,t/700+4.2);g.stroke();g.globalAlpha=1;
  for(let i=0;i<4;i++){const a=t/800+i*1.571;g.strokeStyle='rgba(255,255,255,.7)';g.lineWidth=1.3;g.beginPath();g.arc(0,0,R*.6,a,a+.55);g.stroke()}}
 else{const [r,g2,b]=RFC(l);const gr=g.createRadialGradient(0,0,R*.25,0,0,R*1.25);gr.addColorStop(0,`rgba(${r},${g2},${b},${.16*p})`);gr.addColorStop(.6,`rgba(${r},${g2},${b},${.55*p})`);gr.addColorStop(.78,`rgba(${r},${g2},${b},${.34*p})`);gr.addColorStop(1,`rgba(${r},${g2},${b},0)`);g.fillStyle=gr;g.beginPath();g.arc(0,0,R*1.25,0,7);g.fill();
  if(l>=9){g.lineWidth=1.2;for(let i=0;i<3;i++){const a=t/900+i*2.094;g.strokeStyle=`rgba(255,255,255,${.35*p})`;g.beginPath();g.arc(0,0,R*.86,a,a+.9);g.stroke()}}}
 g.restore();
 const n=GFX>0?(l>=10?16:l>=9?8:l>=8?6:4):0;for(let i=0;i<n;i++){const q=((t/(1500+i*90))+i/n)%1,a=i*2.399,x=Math.cos(a)*R*.85,y=Math.sin(a)*R*.3-q*(l>=10?40:26*(l>=9?1.2:1));const al=Math.sin(Math.PI*q)*.9;const [cr,cg2,cb]=l>=10?hsl2((i*47+t/10)%360,1,.62):RFC(l);g.fillStyle=`rgba(${cr},${cg2},${cb},${al})`;
  if(l>=10&&i%3===0){const r2=2.2;g.beginPath();g.moveTo(x,y-r2*1.6);g.lineTo(x+r2*.4,y);g.lineTo(x,y+r2*1.6);g.lineTo(x-r2*.4,y);g.closePath();g.fill();g.beginPath();g.moveTo(x-r2*1.6,y);g.lineTo(x,y+r2*.4);g.lineTo(x+r2*1.6,y);g.lineTo(x,y-r2*.4);g.closePath();g.fill()}
  else{g.beginPath();g.arc(x,y,l>=9?1.3:1,0,7);g.fill();g.fillStyle=`rgba(255,255,255,${al*.8})`;g.beginPath();g.arc(x,y,.5,0,7);g.fill()}}
 g.restore()}
function rfRGB(l,t,k){return l>=10?hsl2(((t/9)+(k||0))%360,1,.6):RFC(l)}
function rbSparks(t,len,n){g.save();g.globalCompositeOperation='lighter';for(let i=0;i<n;i++){const ph=i/n*6.283+t/600,q=(Math.sin(t/230+i*1.9)+1)/2,x=Math.cos(ph)*5,y=-len*(.15+.8*((i*.618)%1)),r=1.2+q*1.6;const [cr,cg2,cb]=hsl2((i*60+t/8)%360,1,.65);g.globalAlpha=.4+.6*q;g.fillStyle=`rgb(${cr},${cg2},${cb})`;g.beginPath();g.moveTo(x,y-r*1.5);g.lineTo(x+r*.35,y);g.lineTo(x,y+r*1.5);g.lineTo(x-r*.35,y);g.closePath();g.fill();g.beginPath();g.moveTo(x-r*1.5,y);g.lineTo(x,y+r*.35);g.lineTo(x+r*1.5,y);g.lineTo(x,y-r*.35);g.closePath();g.fill()}g.restore()}
/* v0.9.67 glow batching: one blur per glowing item instead of one per drawn part */
const GB={c:null,x:null,st:[],ox:0,oy:0};
const GBW=[-26,-92,26,45],GBH=[-24,-82,24,-24],GBS=[-24,-32,24,32],GBF=[-46,-46,46,46];
function gbBegin(col,bl,box){if(GB.st.length)gbEnd();if(NOGLW&&g===main){GB.st.push(null);return}if(g!==main||!GFX||GBOFF||box===1){g.shadowColor=col;g.shadowBlur=bl;g.shadowOffsetX=0;g.shadowOffsetY=0;GB.st.push(null);return}
 const T=g.getTransform(),B=box||GBW,m=bl*2.2+2,cw=main.canvas.width,ch=main.canvas.height;let X0=1e9,Y0=1e9,X1=-1e9,Y1=-1e9;
 for(const lx of[B[0],B[2]])for(const ly of[B[1],B[3]]){const X=T.a*lx+T.c*ly+T.e,Y=T.b*lx+T.d*ly+T.f;if(X<X0)X0=X;if(X>X1)X1=X;if(Y<Y0)Y0=Y;if(Y>Y1)Y1=Y}
 const x0=Math.max(0,Math.floor(X0-m)),y0=Math.max(0,Math.floor(Y0-m)),x1=Math.min(cw,Math.ceil(X1+m)),y1=Math.min(ch,Math.ceil(Y1+m));
 if(x1<=x0||y1<=y0){g.shadowColor=col;g.shadowBlur=bl;GB.st.push(null);return}
 const w=x1-x0,h=y1-y0;if(!GB.c){GB.c=document.createElement('canvas');GB.c.width=GB.c.height=64;GB.x=GB.c.getContext('2d')}
 if(GB.c.width<w||GB.c.height<h){GB.c.width=Math.max(GB.c.width,w+32);GB.c.height=Math.max(GB.c.height,h+32)}
 const x=GB.x;x.setTransform(1,0,0,1,0,0);x.globalAlpha=1;x.globalCompositeOperation='source-over';x.shadowBlur=0;x.clearRect(0,0,w,h);x.setTransform(T.a,T.b,T.c,T.d,T.e-x0,T.f-y0);GB.ox=x0;GB.oy=y0;
 x.fillStyle=g.fillStyle;x.strokeStyle=g.strokeStyle;x.lineWidth=g.lineWidth;x.lineCap=g.lineCap;x.lineJoin=g.lineJoin;
 GB.st.push({prev:g,col,bl,x0,y0,w,h});g=x}
function gbEnd(){const s=GB.st.pop();if(!s){g.shadowBlur=0;g.shadowColor='transparent';return}
 g=s.prev;if(s.skip)return;g.save();g.setTransform(1,0,0,1,0,0);g.shadowColor=s.col;g.shadowBlur=s.bl;g.shadowOffsetY=0;
 g.shadowOffsetX=0;for(let i=0;i<=GBX;i++)g.drawImage(GB.c,0,0,s.w,s.h,s.x0,s.y0,s.w,s.h);g.restore()}
let GBOFF=1,GBX=2,NOGLW=0;
function glowOn(l,t,bl,box){if(l>=7)emiPush({k:'rf',l,x:0,y:-8});const [r,g2,b]=rfRGB(l,t);const p=.72+.28*Math.sin(t/380);const T=g.getTransform(),k=Math.hypot(T.a,T.b)||1;gbBegin(`rgba(${r},${g2},${b},${l>=10?1:(l>=9?.95:.8)*p})`,(bl||10)*(l>=10?1.75:l>=9?1.3:1)*k/2.4,box)}
function glowOff(){gbEnd()}
function wSheen(l,t,len){if(l<9)return;const q=(t/1100)%1;g.save();g.globalCompositeOperation='lighter';const y=-len*q;const gr=g.createLinearGradient(0,y-5,0,y+5);gr.addColorStop(0,'rgba(255,255,255,0)');gr.addColorStop(.5,'rgba(255,255,255,.55)');gr.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=gr;g.fillRect(-3,y-5,6,10);g.restore()}
/* ---------- signature weapons: high-level items get their own silhouette (WSX: item id -> drawing) ---------- */
function wGem(x,y,r,col,t){orb(x,y,r,col);if(GFX>0){g.save();g.globalCompositeOperation='lighter';cGlow(x,y,r*2.6,'255,255,255',.18+.1*Math.sin(t/300));g.restore()}}
let SGI=0;function sgFx(k,len,t,rgb){if(GFX<=0||SGI)return;g.save();
 if(k==='ember')for(let i=0;i<3;i++){const q=((t/700)+i/3)%1;g.fillStyle=`rgba(255,${150+i*30},60,${1-q})`;el(Math.sin(i*2+t/150)*3,-len*.3-q*len*.7,1.3*(1-q)+.4,1.6*(1-q)+.4)}
 else if(k==='star')for(let i=0;i<3;i++){const ph=i*2.1,a=.5+.5*Math.sin(t/250+ph);g.globalAlpha=a;spark(Math.sin(ph*3)*5,-len*.3-i*len*.22,1.6+a,'#fff')}
 else if(k==='snow')for(let i=0;i<3;i++){const q=((t/1300)+i/3)%1;g.globalAlpha=1-q;spark(Math.sin(i*2.4+t/400)*5,-len*.2-q*len*.8,1.4,'#e8f6ff')}
 else if(k==='wind'){g.strokeStyle=`rgba(${rgb||'140,255,210'},.7)`;g.lineWidth=.8;for(let i=0;i<2;i++){const a=t/260+i*Math.PI;g.beginPath();g.ellipse(0,-len*.55,4.5,len*.4,0,a,a+2);g.stroke()}}
 else if(k==='smoke')for(let i=0;i<3;i++){const q=((t/1000)+i/3)%1;g.fillStyle=`rgba(${rgb||'90,40,140'},${.5*(1-q)})`;el(Math.sin(i*2)*4,-len*.45-q*len*.5,2+q*2,2+q*2)}
 else if(k==='bubble')for(let i=0;i<3;i++){const q=((t/1500)+i/3)%1;g.strokeStyle=`rgba(200,240,255,${.8*(1-q)})`;g.lineWidth=.6;g.beginPath();g.arc(Math.sin(i*2.2+t/500)*4,-len*.25-q*len*.75,.8+q*1.4,0,7);g.stroke()}
 g.restore()}
/* flame-wave blade */
function sgFlame(t,b,gd,gem,L){L=L||35;const st=(L-6)/6.6;g.beginPath();g.moveTo(-2.4,-3);for(let i=0;i<6;i++){const y=-6-i*st;g.quadraticCurveTo(-4.2+(i%2)*1.4,y+1.6,-2.4+(i%2?-.6:.6),y-1.4)}g.lineTo(0,-L);for(let i=5;i>=0;i--){const y=-6-i*st;g.lineTo(2.4+(i%2?.6:-.6),y-1.4);g.quadraticCurveTo(4.2-(i%2)*1.4,y+1.6,2.4,y+3)}g.closePath();cF(b,-4,-L,4,-3);g.save();g.clip();g.fillStyle='rgba(255,240,170,.85)';g.beginPath();g.moveTo(-.6,-5);g.lineTo(0,-L+3);g.lineTo(.6,-5);g.fill();g.restore();
 g.beginPath();g.moveTo(-7.5,-2.6);g.quadraticCurveTo(-4,-6.5,0,-3.6);g.quadraticCurveTo(4,-6.5,7.5,-2.6);g.quadraticCurveTo(3,-1.2,0,-1.8);g.quadraticCurveTo(-3,-1.2,-7.5,-2.6);g.closePath();cF(gd,-7.5,-6.5,7.5,-1.2);wGem(0,-3.4,1.6,gem,t);cP(-1.5,-1.6,3,8,1.2);cF('#5a2a1a',-1.5,-1.6,1.5,6.4);orb(0,7.4,1.8,gem);sgFx('ember',L,t)}
/* star greatsword */
function sgStar(t,b,gem,L){L=L||38;g.beginPath();g.moveTo(-3.6,-4);g.lineTo(-4,-L+8);g.lineTo(0,-L);g.lineTo(4,-L+8);g.lineTo(3.6,-4);g.closePath();cF(b,-4,-L,4,-4);const p=.55+.45*Math.sin(t/320);g.save();g.strokeStyle=`rgba(150,130,255,${p})`;g.lineWidth=1.2;g.beginPath();g.moveTo(0,-6);g.lineTo(0,-L+7);g.stroke();g.restore();
 g.beginPath();for(let i=0;i<10;i++){const a=i*Math.PI/5-Math.PI/2,r=i%2?3.2:7.2;g.lineTo(Math.cos(a)*r,-3.4+Math.sin(a)*r*.8)}g.closePath();cF('#e8c45a',-7,-9,7,2);wGem(0,-3.4,1.9,gem,t);cP(-1.6,1,3.2,8,1.2);cF('#2e2a48',-1.6,1,1.6,9);orb(0,10,1.9,gem);sgFx('star',L,t)}
/* tide blade: curved wave edge with foam */
function sgTide(t,b,gem,L){L=L||34;g.beginPath();g.moveTo(-3,-3);g.quadraticCurveTo(-5.5,-L*.5,-1.5,-L);g.quadraticCurveTo(2,-L*.8,1.2,-L*.7);for(let i=0;i<4;i++){const y=-L*.7+i*L*.15;g.quadraticCurveTo(4.6,y+L*.04,2.4,y+L*.1);g.quadraticCurveTo(4.2,y+L*.1,3.4,y+L*.15)}g.lineTo(3,-3);g.closePath();cF(b,-5,-L,5,-3);g.save();g.clip();g.strokeStyle='rgba(235,250,255,.85)';g.lineWidth=1;g.beginPath();g.moveTo(-2.4,-5);g.quadraticCurveTo(-3.6,-L*.5,-1,-L+3);g.stroke();g.restore();
 g.beginPath();g.moveTo(-7,-1.5);g.quadraticCurveTo(-6,-6,-2,-4);g.lineTo(2,-4);g.quadraticCurveTo(6,-6,7,-1.5);g.quadraticCurveTo(0,-.5,-7,-1.5);g.closePath();cF('#3a6a9a',-7,-6,7,-1);wGem(0,-3,1.7,gem,t);cP(-1.5,-1,3,8,1.2);cF('#1e3a5a',-1.5,-1,1.5,7);orb(0,7.6,1.8,gem);sgFx('bubble',L,t)}
/* crystal blade: faceted shards along the edge */
function sgCrys(t,b,gem,fx,L){L=L||33;g.beginPath();g.moveTo(-2.6,-3);g.lineTo(-3.2,-L*.4);g.lineTo(-5.4,-L*.5);g.lineTo(-3,-L*.6);g.lineTo(-2.4,-L*.85);g.lineTo(0,-L);g.lineTo(2.4,-L*.85);g.lineTo(3,-L*.45);g.lineTo(5.4,-L*.35);g.lineTo(3,-L*.25);g.lineTo(2.6,-3);g.closePath();cF(b,-5,-L,5,-3);g.strokeStyle='rgba(255,255,255,.8)';g.lineWidth=.7;g.beginPath();g.moveTo(0,-5);g.lineTo(0,-L+2);g.moveTo(-3,-L*.6);g.lineTo(0,-L*.55);g.moveTo(3,-L*.25);g.lineTo(0,-L*.3);g.stroke();
 g.beginPath();g.moveTo(-7,-3);g.lineTo(-3,-5.5);g.lineTo(3,-5.5);g.lineTo(7,-3);g.lineTo(3,-1);g.lineTo(-3,-1);g.closePath();cF('#c8d8ec',-7,-5.5,7,-1);wGem(0,-3.2,1.7,gem,t);cP(-1.5,-1,3,8,1.2);cF('#3a4a6a',-1.5,-1,1.5,7);orb(0,7.6,1.8,gem);sgFx(fx||'snow',L,t)}
/* fang dagger: curved fang blade */
function sgFang(t,b,gem,fx,rgb){g.beginPath();g.moveTo(-2.8,-4);g.quadraticCurveTo(-4.4,-16,1.6,-27);g.quadraticCurveTo(1,-18,3.6,-11);g.quadraticCurveTo(4.4,-7,2.8,-4);g.closePath();cF(b,-4,-27,4,-4);g.strokeStyle='rgba(255,255,255,.75)';g.lineWidth=.7;g.beginPath();g.moveTo(-1.6,-6);g.quadraticCurveTo(-2.4,-15,1.2,-24);g.stroke();
 g.beginPath();g.moveTo(-6,-5);g.quadraticCurveTo(-3,-3.4,0,-4.6);g.quadraticCurveTo(3,-3.4,6,-5);g.lineTo(5,-2.6);g.lineTo(-5,-2.6);g.closePath();cF('#3a2a3a',-6,-5,6,-2.6);wGem(0,-3.8,1.4,gem,t);cP(-1.5,-2.6,3,7,1.2);cF('#2a1e2a',-1.5,-2.6,1.5,4.4);orb(0,5,1.6,gem);sgFx(fx,26,t,rgb)}
/* moon staff/mace: crescent cradling an orb */
function sgMoon(t,gem,rgb,top){const H=top||-43;cP(-1.4,H+7,2.8,3-H,1.4);cF('#e8e4f4',-1.4,H+7,1.4,10);for(const y of[H+35,H+23])cP(-2,y,4,2.4,1),cF('#c9a24a',-2,y,2,y+2.4);g.save();g.beginPath();g.arc(0,H,8.4,0,7);g.clip();g.beginPath();g.rect(-20,H-27,40,50);g.arc(3.4,H-3,6.6,0,7);const gr=g.createLinearGradient(-8,H-8,8,H+8);gr.addColorStop(0,'#fff2b0');gr.addColorStop(.5,'#e8c45a');gr.addColorStop(1,'#9a6a10');g.fillStyle=gr;g.fill('evenodd');g.lineWidth=1.3;g.strokeStyle=OL;g.beginPath();g.arc(3.4,H-3,6.6,0,7);g.stroke();g.restore();g.beginPath();g.arc(0,H,8.4,.05*Math.PI,1.55*Math.PI);g.lineWidth=1.3;g.strokeStyle=OL;g.stroke();wGem(-2.6,H+1.6,3,gem,t);if(GFX>0){g.save();g.globalCompositeOperation='lighter';cGlow(-2.6,H+1.6,11,rgb,.4);g.restore()}}
/* orb staff: floating orb inside a rotating ring */
function sgOrb(t,shaft,ring,gem,rgb,fx){cP(-1.5,-34,3,44,1.5);cF(shaft,-1.5,-34,1.5,10);g.beginPath();g.moveTo(-4.5,-33);g.quadraticCurveTo(-6,-40,-2.5,-45);g.lineTo(-1.5,-36);g.lineTo(1.5,-36);g.lineTo(2.5,-45);g.quadraticCurveTo(6,-40,4.5,-33);g.closePath();cF(ring,-6,-45,6,-33);const fy=-42+Math.sin(t/400)*1.2;if(GFX>0){g.save();g.globalCompositeOperation='lighter';cGlow(0,fy,12,rgb,.45);g.restore()}
 g.save();g.translate(0,fy);g.strokeStyle=OL;g.lineWidth=2.6;const a=t/700;g.beginPath();g.ellipse(0,0,7.5,2.6,a%3.1416-.4,0,7);g.stroke();g.strokeStyle=ring;g.lineWidth=1.3;g.stroke();g.restore();wGem(0,fy,3.4,gem,t);sgFx(fx,44,t,rgb)}
/* sun mace: flanged head with rays */
function sgSun(t,head,gem,rgb){cP(-1.5,-20,3,27,1.5);cF('#6b4a2a',-1.5,-20,1.5,7);if(GFX>0){g.save();g.globalCompositeOperation='lighter';cGlow(0,-25,13,rgb,.3+.12*Math.sin(t/300));g.restore()}g.save();g.translate(0,-25);g.rotate(t/2400);g.beginPath();for(let i=0;i<8;i++){const a=i*Math.PI/4;g.lineTo(Math.cos(a-.18)*5,Math.sin(a-.18)*5);g.lineTo(Math.cos(a)*9.5,Math.sin(a)*9.5);g.lineTo(Math.cos(a+.18)*5,Math.sin(a+.18)*5)}g.closePath();cF(head,-9.5,-9.5,9.5,9.5);g.restore();g.beginPath();g.arc(0,-25,5,0,7);cF(shd(head,-.2),-5,-30,5,-20);wGem(0,-25,2.8,gem,t);cP(-3,-17,6,2.4,1);cF('#c9a24a',-3,-17,3,-14.6)}
/* gear hammer */
function sgGear(t,head,gem,rgb){cP(-1.6,-22,3.2,30,1.4);cF('#4a4e5c',-1.6,-22,1.6,8);g.save();g.translate(0,-26);g.rotate(t/1200);g.beginPath();for(let i=0;i<16;i++){const a=i*Math.PI/8,r=i%2?8.6:10.2;g.lineTo(Math.cos(a)*r,Math.sin(a)*r)}g.closePath();cF(head,-10,-10,10,10);g.restore();g.beginPath();g.arc(0,-26,5.4,0,7);cF('#5a6070',-5.4,-31.4,5.4,-20.6);wGem(0,-26,3,gem,t);if(GFX>0){g.save();g.globalCompositeOperation='lighter';cGlow(0,-26,12,rgb,.35);g.restore()}}
/* twin serrated katar */
function sgKat(t,b,line,gem,fx,rgb){for(const d of[-2.4,2.4]){g.beginPath();g.moveTo(d-2.6,-3);for(let i=0;i<4;i++){g.lineTo(d-2.9+i*.25,-8-i*5);g.lineTo(d-1.6+i*.2,-10-i*5)}g.lineTo(d,-30);g.lineTo(d+2.6,-3);g.closePath();cF(b,d-3,-30,d+3,-3);g.strokeStyle=line;g.lineWidth=.6;g.beginPath();g.moveTo(d+1.6,-4);g.lineTo(d+.2,-27);g.stroke()}cP(-7,-4,14,5,1.4);cF('#2a1a3a',-7,-4,7,1);wGem(0,-1.6,1.5,gem,t);sgFx(fx,30,t,rgb)}
/* feathered bow (drawn in bow space: grip at x≈0..2, limbs to y ±15) */
function sgBow(t,o,limb,fea,gem,rgb){const a=t-(o.atkA||0)<240?(t-o.atkA)/240:0,fl=Math.sin(t/200)*2;g.strokeStyle=OL;g.lineWidth=4.6;g.beginPath();g.moveTo(2,-15);g.quadraticCurveTo(10,-12,8,-4);g.quadraticCurveTo(14,0,8,4);g.quadraticCurveTo(10,12,2,15);g.stroke();g.strokeStyle=limb;g.lineWidth=2.8;g.stroke();const pull=a?Math.sin(a*Math.PI)*-7:0;g.strokeStyle='#eef';g.lineWidth=.8;g.beginPath();g.moveTo(2,-15);g.lineTo(pull,0);g.lineTo(2,15);g.stroke();
 for(const s2 of[-1,1]){g.beginPath();g.moveTo(2,15*s2);g.quadraticCurveTo(-4,19*s2,-7+fl,20*s2);g.quadraticCurveTo(-2,16*s2,2,15*s2);g.fillStyle=fea;g.fill();g.lineWidth=.5;g.strokeStyle=OL;g.stroke()}wGem(10.8,0,1.8,gem,t);if(GFX>0){g.save();g.strokeStyle=`rgba(${rgb},.7)`;g.lineWidth=.8;for(let i=0;i<2;i++){const q=t/260+i*Math.PI;g.beginPath();g.ellipse(7,0,5,12,0,q,q+2);g.stroke()}g.restore()}}
const WSX={
 flame:t=>sgFlame(t,'#ff8a4a','#c8343a','#ffb020'),dsword:t=>sgFlame(t,'#e0442a','#5a1a1a','#ff5a1a',37),
 stsword:t=>sgStar(t,'#dfe3ff','#9a86ff',35),tsword105:t=>sgStar(t,'#dfe3ff','#9a86ff',40),
 wsword:t=>sgTide(t,'#5ac0f0','#a8e8ff'),tsword85:t=>sgTide(t,'#6ec3ff','#d8f4ff',40),
 frostblade:t=>sgCrys(t,'#cfeeff','#8fd3ff','snow'),wsabre:t=>sgCrys(t,'#8ff0d0','#5ad8b0','wind'),
 shdag:t=>sgFang(t,'#8a6aa8','#c050ff','smoke'),wdag:t=>sgFang(t,'#8ff0d0','#5ad8b0','wind'),ddag:t=>sgFang(t,'#ff7a4a','#ffb020','ember'),stdag:t=>sgFang(t,'#dfe3ff','#9a86ff','star'),
 skatar:t=>sgKat(t,'#7a5aa8','rgba(210,160,255,.9)','#c050ff','smoke'),dkatar:t=>sgKat(t,'#c8321e','rgba(255,200,120,.9)','#ffb020','ember'),wkatar:t=>sgKat(t,'#5ad8b0','rgba(220,255,240,.9)','#2f8f78','wind'),ikatar:t=>sgKat(t,'#bfe8ff','rgba(255,255,255,.9)','#8fd3ff','snow'),stkatar:t=>sgKat(t,'#c8c0ff','rgba(255,255,255,.9)','#9a86ff','star'),
 hmace:t=>sgMoon(t,'#a8d8ff','160,210,255',-30),astaff:t=>sgMoon(t,'#c8a8ff','200,160,255'),
 wstaff:t=>sgOrb(t,'#2f5a4a','#8ff0d0','#5ad8b0','140,255,210','wind'),tidestaff:t=>sgOrb(t,'#1e3a5a','#8fd8ff','#4ac8e8','120,210,255','bubble'),istaff:t=>sgOrb(t,'#4a2418','#ffb040','#ff6a2a','255,140,60','ember'),bstaff:t=>sgOrb(t,'#2a1e3a','#c8a8ff','#a07ad0','190,130,255','smoke'),ststaff:t=>sgOrb(t,'#2e2a48','#e8c45a','#9a86ff','170,150,255','star'),
 tmace:t=>sgSun(t,'#ffe58a','#fff6d0','255,230,140'),lmace:t=>sgSun(t,'#ff8a3d','#ffd040','255,140,60'),wmace:t=>sgSun(t,'#8ff0d0','#2f8f78','140,255,210'),stmace:t=>sgSun(t,'#c8c0ff','#9a86ff','170,150,255'),
 gmace:t=>sgGear(t,'#c8a040','#ffb43a','255,180,60'),stham:t=>sgGear(t,'#8e98a8','#9a86ff','170,150,255')};
const WSB={wbow:['#2f8f78','#8affd0','#5ad8b0','140,255,210'],fbow:['#a8281c','#ffb040','#ff6a2a','255,150,80'],lbow:['#4a8ac0','#e8f6ff','#8fd3ff','190,230,255'],stbow:['#3a3460','#c8c0ff','#9a86ff','190,170,255'],dbow:['#5a1a1a','#ff7a4a','#ffb020','255,120,60']};
/* v0.8.31: Astral Cipher legendary weapons (one per class line) */
function lgHandle(c0,c1,pom){cP(-1.6,-1,3.2,8,1.2);cF(c0,-2,-1,2,7);g.strokeStyle='rgba(0,0,0,.35)';g.lineWidth=.5;for(let y=0;y<7;y+=1.6){g.beginPath();g.moveTo(-1.6,y);g.lineTo(1.6,y+1);g.stroke()}orb(0,8.2,1.9,pom||c1)}
function lgSpark(x,y,s,c){g.fillStyle=c;g.beginPath();g.moveTo(x,y-s);g.lineTo(x+s*.28,y);g.lineTo(x,y+s);g.lineTo(x-s*.28,y);g.closePath();g.fill();g.beginPath();g.moveTo(x-s,y);g.lineTo(x,y+s*.28);g.lineTo(x+s,y);g.lineTo(x,y-s*.28);g.closePath();g.fill()}
function asGal(path,x0,y0,x1,y1,t){g.save();path();g.fillStyle='#0c0a1e';g.fill();g.clip();g.globalCompositeOperation='lighter';const H=y1-y0,W=x1-x0;
 for(let k=0;k<3;k++){const cy=y0+((k*H/3+t/60)%H),cx=x0+W*(.3+.4*((k*37)%10)/10),r=Math.max(W,8)*.9,gr=g.createRadialGradient(cx,cy,0,cx,cy,r);const c=k===1?'170,110,255':k===2?'255,120,210':'90,140,255';gr.addColorStop(0,`rgba(${c},.65)`);gr.addColorStop(1,`rgba(${c},0)`);g.fillStyle=gr;g.fillRect(x0-2,y0-2,W+4,H+4)}
 g.fillStyle='#fff';const n=Math.max(6,Math.round(Math.abs(H*W)/40));for(let i=0;i<n;i++){const x=x0+((i*7.31)%1)*W,y=y0+((i*.618+t/9000)%1)*H;g.globalAlpha=.35+.65*Math.abs(Math.sin(t/300+i));g.fillRect(x,y,.6,.6)}g.restore();path();g.lineWidth=1.2;g.strokeStyle=OL;g.stroke()}
function asEdge(pts){g.strokeStyle='#b89aff';g.lineWidth=.7;g.beginPath();pts.forEach(([x,y],i)=>i?g.lineTo(x,y):g.moveTo(x,y));g.stroke()}
function asMotes(cx,cy,rx,ry,t,n){if(GFX<1)return;for(let i=0;i<(n||3);i++){const a=t/800+i*6.283/(n||3);g.globalAlpha=.5+.5*Math.sin(a*2);cStar(cx+Math.cos(a)*rx,cy+Math.sin(a)*ry,1.3,'#d8ccff');g.globalAlpha=1}}
const AST={
 sword(t,S){S=S||1;g.save();g.scale(S,S);const L=46;lgHandle('#1e1a30','#9a86ff','#c8b8ff');
  const P=()=>{g.beginPath();g.moveTo(-3.6,-4);g.lineTo(-4.2,-L+12);g.lineTo(0,-L);g.lineTo(4.2,-L+12);g.lineTo(3.6,-4);g.closePath()};asGal(P,-4.2,-L,4.2,-4,t);asEdge([[3.3,-5],[3.9,-L+12],[0,-L+1]]);
  g.beginPath();g.moveTo(-8,-6);g.lineTo(-3,-3.4);g.lineTo(0,-6.5);g.lineTo(3,-3.4);g.lineTo(8,-6);g.lineTo(5,-1.6);g.lineTo(-5,-1.6);g.closePath();hS('#3a3060',-8,-7,8,-1.6,.9);cStar(0,-4.2,1.9,'#fff3a0');asMotes(0,-28,9,14,t);g.restore()},
 great(t){AST.sword(t,1.2);if(GFX>0){g.save();g.globalCompositeOperation='lighter';cGlow(0,-30,16,'150,110,255',.25+.1*Math.sin(t/300));g.restore()}},
 dagger(t){lgHandle('#1e1a30','#9a86ff','#c8b8ff');const P=()=>{g.beginPath();g.moveTo(-2.8,-4);g.quadraticCurveTo(-4.4,-16,1.6,-28);g.quadraticCurveTo(1,-18,3.6,-11);g.quadraticCurveTo(4.4,-7,2.8,-4);g.closePath()};asGal(P,-4.4,-28,4.4,-4,t);asEdge([[3.4,-8],[2.6,-14],[1.6,-26]]);
  g.beginPath();g.moveTo(-6,-5);g.lineTo(-2,-3);g.lineTo(0,-6);g.lineTo(2,-3);g.lineTo(6,-5);g.lineTo(4,-1.8);g.lineTo(-4,-1.8);g.closePath();hS('#3a3060',-6,-6,6,-1.8,.8);cStar(0,-3.8,1.5,'#fff3a0');asMotes(0,-18,7,9,t,2)},
 katar(t){for(const d of[-2.6,2.6]){const P=()=>{g.beginPath();g.moveTo(d-2.8,-3);g.lineTo(d-1.6,-24);g.lineTo(d,-31);g.lineTo(d+1.6,-24);g.lineTo(d+2.8,-3);g.closePath()};asGal(P,d-2.8,-31,d+2.8,-3,t+d*300);asEdge([[d+2.4,-4],[d+1.4,-24],[d,-30]])}
  cP(-7.5,-4,15,5,1.4);hS('#2a2448',-7,-4,7,1,.9);cStar(0,-1.6,1.7,'#fff3a0');asMotes(0,-18,9,10,t)},
 staff(t){cP(-1.5,-32,3,42,1.5);cF('#2a2440',-1.5,-32,1.5,10);g.strokeStyle='#9a86ff';g.lineWidth=.6;for(let y=-26;y<6;y+=5){g.beginPath();g.moveTo(-1.5,y);g.lineTo(1.5,y+1.6);g.stroke()}
  g.beginPath();g.moveTo(-1.5,-31);g.quadraticCurveTo(-9,-36,-6,-47);g.quadraticCurveTo(-5,-39,0,-36);g.quadraticCurveTo(5,-39,6,-47);g.quadraticCurveTo(9,-36,1.5,-31);g.closePath();hS('#3a3060',-9,-47,9,-31,.9);
  const fy=-42+Math.sin(t/400)*1.2,P=()=>{g.beginPath();g.arc(0,fy,4.6,0,7)};if(GFX>0){g.save();g.globalCompositeOperation='lighter';cGlow(0,fy,13,'150,110,255',.45);g.restore()}asGal(P,-4.6,fy-4.6,4.6,fy+4.6,t);
  g.save();g.translate(0,fy);g.rotate(t/900);g.strokeStyle='rgba(216,204,255,.8)';g.lineWidth=.8;g.beginPath();g.ellipse(0,0,8,2.4,0,0,7);g.stroke();g.restore();asMotes(0,fy,10,4,t,4)},
 scepter(t){cP(-1.5,-20,3,27,1.5);cF('#2a2440',-1.5,-20,1.5,7);g.save();g.translate(0,-27);g.rotate(t/2600);const P=()=>{g.beginPath();for(let i=0;i<16;i++){const a=-Math.PI/2+i*Math.PI/8,r=i%2?4.2:9.6;g.lineTo(Math.cos(a)*r,Math.sin(a)*r)}g.closePath()};asGal(P,-9.6,-9.6,9.6,9.6,t);g.restore();
  g.beginPath();g.arc(0,-27,2.6,0,7);g.fillStyle='#fff3a0';g.fill();g.strokeStyle=OL;g.lineWidth=.7;g.stroke();cP(-3.4,-18,6.8,2.4,1);hS('#c9a24a',-3,-18,3,-15.6,.6);asMotes(0,-27,13,7,t)},
 hammer(t){cP(-1.6,-20,3.2,28,1.4);cF('#2a2440',-1.6,-20,1.6,8);const P=()=>{cP(-10,-31,20,11,2.2)};asGal(P,-10,-31,10,-20,t);g.fillStyle='#3a3060';for(const x of[-10.6,8.6]){cP(x,-32,2,13,.8);g.fill();g.strokeStyle=OL;g.lineWidth=.8;g.stroke()}
  cStar(0,-25.5,2.4,'#fff3a0');g.strokeStyle='#b89aff';g.lineWidth=.6;g.beginPath();g.moveTo(-8,-30);g.lineTo(8,-30);g.stroke();asMotes(0,-26,14,6,t)},
 bow(t,o){const a=t-(o.atkA||0)<240?(t-o.atkA)/240:0;const P=()=>{g.beginPath();g.moveTo(1.6,-17);g.quadraticCurveTo(14,-13.5,10.4,-4);g.quadraticCurveTo(15,0,10.4,4);g.quadraticCurveTo(14,13.5,1.6,17);g.lineTo(2.6,12.6);g.quadraticCurveTo(8,9,6,3);g.quadraticCurveTo(8.4,0,6,-3);g.quadraticCurveTo(8,-9,2.6,-12.6);g.closePath()};
  asGal(P,1.6,-17,15,17,t);asEdge([[2.4,-15],[10.6,-11],[8.4,-4]]);asEdge([[2.4,15],[10.6,11],[8.4,4]]);
  const pull=a?Math.sin(a*Math.PI)*-7:0;g.save();g.globalCompositeOperation='lighter';g.strokeStyle='rgba(200,180,255,.95)';g.lineWidth=.9;g.beginPath();g.moveTo(2.2,-15);g.lineTo(pull,0);g.lineTo(2.2,15);g.stroke();g.restore();
  cStar(11.4,0,2,'#fff3a0');for(const s2 of[-1,1])cStar(2,16*s2,1.4,'#d8ccff');asMotes(6,0,8,17,t)}
};

Object.assign(WSX,{lg_great:t=>AST.great(t),lg_staff:t=>AST.staff(t),lg_scep:t=>AST.scepter(t),lg_katar:t=>AST.katar(t),lg_dag:t=>AST.dagger(t),lg_ham:t=>AST.hammer(t),lg_bow:t=>{}});
const isSig=id=>!!(WSX[id]||WSB[id]),wsOf=p=>{const w=p&&wep(p);return w&&isSig(w.id)?w.id:''};
function cWeapon(wt,o,t,c){const a=t-(o.atkA||0)<240?(t-o.atkA)/240:0,PZ=CPZ;if(PZ&&PZ.nh){g.save();g.beginPath();g.arc(6,-19,3,0,7);cF(CSK,3,-22,9,-16);g.restore();if(PZ.aura&&GFX>0){g.save();g.translate(7+PZ.wx,-24+PZ.wy);cGlow(0,wt==='bow'?0:-16,24,PZ.aura,(.38+.14*Math.sin(t/300))*(PZ.auq||1));g.restore()}}g.save();g.translate(7+(PZ&&PZ.wx||0),-24+(PZ&&PZ.wy||0));if(PZ&&PZ.bw)g.rotate(PZ.bw);
 const SG=o.ws&&WSX[o.ws];if(wt==='none'){}else if(wt==='bow'&&o.ws==='lg_bow'){if(o.wr>=7&&GFX>0)glowOn(o.wr,t,11);AST.bow(t,o);glowOff()}else if(wt==='bow'&&o.ws&&WSB[o.ws]){if(o.wr>=7&&GFX>0)glowOn(o.wr,t,11);sgBow(t,o,...WSB[o.ws]);glowOff()}else if(wt==='bow'){const rg=c==='rg';g.strokeStyle=OL;g.lineWidth=4.4;g.beginPath();g.arc(2,0,14,-1.25,1.25);g.stroke();g.strokeStyle=rg?'#3a2a1a':c==='ht'?'#5a3a1b':'#8a5a2b';g.lineWidth=2.6;if(o.wr>=7&&GFX>0)glowOn(o.wr,t,11,1);g.stroke();glowOff();g.strokeStyle='#eee';g.lineWidth=.9;const pull=a?Math.sin(a*Math.PI)*-7:0;g.beginPath();g.moveTo(2+Math.cos(-1.25)*14,Math.sin(-1.25)*14);g.lineTo(pull,0);g.lineTo(2+Math.cos(1.25)*14,Math.sin(1.25)*14);g.stroke();if(rg){cGlow(2+Math.cos(-1.25)*14,Math.sin(-1.25)*14,4,'126,224,240',.7);cGlow(2+Math.cos(1.25)*14,Math.sin(1.25)*14,4,'126,224,240',.7)}}
 else{const base=wt==='staff'?.2:wt==='mace'?.35:.55;g.rotate(PZ&&PZ.ww!=null?PZ.ww:a?-0.9+a*2.6:base+Math.sin(t/600)*.04);const we=o.we,EP=WEP[we],fe=false;if(o.wr>=7&&GFX>0)glowOn(o.wr,t,11);
  if(a>.15&&a<.85){g.save();g.globalAlpha=.35*(1-Math.abs(a-.5)*2);g.strokeStyle=fe?'#ffb46a':'#fff';g.lineWidth=5;g.beginPath();g.arc(0,0,wt==='dagger'?22:30,-2.4,-1.2);g.stroke();g.restore()}
  if(SG){SG(t)}else if(wt==='dagger'){g.beginPath();g.moveTo(-3.2,-5);g.lineTo(-2.4,-20);g.lineTo(0,-26);g.lineTo(2.4,-20);g.lineTo(3.2,-5);g.closePath();cF(EP?EP.b:'#e9eef5',-3,-26,3,-5);g.fillStyle=EP?EP.h:'#fff';g.fillRect(-.4,-21,.8,14);cP(-6.5,-6.5,13,2.8,1);cF('#8a6a3a',-6,-7,6,-4);cP(-1.6,-3.8,3.2,8,1);cF('#4a3424',-2,-4,2,4);orb(0,4.8,1.9,EP?EP.b:'#d8b44a');if(EP&&GFX>0)weFx(we,26,t)}
  else if(wt==='sword'){const rk=c==='rk',L2=rk?34:30,W=rk?5:4;if(rk){const p=.6+.4*Math.sin(t/260);cGlow(0,-L2/2,12,'95,243,255',.35*p)}g.beginPath();g.moveTo(-W/2,-2);g.lineTo(-W/2,-L2+3);g.lineTo(0,-L2-2);g.lineTo(W/2,-L2+3);g.lineTo(W/2,-2);g.closePath();cF(EP?EP.b:rk?'#dfe8f4':'#e6ecf4',-W/2,-L2,W/2,0);g.fillStyle=EP?EP.h:'#fff';g.fillRect(-.5,-L2,1,L2-6);if(rk){g.strokeStyle='#5ff3ff';g.lineWidth=1;for(let i=1;i<4;i++){g.beginPath();g.moveTo(-1.2,-L2*i/4.4);g.lineTo(1.2,-L2*i/4.4-1.6);g.stroke()}}cP(rk?-7:-5.5,-4,rk?14:11,3.2,1);cF(rk?'#4a4e5c':'#e2c35a',-6,-4,6,-1);cP(-1.5,-1,3,7.5,1);cF('#6b4423',-2,-1,2,7);orb(0,7.5,1.7,EP?EP.b:rk?'#5ff3ff':'#e2c35a');if(EP&&GFX>0)weFx(we,L2,t)}
  else if(wt==='katar'){const gx=c==='gx';if(gx)cGlow(0,-14,10,'150,60,220',.4);for(const d of gx?[-2,2]:[0]){g.beginPath();g.moveTo(d-3,-3);g.lineTo(d,-28);g.lineTo(d+3,-3);g.closePath();cF(EP?EP.b:gx?'#d8c8f0':'#dfe4ec',d-3,-28,d+3,-3)}cP(-6,-4,12,5,1);cF(gx?'#2e2048':'#4a3a2a',-6,-4,6,1);if(EP&&GFX>0)weFx(we,28,t)}
  else if(wt==='staff'){const wl=c==='wl',wz=c==='wz';cP(-1.6,-36,3.2,46,1.5);cF(wl?'#3a2030':'#7b5230',-2,-36,2,10);const col=wl?'#d070ff':wz?'#8fb8ff':'#ff8a3d',rgb=wl?'208,112,255':wz?'143,184,255':'255,138,61';cGlow(0,-39,11,rgb,.55);if(wl||wz){g.beginPath();g.arc(0,-40,6.5,.65*Math.PI,2.35*Math.PI);g.arc(0,-42.5,4.6,2.35*Math.PI,.65*Math.PI,true);g.closePath();cF('#c9a24a',-6,-47,6,-34)}orb(0,-39,wl||wz?3.4:4,EP?EP.b:col);if(EP&&GFX>0){g.save();g.translate(0,-30);weFx(we,18,t);g.restore()}}
  else{const ab=c==='ab',pr=c==='pr';cP(-1.5,-20,3,26,1.5);cF('#7b5230',-2,-20,2,6);if(c==='mc'||c==='bs'||c==='mt'){cP(-7,-28,14,9,2);cF(c==='mt'?'#8a9aaa':'#6a6e78',-7,-28,7,-19);if(c==='mt')cGlow(0,-23.5,7,'255,180,60',.4)}else if(ab||pr){cGlow(0,-23,9,'255,240,160',.45);g.beginPath();g.moveTo(0,-30);g.lineTo(5,-23);g.lineTo(0,-16);g.lineTo(-5,-23);g.closePath();cF('#ffe58a',-5,-30,5,-16);cCross(0,-23,3,ab?'#7a2a8a':'#2f4f8f')}else{g.fillStyle=OL;for(let i=0;i<6;i++){const q=i*Math.PI/3;g.beginPath();g.moveTo(Math.cos(q)*5,-22+Math.sin(q)*5);g.lineTo(Math.cos(q+.25)*7.5,-22+Math.sin(q+.25)*7.5);g.lineTo(Math.cos(q+.5)*5,-22+Math.sin(q+.5)*5);g.fill()}orb(0,-22,5.4,EP?EP.b:'#a9b2bf')}if(EP&&GFX>0)weFx(we,26,t)}}
 glowOff();if(GFX>0&&o.wr>=9&&wt!=='bow'&&wt!=='none')wSheen(o.wr,t,wt==='staff'?40:wt==='dagger'?22:28);if(GFX>0&&o.wr>=10&&wt!=='none')rbSparks(t,wt==='staff'?42:wt==='dagger'?24:30,6);if(!(PZ&&PZ.nh)){g.beginPath();g.arc(0,0,3,0,7);cF(CSK,-3,-3,3,3)}g.restore()}
const PZE=x=>1-(1-x)*(1-x);let CPZ=null;
const PHC=new Map();function idPh(o){const n=o.name||o.id;if(!n)return o.x||0;let h=PHC.get(n);if(h===undefined){h=0;for(let i=0;i<n.length;i++)h=(h*31+n.charCodeAt(i))|0;h=((h>>>0)%62832)/10000;PHC.set(n,h)}return h}
function idleOf(c,o,t,P){const L=CLS[c]&&CLS[c].base||c,b=Math.sin(t/640+idPh(o));
 if(L==='sw'){P.ww=2.98+.03*b;P.wx=-2.5;P.wy=-1;P.arm=.5;P.lean=-.02;P.sy=1+.02*b;P.sx=1-.011*b;return P}
 if(L==='mg'){const f=Math.sin(t/520+idPh(o));P.dy=-4-1.8*f;P.ww=.02;P.wy=-3;P.arm=.3+.06*f;P.fl2=1;return P}
 if(L==='ar'){P.lean=-.04+.015*b;P.dx=-.5;P.arm=.35;P.sy=1+.018*b;P.sx=1-.01*b;return P}
 if(L==='ac'){const q=(Math.sin(t/900+idPh(o))+1)/2;P.ww=.05;P.wy=-2;P.arm=.42+.08*q;P.lean=.04*q;P.sy=1+.015*b;P.sx=1-.008*b;return P}
 if(L==='th'){P.sy=.94+.015*b;P.sx=1.035;P.lean=.09;P.dy=.6;P.ww=2.55;P.wy=2;P.wx=1;P.arm=.55;return P}
 if(L==='mc'){const k=Math.abs(Math.sin(t/380+idPh(o)));P.ww=2.9;P.wx=-1.5;P.wy=-3;P.dy=-k*1.3;P.arm=.25;return P}
 P.sy=1+.02*b;P.sx=1-.011*b;return P}
/* ===== v0.9.25: idle stances for unique (signature) and legendary weapons. Only while standing still; walking/attacking returns to the normal grip. Legendary weapons float beside the right hand with an aura ===== */
const SIGT=new Map(),SIGLG={lg_great:[-6,.12,'170,150,255'],lg_staff:[-9,0,'200,120,255'],lg_bow:[-6,0,'150,190,255'],lg_scep:[-9,0,'255,230,150'],lg_katar:[-4,.3,'255,150,90'],lg_dag:[-2,.25,'140,210,255'],lg_ham:[-8,.15,'180,170,255']},
 SIGU={sword:{wx:3,wy:3,ww:2.05,lean:.05},dagger:{wx:2,wy:-1,ww:1.57,lean:.1,dy:1.2},katar:{wx:2,wy:-1,ww:1.57,lean:.1,dy:1.2},staff:{wx:3,wy:-5,ww:.38},mace:{wx:6,wy:6,ww:2.55,lean:.04},bow:{wx:-3,wy:5,bw:.75}};
const sigKey=o=>o.name||o.n||'me';
function sigMark(o,t){if(o&&o.ws&&t)SIGT.set(sigKey(o),t);if(SIGT.size>300)SIGT.clear()}
function sigIdle(o,t,wt,P){if(!o.ws||!isSig(o.ws)||wt==='none'||SIGOFF)return P;const k=sigKey(o);if(!SIGT.has(k))SIGT.set(k,t-1e4);const q=cl((t-SIGT.get(k)-600)/350,0,1);if(q<=0)return P;const L=(a,b)=>a+(b-a)*q,base=wt==='staff'?.2:wt==='mace'?.35:.55;
 const lg=SIGLG[o.ws];if(lg){const bob=Math.sin(t/600+idPh(o))*2.5;P.wx=L(P.wx||0,12);P.wy=L(P.wy||0,lg[0]+bob);if(wt==='bow')P.bw=L(0,-.1);else P.ww=L(P.ww!=null?P.ww:base,lg[1]+Math.sin(t/900)*.06);if(q>.35){P.nh=1;P.aura=lg[2];P.auq=q}return P}
 const U=SIGU[wt];if(!U)return P;P.wx=L(P.wx||0,U.wx);P.wy=L(P.wy||0,U.wy);if(U.ww!=null)P.ww=L(P.ww!=null?P.ww:base,U.ww);if(U.bw!=null)P.bw=L(0,U.bw);if(U.lean)P.lean=L(P.lean||0,U.lean);if(U.dy)P.dy=L(P.dy||0,U.dy);return P}
let SIGOFF=0;
function poseOf(o,t,wt,c){if(!t)return null;const P={};
 if(o.dead){const q=o.dtT?cl((t-o.dtT)/420,0,1):1;P.dq=q<.75?PZE(q/.75):1-Math.sin(Math.PI*(q-.75)/.25)*.12;return P}
 const hu=o.huT?t-o.huT:1e9;if(hu>=0&&hu<380){const q=hu<70?PZE(hu/70):1-PZE((hu-70)/310);P.dx=-5*q;P.lean=-.2*q;P.arm=.12+.9*q;P.ww=.9*q+.5*(1-q);P.fl=1;return P}
 if(o.castP!=null&&!o.sit){const q=1;P.dy=-2.5-1.2*Math.sin(t/160);P.ww=-.1;P.wy=-9;P.wx=-1;P.arm=2.2+.1*Math.sin(t/200);P.cast=1;return P}
 const ch=o.chT?t-o.chT:1e9;if(ch>=0&&ch<1000&&!o.sit){const u=ch/1000,q=Math.min(1,u/.6);P.dy=-16*Math.sin(Math.PI*q);if(u>.6){const sq=Math.sin(Math.PI*Math.min(1,(u-.6)/.2))*.12;P.sy=1-sq;P.sx=1+sq}else if(u<.08){const k=Math.sin(Math.PI*u/.08);P.sy=1-.12*k;P.sx=1+.1*k}P.ww=.12;P.wy=-10;P.wx=4;P.arm=2.25+.15*Math.sin(u*12.6);P.cf=u;return P}
 const at=o.atkA?t-o.atkA:1e9;if(at>=0&&at<420&&!o.sit){sigMark(o,t);if(wt==='bow'){const q=at<240?at/240:1-(at-240)/180;P.lean=-.05*q;P.arm=.12-.25*q}else if(wt==='staff'){const q=Math.sin(Math.PI*Math.min(1,at/420));P.lean=.06*q;P.dx=1.5*q}else if(wt!=='none'){if(at<240){const q=PZE(at/240);P.lean=.16*q;P.dx=5*q;P.arm=.5-.8*q;P.sl=at/240}else{const q=PZE((at-240)/180);P.lean=.16*(1-q);P.dx=5*(1-q);P.arm=-.3+.42*q}}return P}
 const em=o.emo&&o.et?t-o.et:1e9;if(em>=0&&em<1800&&o.emo===EMO['/hi']&&!o.mv&&!o.sit){P.arm=2.2+.35*Math.sin(em/80);P.lean=.03*Math.sin(em/80);return P}
 if(o.mv){sigMark(o,t);if(WFLY&&t-(o.__flyT||-1e9)<250){P.lean=.1;P.arm=.18+Math.sin(t/520)*.05;P.wy=0;return P}P.lean=.07;P.arm=.12-Math.sin(+o.wk||0)*.6;P.wy=Math.sin(+o.wk||0)*1.2;P.dust=1;return P}
 if(!o.sit&&c)return sigIdle(o,t,wt,idleOf(c,o,t,P));if(o.sit)sigMark(o,t);const b=Math.sin(t/640+idPh(o));P.sy=1+.02*b;P.sx=1-.011*b;return P}
/* ===== v0.9.39 player sprite cache: walking (8 steps) and standing (12 breaths) are drawn once per look and reused.
   Attacks, casting, hits, sitting, death, emotes, wings, stance changes and refine glow (+7) are still drawn live. ===== */
let PCOFF=0,PCB=2,PCBY=0;try{PCOFF=localStorage.getItem('lumina-nopc')==='1'?1:0}catch(e){}
const PC=new Map(),PCMAX=40*1024*1024,PCWF=8,PCIF=12,PCIP=640*Math.PI*2,PCK='\u0001pc';
function pcLook(c,o){return c+'|'+(o.hair||'')+'|'+(o.hs|0)+'|'+(o.hv||'')+'|'+(o.hrf|0)+'|'+(o.wt||'')+'|'+(o.ws||'')+'|'+(o.wr|0)+'|'+(o.we||'')+'|'+(o.sd||'')+'|'+(o.ar|0)+'|'+(o.ey||'')+'|'+(o.mo||'')+'|'+(o.skn||'')+'|'+(o.skh?1:0)+'|'+(Array.isArray(o.ax)?o.ax.join(','):'')+'|'+GFX+'|'+RIMON}
function pcState(c,o,t){if(PCOFF||g!==main||o.dead||o.sit||o.castP!=null||o.__w||WFLY||(WEV[o.ey]))return null;
 if(o.atkA&&t-o.atkA<460)return null;if(o.chT&&t-o.chT<1050)return null;if(o.huT&&t-o.huT<400)return null;if(o.emo&&o.et&&t-o.et<3000)return null;if(chLv(o)>=7)return null;
 if(o.mv){const p=(((+o.wk||0)%6.2832)+6.2832)%6.2832;return{w:1,i:Math.min(PCWF-1,p/6.2832*PCWF|0),st:0}}
 let st=1;if(o.ws&&isSig(o.ws)&&wt0(c,o)!=='none'){const k=sigKey(o);if(SIGT.has(k)){const q=(t-SIGT.get(k)-600)/350;if(q>0&&q<1)return null;st=q>=1?1:0}}
 const p=(((t/640+idPh(o))%6.2832)+6.2832)%6.2832;return{w:0,i:Math.min(PCIF-1,p/6.2832*PCIF|0),st}}
const wt0=(c,o)=>o.wt||DEFW[c]||'none';
function pcFrame(c,o,s,t){const S=DPR*Z,key=pcLook(c,o)+'|'+S.toFixed(3);let E=PC.get(key);if(!E){E={fr:{},by:0,u:t};PC.set(key,E)}E.u=t;
 const fk=(s.w?'w':'i'+s.st)+s.i;let F=E.fr[fk];if(F)return F;if(PCB<=0)return null;PCB--;
 const W=130,H=150,ox=62,oy=128,cv=rcv(Math.ceil(W*S),Math.ceil(H*S)),q=cv.getContext('2d'),og=g,ph=(s.i+.5)/(s.w?PCWF:PCIF)*6.2832,
  tb=s.w?4e6+s.i*60:4e6*0+PCIP*600+(s.i+.5)/PCIF*PCIP,o2=Object.assign({},o,{f:1,x:0,wk:s.w?ph:0,mv:!!s.w,atkA:-1e9,huT:0,chT:0,emo:0,castP:null,name:PCK,n:PCK,__ln:0});
 SIGT.set(PCK,s.st?tb-1e4:tb);q.setTransform(S,0,0,S,ox*S,oy*S);g=q;const sm=main;
 try{drawChar0(c,o2,tb)}catch(err){g=og;return null}finally{g=og}
 const tc=trimCv(cv);F=E.fr[fk]={c:tc.c,x:tc.x/S-ox,y:tc.y/S-oy,w:tc.w/S,h:tc.h/S};const b=tc.c.width*tc.c.height*4;E.by+=b;PCBY+=b;if(PCBY>PCMAX)pcEvict(t);return F}
function pcEvict(t){const L=[...PC.entries()].sort((a,b)=>a[1].u-b[1].u);for(const[k,E]of L){if(PCBY<=PCMAX*.7)break;if(t-E.u<200)continue;PCBY-=E.by;PC.delete(k)}}
function pcDraw(c,o,t){const s=pcState(c,o,t);if(!s)return false;const F=pcFrame(c,o,s,t);if(!F)return false;g.save();g.scale(o.f||1,1);g.drawImage(F.c,F.x,F.y,F.w,F.h);g.restore();return true}
