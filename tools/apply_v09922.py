import sys
sys.path.insert(0,'tools')
from srcpatch import rep,done
# art rule (HANDOFF, Standing decisions): one thin black line round the outside, no black lines between the parts
# 1. item icons
rep("function drawIcon(I,id,S){","""/* outer line made from the solid parts of what is on the canvas (alpha^8, so glows get no line); goes under the picture. w = width in drawing units (v0.9.9922) */
function edgeUnder(src,w,col){const m=g.getTransform(),r=Math.max(.9,w*Math.hypot(m.a,m.b)),n=Math.max(10,Math.ceil(r*5)),c=document.createElement('canvas');c.width=src.width;c.height=src.height;const x=c.getContext('2d');x.drawImage(src,0,0);x.globalCompositeOperation='destination-in';for(let i=0;i<7;i++)x.drawImage(src,0,0);
 const b=document.createElement('canvas');b.width=c.width;b.height=c.height;const y=b.getContext('2d');y.drawImage(c,0,0);y.globalCompositeOperation='source-in';y.fillStyle=col||'#0a0c1a';y.fillRect(0,0,b.width,b.height);return{solid:c,put(){g.save();g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.globalCompositeOperation='destination-over';for(let i=0;i<n;i++){const a=i/n*6.2832;g.drawImage(b,Math.cos(a)*r,Math.sin(a)*r)}g.restore()}}}
/* icons: solid parts first, then the drawing again with every dark outline at 30% (thin lone lines stay), then the outer line */
function icOut(fn){const G=g,M=G.getTransform(),a=document.createElement('canvas');a.width=G.canvas.width;a.height=G.canvas.height;const x=a.getContext('2d');x.setTransform(M);x.lineCap=x.lineJoin='round';g=x;try{fn()}finally{g=G}
 const E=edgeUnder(a,.8),Q=CanvasRenderingContext2D.prototype;G.save();G.setTransform(1,0,0,1,0,0);G.drawImage(E.solid,0,0);G.restore();let fl=0;G.beginPath=function(){fl=0;Q.beginPath.call(this)};G.fill=function(...q){fl=1;Q.fill.apply(this,q)};G.stroke=function(...q){if(!fDk(this.strokeStyle)||(!fl&&this.lineWidth<=2.2))return Q.stroke.apply(this,q);const o=this.globalAlpha,l=this.lineWidth;this.globalAlpha=o*.3;this.lineWidth=l*.7;Q.stroke.apply(this,q);this.globalAlpha=o;this.lineWidth=l};
 G.save();try{fn()}finally{delete G.stroke;delete G.fill;delete G.beginPath;G.restore()}G.setTransform(M);E.put()}
const ICRAW={card:1,skin:1};
function drawIcon(I,id,S){""")
rep("try{if(isSig(id)&&!WSP[id])","const BD=()=>{g.save();const M0=g.getTransform();try{if(isSig(id)&&!WSP[id])")
rep("g.fillStyle=col;el(0,0,10,10)}}\n g.setTransform(S,0,0,S,0,0);g.lineCap='round';","g.fillStyle=col;el(0,0,10,10)}}g.setTransform(M0);g.restore()};if(ICRAW[I.ic])BD();else icOut(BD);\n g.setTransform(S,0,0,S,0,0);g.lineCap='round';")
# 2. characters and NPC: inner lines lighter, edge black and thinner
rep("vMix(vMix(c,'#000000',.52),'#4a1f4e',.3)","vMix(vMix(c,'#000000',.24),'#4a1f4e',.16)")
rep("this.strokeStyle='rgba(74,42,66,.85)'","this.strokeStyle='rgba(74,42,66,.34)'")
rep("b.fillStyle='#2e1830'","b.fillStyle='#0a0c1a'")
rep("const r=Math.max(.9,S<4?1.1*S:4.4+(S-4)*.55)","const r=Math.max(.9,S<4?.85*S:3.4+(S-4)*.55)")
# 3. wings without an outer line
rep("function wingFrame(k,W,t,far,ks){","const WNED={mxjet:1,mxsun:1,w6d:1,w6e:1,w6f:1};/* these have dark plates of their own */\nfunction wingEdge(k){if(!WNED[k])edgeUnder(g.canvas,.65).put()}\nfunction wingFrame(k,W,t,far,ks){")
rep("150,190,-34,-112,()=>W.draw(tf,far))}","150,190,-34,-112,()=>{W.draw(tf,far);wingEdge(k)})}")
# 4. iron shield: a heart instead of the red cross
rep("g.fillStyle='#c8343a';g.fillRect(-1.6,-11,3.2,22);g.fillRect(-7,-4.6,14,3.2);g.restore();","g.beginPath();g.moveTo(0,5.6);g.bezierCurveTo(-8.2,-.6,-4.6,-6.6,0,-2.9);g.bezierCurveTo(4.6,-6.6,8.2,-.6,0,5.6);g.closePath();const hg=g.createLinearGradient(-4,-5,4,6);hg.addColorStop(0,'#ff8a96');hg.addColorStop(.5,'#dc3a4c');hg.addColorStop(1,'#962038');g.fillStyle=hg;g.fill();g.fillStyle='rgba(255,255,255,.6)';g.beginPath();g.ellipse(-2.5,-2,1.1,.8,-.6,0,7);g.fill();g.restore();")
rep("VER='0.9.9921',NEWSD='25 ธ.ค.',NEWSN=188;","VER='0.9.9922',NEWSD='25 ธ.ค.',NEWSN=189;")
rep("และป้ายเขตปลอดภัยไม่โดนบัง'];","และป้ายเขตปลอดภัยไม่โดนบัง','🎨 ลายเส้นใหม่ทั้งเกม: ไอคอนไอเทม ตัวละคร NPC และปีก มีเส้นดำบางเฉพาะขอบนอก ข้างในนุ่มและมีมิติขึ้น · โล่เหล็กเปลี่ยนเป็นลายหัวใจ'];")
done()
