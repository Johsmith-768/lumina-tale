/* ===== v0.9.985 the statue of Lumina in the middle of the town: a moon fountain on a tall base. First made by tools/mk_statue.py from the owner's picked design (3, tall base).
   Still parts are baked (tsBake) in two layers with the water between them; only stars and candle flames are drawn live, the water is a baked loop. The face stays blank until the story is over. ===== */
const LSTAT=(()=>{
const {P:sP,L:sL,G:sG,E:sE,f:sf,S:sS,at:sAt,flame:sFl}=MK;
const LN='rgba(98,104,150,.5)',sF=(p,c0,c1,x0,y0,x1,y1,cm,ln)=>{sP(p);const q=g.createLinearGradient(x0,y0,x1,y1);q.addColorStop(0,c0);if(cm)q.addColorStop(.5,cm);q.addColorStop(1,c1);g.fillStyle=q;g.fill();if(ln!==0){g.lineWidth=.8;g.lineJoin='round';g.strokeStyle=ln||LN;g.stroke()}},
 mb=(p,x0,y0,x1,y1)=>sF(p,'#ffffff','#a9add2',x0,y0,x1,y1,'#eceefa'),md=(p,x0,y0,x1,y1)=>sF(p,'#dfe3f6','#8088bb',x0,y0,x1,y1,'#b9bfe0'),gd=(p,x0,y0,x1,y1)=>sF(p,'#fff6cc','#9a641f',x0,y0,x1,y1,'#ecbd50','rgba(110,64,20,.6)'),
 ln=(p,w,c)=>{sP(p,0);sL(w||.8,c||LN)},hi=(p,w)=>{sP(p,0);sL(w||1.4,'rgba(255,255,255,.95)')},
 gE=(x,y,a,b,r)=>{sE(x,y,a,b,r);const q=g.createLinearGradient(x-a,y-b,x+a,y+b);q.addColorStop(0,'#fff6cc');q.addColorStop(.5,'#ecbd50');q.addColorStop(1,'#9a641f');g.fillStyle=q;g.fill();g.lineWidth=.7;g.strokeStyle='rgba(110,64,20,.6)';g.stroke()},
 cres=(x,y,r,rot,fn)=>sAt(x,y,rot||0,1,1,()=>{const q=.62,d=.42*r,X=r*Math.cos(q)-d,Y=r*Math.sin(q),a=Math.atan2(Y,X);g.beginPath();g.arc(0,0,r,q,6.2832-q);g.arc(d,0,Math.hypot(X,Y),-a,a,true);g.closePath();fn(r)}),
 cresG=(x,y,r,rot)=>cres(x,y,r,rot,r=>{const q=g.createLinearGradient(-r,-r,r*.6,r);q.addColorStop(0,'#fffbe2');q.addColorStop(.5,'#f2c75c');q.addColorStop(1,'#9a641f');g.fillStyle=q;g.fill();g.lineWidth=.7;g.strokeStyle='rgba(110,64,20,.6)';g.stroke()}),
 star5=(x,y,r,c0,c1,k)=>{g.beginPath();for(let i=0;i<10;i++){const a=-1.5708+i*.6283+(k||0),q=i%2?r*.46:r;g.lineTo(x+Math.cos(a)*q,y+Math.sin(a)*q)}g.closePath();const q=g.createLinearGradient(x-r,y-r,x+r,y+r);q.addColorStop(0,c0||'#fffbe0');q.addColorStop(1,c1||'#f0b93c');g.fillStyle=q;g.fill();g.lineWidth=.6;g.strokeStyle='rgba(130,80,20,.55)';g.stroke()};
/* the face: blank stone until the story is over, then carved (closed eyes, lashes, soft smile) */
const sFace=(done)=>{sF([[-9.6,-4],[-10.4,5,-6.4,10.4],[-3,13.8,0,14.2],[3,13.8,6.4,10.4],[10.4,5,9.6,-4],[8,-14,0,-14],[-8,-14,-9.6,-4]],'#ffffff','#cfd0e8',-8,-12,10,16,'#fbf8fb');
 if(done){for(const s of[-1,1]){g.beginPath();g.moveTo(s*2,3.4);g.quadraticCurveTo(s*4.6,6.4,s*7.6,3);g.lineCap='round';g.lineWidth=1.25;g.strokeStyle='#59608f';g.stroke();for(const[a,b,c,d]of[[7.6,3,9,3.6],[6.4,4.3,7.4,5.5],[4.9,5,5.3,6.4]])ln([[s*a,b],[s*c,d]],.8,'#59608f');ln([[s*2.4,-1.4],[s*5,-3,s*7.8,-1]],.8,'rgba(98,104,150,.8)')}ln([[-.4,5.4],[.5,7.6,-.7,7.9]],.7,'rgba(98,104,150,.7)');ln([[-2.3,10.2],[0,11.9,2.3,10.2]],1,'#6a6fa0')}
 else{ln([[-.3,2],[.6,7.4,-.7,7.8]],.7,'rgba(98,104,150,.45)');ln([[-1.8,10.5],[0,11.2,1.8,10.5]],.7,'rgba(98,104,150,.4)');for(const s of[-1,1])ln([[s*2.6,1.6],[s*5,3.2,s*7.4,1.4]],.7,'rgba(98,104,150,.3)')}},
 sBang=()=>{mb([[0,-16.4],[-9,-17,-12.6,-9],[-14,-2,-12,6],[-11.4,10,-13,13],[-9.4,10,-9.2,4],[-9.4,-2,-6,-5],[-1.6,-8,.6,-13],[1.6,-8,6,-5.4],[9.4,-2.6,9.4,4],[9.6,10,13,13],[11.4,10,12,6],[14,-2,12.6,-9],[9,-17,0,-16.4]],-10,-16,11,8);for(const s of[-1,1]){ln([[s*2,-13.8],[s*7,-11,s*10,-3]],.7);ln([[s*5,-14.4],[s*10.4,-10,s*11.4,0]],.7)}hi([[-9.4,-10],[-6,-14.6,-2.4,-14.8]],1.5)},
 sCrown=(k)=>{gd([[-11,-10.4],[0,-16.4,11,-10.4],[11.4,-8],[0,-13.6,-11.4,-8]],-8,-16,8,-8);for(const s of[-1,1])for(let i=0;i<3;i++)sAt(s*(4.6+i*3),-14.4+i*1.6,s*(.25+i*.38),1,1,()=>gd([[0,0],[2.2,-3.4,0,-7+i*.7],[-2.2,-3.4,0,0]],-1,-6,1,0));cresG(0,-21,k||5.4,-1.5708);star5(0,-22.6,2.7);sE(0,-14.6,1.5,1.8);sf('#7ad0ff')};
const sGlow=(x,y,r,c,a)=>{if(GFX>0)sG(x,y,r,c,a)};
const sPetals=(n,R,ry,y)=>{if(!GFX)return;const c=['#ffb3cd','#fff0a8','#ffffff','#cbb4ff'];for(let i=0;i<n;i++){const a=i*2.4,r=R*(.72+((i*37)%22)/60);sE(Math.cos(a)*r,y+Math.sin(a)*r*ry,2.1,1.2,a);sf(c[i%4])}};
const sRose=(x,y,r,c)=>{sE(x,y,r,r*.94);sf(c);g.lineWidth=r*.2;g.strokeStyle='rgba(120,20,60,.35)';g.beginPath();g.arc(x,y,r*.55,.4,4.6);g.stroke();g.beginPath();g.arc(x+r*.1,y,r*.24,2,6.6);g.stroke();sE(x-r*.36,y-r*.4,r*.26,r*.18);sf('rgba(255,255,255,.65)')},sLeaf=(x,y,a,h)=>sAt(x,y,a,1,1,()=>{sP([[0,0],[h*.42,-h*.45,0,-h],[-h*.42,-h*.45,0,0]]);sf('#5ea651');ln([[0,-1],[0,-h*.8]],.5,'rgba(230,255,200,.7)')});
/* round tiers of a pedestal: elliptical top, reads as marble */
const sTier=(y,w,h,ry,gold)=>{mb([[-w,y-h],[-w,y],[-w*.96,y+ry,0,y+ry],[w*.96,y+ry,w,y],[w,y-h],[w*.96,y-h+ry,0,y-h+ry],[-w*.96,y-h+ry,-w,y-h]],-w,y-h,w,y+ry);sE(0,y-h,w,ry);{const q=g.createLinearGradient(-w,0,w,0);q.addColorStop(0,'#ffffff');q.addColorStop(1,'#ccd0ea');g.fillStyle=q;g.fill();g.lineWidth=.8;g.strokeStyle=LN;g.stroke()}if(gold){sP([[-w,y-h*.18],[-w*.96,y-h*.18+ry,0,y-h*.18+ry],[w*.96,y-h*.18+ry,w,y-h*.18]],0);sL(2.2,'#c58c30');sP([[-w,y-h*.18],[-w*.96,y-h*.18+ry,0,y-h*.18+ry],[w*.96,y-h*.18+ry,w,y-h*.18]],0);sL(1.1,'#ffe7a0')}};

function stFount(t,done,P){const cy=-88,Ro=73,Ri=60,lady=f=>sAt(0,-24,0,.92,.92,()=>{g.translate(0,24);f()});if(P&1){
 /* pool */mb([[-66,-10],[-66,2],[-62,17,0,18],[62,17,66,2],[66,-10]],-60,-12,60,16);sE(0,-10,66,17);{const q=g.createLinearGradient(-60,0,60,0);q.addColorStop(0,'#ffffff');q.addColorStop(1,'#c4c9e8');g.fillStyle=q;g.fill();g.lineWidth=.8;g.strokeStyle=LN;g.stroke()}sE(0,-9.4,58,13.4);{const q=g.createRadialGradient(8,-10,4,0,-9,60);q.addColorStop(0,'#c8fbff');q.addColorStop(.45,'#5cc4ea');q.addColorStop(1,'#2a6cb8');g.fillStyle=q;g.fill()}
 for(let i=0;i<9;i++){const x=-56+i*14,y=2+13.6*Math.sqrt(Math.max(0,1-(x/66)**2));i%2?star5(x,y-1,3.4,'#fff6cc','#d79a34'):cresG(x,y-1,3.6,-.5)}
 
 /* moon gate */g.save();g.beginPath();g.rect(-90,-180,180,167);g.clip();g.beginPath();g.arc(0,cy,Ro,0,6.2832);g.arc(0,cy,Ri,0,6.2832,true);{const q=g.createLinearGradient(-50,-140,50,-20);q.addColorStop(0,'#ffffff');q.addColorStop(.5,'#e6e9f8');q.addColorStop(1,'#9aa0cb');g.fillStyle=q;g.fill('evenodd')}g.lineWidth=.9;g.strokeStyle=LN;g.stroke();for(let i=0;i<20;i++){const a=i*.31416;ln([[Math.cos(a)*Ri,cy+Math.sin(a)*Ri],[Math.cos(a)*Ro,cy+Math.sin(a)*Ro]],.8)}for(const[r,w,c]of[[Ri+1.6,2.6,'#b27a2a'],[Ri+1.6,1.4,'#ffe39a'],[Ro-2,1.1,'#e2ae48']]){g.beginPath();g.arc(0,cy,r,0,7);g.lineWidth=w;g.strokeStyle=c;g.stroke()}
 g.beginPath();g.arc(0,cy,Ri,0,7);{const q=g.createRadialGradient(0,cy-6,6,0,cy,Ri);q.addColorStop(0,'#8d8fd8');q.addColorStop(.45,'#4c4f9e');q.addColorStop(1,'#1d1f52');g.fillStyle=q;g.fill()}g.restore();
 for(let i=0;i<26;i++){const a=i*2.4,r=Math.sqrt((i+4)/31)*56;sE(Math.cos(a)*r,cy+Math.sin(a)*r,.5+i%3*.25,.5+i%3*.25);sf('rgba(255,255,255,.8)')}
 cresG(0,cy-Ro-7,10.5,-1.5708);sGlow(0,cy-Ro-11,20,'255,232,150',.7);star5(0,cy-Ro-10.6,5.2);
 for(const k of[-1,1]){const x=k*47;mb([[x-11,-14],[x-9.6,-36],[x+9.6,-36],[x+11,-14]],x-10,-36,x+10,-14);gd([[x-11.4,-36],[x+11.4,-36],[x+10.6,-40],[x-10.6,-40]],x-10,-40,x+10,-36);cresG(x-.6,-25,4.6,-.5)}
 /* rock she stands on */mb([[-30,-6],[-33,-18,-21,-22],[-13,-31,2,-28],[16,-30,19,-20],[27,-17,25,-6],[0,0,-30,-6]],-24,-28,22,-4);ln([[-18,-21],[-12,-14,-15,-6]],.8);ln([[6,-27],[5,-18,11,-12]],.8);
 lady(()=>{
 /* hair in one long wave on the left */mb([[-6,-141],[-22,-134,-21,-114],[-28,-100,-24,-84],[-33,-68,-27,-52],[-37,-40,-29,-31],[-20,-31,-18,-44],[-9,-60,-10,-80],[-6,-96,6,-112],[12,-128,8,-140]],-28,-138,2,-40);for(const p of[[[-15,-128],[-19,-106,-17,-86],[-24,-64,-22,-40]],[[-9,-120],[-13,-98,-13,-80],[-17,-62,-20,-48]],[[-20,-112],[-24,-96,-21,-80]]])ln(p,.9);hi([[-18,-124],[-21,-108,-20,-92]],1.8);hi([[-25,-78],[-28,-62,-26,-48]],1.6);
 /* gown, weight on one leg */mb([[-9,-93],[-13,-74,-17,-58],[-23,-42,-26,-26],[-19,-18,-12,-24],[-5,-17,1,-23],[8,-17,14,-23],[21,-19,23,-27],[21,-46,15,-62],[14,-76,10,-93]],-16,-90,18,-22);for(const p of[[[-4,-84],[-8,-58,-15,-24]],[[0,-82],[-1,-56,-4,-22]],[[4,-82],[9,-58,8,-21]],[[8,-84],[15,-58,17,-22]]])ln(p,.9);hi([[-8,-78],[-12,-58,-19,-38]],2);hi([[5,-74],[9,-56,9.6,-38]],1.8);
 mb([[-11,-88],[-2,-77,8,-76],[16,-77,15,-70],[2,-64,-8,-72],[-14,-78,-14,-84]],-12,-88,14,-68);ln([[-11,-82],[-2,-72,12,-73]],.8);mb([[12,-77],[20,-70,19,-56],[25,-46,20,-40],[16,-46,14,-56],[12,-66,9,-71]],10,-76,22,-44);ln([[-25.6,-26],[-19,-18.6,-12,-24.4],[-5,-17.6,1,-23.4],[8,-17.6,14,-23.4],[21,-19.4,23,-27]],1.6,'#e2ae48');
 /* torso leans to the jar */sAt(0,-88,.07,1,1,()=>{mb([[-10,-28],[-13,-19,-9.4,-10],[-11,-4,-10.6,2],[0,8,10.6,2],[11,-4,9.4,-10],[13,-19,10,-28],[0,-32,-10,-28]],-10,-28,10,2);ln([[-9.6,-16],[-5,-9.6,0,-15],[5,-9.6,9.6,-16]],.9);gd([[-9.8,-9],[0,-4.4,9.8,-9],[10.6,-5],[0,.4,-10.6,-5]],-10,-9,10,-1);cresG(0,-4.6,2.8,-1.57);mb([[-4,-37],[4,-37],[5,-28.6],[0,-25],[-5,-28.6]],-4,-37,5,-27);gd([[-7,-29],[0,-23.4,7,-29],[7.4,-27],[0,-20.6,-7.4,-27]],-7,-29,7,-21);sE(0,-20.8,1.7,2.1);sf('#7ad0ff')});
 sGlow(35,-48,24,'150,230,255',.5)})}
 if(P&2){for(const[a,r]of[[3.6,2.6],[4.1,2],[5.5,2.4],[5.95,1.8],[2.9,1.8],[.3,2.2]]){const q=r*(1+.25*Math.sin(t/420+a*5));stStar(Math.cos(a)*47,-88+Math.sin(a)*47,q*1.7)}}
 if(P&16){g.save();g.beginPath();g.rect(26,-30,64,50);g.clip();for(let i=0;i<3;i++){const u=(t/2600+i/3)%1;g.globalAlpha=(1-u)*.8;sE(31,-7.2,5+u*22,1.4+u*6);sL(1,'#eaffff');g.globalAlpha=1}g.restore();
 /* water of light */lady(()=>{const wv=Math.sin(t*.0048332);{const q=g.createLinearGradient(0,-74,0,-8);q.addColorStop(0,'#ffffff');q.addColorStop(.35,'#c6f6ff');q.addColorStop(1,'#6fd0f4');sP([[31,-81],[40,-77+wv*.6,39.6,-52],[40.4,-30,41,-6],[34,-3],[27,-6],[31,-30,31.6,-52],[31.8,-68,28.4,-73]]);g.fillStyle=q;g.fill()}for(const x of[33,35.4,37.6])ln([[x-1.4,-72],[x+1+wv*.8,-46,x-.6,-9]],1,'rgba(255,255,255,.85)');for(let i=0;i<6;i++){const u=(t/1300+i/6)%1;sS(34+Math.sin(i*2.7)*5,-70+u*62,2.3,'#fffbe0')}sE(34,-5.6,10,3);sf('rgba(255,255,255,.8)');
 })}
 if(P&4){lady(()=>{/* jar */sAt(24,-84,2.15,1,1,()=>{mb([[-5.6,-8],[-11,-3,-9.4,5],[-6,12.6,0,12.6],[6,12.6,9.4,5],[11,-3,5.6,-8]],-8,-8,9,12);gd([[-6.4,-11],[6.4,-11],[5.4,-7.6],[-5.4,-7.6]],-6,-11,6,-7);gd([[-9.8,1],[0,5.4,9.8,1],[9.4,4.6],[0,9,-9.4,4.6]],-9,1,9,8);hi([[-6.4,-4],[-8.4,1,-6.6,5]],1.4)});
 /* arms hold the jar */mb([[-9,-115],[-17,-111,-16,-100],[-14,-90,-3,-84],[8,-79,15,-79],[17.6,-81.6,14.6,-84],[4,-87,-4,-93],[-9.6,-98,-7.6,-107]],-16,-113,12,-80);gd([[-16.4,-102.6],[-12,-100,-8.6,-103],[-8.2,-99.6],[-11.6,-96.8,-15.8,-98.8]],-16,-102,-8,-97);hi([[-13.4,-108],[-14,-99,-9,-94]],1.2);
 mb([[11.4,-114],[19,-111,24,-102],[28,-95,29.4,-90],[29,-86.4,25.6,-88],[21,-94,15,-99],[10,-104,9.6,-110]],12,-113,28,-88);gd([[17.4,-104.6],[21,-105.6,24,-102.6],[21.6,-99],[18.6,-101,15.4,-100.6]],16,-105,24,-99);
 sAt(3.4,-133.6,.17,1.08,1.08,()=>{sFace(done);sBang();sCrown()});
 });
 /* roses on the gate */const RS=[[2.72,5],[2.55,4.2],[2.9,4.4],[3.06,3.6],[3.4,4.6],[3.55,5.2],[3.72,4],[3.24,3.4],[-.3,4.6],[-.12,5],[.05,3.8],[-.5,3.8],[.42,4.4],[.26,3.6],[-.66,3]].map(([a,r])=>[Math.cos(a)*70,cy+Math.sin(a)*70,r]);for(const[x,y,r]of RS)for(const a of[-1,.6,2.4])sLeaf(x+Math.cos(a)*r,y+Math.sin(a)*r,a+1.57,r*1.9);RS.forEach(([x,y,r],i)=>sRose(x,y,r,['#ff8fb0','#ffd0de','#ffffff','#f7668f'][i%4]));
 /* water lilies */for(const[x,y,q]of[[-38,-5,1],[-22,-.4,.8],[46,-10,.8]]){sE(x+3*q,y+1,8*q,2.8*q);sf('#4f9f6a');for(const a of[-.9,-.45,0,.45,.9])sAt(x,y,a,q,q,()=>{sP([[0,0],[2.6,-4,0,-8.4],[-2.6,-4,0,0]]);sf(Math.abs(a)>.6?'#ffb6d0':'#fff0f6')});sE(x,y-1.4,1.6*q,1.2*q);sf('#ffd86a')}
 }}

function stAll(t,done,P){const U=33;if(P&1){
 sTier(8,82,8,20.5,0);sTier(0,75,8,19,1);
 /* drum */const w=61,y0=-8,h=19,ry=15.6,edge=x=>ry*Math.sqrt(Math.max(0,1-(x/w)**2));
 mb([[-w,y0-h],[-w,y0],[-w*.96,y0+ry,0,y0+ry],[w*.96,y0+ry,w,y0],[w,y0-h]],-w,y0-h,w,y0+ry);
 /* contact shade under the pool rim and at the foot */sP([[-w,y0-h],[w,y0-h],[w,y0-h+2.4],[w*.96,y0-h+2.4+ry,0,y0-h+2.4+ry],[-w*.96,y0-h+2.4+ry,-w,y0-h+2.4]]);sf('rgba(110,116,170,.28)');
 for(const x of[-45,-16,16,45]){const e=edge(x),pw=x*x>1000?5:6.4;mb([[x-pw,y0-h+e-3],[x+pw,y0-h+e-3],[x+pw,y0+e+2],[x-pw,y0+e+2]],x-pw,y0-h,x+pw,y0+e);gd([[x-pw-1,y0-h+e-4],[x+pw+1,y0-h+e-4],[x+pw+1,y0-h+e+.4],[x-pw-1,y0-h+e+.4]],x-pw,0,x+pw,0);mb([[x-pw-1.4,y0+e-2],[x+pw+1.4,y0+e-2],[x+pw+1.4,y0+e+3],[x-pw-1.4,y0+e+3]],x-pw,y0+e-2,x+pw,y0+e+3)}
 {const y=y0-h*.5+ry+1.5;cresG(0,y,6.4,-.5);star5(3.4,y-1,2.6);for(const x of[-30.5,30.5])star5(x,y0-h*.5+edge(x)+1.5,4.6,'#fff6cc','#d79a34')}
 }
 g.save();g.translate(0,-U); stFount(t,done,P);g.restore();
 /* candles and flower bowls on the lower step */if(P&12)for(const k of[-1,1]){const x=k*70,y=6;if(P&4){mb([[x-4,y],[x+4,y],[x+3,y-9],[x-3,y-9]],x-4,y-9,x+4,y);gd([[x-4.8,y-9],[x+4.8,y-9],[x+4,y-11.6],[x-4,y-11.6]],x-4,y-12,x+4,y-9);sGlow(x,y-16,15,'255,180,80',.45)}if(P&8){const q=Math.sin(t/160+k)*.7;sF([[x-3,y-12],[x-3.5,y-17,x+q,y-23],[x+3.5,y-17,x+3,y-12],[x,y-9.6,x-3,y-12]],'#ffe08a','#ff8a2a',x,y-23,x,y-11,'#ffb84a','rgba(180,80,20,.5)');sP([[x-1.4,y-12],[x-1.8,y-15,x+q*.6,y-18.6],[x+1.8,y-15,x+1.4,y-12]]);sf('#fffbe0')}}
 if(P&4)sPetals(26,92,.25,14)}

/* thin dark line only around the outside: silhouette copies behind the picture */
const rim=(t,done)=>{const m=g.getTransform(),G0=g,W0=g.canvas.width,H0=g.canvas.height,mk=()=>{const c=document.createElement('canvas');c.width=W0;c.height=H0;return c},c=mk(),gf=GFX;g=c.getContext('2d');g.setTransform(m);GFX=0;try{stAll(t,done,31)}finally{GFX=gf;g=G0}
 const s=mk(),y=s.getContext('2d');y.drawImage(c,0,0);y.globalCompositeOperation='source-in';y.fillStyle='#2b2a4a';y.fillRect(0,0,W0,H0);const R=.8*Math.hypot(m.a,m.b);g.save();g.setTransform(1,0,0,1,0,0);for(let k=0;k<16;k++)g.drawImage(s,Math.cos(k*.3927)*R,Math.sin(k*.3927)*R);g.restore()};
return{all:stAll,rim}})();
const LSK=1.02;
/* water: one loop of 2.6 s in 32 small baked pictures; drawn live only until they are ready */
const LSW=32,LSWT=2600;let LSF=1,LSFT=0;
/* the same picture on the ground, behind everybody: shows while the front one is faded */
function drawStatueBack(){if(LSF>=1)return;const f=TSP.get('lstf'+(sqDone()?1:0)+(GFX>0?1:0));if(!f)return;const{x,y}=SQS;g.fillStyle='rgba(60,36,30,.24)';el(x+3,y+12,92,25);g.globalAlpha=.55*(1-LSF);tsImg(f,x,y);g.globalAlpha=1}
function drawStatue(t){const done=!!sqDone(),k=(done?1:0)+''+(GFX>0?1:0),bk=(n,P,r,T)=>tsBake('lst'+n+k,-108,-220,216,262,()=>{g.scale(LSK,LSK);if(r)LSTAT.rim(700,done);LSTAT.all(T||700,done,P)}),a=bk('a',1,1),b=bk('b',4,0),{x,y}=SQS;
 /* I am behind it: the statue turns see-through (one flat picture, so the layers do not show through each other) */
 const bh=me&&!me.dead&&me.y<y&&me.y>y-215&&Math.abs(me.x-x)<(me.y>y-60?104:92),dt=Math.min(100,Math.max(0,t-LSFT));LSFT=t;LSF=cl(LSF+(bh?-dt:dt)/260,0,1);
 if(LSF>=1){g.fillStyle='rgba(60,36,30,.24)';el(x+3,y+12,92,25)}
 const f=bk('f',31,1);if(LSF<1&&f){if(LSF>0){g.globalAlpha=LSF;tsImg(f,x,y);g.globalAlpha=1}}
 else{if(a)tsImg(a,x,y);const live=P=>{g.save();g.translate(x,y);g.scale(LSK,LSK);LSTAT.all(t,done,P);g.restore()};
  if(a&&b){live(2);const i=Math.floor(t/LSWT*LSW)%LSW,w=tsBake('lsw'+i+(GFX>0?1:0),8,-128,64,112,()=>{g.scale(LSK,LSK);LSTAT.all(i/LSW*LSWT,done,16)});if(w)tsImg(w,x,y);else live(16);tsImg(b,x,y);stCandle(x,y,t,done,live)}}
 const S=sqSt();if(S&&S.k==='spot'&&S.map==='field'&&sqCh()===SQC[1])cGlow(x,y-120,70+8*Math.sin(t/250),'255,236,160',.45);
 if(tpReady())emote('!',x+34,y-196,1)}
