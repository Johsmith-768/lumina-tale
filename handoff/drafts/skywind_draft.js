/* ===== draft v3 (owner 24 ธ.ค., own painting as mood): ขอบฟ้ามหาสมุทร. White stone terraces in tall clouds, falls pouring into the sky, wind that curls like surf,
   gentle sea animals who believe the sky is their sea. Everything original, drawn in game code. ===== */
{const RR=s=>{s=(s*7919+13)%2147483647;return()=>((s=s*16807%2147483647)/2147483647)},TAU=6.2832;
const P=(...L)=>{g.beginPath();for(const p of L)p.length===2?(L[0]===p?g.moveTo(p[0],p[1]):g.lineTo(p[0],p[1])):p.length===4?g.quadraticCurveTo(...p):g.bezierCurveTo(...p)};
const LG=(x0,y0,x1,y1,...c)=>{const q=g.createLinearGradient(x0,y0,x1,y1);c.forEach((k,i)=>Array.isArray(k)?q.addColorStop(k[0],k[1]):q.addColorStop(i/(c.length-1),k));return q};
const RG=(x,y,r0,r,...c)=>{const q=g.createRadialGradient(x,y,r0,x,y,r);c.forEach((k,i)=>Array.isArray(k)?q.addColorStop(k[0],k[1]):q.addColorStop(i/(c.length-1),k));return q};
const F=c=>{g.fillStyle=c;g.fill()},ST=(w,c)=>{g.lineWidth=w;g.strokeStyle=c;g.lineCap='round';g.lineJoin='round';g.stroke()},C=(x,y,r,c)=>{g.beginPath();g.arc(x,y,r,0,7);F(c)},E=(x,y,a,b,k,c)=>{g.beginPath();g.ellipse(x,y,a,b,k,0,7);F(c)};
const glow=(x,y,r,c,a)=>{g.save();g.globalCompositeOperation='lighter';g.fillStyle=RG(x,y,0,r,[0,`rgba(${c},${a})`],[.4,`rgba(${c},${a*.38})`],[1,`rgba(${c},0)`]);g.fillRect(x-r,y-r,r*2,r*2);g.restore()};
const lay=(w,h,f)=>{const m=g.getTransform(),s=Math.hypot(m.a,m.b),c=document.createElement('canvas');c.width=Math.ceil(w*s);c.height=Math.ceil(h*s);const G=g;g=c.getContext('2d');g.scale(s,s);try{f(s)}finally{g=G}return c};
/* ---- cumulus: puffs from the back down, each lit from the upper right and lavender below; warm bounce low ---- */
function cum(x,y,w,h,seed,o){o=o||{};const r=RR(seed),pad=h*.5,W=w*2+pad*2,H=h+pad*2,L=o.lit||'#fffdf7',M=o.mid||'#f3e6ee',D=o.sh||'#9aaede',bo=o.bot||'#8fa9d8';
 const c=lay(W,H,s=>{const cx=W/2,by=H-pad*.75,pt=[],N=Math.round((o.n||80+w*.5)*1.5);
  /* heaps: several domes on one base */const D0=[],k=o.k||4+Math.round(r()*2);for(let i=0;i<k;i++){const u=(i+.5)/k*2-1;D0.push([u*w*.72+(r()-.5)*w*.12,h*(.95-.62*u*u)*(.62+r()*.42),w*(.24+r()*.16)])}
  for(let i=0;i<N;i++){const d=D0[Math.floor(r()*k)],a=r()*Math.PI,q=Math.pow(r(),.6)*.94,X=d[0]+Math.cos(a)*d[2]*q,Y=-Math.sin(a)*d[1]*q;pt.push([cx+X,by+Y*.96+ (r()*.1)*h,Math.min(26,h*(.1+.14*(1-q)+r()*.05))*(o.p||1)*(q>.8?.8:1)])}
  for(let i=0;i<N*.35;i++){const X=(r()+r()-1)*w*.9;pt.push([cx+X,by-r()*h*.1,Math.min(20,h*(.09+r()*.1))*(1-.45*Math.abs(X)/w)])}
  pt.sort((a,b)=>a[1]-b[1]);
  for(const[X,Y,R]of pt){const q=RG(X+R*.42,Y-R*.52,R*.05,R*1.5,[0,L],[.42,L],[.68,M],[1,D]);g.beginPath();g.arc(X,Y,R,0,7);g.fillStyle=q;g.fill()}
  /* small crisp curls on the lit rim */g.globalAlpha=.75;for(const[X,Y,R]of pt)if(r()<.4){g.fillStyle=RG(X+R*.5,Y-R*.6,0,R*.5,'#ffffff','rgba(255,255,255,0)');g.beginPath();g.arc(X+R*.42,Y-R*.5,R*.5,0,7);g.fill()}g.globalAlpha=1;
  g.globalCompositeOperation='source-atop';g.fillStyle=LG(0,by-h*.95,0,by+h*.14,[0,'rgba(255,250,235,0)'],[.45,'rgba(232,205,226,.14)'],[.78,'rgba(150,170,220,.42)'],[1,bo]);g.fillRect(0,0,W,H);
  g.fillStyle=LG(0,0,W,0,[0,'rgba(120,140,205,.34)'],[.5,'rgba(120,140,205,0)'],[1,'rgba(255,214,176,.26)']);g.fillRect(0,0,W,H);
  g.globalCompositeOperation='destination-out';g.fillStyle=LG(0,by-h*.02,0,by+h*.2,'rgba(0,0,0,0)','rgba(0,0,0,1)');g.fillRect(0,by-h*.02,W,H)});
 g.save();g.globalAlpha*=o.a==null?1:o.a;if(o.blur)g.filter=`blur(${o.blur}px)`;g.drawImage(c,x-W/2,y-H+pad*.75,W,H);g.restore()}
/* ---- wind like surf: a braided glowing ribbon with curls that break off its crest ---- */
const bz=(B,t)=>{const n=(B.length-1)/3,i=Math.min(n-1,Math.floor(t*n)),u=t*n-i,p=B.slice(i*3,i*3+4),v=1-u,f=k=>v*v*v*p[0][k]+3*v*v*u*p[1][k]+3*v*u*u*p[2][k]+u*u*u*p[3][k];return[f(0),f(1)]};
function wind(B,w,t,o){o=o||{};const a=o.a==null?1:o.a,N=90,pt=[];for(let i=0;i<=N;i++){const u=i/N,p=bz(B,u),q=bz(B,Math.min(1,u+.004)),z=bz(B,Math.max(0,u-.004)),d=Math.hypot(q[0]-z[0],q[1]-z[1])||1;pt.push([p[0],p[1],-(q[1]-z[1])/d,(q[0]-z[0])/d,u])}
 const W=u=>w*Math.pow(Math.sin(Math.PI*Math.min(1,Math.max(0,u*.94+.03))),.6)*(1+.22*Math.sin(u*13+1));
 const T=u=>Math.min(1,u*7,(1-u)*7);
 g.save();
 /* body: pale water, soft */for(const[m,al,bl,c]of[[1.25,.3,.42,'#a4ecf4'],[.8,.42,.24,'#d9f8fa']]){g.beginPath();pt.forEach((p,i)=>{const k=W(p[4])*m*T(p[4]);g[i?'lineTo':'moveTo'](p[0]+p[2]*k,p[1]+p[3]*k)});for(let i=N;i>=0;i--){const p=pt[i],k=W(p[4])*m*T(p[4]);g.lineTo(p[0]-p[2]*k,p[1]-p[3]*k)}g.closePath();g.save();g.filter=`blur(${w*bl*g.getTransform().a}px)`;g.globalAlpha=al*a;F(c);g.restore()}
 /* strands: each swells and thins, some leave the stream */const S=o.n||15,r0=RR((o.s||3)+40);for(let k=0;k<S;k++){const v=(k+.5)/S*2-1,ph=r0()*7,fr=5+r0()*7,am=.16+r0()*.24,u0=r0()*.3,u1=.68+r0()*.32,out=r0()<.3?1.5:1.05,th=w*(.035+r0()*.11),col=k%4===1?'#cfc4fa':k%3===2?'#86e4ec':'#ffffff',al=.45+r0()*.5;
  for(let i=1;i<=N;i++){const p=pt[i-1],q=pt[i],u=(p[4]-u0)/(u1-u0);if(u<0||u>1)continue;const E1=z=>(v*out+am*Math.sin(z[4]*fr+ph+t/900))*W(z[4]),e=E1(p),f=E1(q),kk=Math.sin(Math.PI*u);g.beginPath();g.moveTo(p[0]+p[2]*e,p[1]+p[3]*e);g.lineTo(q[0]+q[2]*f,q[1]+q[3]*f);g.globalAlpha=al*a*Math.min(1,kk*1.6);g.lineWidth=Math.max(.35,th*kk);g.strokeStyle=col;g.lineCap='butt';g.stroke()}}
 /* surf: the crest lifts off the stream and rolls into a spiral */const r=RR(o.s||3),K=o.c==null?7:o.c;for(let i=0;i<K;i++){const u=.06+.8*(i+.7*r())/K,p=pt[Math.round(u*N)],sd=i%3===2?-1:1,k=W(p[4]),z=w*(.7+r()*.6),dir=Math.atan2(-p[2],p[3]);
  const poly=[];for(let j=0;j<4;j++){let X=p[0]-p[2]*k*sd*(.95-j*.3)*-1*-1,Y=p[1]-p[3]*k*sd*(.95-j*.3),an=dir;const L=z*(5.6-j*.7),n=70,h=L/n;let c0=.02;for(let q=0;q<n;q++){const v=q/n;an-=sd*h/z*(.12+v*v*3.1)*(1+j*.12);const X2=X+Math.cos(an)*h,Y2=Y+Math.sin(an)*h;g.beginPath();g.moveTo(X,Y);g.lineTo(X2,Y2);g.globalAlpha=a*Math.min(1,v*5)*(j?(.75-j*.16):1)*(1-v*v*.45);g.lineWidth=Math.max(.4,w*(j?.075:.23)*(Math.sin(Math.PI*Math.min(1,v*.86+.1))));g.strokeStyle=j%2?'#93e8ef':'#ffffff';g.lineCap='round';g.stroke();if(!j)poly.push([X,Y]);X=X2;Y=Y2}if(!j){g.beginPath();poly.forEach((q,i)=>g[i?'lineTo':'moveTo'](q[0],q[1]));g.closePath();g.save();g.globalAlpha=.34*a;g.filter=`blur(${w*.05*g.getTransform().a}px)`;F('#bdf3f6');g.restore()}}}
 /* spray */for(let i=0;i<(o.sp||34);i++){const u=r(),p=pt[Math.round(u*N)],e=(r()*2-1)*2*W(p[4]);g.globalAlpha=(.4+r()*.6)*a;C(p[0]+p[2]*e,p[1]+p[3]*e,w*(.018+r()*.05),'#fff')}
 g.restore()}
/* ---- light net on skin, as under water: borders of warped cells, baked once ---- */
let NT=null;function netTile(){if(NT)return NT;const n=512,K=9,c=document.createElement('canvas');c.width=c.height=n;const x=c.getContext('2d'),d=x.createImageData(n,n),r=RR(77),pt=[];for(let i=0;i<K*K;i++)pt.push([(i%K+.1+r()*.8)/K,((i/K|0)+.1+r()*.8)/K]);
 for(let j=0;j<n;j++)for(let i=0;i<n;i++){let u=i/n,v=j/n;const a=u+.018*Math.sin(v*TAU*3)+.009*Math.sin(u*TAU*7+1),b=v+.018*Math.sin(u*TAU*3+2)+.009*Math.sin(v*TAU*6);let A=9,B=9,C0=9;const ci=Math.floor(a*K),cj=Math.floor(b*K);for(let q=-2;q<=2;q++)for(let p=-2;p<=2;p++){const m=((ci+p)%K+K)%K,k=((cj+q)%K+K)%K,P0=pt[k*K+m],dx=P0[0]+(ci+p-m)/K-a,dy=P0[1]+(cj+q-k)/K-b,D=Math.sqrt(dx*dx+dy*dy)*K;if(D<A){C0=B;B=A;A=D}else if(D<B){C0=B;B=D}else if(D<C0)C0=D}
  const e=B-A,k=C0-A,l=Math.exp(-e*e*150)*.95+Math.exp(-e*7)*.3+Math.exp(-k*k*26)*.4,q=(j*n+i)*4;d.data[q]=190;d.data[q+1]=255;d.data[q+2]=248;d.data[q+3]=Math.min(255,l*255)}
 x.putImageData(d,0,0);return NT=c}
function net(x0,y0,x1,y1,s,sd,a,c){const T=netTile(),z=s*9/512;g.save();g.beginPath();g.rect(x0,y0,x1-x0,y1-y0);g.clip();g.globalCompositeOperation='screen';for(const[k,al,q]of[[.62,.95,0],[.34,.42,.4]]){const Z=z*k*512;g.globalAlpha=Math.min(1,a*al);const ox=x0-((sd*37%100)/100+q)%1*s*3,oy=y0-((sd*61%100)/100+q)%1*s*3;for(let X=ox;X<x1;X+=Z)for(let Y=oy;Y<y1;Y+=Z)g.drawImage(T,X,Y,Z,Z)}g.restore()}
const eye=(x,y,r,o)=>{C(x,y,r,'#101c3a');C(x+r*.1,y+r*.15,r*.72,o||'#1f4f86');C(x+r*.05,y+r*.1,r*.42,'#071024');C(x+r*.32,y-r*.36,r*.3,'#fff');C(x-r*.3,y+r*.36,r*.15,'rgba(255,255,255,.8)')};
const lid=(x,y,r,c)=>{g.beginPath();g.moveTo(x-r*1.35,y-r*.2);g.quadraticCurveTo(x,y-r*1.7,x+r*1.35,y-r*.2);g.quadraticCurveTo(x,y-r*.75,x-r*1.35,y-r*.2);F(c)};
/* outline only outside; translucent fins stay clear inside */
function rim(f,w,R){const m=g.getTransform(),s=Math.hypot(m.a,m.b),n=Math.ceil(R*2*s),mk=()=>{const c=document.createElement('canvas');c.width=c.height=n;return c},A=mk(),x=A.getContext('2d'),G=g;x.setTransform(s,0,0,s,n/2,n/2);g=x;try{f()}finally{g=G}
 const B=mk(),b=B.getContext('2d');for(let i=0;i<5;i++)b.drawImage(A,0,0);b.globalCompositeOperation='source-in';b.fillStyle='#0c1230';b.fillRect(0,0,n,n);
 const O=mk(),o=O.getContext('2d'),q=w*s,M=Math.max(16,Math.ceil(q*7));for(let i=0;i<M;i++)o.drawImage(B,Math.cos(i/M*TAU)*q,Math.sin(i/M*TAU)*q);o.globalCompositeOperation='destination-out';o.drawImage(B,0,0);
 G.drawImage(O,-R,-R,R*2,R*2);G.drawImage(A,-R,-R,R*2,R*2)}
/* ================= animals: centre 0,0, facing right ================= */
const AN={
whale(t){const w=Math.sin(t/900),fl=w*7;
 g.save();g.translate(-20,14);g.rotate(.5+w*.08);P([34,8],[10,18,-10,44,-20,70],[-26,78,-34,70],[-34,44,-14,8,8,0]);F(LG(0,0,-20,70,'#2f5f98','#7fd0dc'));g.restore();
 P([-108,-10+fl*.4],[-124,-22+fl,-140,-42+fl,-162,-46+fl],[-150,-28+fl,-146,-14+fl,-140,-4+fl],[-150,10+fl,-158,20+fl,-172,26+fl],[-146,30+fl,-122,14+fl,-106,2+fl*.4]);F(LG(-170,0,-112,0,'#8fe0e6','#2f6ba4'));
 const body=()=>P([124,2],[118,-22,78,-44,18,-42],[4,-54,-8,-56],[-8,-46,-16,-38],[-52,-32,-86,-18,-116,-11+fl*.4],[-118,2+fl*.4],[-84,6,-46,36,8,42],[66,46,116,34,124,2]);
 body();F(LG(0,-54,0,44,[0,'#5fa6cf'],[.28,'#2f659f'],[.62,'#254c86'],[1,'#3a6aa4']));g.save();body();g.clip();
 net(-120,-56,126,34,25,5,.6);P([126,8],[92,10,60,14,30,22],[0,32,-30,28,-62,12],[-30,60],[130,60]);F(LG(0,8,0,46,'#cfeaf4','#f4e4ec'));for(let i=0;i<8;i++){P([122-i*3,14+i*3.6],[84,20+i*4,44,28+i*4.4,4-i*5,31+i*3]);ST(1.1,'rgba(70,110,165,.42)')}
 g.fillStyle=LG(-118,0,-74,0,'#2f6ba4','rgba(47,107,164,0)');g.fillRect(-124,-60,54,110);g.fillStyle=LG(0,-56,0,-22,'rgba(255,246,220,.55)','rgba(255,246,220,0)');g.fillRect(-130,-60,260,40);
 for(const[x,y,r]of[[96,-18,1.6],[84,-26,1.2],[104,-10,1.1],[70,-31,1.5],[50,-34,1.1]])C(x,y,r,'rgba(225,250,255,.9)');g.restore();
 P([120,9],[104,13,92,11,82,4]);ST(1.7,'rgba(16,34,74,.8)');eye(77,-1,5);lid(77,-1,5.2,'#254c86');
 g.save();g.translate(38,22);g.rotate(.18+w*.13);P([14,-4],[10,20,-6,50,-34,70],[-44,74,-46,64],[-40,38,-24,8,-8,-4],[3,-15,14,-4]);F(LG(0,-10,-34,72,'#27518c','#3b78b0','#9be8ea'));g.save();P([14,-4],[10,20,-6,50,-34,70],[-44,74,-46,64],[-40,38,-24,8,-8,-4]);g.clip();net(-50,0,20,74,15,9,.6);g.restore();g.restore()},
manta(t){const w=Math.sin(t/420);
 P([-34,1],[-60,4+w*3,-78,-6-w*4,-104,2+w*4]);ST(2.6,'#4c86b8');
 const wg=(k,c0,c1)=>{P([26,k*3],[18,k*(18),2,k*(36+w*4),-26,k*(58+w*7)],[-22,k*34,-26,k*16,-34,k*3]);F(LG(0,0,-20,k*56,c0,c1));g.save();P([26,k*3],[18,k*(18),2,k*(36+w*4),-26,k*(58+w*7)],[-22,k*34,-26,k*16,-34,k*3]);g.clip();net(-36,k<0?-60:-4,30,k<0?6:62,14,k<0?3:8,.7);P([24,k*4],[14,k*20,0,k*38,-26,k*58]);ST(3,'rgba(240,255,255,.65)');g.restore()};
 wg(-1,'#3f86b4','#a5e6ea');wg(1,'#2f6fa4','#86dbe4');
 P([36,0],[28,-11,4,-12,-36,-1],[-36,2],[4,13,28,11,36,0]);F(LG(0,-12,0,12,'#7cc6dc','#2f6ba0'));g.save();P([36,0],[28,-11,4,-12,-36,-1],[-36,2],[4,13,28,11,36,0]);g.clip();net(-36,-12,34,12,11,4,.55);g.restore();
 for(const k of[-1,1]){P([31,k*5],[44,k*9,50,k*4],[46,k*2,38,k*1]);F('#4f97be')}eye(27,-6.5,2.5);eye(27.4,6.6,2.5);lid(27,-6.5,2.7,'#5aa6c6');lid(27.4,6.6,2.7,'#3a7cac')},
shark(t){const w=Math.sin(t/300);
 P([-58,-1],[-74,-10+w*4,-82,-26+w*5,-92,-34+w*6],[-86,-14+w*6,-84,-6+w*5],[-86,6+w*5,-94,18+w*6],[-76,14+w*4,-66,8+w*2,-56,4]);F(LG(-92,0,-56,0,'#9beae6','#2c7f92'));
 P([-6,14],[-14,30,-32,38],[-30,24,-26,12]);F('#2a7c90');
 P([8,-19],[2,-40,-22,-54],[-16,-34,-28,-15]);F(LG(-10,-54,-10,-16,'#a9eee6','#2f8c98'));
 const b=()=>P([74,-1],[62,-17,34,-24,6,-21],[-22,-18,-42,-8,-60,-3],[-60,4],[-40,8,-20,19,8,20],[40,21,64,14,74,-1]);b();F(LG(0,-24,0,20,[0,'#63c0c2'],[.4,'#2b8492'],[1,'#1f6480']));g.save();b();g.clip();net(-62,-26,72,14,17,12,.66);P([76,2],[50,6,20,8,-10,9],[-40,8,-62,2],[-40,30],[76,30]);F(LG(0,4,0,20,'#d6f2ee','#f6e8ea'));g.restore();
 for(let i=0;i<3;i++){P([32-i*5,-6],[29-i*5,0,32-i*5,7]);ST(1.4,'rgba(12,50,70,.6)')}P([68,6],[58,11,50,8]);ST(1.5,'rgba(14,44,66,.8)');eye(52,-5,3.7,'#1f7a74');lid(52,-5,3.9,'#2f8c98');
 P([20,10],[15,30,-6,42],[-5,26,0,9],[10,4,20,10]);F(LG(10,6,-4,42,'#25788a','#a2ece4'))},
jelly(t){const p=Math.sin(t/480),W=30+p*2,H=30-p*2;
 for(let i=0;i<9;i++){const x=-22+i*5.5;g.beginPath();for(let j=0;j<=26;j++){const u=j/26,X=x*(1-.25*u)+Math.sin(u*6+t/420+i*1.1)*(2+u*8)-u*10,Y=3+u*(62+((i*29)%7)*5);g[j?'lineTo':'moveTo'](X,Y)}ST(1.5,i%2?'rgba(214,196,255,.95)':'rgba(190,244,250,.95)')}
 for(let i=0;i<4;i++){const x=-10+i*7;for(const s of[5.4,3]){g.beginPath();for(let j=0;j<=18;j++){const u=j/18;g[j?'lineTo':'moveTo'](x+Math.sin(u*9+t/380+i*2)*(2+3.4*(1-u))-u*7,2+u*46)}ST(s*(s>4?1:1),s>4?'rgba(238,210,250,.6)':'rgba(255,246,255,.95)')}}
 P([-W,2],[-W,-H*1.25,W,-H*1.25,W,2],[W*.8,8,W*.62,2],[W*.42,8,W*.22,2],[0,8,-W*.22,2],[-W*.42,8,-W*.62,2],[-W*.8,8,-W,2]);F(RG(6,-8,2,36,[0,'rgba(255,250,235,.98)'],[.4,'rgba(236,222,255,.93)'],[.8,'rgba(170,186,248,.9)'],[1,'rgba(140,214,240,.95)']));
 g.save();P([-W,2],[-W,-H*1.25,W,-H*1.25,W,2]);g.clip();for(let i=-3;i<=3;i++){P([i*3,-H],[i*9,-H*.5,i*9.4,2]);ST(1,'rgba(255,255,255,.55)')}g.restore();
 g.save();P([-W,2],[-W,-H*1.25,W,-H*1.25,W,2]);g.clip();glow(3,-9,19,'255,238,190',.5);g.restore();g.beginPath();g.arc(2,-10,7,0,7);g.arc(5.4,-12.4,6,0,7,true);F('#fff6cf');P([-19,-8],[-15,-20,-5,-24]);ST(3,'rgba(255,255,255,.85)')},
angel(t,k){const Q=[['#ffd66b','#f09a3a','#fff3c4'],['#6fd6d2','#2f8fa8','#d8fbf4'],['#f59aae','#d2567e','#ffe2e4'],['#8fa4f0','#4a55b8','#e2e6ff']][k||0],w=Math.sin(t/200+(k||0));
 P([2,-16],[-10,-40,-34,-46],[-20,-30,-16,-14]);F(LG(0,-14,-26,-46,Q[1],Q[2]));P([2,16],[-10,38,-32,44],[-20,28,-16,14]);F(LG(0,14,-26,44,Q[1],Q[2]));P([-17,-3],[-26,-10+w*2,-36,-14+w*3],[-31,0+w*2,-37,13+w*3],[-26,8+w*2,-17,4]);F(LG(-36,0,-17,0,Q[2],Q[1]));
 const b=()=>P([28,1],[18,-18,0,-23],[-14,-18,-20,0],[-14,18,0,22],[18,17,28,1]);b();F(LG(0,-22,0,22,Q[2],Q[0],Q[1]));g.save();b();g.clip();for(const[x,W]of[[11,3.4],[-2,5],[-13,3.6]]){P([x,-26],[x-6,0,x,26]);ST(W,'rgba(255,255,255,.55)')}net(-20,-22,26,20,11,3+(k||0),.4,'#ffffff');g.restore();eye(17,-3,2.8,'#2a4a78');P([5,3],[0,10,-8,10],[-6,4,0,1]);F(LG(5,3,-8,10,Q[1],Q[2]))},
turtle(t){const w=Math.sin(t/520);
 P([-28,8],[-44,14+w*2,-54,24+w*5],[-38,26,-20,14]);F('#2f8f8e');P([20,2],[40,-12,50,-10],[64,-8,64,3],[62,14,46,13],[34,14,20,12]);F(LG(0,-12,0,14,'#7fd8c4','#2f8f8e'));eye(53,-1.5,3.6,'#256a5c');lid(53,-1.5,3.7,'#5cc0b0');P([62,6],[57,9,52,8]);ST(1.3,'rgba(14,60,66,.8)');
 const s=()=>P([34,8],[28,-20,2,-26],[-28,-24,-38,7],[-10,18,34,8]);s();F(LG(0,-26,0,16,'#8fb8e6','#4a68b4','#3a4f98'));g.save();s();g.clip();for(const[a,b,c,d,e,f]of[[-26,-14,-8,-6,14,-9],[14,-9,24,-4,31,-3],[-13,-24,-16,-8,-20,11],[6,-26,5,-6,2,15],[20,-20,22,-4,21,12]]){P([a,b],[c,d,e,f]);ST(2,'rgba(214,240,255,.55)')}net(-40,-28,36,16,19,6,.55);g.restore();
 P([36,7],[0,20,-40,7],[-34,15,0,25],[30,17,36,7]);F('#e9f0f6');
 cum(-6,-13,25,24,31,{n:70,k:3,bot:'#b5c6ea'});
 g.save();g.translate(18,12);g.rotate(w*.22);P([8,0],[2,26,-20,44],[-30,44,-26,34],[-14,16,-10,0]);F(LG(0,0,-22,44,'#3fa59c','#a5ecd8'));for(const[x,y]of[[-2,10],[-9,20],[-16,30],[-4,22]])E(x,y,2.6,3.4,.6,'rgba(24,96,100,.35)');g.restore()},
horse(t){const f=Math.sin(t/110),R=LG(-9,0,-46,0,'rgba(120,222,232,.95)','rgba(214,206,255,.85)');
 P([-6,-16],[-22,-34+f*2,-46,-30+f*4],[-40,-22+f*3,-44,-14+f*4],[-36,-9+f*2,-39,-1+f*3],[-28,3,-7,2]);F(R);for(const[x,y]of[[-42,-27],[-41,-14],[-36,-3]]){P([-8,-8],[-24,(y-10)/1.7,x,y+f*3]);ST(1,'rgba(255,255,255,.8)')}
 const S=[],n=120;for(let i=0;i<=n;i++){const u=i/n;if(u<.6)S.push([Math.sin(u*5.4-.6)*9-1,-32+u*80]);else{const z=(u-.6)/.4,p=S[Math.round(.6*n)-1]||[0,16],a=z*8.6,q=15*(1-z*.86);S.push([-10+Math.cos(a)*q+(p[0]+10-15)*(1-z),16+Math.sin(a)*q])}}
 const wd=u=>u<.35?9.4+Math.sin(u*9)*3.2:12.4*(1-(u-.35)/.68)+1.5;for(let i=n;i>=0;i--){const[x,y]=S[i],r=wd(i/n);C(x,y,r,'#e98f62')}for(let i=n;i>=0;i--){const[x,y]=S[i],r=wd(i/n);C(x+r*.2,y-r*.08,r*.78,i%9<5?'#ffcb94':'#ffbb84')}for(let i=6;i<70;i+=1){const[x,y]=S[i],r=wd(i/n);C(x+r*.52,y,r*.3,'rgba(255,238,206,.5)')}
 for(const[x,y,a,l]of[[-7,-54,-.75,15],[0,-59,-.25,18],[8,-59,.25,14]]){g.save();g.translate(x,y);g.rotate(a);P([-4.6,5],[-6,-l*.6,2,-l],[1,-l*.4,5,5]);F(LG(0,4,0,-l,'#5cc4d6','#d2f8f6'));g.restore()}
 P([-10,-36],[-15,-54,-2,-60],[8,-65,15,-54],[19,-47,25,-46],[35,-45,39,-41],[41,-34,35,-33],[22,-32,11,-27],[-7,-26,-10,-36]);F(LG(0,-62,0,-26,'#ffdcaa','#f2a576'));g.save();P([-10,-36],[-15,-54,-2,-60],[8,-65,15,-54],[19,-47,25,-46],[35,-45,39,-41],[41,-34,35,-33],[22,-32,11,-27],[-7,-26,-10,-36]);g.clip();net(-14,-64,40,-26,12,4,.35,'#fff');g.restore();
 eye(9,-46,4.3,'#8a4a28');lid(9,-46,4.5,'#f3ab7c');C(3,-37,2.8,'rgba(255,120,120,.4)')},
dolphin(t){const w=Math.sin(t/340);
 P([-52,-6],[-64,-14+w*5,-80,-20+w*7],[-74,-6+w*7],[-82,8+w*7],[-66,6+w*5,-50,2]);F('#7f9fe0');P([4,-19],[-2,-36,-20,-40],[-16,-26,-20,-15]);F('#6f90d8');
 const b=()=>P([72,4],[64,-3,56,-4],[50,-18,28,-23,4,-21],[-22,-18,-40,-10,-54,-7],[-52,1],[-30,4,-14,16,12,16],[38,16,52,12,58,9],[68,10,72,4]);b();F(LG(0,-23,0,17,'#a9c4f6','#6a88d4','#5a72c0'));g.save();b();g.clip();net(-54,-24,70,12,16,15,.5);P([74,7],[50,6,20,6,-6,8],[-30,6,-50,0],[-20,30],[74,30]);F(LG(0,4,0,17,'#eef4ff','#ffe9ee'));g.restore();P([70,6],[60,8,52,5]);ST(1.3,'rgba(30,40,100,.8)');eye(44,-5,3.8,'#3a4aa0');lid(44,-5,4,'#6a88d4');C(37,4,3,'rgba(255,150,180,.45)');P([16,8],[10,26,-8,34],[-7,20,0,8],[8,3,16,8]);F(LG(8,5,-6,34,'#6a88d4','#c4d6ff'))}};
const RA={whale:185,manta:112,shark:104,jelly:104,angel:60,turtle:78,horse:86,dolphin:92};
const an=(k,x,y,s,t,o)=>{o=o||{};g.save();g.translate(x,y);if(o.r)g.rotate(o.r);g.scale(s*(o.f||1),s);if(o.far){const R=RA[k],m=g.getTransform(),c=lay(R*2,R*2,()=>{g.translate(R,R);AN[k](t,o.k);g.setTransform(1,0,0,1,0,0);g.globalCompositeOperation='source-atop';g.fillStyle=o.tint||'rgba(190,220,246,.5)';g.fillRect(0,0,9999,9999)});g.globalAlpha=o.a||.75;g.drawImage(c,-R,-R,R*2,R*2)}else rim(()=>AN[k](t,o.k),(o.w||1.15)/s,RA[k]);g.restore()};
/* ---- white stone, in layers ---- */
function stone(pts,H,seed,o){o=o||{};const r=RR(seed),path=dy=>{const n=pts.length;g.beginPath();for(let i=0;i<n;i++){const a=pts[i],b=pts[(i+1)%n];const mx=(a[0]+b[0])/2,my=(a[1]+b[1])/2;i?g.quadraticCurveTo(a[0],a[1]+dy,mx,my+dy):(g.moveTo((pts[n-1][0]+a[0])/2,(pts[n-1][1]+a[1])/2+dy),g.quadraticCurveTo(a[0],a[1]+dy,mx,my+dy))}g.closePath()};
 const x0=Math.min(...pts.map(p=>p[0]))-6,x1=Math.max(...pts.map(p=>p[0]))+6,y0=Math.min(...pts.map(p=>p[1]))-4,y1=Math.max(...pts.map(p=>p[1]))+H+8,W=x1-x0,HH=y1-y0;
 const c=lay(W,HH,s=>{g.translate(-x0,-y0);
  /* front edge height at x */const M=document.createElement('canvas').getContext('2d'),P2=new Path2D();{const n=pts.length;for(let i=0;i<=n;i++){const a=pts[i%n],b=pts[(i+1)%n],mx=(a[0]+b[0])/2,my=(a[1]+b[1])/2;i?P2.quadraticCurveTo(a[0],a[1],mx,my):P2.moveTo(mx,my)}P2.closePath()}
  const yt=y1-H-8,fy=x=>{for(let y=yt+4;y>y0;y-=.7)if(M.isPointInPath(P2,x,y))return y;return null};
  for(let i=0;i<=H*.22;i+=.8){path(i);g.fillStyle='#b9bcdc';g.fill()}
  for(const[pass,Hk,dy]of[[0,1,0],[1,.62,0],[2,.3,0]]){let x=x0+4;while(x<x1-4){const w=(pass===2?4:6)+r()*(pass?15:20),xa=x,xb=Math.min(x1-4,x+w),ya=fy(xa+.6),yb=fy(xb-.6);x=xb;if(ya==null||yb==null)continue;const u=((xa+xb)/2-x0)/W,tp=Math.pow(Math.sin(Math.PI*Math.min(.97,Math.max(.03,u))),.5);if(pass&&r()<.42)continue;const h=H*Hk*tp*(.66+r()*.42)*(o.solid?.95:1),lt=.5+.5*Math.sin(u*2.4-.75)+(r()-.5)*.5,mixc=(k,d)=>{const A=[126,136,190],B=[250,238,232],q=Math.max(0,Math.min(1,k));return`rgb(${A.map((v,i)=>Math.round((v+(B[i]-v)*q)*d)).join()})`};
    const L=LG(0,ya,0,ya+h,[0,mixc(lt+.22,1)],[.5,mixc(lt-.05,.95)],[1,mixc(lt-.42,.9)]);g.beginPath();g.moveTo(xa-.4,ya-1);g.lineTo(xb+.4,yb-1);g.lineTo(xb+.4,yb+h*(.9+r()*.1));g.lineTo((xa+xb)/2+(r()-.5)*w*.5,(ya+yb)/2+h*(1+r()*.07));g.lineTo(xa-.4,ya+h*(.86+r()*.1));g.closePath();g.fillStyle=L;g.fill();
    /* lit and shaded edge of the prism */g.fillStyle='rgba(255,250,242,.5)';g.fillRect(xb-1.1,yb,1,h*.72);g.fillStyle='rgba(70,80,150,.3)';g.fillRect(xa,ya,1.2,h*.8);
    /* broken ledges */let Y=ya+h*(.12+r()*.2);while(Y<ya+h*.82){g.beginPath();g.moveTo(xa,Y);g.lineTo(xb,Y+(r()-.5)*2.4);g.lineTo(xb,Y+1.6);g.lineTo(xa,Y+2.6);g.closePath();g.fillStyle=r()<.5?'rgba(255,252,246,.5)':'rgba(84,92,158,.26)';g.fill();Y+=h*(.12+r()*.3)}}}
  /* shade right under the rim, colour of the evening, mist at the foot */g.globalCompositeOperation='source-atop';g.fillStyle=LG(x0,0,x1,0,[0,'rgba(84,104,178,.34)'],[.55,'rgba(170,160,215,.08)'],[1,'rgba(255,206,160,.34)']);g.fillRect(x0,y0,W,HH);g.fillStyle=LG(0,y1-H*.95,0,y1,'rgba(196,214,244,0)','rgba(196,214,244,.85)');g.fillRect(x0,y0,W,HH);
  g.globalCompositeOperation='destination-out';g.fillStyle=LG(0,y1-H*.5,0,y1-H*.02,'rgba(0,0,0,0)',o.solid?'rgba(0,0,0,.3)':'rgba(0,0,0,.95)');g.fillRect(x0,y1-H*.5,W,H);g.globalCompositeOperation='source-over';
  /* top */path(0);g.fillStyle=LG(x0,y0,x1,y1-H,[0,'#d5d6ea'],[.45,'#f1eaee'],[1,'#fff6e6']);g.fill();g.save();path(0);g.clip();
  for(let i=0;i<W*HH/420;i++){const X=x0+r()*W,Y=y0+r()*HH;E(X,Y,3+r()*14,1.2+r()*4,0,r()<.5?'rgba(255,255,255,.3)':'rgba(160,165,205,.13)')}
  for(let i=0;i<W/26;i++){let X=x0+r()*W,Y=y0+r()*(HH-H);g.beginPath();g.moveTo(X,Y);for(let j=0;j<4;j++){X+=6+r()*12;Y+=(r()-.5)*9;g.lineTo(X,Y)}ST(.9,'rgba(110,116,170,.3)')}
  for(const[a,b,A,B]of o.pool||[]){E(a,b,A+2.4,B+1.6,0,'rgba(120,130,180,.3)');g.save();g.beginPath();g.ellipse(a,b,A,B,0,0,7);g.clip();g.fillStyle=LG(0,b-B,0,b+B,'#8fdbe8','#e4f4f4');g.fillRect(a-A,b-B,A*2,B*2);net(a-A,b-B,a+A,b+B,11,7,.7,'#ffffff');g.restore()}
  g.restore();path(0);ST(1.5,'rgba(255,255,255,.95)')});
 g.drawImage(c,x0,y0,W,HH)}
/* irregular slab outline */
const slab=(cx,cy,a,b,sd,n)=>{const r=RR(sd),L=[];n=n||17;for(let i=0;i<n;i++){const k=i/n*TAU,q=.84+r()*.3;L.push([cx+Math.cos(k)*a*q,cy+Math.sin(k)*b*q])}return L};
function falls(x,y,w,h,t,sd){const r=RR(sd||4),cl=lay(w*3,h+6,()=>{g.translate(-x+w*1.5,-y);for(let i=0;i<w*6;i++){const u=r()+r()-1,X=x+u*w*.52,Y=y+Math.pow(r(),1.6)*h*.8,L=h*(.1+r()*.45),k=1-Math.abs(u)*.5;g.beginPath();g.moveTo(X,Y);g.quadraticCurveTo(X+u*w*.06,Y+L*.5,X+u*w*(.1+.12*Y/h*0),Y+L);g.globalAlpha=k*(.25+r()*.6);ST(.5+r()*Math.min(3,w*.16),r()<.72?'#ffffff':'#8fd4ea')}g.globalAlpha=1;g.globalCompositeOperation='destination-over';g.fillStyle=LG(x-w*.55,0,x+w*.55,0,[0,'rgba(190,232,246,0)'],[.18,'rgba(196,236,248,.85)'],[.82,'rgba(206,240,250,.85)'],[1,'rgba(190,232,246,0)']);g.fillRect(x-w*.55,y,w*1.1,h);g.globalCompositeOperation='destination-out';g.fillStyle=LG(0,y+h*.45,0,y+h,'rgba(0,0,0,0)','rgba(0,0,0,1)');g.fillRect(x-w*2,y,w*4,h+6)});g.drawImage(cl,x-w*1.5,y,w*3,h+6);
 E(x,y+.4,w*.47,1.5,0,'rgba(255,255,255,.95)');g.save();g.filter=`blur(${w*.16*g.getTransform().a}px)`;for(let i=0;i<9;i++)C(x+(r()-.5)*w*1.6,y+h*(.74+r()*.26),w*(.2+r()*.3),'rgba(255,255,255,.34)');g.restore()}
/* moon shrine: eight thin posts under a shell-ribbed dome, a crescent on top */
function shrine(x,y,s){g.save();g.translate(x,y);g.scale(s,s);E(0,2,30,7,0,'rgba(90,96,150,.3)');for(const[w,Y,h]of[[27,0,5],[22,-5,5]]){E(0,Y,w,w*.24,0,'#a9aed2');g.fillStyle='#a9aed2';g.fillRect(-w,Y-h,w*2,h);E(0,Y-h,w,w*.24,0,'#fbf4ee')}
 for(const X of[-16,-6,6,16]){const b=Math.abs(X)<10?1:0;g.fillStyle=LG(X-2,0,X+2,0,'#9aa2cc','#fff8ec');g.fillRect(X-1.8,-40+b*2,3.6,30);g.fillStyle='#fff6e4';g.fillRect(X-2.8,-41+b*2,5.6,2.4)}
 E(0,-41,22,5.4,0,'#8f98c6');P([-22,-42],[-20,-64,0,-68],[20,-64,22,-42],[0,-35,-22,-42]);F(LG(-22,0,22,0,'#7a8cc8','#a9c6ea','#fff0d8'));for(let i=-2;i<=2;i++){P([0,-67],[i*8,-58,i*9.4,-39]);ST(1,'rgba(255,255,255,.6)')}g.beginPath();g.arc(0,-76,6.4,0,7);g.arc(2.4,-78.6,5.6,0,7,true);F('#ffe08a');g.fillStyle='#ffe08a';g.fillRect(-1,-71,2,4);g.restore()}
/* broken arch grown over by cloud */
function arch(x,y,s,f){g.save();g.translate(x,y);g.scale(s*(f||1),s);E(0,1,34,6,0,'rgba(90,96,150,.28)');const pil=(X,H)=>{g.fillStyle=LG(X-7,0,X+7,0,'#8f98c8','#d9d6ea','#fff4e2');g.fillRect(X-6,-H,12,H);g.fillStyle='#fbf3ea';g.fillRect(X-8,-H-3,16,5);g.fillRect(X-8,-4,16,5);for(const k of[-2.5,1.5]){g.fillStyle='rgba(96,104,164,.28)';g.fillRect(X+k,-H+3,1.1,H-8)}};pil(-23,44);pil(23,24);
 for(let i=0;i<7;i++){const a=Math.PI+i*.262,b=a+.245,R=29,q=17;g.beginPath();g.arc(0,-46,R,a,b);g.arc(0,-46,q,b,a,true);g.closePath();const k=i/7;F(`rgb(${190+k*62|0},${192+k*50|0},${222+k*8|0})`);ST(.8,'rgba(96,104,164,.35)')}g.restore()}
/* far below: the true sea */
function sea(x0,y0,w,h,sx,t,o){o=o||{};g.save();g.beginPath();g.rect(x0,y0,w,h);g.clip();g.fillStyle=LG(0,y0,0,y0+h,...(o.c||[[0,'#f3dfc6'],[.08,'#a9cbdc'],[.3,'#4e9cc6'],[.65,'#2a72ac'],[1,'#1d5290']]));g.fillRect(x0,y0,w,h);const r=RR(o.s||21);
 for(let i=0;i<w*h/620;i++){const u=Math.pow(r(),1.5),Y=y0+u*h,X=x0+r()*w,L=(4+u*46)*(.5+r());g.globalAlpha=.1+r()*.2;g.fillStyle=r()<.6?'#d6f4fa':'#123f7c';g.beginPath();g.ellipse(X,Y,L,.35+u*1.3,0,0,7);g.fill()}
 g.globalCompositeOperation='lighter';for(let i=0;i<w*.55;i++){const u=Math.pow(r(),1.25),Y=y0+u*h*.8,X=sx+(r()+r()-1)*(w*.045+u*w*.17),L=1.5+u*11*r();g.globalAlpha=(1-u*.85)*(.3+r()*.7);g.fillStyle='#ffe9ba';g.beginPath();g.ellipse(X,Y,L,.3+u*.95,0,0,7);g.fill()}g.restore()}
const isle=(x,y,w,h,s)=>{const r=RR(s);g.beginPath();g.moveTo(x-w,y);for(let i=1;i<9;i++){const u=i/9;g.quadraticCurveTo(x-w+(u-.05)*2*w,y-h*Math.sin(u*3.14)*(.6+r()*.7),x-w+u*2*w,y-h*Math.sin(u*3.14)*(.6+r()*.5))}g.lineTo(x+w,y);g.closePath();F(LG(0,y-h,0,y,'#8fb690','#5f93a2'));g.fillStyle='rgba(255,246,220,.7)';g.fillRect(x-w,y,w*2,.9)};
const rays=(x,y,L,n,a0,a1,a,s)=>{const r=RR(s||8);g.save();g.globalCompositeOperation='screen';g.filter=`blur(${7*g.getTransform().a}px)`;for(let i=0;i<n;i++){const k=a0+(a1-a0)*(i+r()*.8)/n,w=.014+r()*.05,al=a*(.35+r()*.65);g.beginPath();g.moveTo(x,y);g.lineTo(x+Math.cos(k-w)*L,y+Math.sin(k-w)*L);g.lineTo(x+Math.cos(k+w)*L,y+Math.sin(k+w)*L);g.closePath();g.fillStyle=RG(x,y,L*.12,L,[0,`rgba(255,236,196,${al})`],[.45,`rgba(255,238,210,${al*.55})`],[1,'rgba(255,238,216,0)']);g.fill()}g.restore()};
const spark=(n,x,y,w,h,s)=>{const r=RR(s);g.save();g.globalCompositeOperation='lighter';for(let i=0;i<n;i++){const X=x+r()*w,Y=y+r()*h,z=.7+r()*1.5;glow(X,Y,z*5,i%2?'255,236,190':'190,245,250',.16);g.fillStyle='rgba(255,255,255,.9)';g.fillRect(X-z*2.2,Y-.3,z*4.4,.6);g.fillRect(X-.3,Y-z*2.2,.6,z*4.4)}g.restore()};
const cirrus=(x,y,w,s,a,c)=>{const r=RR(s);g.save();g.filter=`blur(${3.4*g.getTransform().a}px)`;for(let i=0;i<20;i++){const X=x+(r()-.5)*w,Y=y+(r()-.5)*w*.09,L=w*(.08+r()*.25);P([X-L,Y+r()*8],[X,Y-6,X+L,Y+(r()-.5)*8]);g.globalAlpha=a*(.2+r()*.5);ST(1.5+r()*5,c||'#fff')}g.restore()};
const pl=(c,x,y,f,o,t)=>{g.save();g.translate(x,y);g.fillRect=function(X,Y,w,h){if((w===38&&h===5)||(h===3&&w<=36))return;CanvasRenderingContext2D.prototype.fillRect.call(this,X,Y,w,h)};drawPlayer(Object.assign({x:0,y:0,f,wk:0,mv:false,atkA:-1e9,hair:HAIR[1],hs:3,name:'',c,},o),0,0,t,false);delete g.fillRect;g.restore()};
/* ================= wide picture ================= */
function wide(W,H,t){const hy=H*.55,sx=W*.72;
 g.fillStyle=LG(0,0,0,hy,[0,'#2f6fc0'],[.38,'#6fb3e2'],[.66,'#bfdcea'],[.86,'#fbe0c0'],[1,'#ffd0a0']);g.fillRect(0,0,W,hy+2);g.fillStyle=RG(sx,hy-26,0,W*.42,[0,'rgba(255,248,216,.98)'],[.2,'rgba(255,232,178,.7)'],[1,'rgba(255,220,170,0)']);g.fillRect(0,0,W,hy);
 cirrus(W*.3,H*.1,W*.5,4,.5);cirrus(W*.8,H*.13,W*.42,9,.55,'#ffe9d6');glow(sx,hy-22,120,'255,220,150',.55);C(sx,hy-22,15,'#fffdf0');rays(W*.9,-150,H*1.5,12,1.75,2.4,.46,6);
 sea(0,hy,W,H-hy,sx,t);isle(W*.6,hy+20,46,7,3);isle(W*.9,hy+46,92,19,7);isle(W*.8,hy+30,30,5,9);
 for(const[x,y,w,h,s]of[[W*.56,hy+4,92,42,3],[W*.86,hy+2,120,50,5],[W*1.0,hy+3,96,74,8],[W*.45,hy+6,86,56,11]])cum(x,y,w,h,s,{a:.9,lit:'#fff6e6',mid:'#f6d6cc',sh:'#c0b6da',bot:'#e4c6cc'});
 /* far terraces */g.save();g.globalAlpha=.72;stone(slab(W*.485,hy-34,54,8,31),42,3);stone(slab(W*.49,hy-62,34,5.6,32),24,4);shrine(W*.49,hy-64,.5);falls(W*.505,hy-29,6,52,t,3);g.restore();cum(W*.5,hy+16,96,30,14,{bot:'#d8c6da'});
 wind([[W*1.06,H*.3],[W*.93,H*.24],[W*.86,H*.42],[W*.74,H*.35],[W*.62,H*.27],[W*.68,H*.12],[W*.52,H*.1],[W*.42,H*.09],[W*.38,H*.2],[W*.28,H*.15]],13,t,{a:.92,s:5,c:6});
 /* big tower cloud */cum(W*.215,H*.6,150,250,22,{n:330,k:5});cum(W*.04,H*.62,120,170,25,{n:190});cum(W*.36,H*.6,76,96,27);
 an('whale',W*.735,H*.2,1.02,t,{r:-.07,f:-1});an('whale',W*.93,H*.42,.27,t,{far:1,f:-1,r:.1});an('whale',W*.885,H*.47,.17,t,{far:1,f:-1});
 an('manta',W*.42,H*.24,.62,t,{f:1,r:-.16});an('manta',W*.335,H*.34,.3,t+600,{far:1,r:-.1});
 /* near terraces with falls */
 stone(slab(W*.235,H*.62,150,22,41,17),120,11);arch(W*.335,H*.612,.95);stone(slab(W*.2,H*.575,86,13,42),34,12);shrine(W*.215,H*.572,.92);
 falls(W*.3,H*.645,17,120,t,5);falls(W*.18,H*.65,11,104,t,6);
 cum(W*.12,H*.86,120,74,33);cum(W*.34,H*.84,86,44,35);
 stone(slab(W*.33,H*.8,185,28,51,19),130,15,{pool:[[W*.27,H*.797,46,8],[W*.41,H*.805,30,5.4]]});falls(W*.25,H*.832,24,140,t,7);falls(W*.385,H*.83,17,130,t,8);falls(W*.44,H*.815,10,110,t,9);
 wind([[W*-.04,H*.42],[W*.07,H*.34],[W*.14,H*.5],[W*.27,H*.47],[W*.4,H*.44],[W*.45,H*.6],[W*.57,H*.62],[W*.72,H*.64],[W*.78,H*.78],[W*.64,H*.9],[W*.56,H*.97],[W*.46,H*.98],[W*.4,H*1.06]],19,t,{s:9,c:9,sp:70});
 an('shark',W*.115,H*.36,.72,t,{r:.18});an('dolphin',W*.6,H*.6,.6,t,{r:.05});an('dolphin',W*.525,H*.555,.42,t+400,{r:.12});an('turtle',W*.68,H*.8,.8,t,{f:1,r:-.1});
 for(const[x,y,s,k]of[[.83,.6,.36,0],[.865,.63,.32,2],[.8,.645,.3,1],[.9,.6,.28,3],[.845,.68,.26,0]])an('angel',W*x,H*y,s*1.25,t,{k,f:-1});
 an('jelly',W*.6,H*.31,.5,t);an('jelly',W*.93,H*.66,.62,t+500);an('jelly',W*.055,H*.2,.42,t+900);an('horse',W*.485,H*.73,.62,t,{f:-1});
 cum(W*.02,H*1.03,150,120,61,{n:200});cum(W*.2,H*1.08,120,84,63);cum(W*.97,H*1.04,150,130,65,{n:230});cum(W*.8,H*1.09,110,80,67);cum(W*.47,H*1.1,90,60,68);
 pl('rg',W*.365,H*.822,1,{hair:HAIR[1],hs:3},900);pl('ab',W*.3,H*.808,1,{hair:HAIR[7],hs:1},1200);
 spark(46,0,H*.1,W,H*.85,12)}
/* ================= the map on a phone ================= */
function phone(W,H,t){const hy=H*.1;
 g.fillStyle=LG(0,0,0,hy,'#74b6e4','#ffe0bc');g.fillRect(0,0,W,hy+1);C(W*.7,hy-8,13,'#fffbe6');glow(W*.7,hy-8,60,'255,226,170',.5);cum(W*.16,hy+3,70,40,3,{lit:'#fff8ec',mid:'#f6d8d0'});cum(W*.96,hy+3,56,46,5,{lit:'#fff8ec',mid:'#f6d8d0'});
 sea(0,hy,W,H-hy,W*.7,t,{c:[[0,'#f6dcc4'],[.06,'#a2cbdd'],[.25,'#57a6cc'],[.6,'#3681b6'],[1,'#28639f']]});isle(W*.42,hy+15,34,6,7);
 for(const[x,y,w,h,s]of[[W*.45,H*.36,60,26,71],[W*.02,H*.4,60,34,72],[W*.98,H*.6,66,36,73],[W*.3,H*.8,70,30,74]])cum(x,y,w,h,s,{a:.55,blur:1.5,bot:'#b9cbe8'});
 /* upper terrace */cum(W*.2,H*.375,110,44,81);stone(slab(W*.2,H*.265,112,34,82,17),46,83,{pool:[[W*.11,H*.27,30,9]]});stone(slab(W*.17,H*.215,62,15,84),17,85);shrine(W*.17,H*.212,1.15);falls(W*.335,H*.297,17,86,t,3);falls(W*.05,H*.305,13,80,t,4);
 cum(W*.9,H*.42,86,46,86);stone(slab(W*.88,H*.345,70,22,87,14),44,88);arch(W*.88,H*.345,1,-1);falls(W*.76,H*.362,12,82,t,5);
 cum(W*.42,H*.405,60,22,90,{});
 wind([[W*-.08,H*.52],[W*.1,H*.44],[W*.2,H*.5],[W*.36,H*.46],[W*.52,H*.42],[W*.52,H*.3],[W*.68,H*.27],[W*.84,H*.24],[W*.9,H*.2],[W*1.06,H*.19]],14,t,{s:4,c:6});
 an('shark',W*.6,H*.315,.62,t,{r:-.35});an('angel',W*.42,H*.435,.4,t,{k:0,r:-.2});an('angel',W*.48,H*.405,.36,t,{k:2,r:-.4});an('angel',W*.35,H*.462,.34,t,{k:1,r:-.1});
 /* main terrace */cum(W*.5,H*.79,190,80,91,{n:200});stone(slab(W*.5,H*.615,150,68,92,21),66,93,{pool:[[W*.68,H*.588,42,14],[W*.27,H*.665,28,9]]});falls(W*.72,H*.707,26,120,t,6);falls(W*.24,H*.705,18,112,t,7);falls(W*.52,H*.722,12,96,t,8);stone(slab(W*.36,H*.552,44,12,94),11,95);
 for(const[x,y,w,h,s]of[[W*.08,H*.64,44,30,96],[W*.93,H*.655,42,28,97],[W*.62,H*.8,70,30,98],[W*.2,H*.81,60,30,99]])cum(x,y,w,h,s);
 wind([[W*1.08,H*.77],[W*.94,H*.7],[W*.86,H*.83],[W*.7,H*.84],[W*.5,H*.85],[W*.44,H*.93],[W*.26,H*.9],[W*.12,H*.88],[W*.06,H*.95],[W*-.08,H*.93]],17,t,{s:8,c:6});
 g.save();g.globalAlpha=.3;g.filter=`blur(${3*g.getTransform().a}px)`;E(W*.6,H*.6,90,15,0,'#3a4a8c');g.restore();an('whale',W*.63,H*.455,.8,t,{f:-1,r:.05});
 const sh=(x,y,a)=>E(x,y,a,a*.24,0,'rgba(60,70,130,.3)');
 sh(W*.22,H*.65,15);an('turtle',W*.22,H*.615,.62,t);sh(W*.86,H*.645,11);an('jelly',W*.86,H*.57,.5,t);
 pl('ab',W*.42,H*.625,1,{hair:HAIR[7],hs:1,ey:'6c'},1200);pl('kn',W*.62,H*.668,-1,{hair:HAIR[1],hs:3,ey:'ws',wt:'sword'},900);
 sh(W*.42,H*.71,10);an('horse',W*.42,H*.678,.44,t);
 an('dolphin',W*.62,H*.826,.62,t,{f:-1,r:-.06});an('manta',W*.24,H*.885,.62,t,{f:-1,r:-.05});an('angel',W*.8,H*.8,.36,t,{k:3,f:-1});an('angel',W*.87,H*.775,.32,t,{k:0,f:-1});
 cum(W*.04,H*1.04,96,80,101);cum(W*.95,H*1.05,110,90,102);cum(W*.5,H*1.07,90,60,103);
 rays(W*.95,-170,H*1.15,9,1.7,2.35,.34,4);spark(30,0,H*.12,W,H*.84,15)}
/* one animal on a card */
function card(k,W,H,t,o){const r=o.s||1;g.fillStyle=LG(0,0,0,H,'#4f9ad8','#a9d5ee','#fbe6d2');g.fillRect(0,0,W,H);glow(W*.82,H*.1,W*.5,'255,210,150',.3);cum(W*.12,H*1.04,W*.36,H*.36,o.c,{n:150});cum(W*.9,H*1.06,W*.4,H*.42,o.c+3,{n:170});cum(W*.5,H*1.1,W*.3,H*.24,o.c+6);
 wind([[-20,H*.72],[W*.2,H*.5],[W*.4,H*.92],[W*.62,H*.74],[W*.8,H*.6],[W*.9,H*.8],[W+20,H*.62]],9,t,{s:o.c,c:4,sp:16,n:8,a:.9});if(k==='angel')for(const[x,y,s,q]of[[.36,.34,.8,0],[.66,.3,.68,1],[.56,.56,.74,2],[.27,.62,.52,3]])an('angel',W*x,H*y,s*r,t,{k:q});else an(k,W*(o.x||.5),H*(o.y||.45),r,t,{r:o.r||0});spark(7,0,0,W,H*.8,o.c)}
/* ================= the deep: night sea of the sky, hunters, the giant serpent behind the clouds ================= */
const DK={lit:'#a9b2ee',mid:'#6f78c4',sh:'#2b3076',bot:'#1c2058'},dk=(x,y,w,h,s,o)=>cum(x,y,w,h,s,Object.assign({},DK,o));
const wash=(W,H,c,m)=>{g.save();g.globalCompositeOperation=m||'multiply';g.fillStyle=c;g.fillRect(0,0,W,H);g.restore()};
const hunt=(f,x,y,s,t,o)=>{o=o||{};g.save();g.translate(x,y);g.rotate(o.r||0);g.scale(s*(o.f||1),s);fOut(f,t,o.w||.8);g.restore()};
const bolt=(x,y,L,s,w,a)=>{const r=RR(s);g.save();g.globalCompositeOperation='lighter';const go=(X,Y,n,W0,d)=>{const p=[[X,Y]];for(let i=0;i<n;i++){X+=(r()-.5)*L*.13+d*L*.02;Y+=L/16*(.6+r()*.8);p.push([X,Y]);if(W0>w*.5&&r()<.24)go(X,Y,5+r()*4|0,W0*.45,r()<.5?-3:3)}for(const[k,c]of[[7,'rgba(120,130,255,.12)'],[3,'rgba(170,190,255,.4)'],[1,'#fff']]){g.beginPath();p.forEach((q,i)=>g[i?'lineTo':'moveTo'](q[0],q[1]));g.globalAlpha=a;ST(W0*k,c)}};go(x,y,16,w,0);g.restore()};
/* serpent far off: a dark body with a cold edge, no face to see but the eyes */
function serp(PT,L,HD,w,t,W,H,o){const m=g.getTransform(),s=m.a,A=document.createElement('canvas');A.width=W*s;A.height=H*s;const x=A.getContext('2d'),G=g;x.scale(s,s);g=x;try{zSerp(PT,L,HD,w,t,'art')}finally{g=G}
 const M=document.createElement('canvas');M.width=A.width;M.height=A.height;const y=M.getContext('2d');y.drawImage(A,0,0);y.globalCompositeOperation='source-in';y.fillStyle='#9fb4ff';y.fillRect(0,0,M.width,M.height);
 const n=x;n.setTransform(1,0,0,1,0,0);n.globalCompositeOperation='source-atop';const q=n.createLinearGradient(0,0,0,A.height*.6);q.addColorStop(0,'rgba(34,40,108,.72)');q.addColorStop(1,'rgba(18,20,70,.88)');n.fillStyle=q;n.fillRect(0,0,A.width,A.height);
 g.save();g.globalAlpha=o.a||.9;g.setTransform(1,0,0,1,0,0);g.globalAlpha=.55*(o.a||.9);g.drawImage(M,-.9*s,-1.4*s);g.globalAlpha=o.a||.9;g.drawImage(A,0,0);g.restore()}
function night(W,H,hy,mx,my,mr,t){g.fillStyle=LG(0,0,0,hy,[0,'#070a2a'],[.45,'#171c5c'],[.8,'#3d3d92'],[1,'#7a68b8']);g.fillRect(0,0,W,hy+2);const r=RR(31);for(let i=0;i<W*hy/520;i++){g.globalAlpha=.25+r()*.75;C(r()*W,r()*hy*.9,.3+r()*.8,'#dfe6ff')}g.globalAlpha=1;
 if(mr){glow(mx,my,mr*4.6,'150,170,255',.5);C(mx,my,mr,'#eef0ff');for(const[a,b,k]of[[-.3,-.2,.2],[.25,.3,.16],[.35,-.3,.1],[-.15,.42,.12]])C(mx+a*mr,my+b*mr,k*mr,'rgba(140,150,215,.38)')}}
const dsea=(W,H,hy,sx,t)=>{sea(0,hy,W,H-hy,sx,t,{c:[[0,'#7a72c0'],[.08,'#3f4596'],[.35,'#1f2a6e'],[.7,'#131a50'],[1,'#0a0f38']]});wash(W,H,'rgba(188,182,232,1)')};
/* rings of low cloud light under feet so people read in the dark */
const moon=(x,y,r)=>{glow(x,y,r*5,'150,170,255',.42);C(x,y,r,'#eef1ff');for(const[a,b,k]of[[-.3,-.2,.2],[.25,.3,.16],[.35,-.3,.1],[-.15,.42,.12]])C(x+a*r,y+b*r,k*r,'rgba(140,150,215,.38)')};
const lamp=(x,y,r)=>{glow(x,y,r,'150,190,255',.42);glow(x,y,r*.5,'220,235,255',.25)};
function deepW(W,H,t){const hy=H*.55,mx=W*.78,my=H*.2;night(W,H,hy,mx,my,0,t);cirrus(W*.35,H*.14,W*.6,4,.18,'#a9b4ff');
 dk(W*.2,H*.5,150,130,41,{a:.55});dk(W*.62,H*.48,170,110,42,{a:.5});
 serp(q=>[-W*.05+q*.92,H*.3+H*.155*Math.sin(q/205+.9)],1010,985,44,t,W,H,{a:.96});
 dsea(W,H,hy,W*.78,t);
 for(const[x,y,w,h,s]of[[W*.5,hy+6,130,58,3],[W*.9,hy+4,140,76,5],[W*.12,hy+8,150,90,8],[W*.3,hy+10,90,44,11]])dk(x,y,w,h,s);
 dk(W*.4,H*.42,86,40,44,{a:.85});dk(W*.86,H*.4,96,44,45,{a:.85});
 bolt(W*.56,H*.18,190,6,1.1,.95);glow(W*.56,H*.2,130,'150,160,255',.5);
 g.save();stone(slab(W*.23,H*.62,150,22,41,17),120,11);arch(W*.33,H*.612,.95);stone(slab(W*.2,H*.575,86,13,42),34,12);g.save();g.translate(W*.2,H*.572);g.rotate(-.05);shrine(0,0,.92);g.restore();falls(W*.3,H*.645,14,110,t,5);
 stone(slab(W*.5,H*.8,200,30,52,19),130,15,{pool:[[W*.43,H*.797,46,8]]});falls(W*.42,H*.836,20,140,t,7);falls(W*.58,H*.832,14,130,t,8);stone(slab(W*.9,H*.68,80,14,53),80,17);g.restore();
 dk(W*.2,H*.88,120,70,33);dk(W*.74,H*.92,120,70,35);
 /* moonlight on the stone */wash(W,H,LG(0,hy*.9,0,H,[0,'rgba(168,166,222,1)'],[1,'rgba(104,108,176,1)']));glow(W*.16,H*.3,W*.4,'130,140,230',.26);moon(W*.12,H*.16,34);dk(W*.07,H*.24,74,26,48,{a:.9});dk(W*.19,H*.2,40,14,49,{a:.8});
 wind([[W*1.05,H*.5],[W*.95,H*.44],[W*.86,H*.62],[W*.74,H*.58],[W*.62,H*.54],[W*.6,H*.68],[W*.44,H*.66],[W*.3,H*.64],[W*.2,H*.76],[W*-.05,H*.74]],15,t,{s:6,c:8,a:.85});
 hunt(hOrca,W*.74,H*.52,1.25,t,{f:-1,w:1});hunt(hHawk,W*.36,H*.34,1,t);hunt(hHawk,W*.47,H*.22,.62,t+400,{f:-1});hunt(hShark,W*.14,H*.5,1.15,t);hunt(hRay,W*.6,H*.74,.9,t,{f:-1});hunt(hRay,W*.68,H*.8,.72,t+500,{f:-1});
 hunt(hAngler,W*.31,H*.83,1.1,t);glow(W*.31+38,H*.83-66,60,'255,226,140',.5);hunt(hSquid,W*.9,H*.7,1,t,{f:-1});hunt(fJelly,W*.94,H*.36,1,t);bolt(W*.945,H*.37,80,9,.7,.8);
 lamp(W*.5,H*.79,95);pl('ab',W*.47,H*.8,1,{hair:HAIR[7],hs:1,ey:'6c'},1200);pl('kn',W*.55,H*.825,1,{hair:HAIR[1],hs:3,ey:'ws',wt:'sword'},900);hunt(hPuffer,W*.41,H*.79,.8,t);
 dk(W*.02,H*1.05,150,120,61,{n:200});dk(W*.27,H*1.1,120,80,63);dk(W*.97,H*1.05,150,120,65,{n:230});dk(W*.7,H*1.1,110,76,67);spark(40,0,H*.1,W,H*.85,12);
 {const q=RG(W*.5,H*.62,H*.42,W*.68,'rgba(4,6,30,0)','rgba(4,6,30,.42)');g.fillStyle=q;g.fillRect(0,0,W,H)}}
function deepP(W,H,t){const hy=H*.2;night(W,H,hy,W*.77,H*.075,0,t);dk(W*.2,hy-14,120,80,41,{a:.5});
 serp(q=>[-40+q*.95,H*.112+H*.042*Math.sin(q/88+.8)],500,482,24,t,W,H,{a:.97});dsea(W,H,hy,W*.77,t);
 for(const[x,y,w,h,s]of[[W*.12,hy+4,84,44,3],[W*.95,hy+4,80,52,5],[W*.52,hy+3,70,26,8]])dk(x,y,w,h,s);
 dk(W*.2,H*.44,110,44,81);stone(slab(W*.17,H*.335,104,30,82,17),46,83);arch(W*.14,H*.33,1.1);falls(W*.3,H*.362,14,86,t,3);dk(W*.92,H*.47,86,46,86);stone(slab(W*.93,H*.395,74,20,87,14),44,88);stone(slab(W*.95,H*.372,42,9,84),12,85);g.save();g.translate(W*.94,H*.37);g.rotate(.08);shrine(0,0,.85);g.restore();
 dk(W*.5,H*.79,190,80,91,{n:200});stone(slab(W*.5,H*.635,150,64,92,21),66,93,{pool:[[W*.7,H*.605,38,12]]});falls(W*.72,H*.722,22,120,t,6);falls(W*.24,H*.72,16,112,t,7);
 for(const[x,y,w,h,s]of[[W*.06,H*.665,44,30,96],[W*.95,H*.67,42,28,97],[W*.62,H*.82,70,30,98],[W*.2,H*.83,60,30,99]])dk(x,y,w,h,s);
 wash(W,H,LG(0,hy,0,H,[0,'rgba(176,172,226,1)'],[.6,'rgba(158,158,218,1)'],[1,'rgba(98,102,172,1)']));glow(W*.2,H*.08,W*.45,'130,140,230',.26);moon(W*.17,H*.05,22);dk(W*.13,H*.085,44,16,48,{a:.9});
 wind([[W*-.08,H*.52],[W*.1,H*.46],[W*.2,H*.54],[W*.38,H*.5],[W*.56,H*.46],[W*.6,H*.36],[W*.72,H*.32],[W*.84,H*.28],[W*.94,H*.27],[W*1.08,H*.25]],13,t,{s:4,c:6,a:.85});wind([[W*1.08,H*.78],[W*.94,H*.72],[W*.86,H*.84],[W*.7,H*.85],[W*.5,H*.86],[W*.44,H*.94],[W*.26,H*.91],[W*.12,H*.89],[W*.06,H*.96],[W*-.08,H*.94]],16,t,{s:8,c:6,a:.8});
 hunt(hOrca,W*.6,H*.475,.98,t,{f:-1,w:1});hunt(hHawk,W*.42,H*.34,.8,t);bolt(W*.62,H*.21,96,6,.8,.9);
 lamp(W*.5,H*.63,110);hunt(hAngler,W*.17,H*.655,.86,t);glow(W*.17+30,H*.655-51,46,'255,226,140',.55);hunt(hPuffer,W*.87,H*.66,.76,t,{f:-1});hunt(hStar,W*.53,H*.725,.7,t);
 pl('ab',W*.4,H*.645,-1,{hair:HAIR[7],hs:1,ey:'6c'},1200);pl('kn',W*.63,H*.685,1,{hair:HAIR[1],hs:3,ey:'ws',wt:'sword'},900);
 hunt(hShark,W*.68,H*.87,.95,t,{f:-1});hunt(hRay,W*.27,H*.92,.86,t);hunt(hRay,W*.12,H*.86,.64,t+500);hunt(fJelly,W*.9,H*.58,.56,t);
 dk(W*.04,H*1.04,96,80,101);dk(W*.95,H*1.05,110,90,102);dk(W*.5,H*1.07,90,60,103);spark(26,0,H*.12,W,H*.84,15);
 {const q=RG(W*.5,H*.6,W*.6,H*.62,'rgba(4,6,30,0)','rgba(4,6,30,.4)');g.fillStyle=q;g.fillRect(0,0,W,H)}}
/* ================= the whole map: in from below, deeper upwards ================= */
function plan(W,H,t){g.fillStyle=LG(0,0,0,H,[0,'#0b0f3a'],[.2,'#1b2468'],[.36,'#46489c'],[.5,'#a478b4'],[.6,'#e2a9a0'],[.7,'#7fb8d4'],[1,'#3f93c8']);g.fillRect(0,0,W,H);const r=RR(9);for(let i=0;i<620;i++){const Y=r()*H,u=Y/H;g.globalAlpha=.08+r()*.16;E(r()*W,Y,6+r()*26,.7+r(),0,u<.45?'#8f9cff':'#ffffff')}for(let i=0;i<110;i++){g.globalAlpha=.3+r()*.7;C(r()*W,r()*H*.3,.4+r()*.8,'#e4e9ff')}g.globalAlpha=1;
 const isl=(x,y,a,b,h,s,z)=>{const o=z===2?DK:z===1?{lit:'#ffe9dc',mid:'#eeb9c4',sh:'#8a78c0',bot:'#7a6cb8'}:{};cum(x,y+h+b*.7,a*1.25,b*1.5,s,o);const c=lay(a*2.6,b*2+h+60,()=>{g.translate(a*1.3,b+22);stone(slab(0,0,a,b,s,17),h,s+1);g.setTransform(1,0,0,1,0,0);if(z){g.globalCompositeOperation='source-atop';g.fillStyle=z===2?'rgba(44,48,128,.44)':'rgba(190,96,140,.28)';g.fillRect(0,0,9999,9999)}});g.drawImage(c,x-a*1.3,y-b-22,a*2.6,b*2+h+60);for(let i=0;i<3;i++)cum(x+(i-1)*a*.8,y+h+b*.95,a*.42,b*.7,s+20+i,o)};
 const I=[[.5,.915,96,23,30,1,0],[.22,.785,72,18,26,2,0],[.76,.76,80,20,28,3,0],[.5,.62,86,20,28,4,1],[.17,.53,58,14,24,5,1],[.82,.5,66,16,26,6,1],[.45,.385,74,18,28,7,2],[.8,.27,68,16,26,8,2],[.2,.24,62,15,24,9,2],[.52,.125,100,22,32,10,2]];
 const wd=(B,a,s)=>wind(B.map(p=>[p[0]*W,p[1]*H]),7.5,t,{a:a||.95,s:s,c:3,sp:8,n:9});
 wd([[.4,.89],[.3,.9],[.12,.86],[.2,.8]],1,3);wd([[.6,.89],[.74,.9],[.9,.84],[.78,.78]],1,4);wd([[.28,.77],[.36,.72],[.3,.67],[.46,.63]],1,5);wd([[.72,.74],[.66,.7],[.74,.65],[.56,.625]],1,6);wd([[.42,.605],[.3,.61],[.12,.6],[.17,.545]],1,7);wd([[.6,.605],[.7,.6],[.88,.58],[.83,.515]],1,8);wd([[.2,.515],[.24,.45],[.32,.45],[.4,.4]],.95,9);wd([[.78,.485],[.72,.43],[.62,.45],[.52,.4]],.95,10);wd([[.52,.37],[.62,.36],[.84,.35],[.8,.285]],.9,11);wd([[.38,.37],[.28,.36],[.12,.32],[.19,.255]],.9,12);wd([[.24,.225],[.26,.18],[.34,.18],[.42,.14]],.9,13);wd([[.78,.25],[.78,.2],[.68,.19],[.62,.145]],.9,14);
 serp(q=>[W*-.06+q*.98,H*.19+H*.032*Math.sin(q/70+.6)],470,455,15,t,W,H,{a:.8});
 for(const q of I.slice().sort((a,b)=>a[1]-b[1]))isl(q[0]*W,q[1]*H,q[2]*.78,q[3]*.8,q[4],q[5]*13,q[6]);
 shrine(W*.5,H*.908,.66);arch(W*.78,H*.756,.55);arch(W*.8,H*.497,.5,-1);g.save();g.translate(W*.64,H*.118);shrine(0,0,.6);g.restore();
 an('whale',W*.3,H*.7,.34,t,{w:.9});an('turtle',W*.2,H*.772,.36,t);an('dolphin',W*.88,H*.86,.34,t,{f:-1});an('manta',W*.13,H*.89,.3,t);for(const[x,y,k]of[[.62,.83,0],[.68,.842,1],[.65,.815,2]])an('angel',W*x,H*y,.26,t,{k});an('jelly',W*.52,H*.61,.26,t);an('horse',W*.17,H*.518,.26,t);an('shark',W*.6,H*.54,.36,t,{f:-1});
 hunt(hShark,W*.28,H*.415,.48,t);hunt(hHawk,W*.47,H*.385,.46,t);hunt(hRay,W*.66,H*.325,.48,t);hunt(hAngler,W*.8,H*.268,.46,t,{f:-1});hunt(hSquid,W*.19,H*.24,.44,t);hunt(hOrca,W*.4,H*.098,.58,t,{w:.9});hunt(fJelly,W*.88,H*.13,.4,t);bolt(W*.885,H*.14,40,9,.5,.9);
 spark(30,0,H*.05,W,H*.9,15);
 const lb=(x,y,a,b,c)=>{g.font='600 15px Mitr';const w=Math.max(g.measureText(a).width,(g.font='400 11.5px Mitr',g.measureText(b).width))+26;g.fillStyle=c;g.beginPath();g.roundRect(x-w/2,y-21,w,42,14);g.fill();ST(1.2,'rgba(255,255,255,.55)');g.textAlign='center';g.textBaseline='middle';g.fillStyle='#fff';g.font='600 15px Mitr';g.fillText(a,x,y-7.5);g.font='400 11.5px Mitr';g.fillText(b,x,y+10.5)};
 lb(W*.5,H*.968,'ลานแสง','สงบ สัตว์ไม่ตีก่อน','rgba(20,84,130,.86)');lb(W*.5,H*.472,'ลานสนธยา','เริ่มอันตราย บางตัวหวงถิ่น','rgba(120,54,110,.86)');lb(W*.5,H*.29,'ห้วงฟ้าลึก','นักล่าทุกตัว เงางูยักษ์พาดผ่าน','rgba(16,18,66,.9)')}
window.__sky={run:(c,s,f,a)=>{const x=c.getContext('2d'),G=g;g=x;g.setTransform(s,0,0,s,0,0);try{({wide,phone,card,deepW,deepP,plan})[f](...a)}finally{g=G}}}}
