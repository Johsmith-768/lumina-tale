/* ===== v0.9.961 drawing kit of the redrawn monsters: MK.{P path, F gradient fill + line, L stroke, G glow, E ellipse, f fill, S star, at place, leaf, flower, eye, flame, claws, emb, ic ice, flake, snow, dots, tube, cap mushroom}. Files 38t… use it. ===== */
const MK=(()=>{
const O='#1e1a2c',P=(p,z)=>{g.beginPath();p.forEach((a,i)=>i?(a.length>4?g.bezierCurveTo(...a):a.length>2?g.quadraticCurveTo(...a):g.lineTo(...a)):g.moveTo(...a));if(z!==0)g.closePath()},
 F=(c0,c1,x0,y0,x1,y1,m)=>{const q=g.createLinearGradient(x0,y0,x1,y1);q.addColorStop(0,c0);if(m)q.addColorStop(.5,m);q.addColorStop(1,c1);g.fillStyle=q;g.fill();g.lineWidth=1.1;g.lineJoin='round';g.strokeStyle=O;g.stroke()},
 L=(w,c)=>{g.lineCap=g.lineJoin='round';g.lineWidth=w;g.strokeStyle=c;g.stroke()},G=(x,y,r,c,a)=>{g.save();g.globalCompositeOperation='lighter';cGlow(x,y,r,c,a);g.restore()},
 E=(x,y,a,b,r)=>{g.beginPath();g.ellipse(x,y,a,b,r||0,0,7)},f=c=>{g.fillStyle=c;g.fill()},
 S=(x,y,r,c,k)=>{g.beginPath();for(let i=0;i<8;i++){const a=-1.571+i*.7854+(k||0),q=i%2?r*.38:r;g.lineTo(x+Math.cos(a)*q,y+Math.sin(a)*q)}g.closePath();f(c)},
 at=(x,y,r,sx,sy,fn)=>{g.save();g.translate(x,y);g.rotate(r);g.scale(sx,sy);fn();g.restore()},
 leaf=(x,y,r,h,c0,c1)=>at(x,y,r,1,1,()=>{P([[0,0],[h*.42,-h*.45,0,-h],[-h*.42,-h*.45,0,0]]);F(c0||'#b8f07a',c1||'#3f8a3a',-h*.3,-h,h*.3,0);P([[0,-1],[0,-h*.8]],0);L(.8,'rgba(255,255,255,.55)')}),
 flower=(x,y,r,c,m)=>{for(let i=0;i<5;i++){const a=i*1.2566-.5;E(x+Math.cos(a)*r*.62,y+Math.sin(a)*r*.62,r*.5,r*.5);F(c,c,0,y-r,0,y+r)}E(x,y,r*.36,r*.36);f(m||'#ffd84a')},
 eye=(x,y,w,h,c0,c1)=>{E(x,y,w,h);F(c0,c1,x,y-h,x,y+h);E(x+w*.12,y+h*.1,w*.5,h*.62);f('#1a1230');E(x-w*.22,y-h*.38,w*.3,h*.26);f('#fff');E(x+w*.32,y+h*.42,w*.15,h*.13);f('rgba(255,255,255,.85)')},
 flame=(x,y,w,h,k,c0,c1,c2)=>{P([[x-w,y],[x-w*1.1,y-h*.45,x-w*.2+k,y-h*.62],[x-w*.1+k,y-h*.85,x+w*.2+k,y-h],[x+w*.35+k*.6,y-h*.7,x+w*.8,y-h*.5],[x+w*1.2,y-h*.2,x+w,y],[x,y+w*.55,x-w,y]]);F(c0,c1,x,y-h,x,y);if(c2){P([[x-w*.5,y-w*.05],[x-w*.5,y-h*.3,x+k*.5,y-h*.55],[x+w*.6,y-h*.28,x+w*.5,y-w*.05],[x,y+w*.25,x-w*.5,y-w*.05]]);f(c2)}},
 claws=(x,y,n,d,c)=>{for(let i=0;i<n;i++){P([[x+i*d-1.4,y-2.2],[x+i*d+1.4,y-2.2],[x+i*d+1.4,y+2]]);F(c||'#fff6dc','#b89a68',0,y-3,0,y+2)}},
 emb=(ph,n,w,y0,h,c,r)=>{for(let i=0;i<n;i++){const p=(ph/6.2832+i/n)%1;g.globalAlpha=Math.sin(p*3.14)*.9;G(Math.sin(i*2.5)*w,y0-p*h,r||4,c,.9);g.globalAlpha=1}};
const ic=(x,y,r,h,w)=>at(x,y,r,w||1,1,()=>{P([[-h*.24,0],[-h*.2,-h*.62],[0,-h],[h*.22,-h*.56],[h*.26,0]]);F('#ffffff','#3a90dc',0,-h,0,0,'#a4e6ff');P([[-h*.02,-h*.9],[h*.04,-h*.5],[h*.02,-1],[h*.24,-1],[h*.2,-h*.55]]);f('rgba(40,110,200,.28)');P([[-h*.1,-h*.68],[-h*.12,-h*.12]],0);L(1,'rgba(255,255,255,.9)')}),
 flake=(x,y,r,k,c)=>{for(let i=0;i<6;i++){const a=k+i*1.0472,X=Math.cos(a),Y=Math.sin(a);P([[x,y],[x+X*r,y+Y*r]],0);L(1.2,c||'#fff');P([[x+X*r*.55-Y*r*.28,y+Y*r*.55+X*r*.28],[x+X*r*.45,y+Y*r*.45],[x+X*r*.55+Y*r*.28,y+Y*r*.55-X*r*.28]],0);L(1,c||'#fff')}},
 snow=(ph,n,w,h)=>{for(let i=0;i<n;i++){const p=(ph/6.2832+i/n)%1;g.globalAlpha=Math.sin(p*3.14)*.95;G(Math.sin(i*2.5)*w+Math.sin(ph+i)*3,-h+p*h,3.4,'225,245,255',.95);g.globalAlpha=1}};
const dots=(ph,n,w,y0,hh,c,r)=>{for(let i=0;i<n;i++){const p=(ph/6.2832+i/n)%1;g.globalAlpha=Math.sin(p*3.14)*.95;G(Math.sin(i*2.5)*w,y0-p*hh,r||3.6,c,.95);g.globalAlpha=1}},
 tube=(p,w,c,hi)=>{P(p,0);L(w+2,O);P(p,0);L(w,c);if(hi){P(p,0);L(w*.3,hi)}},
 cap=(x,y,w,h,c0,c1,cm,sp,sc)=>{P([[x-w,y],[x-w*1.05,y-h*.92,x,y-h],[x+w*1.05,y-h*.92,x+w,y],[x+w*.5,y+h*.22,x,y+h*.2],[x-w*.5,y+h*.22,x-w,y]]);F(c0,c1,x-w*.5,y-h,x+w*.5,y+h*.2,cm);for(const[a,b,r]of sp||[]){E(x+a*w,y-b*h,r*w,r*w*.78);f(sc||'#fff')}P([[x-w*.78,y-h*.36],[x-w*.6,y-h*.84,x-w*.04,y-h*.88],[x-w*.5,y-h*.66,x-w*.6,y-h*.3]]);f('rgba(255,255,255,.4)')};
return{O,P,F,L,G,E,f,S,at,leaf,flower,eye,flame,claws,emb,ic,flake,snow,dots,tube,cap}})();