/* he stands on the base like on a wall: an oval, and walking on slides around it */
const STBX=96,STBY=36;
const stIn=(x,y)=>Math.hypot((x-SQS.x)/STBX,(y-SQS.y-2)/STBY);
function stBlock(dt){if(!MAP||MAP.id!=='field'||stIn(me.x,me.y)>=1)return;const X=SQS.x,Y=SQS.y+2;let a=Math.atan2((me.y-Y)/STBY,(me.x-X)/STBX);if(me.x===X&&me.y===Y)a=Math.PI/2;
 const px=stBlock.x,py=stBlock.y,inn=stIn(me.tx,me.ty)<1;
 if(me.mv&&!inn){let q=Math.atan2((me.ty-Y)/STBY,(me.tx-X)/STBX)-a;q=Math.atan2(Math.sin(q),Math.cos(q));const s=165*dt/Math.max(20,Math.hypot(STBX*Math.sin(a),STBY*Math.cos(a)));a+=Math.sign(q)*Math.min(Math.abs(q),s)}
 me.x=X+Math.cos(a)*STBX*1.001;me.y=Y+Math.sin(a)*STBY*1.001;
 /* a target inside the base: stop once there is nothing left to slide */if(inn&&!me.npc&&!me.at&&Math.hypot(me.x-px,me.y-py)<.35){me.tx=me.x;me.ty=me.y}stBlock.x=me.x;stBlock.y=me.y}
