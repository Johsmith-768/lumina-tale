"""v0.9.6: cheaper dusk wing glow. Characters with +7 or better gear (their body is redrawn on top anyway) use the direct glow path;
others cut the body out at half resolution; on a struggling device (DRS<.75) the wing glow is skipped."""
import sys,os
D=os.path.dirname(os.path.abspath(__file__))
P=sys.argv[1] if len(sys.argv)>1 else os.path.join(D,'..','index.html')
s=open(P).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:100],s.count(a));s=s.replace(a,b)
rep("if(e.k==='wing'){let b=null;for(let j=ei+1;j<EMQ.length&&j<ei+4;j++)if(EMQ[j].k==='body'){b=EMQ[j];break}else if(EMQ[j].k==='wing')break;emiWing(e,b,L,t)}",
    "if(e.k==='wing'){if(DRS<.75)continue;let b=null;for(let j=ei+1;j<EMQ.length&&j<ei+4;j++)if(EMQ[j].k==='body'){b=EMQ[j];break}else if(EMQ[j].k==='wing')break;\n   const bo=b&&b.o,blv=bo?Math.max(bo.wr|0,bo.ar|0,bo.hrf|0,+String(bo.sd||'').slice(1)||0):0;\n   if(blv>=7&&!bo.dead&&!(bo.sit&&bo.vd)){const c=WGC[e.w]||hsl2((t/9)%360,1,.65);g.globalAlpha=.22*L;g.drawImage(emiSpr(c),-72,-122,144,134);g.globalAlpha=.28*L;drawWings(e.w,e.o,t,false)}else emiWing(e,b,L,t)}")
# half resolution layer for the cut-out path
rep("x0=Math.floor(x0);y0=Math.floor(y0);const w=Math.ceil(x1-x0),h=Math.ceil(y1-y0);if(w<2||h<2||w>2400||h>2400)return;",
    "x0=Math.floor(x0);y0=Math.floor(y0);const RS=.5,w=Math.ceil((x1-x0)*RS),h=Math.ceil((y1-y0)*RS);if(w<2||h<2||w>1600||h>1600)return;")
rep("q.setTransform(M.a,M.b,M.c,M.d,M.e-x0,M.f-y0);\n g=q;","q.setTransform(M.a*RS,M.b*RS,M.c*RS,M.d*RS,(M.e-x0)*RS,(M.f-y0)*RS);\n g=q;")
rep("r.setTransform(b.M.a,b.M.b,b.M.c,b.M.d,b.M.e-x0,b.M.f-y0);","r.setTransform(b.M.a*RS,b.M.b*RS,b.M.c*RS,b.M.d*RS,(b.M.e-x0)*RS,(b.M.f-y0)*RS);")
rep("g.drawImage(A,0,0,w,h,x0,y0,w,h);g.restore()}","g.drawImage(A,0,0,w,h,x0,y0,w/RS,h/RS);g.restore()}")
rep("const VER='0.9.5',NEWSD='5 ธ.ค.',NEWSN=1;","const VER='0.9.6',NEWSD='5 ธ.ค.',NEWSN=1;")
NEWS=["⚡ ลดภาระเครื่องตอนพลบค่ำ/แมพมืดเมื่อใส่ปีก: แสงปีกวาดเบาลง และถ้าเครื่องเริ่มหน่วงจะปิดแสงปีกให้อัตโนมัติ"]
i=s.index("NEWS=[");j=s.index("'];",i)
s=s[:j]+"','"+"','".join(NEWS)+s[j:]
open(P,'w').write(s);print('ok')
