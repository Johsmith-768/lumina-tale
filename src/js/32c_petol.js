/* ===== v0.9.921 pets: black outline only around the outside (owner 20 ธ.ค.). The pet is drawn into an offscreen canvas with the dark outline strokes
   and the mob ground shadow skipped, a black silhouette of it is stamped 12× around as the outer edge, then the colours on top. Pets only; monsters unchanged. ===== */
const POL={o:document.createElement('canvas'),s:document.createElement('canvas'),k:0};
function polRender(ti,f,ph,t,filt){const M=g.getTransform(),k=Math.min(4,Math.max(1,Math.hypot(M.a,M.b)));const N=Math.ceil(170*k);
 if(POL.k!==N){POL.o.width=POL.o.height=POL.s.width=POL.s.height=N;POL.k=N}
 const oc=POL.o.getContext('2d');oc.setTransform(1,0,0,1,0,0);oc.clearRect(0,0,N,N);oc.setTransform(k,0,0,k,0,0);oc.translate(85,128);oc.scale(.58,.58);
 const st=oc.stroke,fl=oc.fill;oc.stroke=function(){const s=String(this.strokeStyle).toLowerCase();if(s==='#2a1d1a'||s==='#2a2438')return;return st.apply(this,arguments)};
 oc.fill=function(){const s=String(this.fillStyle);if(/^rgba\(0, 0, 0, 0\.[23]/.test(s))return;return fl.apply(this,arguments)};
 const g0=g;g=oc;try{drawMob({t:ti,rx:0,ry:0,f,ph,fl:0,atkA:0,id:-3,pet:1},t,true)}catch(e){}finally{g=g0;delete oc.stroke;delete oc.fill}
 const sc=POL.s.getContext('2d');sc.setTransform(1,0,0,1,0,0);sc.globalCompositeOperation='source-over';sc.clearRect(0,0,N,N);sc.drawImage(POL.o,0,0);sc.globalCompositeOperation='source-in';sc.fillStyle='#1c1416';sc.fillRect(0,0,N,N);sc.globalCompositeOperation='source-over';
 return N}
drawPet=function(x,y,d,f,nm,t,mv,emo,rb){const ti=petMT(d);if(ti<0)return;const b=mv?Math.abs(Math.sin(t/140))*4:0;
 g.fillStyle='rgba(0,0,0,.2)';g.beginPath();g.ellipse(x,y+1,MT[ti].r*.5+4,4,0,0,7);g.fill();
 if(GFX<1){g.save();g.translate(x,y-b);g.scale(.58,.58);drawMob({t:ti,rx:0,ry:0,f,ph:x*.013,fl:0,atkA:0,id:-3,pet:1},t,true);g.restore()}
 else{polRender(ti,f,x*.013,t);g.save();g.translate(x,y-b);const w=1.5;for(let i=0;i<12;i++){const a=i/12*6.283;g.drawImage(POL.s,-85+Math.cos(a)*w,-128+Math.sin(a)*w,170,170)}
  if(rb&&GFX>0)g.filter=`hue-rotate(${(t/6)%360}deg) saturate(1.5)`;g.drawImage(POL.o,-85,-128,170,170);g.restore()}
 label(nm,x,y+15,'#ffd9ea',9.5);
 if(emo&&t-emo.t<2200){g.save();g.globalAlpha=Math.min(1,(2200-(t-emo.t))/400);label(emo.s,x,y-MT[ti].r*1.3-16,emo.s==='♥'?'#ff6a9a':'#fff',emo.s==='♥'?16:11);g.restore()}};
