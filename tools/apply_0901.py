"""v0.9.1: dusk/dark glow of wings no longer paints over the character (wing glow is cut out by the body silhouette)."""
import sys,os
D=os.path.dirname(os.path.abspath(__file__))
P=sys.argv[1] if len(sys.argv)>1 else os.path.join(D,'..','index.html')
s=open(P).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:100],s.count(a));s=s.replace(a,b)
rep("""function emiPass(t){if(!EMQ.length)return;const L=LK;g.save();EMIN=1;try{
 for(const e of EMQ){if(!(e.A>.98))continue;g.setTransform(e.M);g.globalCompositeOperation='lighter';g.shadowBlur=0;
  if(e.k==='wing'){const c=WGC[e.w]||hsl2((t/9)%360,1,.65);g.globalAlpha=.22*L;g.drawImage(emiSpr(c),-72,-122,144,134);g.globalAlpha=.28*L;drawWings(e.w,e.o,t,false)}""",
"""/* wing glow is drawn into a small layer, the owner's body silhouette is cut out of it, then the layer is added: wings stay behind the character */
const EWC=[null,null];
function emiWing(e,b,L,t){const M=e.M,c=WGC[e.w]||hsl2((t/9)%360,1,.65);let x0=1e9,y0=1e9,x1=-1e9,y1=-1e9;for(const[x,y]of[[-92,-140],[92,-140],[-92,22],[92,22]]){const X=M.a*x+M.c*y+M.e,Y=M.b*x+M.d*y+M.f;x0=Math.min(x0,X);y0=Math.min(y0,Y);x1=Math.max(x1,X);y1=Math.max(y1,Y)}
 x0=Math.floor(x0);y0=Math.floor(y0);const w=Math.ceil(x1-x0),h=Math.ceil(y1-y0);if(w<2||h<2||w>2400||h>2400)return;
 for(let i=0;i<2;i++){const cv=EWC[i]||(EWC[i]=document.createElement('canvas'));if(cv.width<w||cv.height<h){cv.width=Math.max(cv.width,w);cv.height=Math.max(cv.height,h)}}
 const A=EWC[0],q=A.getContext('2d'),og=g;q.setTransform(1,0,0,1,0,0);q.clearRect(0,0,w,h);q.globalCompositeOperation='lighter';q.setTransform(M.a,M.b,M.c,M.d,M.e-x0,M.f-y0);
 g=q;try{q.globalAlpha=.22*L;q.drawImage(emiSpr(c),-72,-122,144,134);q.globalAlpha=.28*L;drawWings(e.w,e.o,t,false)}finally{g=og}
 if(b&&!(b.o&&b.o.dead)){const B=EWC[1],r=B.getContext('2d');r.setTransform(1,0,0,1,0,0);r.clearRect(0,0,w,h);r.globalCompositeOperation='source-over';r.globalAlpha=1;r.setTransform(b.M.a,b.M.b,b.M.c,b.M.d,b.M.e-x0,b.M.f-y0);
  const ns=NOSH,wf=WFLY;g=r;NOSH=1;WFLY=1;try{drawChar(b.c,b.o,t)}catch(err){}finally{g=og;NOSH=ns;WFLY=wf}
  q.setTransform(1,0,0,1,0,0);q.globalAlpha=1;q.globalCompositeOperation='destination-out';q.drawImage(B,0,0,w,h,0,0,w,h)}
 g.save();g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.globalCompositeOperation='lighter';g.drawImage(A,0,0,w,h,x0,y0,w,h);g.restore()}
function emiPass(t){if(!EMQ.length)return;const L=LK;g.save();EMIN=1;try{
 for(let ei=0;ei<EMQ.length;ei++){const e=EMQ[ei];if(!(e.A>.98))continue;g.setTransform(e.M);g.globalCompositeOperation='lighter';g.shadowBlur=0;
  if(e.k==='wing'){let b=null;for(let j=ei+1;j<EMQ.length&&j<ei+4;j++)if(EMQ[j].k==='body'){b=EMQ[j];break}else if(EMQ[j].k==='wing')break;emiWing(e,b,L,t)}""")
rep("const VER='0.9.0',NEWSD='4 ธ.ค.',NEWSN=5;","const VER='0.9.1',NEWSD='4 ธ.ค.',NEWSN=1;")
NEWS=["🛠️ แก้ปีกเรืองแสงทับตัวละครตอนพลบค่ำและในแมพมืด ปีกอยู่ข้างหลังตัวเหมือนเดิมแล้ว"]
i=s.index("NEWS=[");j=s.index("'];",i)
s=s[:j]+"','"+"','".join(NEWS)+s[j:]
open(P,'w').write(s);print('ok')