/* tap the statue = walk up and open its window */
const stHit=p=>MAP&&MAP.id==='field'&&Math.abs(p.x-SQS.x)<(p.y>SQS.y-60?86:66)&&p.y<SQS.y+30&&p.y>SQS.y-196?TPST:null;
const stNear=()=>stIn(me.x,me.y)<1.25;
function stUI(){if(!me)return;if(me.c==='sw'){tpStUI();return}if(isTpl()){msUI();return}const d=sqDone(),q=sqS(),c=Math.min(SQN,Math.max(0,(q.c|0)-1));
 openDlg('🌙 รูปปั้นลูมินา',`<div style="text-align:center;margin:2px 0 6px"><canvas id="tpEm" width="120" height="120" style="width:60px;height:60px"></canvas></div><p>${d?'"เธอตามหาฉันจนเจอ… ขอบคุณที่จำฉันได้"':'"จันทร์เสี้ยวโอบดาว… ตราของผู้ที่ยังเฝ้ารอแสงของนาง"'}</p><p class="note">${d?'เทพธิดาลูมินา ผู้สร้างดินแดนนี้ ใบหน้าบนหินกลับมาแล้ว':'เทพธิดาลูมินา ผู้สร้างดินแดนนี้ ใบหน้าบนหินยังว่างเปล่า เพราะไม่มีใครจำนางได้'}</p><div class="req"><div><span>เนื้อเรื่องตามหาเทพธิดาลูมินา</span><span class="${d?'ok':'no'}">${d?'จบแล้ว':`${c}/${SQN} บท`}</span></div></div><p class="note">⚔️ นักดาบสาบานตนเป็นเทมพลาร์ได้ที่นี่<br>🛡️ เทมพลาร์และผู้พิทักษ์ลูมินาคราฟต์เซ็ตจันทราศักดิ์สิทธิ์ได้ที่นี่</p>`,TPST,'lstat');tpEmDraw()}
function tpEmDraw(){const cv=$('#tpEm');if(cv){const og=g;try{g=cv.getContext('2d');g.translate(60,60);lmMoon(0,0,40,'#fff4b8','#e0a830',now(),.5)}catch(e){}g=og}}
