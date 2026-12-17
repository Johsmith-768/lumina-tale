"""v0.9.9: draw wings and the refine smith NPC from cached animation frames (they were drawn feather by feather every frame —
the biggest cost on phones per the v0.9.8 perf bar)."""
import sys,os
D=os.path.dirname(os.path.abspath(__file__))
P=sys.argv[1] if len(sys.argv)>1 else os.path.join(D,'..','index.html')
s=open(P).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:100],s.count(a));s=s.replace(a,b)
rep("function drawWings(k,o,t,hi){","""/* v0.9.9 frame cache: key → canvas drawn once at a resolution bucket; ~24 MB cap, oldest out first; at most 2 builds per frame */
const SFC=new Map();let SFCB=2,SFCPX=0;
function sfcKs(){const M=g.getTransform();return Math.max(1,Math.min(2.5,Math.ceil(Math.hypot(M.a,M.b)*2)/2))}
function sfcGet(key,ks,W,H,X0,Y0,draw){const k=key+'@'+ks;let c=SFC.get(k);if(c)return c;if(SFCB<=0)return null;SFCB--;c=document.createElement('canvas');c.width=Math.ceil(W*ks);c.height=Math.ceil(H*ks);const q=c.getContext('2d'),og=g;g=q;q.setTransform(ks,0,0,ks,-X0*ks,-Y0*ks);try{draw()}catch(e){}finally{g=og}
 SFC.set(k,c);SFCPX+=c.width*c.height;while(SFCPX>6e6&&SFC.size>1){const[k0,c0]=SFC.entries().next().value;SFCPX-=c0.width*c0.height;SFC.delete(k0)}return c}
const WNF=6,WPER=1885;
function wingFrame(k,W,t,far,ks){const fr=W.st?0:Math.floor((((t%WPER)+WPER)%WPER)/WPER*WNF),tf=fr*WPER/WNF;return sfcGet(`w${k}${far?1:0}${fr}`,ks,150,190,-34,-112,()=>W.draw(tf,far))}
function drawWings(k,o,t,hi){""")
# hi path: use the cached frame as the glow source
rep("q.rotate(rot);const G=g;g=q;try{W.draw(t,far)}finally{g=G}","q.rotate(rot);const sc=wingFrame(k,W,t,far,Math.min(2.5,ks));if(sc)q.drawImage(sc,-34,-112,150,190);else{const G=g;g=q;try{W.draw(t,far)}finally{g=G}}")
rep("else{g.save();g.translate(side*3,-30);g.scale(side*sx,sy);g.rotate(rot);W.draw(t,far);g.restore()}}}",
    "else{g.save();g.translate(side*3,-30);g.scale(side*sx,sy);g.rotate(rot);const sc=wingFrame(k,W,t,far,sfcKs());if(sc)g.drawImage(sc,-34,-112,150,190);else W.draw(t,far);g.restore()}}}")
rep("const WEV={ws:'seraph',wd:'dragon',","WNG.dragon.st=1;const WEV={ws:'seraph',wd:'dragon',")
# refine smith: hammering loop (1400 ms) in 14 cached frames
rep("if(n.k==='refine')drawChar(n.c,{f:-1,wk:t/300,mv:false,hair:n.hair,hs:n.hs|0,atkA:Math.floor(t/1400)*1400},t);",
    "if(n.k==='refine'){const fr=Math.floor((t%1400)/100),tf=1400000+fr*100,sc=sfcGet('nref'+fr+n.c+n.hair,sfcKs(),120,130,-60,-112,()=>drawChar(n.c,{f:-1,wk:tf/300,mv:false,hair:n.hair,hs:n.hs|0,atkA:1400000},tf));if(sc)g.drawImage(sc,-60,-112,120,130);else drawChar(n.c,{f:-1,wk:t/300,mv:false,hair:n.hair,hs:n.hs|0,atkA:Math.floor(t/1400)*1400},t)}")
# event snow: frost baked into the grass pattern instead of an extra full-screen layer every frame
rep("g.fillStyle=grass;const ax=Math.max(0,x0)","g.fillStyle=xmSnowOn()?xmPatX():grass;const ax=Math.max(0,x0)")
rep("g.fillStyle='rgba(236,244,255,.34)';g.fillRect(x0,y0,x1-x0,y1-y0);const C=110","const C=110")
rep("function xmGround(t){","let PATX=null;function xmPatX(){if(PATX)return PATX;const c=document.createElement('canvas');c.width=c.height=256;const q=c.getContext('2d');q.fillStyle=PAT.field;q.fillRect(0,0,256,256);q.fillStyle='rgba(236,244,255,.34)';q.fillRect(0,0,256,256);return PATX=q.createPattern(c,'repeat')}\nfunction xmGround(t){")
rep("SPB=1;logic();pfm(0);","SPB=1;SFCB=2;logic();pfm(0);")
rep("const VER='0.9.8',NEWSD='5 ธ.ค.',NEWSN=1;","const VER='0.9.9',NEWSD='5 ธ.ค.',NEWSN=1;")
NEWS=["⚡ เกมลื่นขึ้นตอนใส่ปีก: ปีกและช่างตีบวกวาดจากภาพที่เตรียมไว้แทนการวาดขนนกใหม่ทุกเฟรม"]
i=s.index("NEWS=[");j=s.index("'];",i)
s=s[:j]+"','"+"','".join(NEWS)+s[j:]
open(P,'w').write(s);print('ok')
