import sys
P=sys.argv[1] if len(sys.argv)>1 else 'index.html'
s=open(P).read()
def rep(a,b,n=1):
    global s;c=s.count(a);assert c==n,(a[:70],c);s=s.replace(a,b)
rep("\n/* ===== v0.9.40 Lunar Frames (จักรกลจันทรา): emergency","\n"+open('tools/v0942.js').read()+"\n/* ===== v0.9.40 Lunar Frames (จักรกลจันทรา): emergency")
# front views: lift legs while walking
rep("for(const s of B){const x=s*7;SG(x,-48,s*8,-28,11,s>0?SD:SV);","for(const s of B){g.save();g.translate(0,-LFRL(s));const x=s*7;SG(x,-48,s*8,-28,11,s>0?SD:SV);")
rep("SPK(s*13,-27,s>0?0:3.14,4,1.4,GD)}","SPK(s*13,-27,s>0?0:3.14,4,1.4,GD);g.restore()}")
rep("for(const s of B){const c=s>0?OD:O;JT(s*13,-42,7,DK);","for(const s of B){g.save();g.translate(0,-LFRL(s));const c=s>0?OD:O;JT(s*13,-42,7,DK);")
rep("'#1c1c18')}\n","'#1c1c18');g.restore()}\n")
rep("for(const s of B){const c=s>0?YD:Y;SG(s*11,-48,","for(const s of B){g.save();g.translate(0,-LFRL(s));const c=s>0?YD:Y;SG(s*11,-48,")
rep("for(let i=0;i<5;i++)LS(s,'#14161a',.7,4+i*4,-2.6,4+i*4,0)}","for(let i=0;i<5;i++)LS(s,'#14161a',.7,4+i*4,-2.6,4+i*4,0);g.restore()}")
rep("for(const s of B){SG(s*5,-44,s*6,-26,6.6,s>0?KD:K);","for(const s of B){g.save();g.translate(0,-LFRL(s)*.5);SG(s*5,-44,s*6,-26,6.6,s>0?KD:K);")
rep("JET(s*6.5,0,.7)}","JET(s*6.5,0,.7);g.restore()}")
# drawing + state
rep("if(o.x==null)o.x=x;","if(o.x==null)o.x=x;o.__y=y;")
rep("g.save();g.translate(0,fy+bob);lfSide(M.k,o,t,f);g.restore();","lfDirUpd(M,o,t);g.save();g.translate(0,fy);lfBody(M.k,o,t,M,f);g.restore();")
rep("if(a<1050)RBF[M.k](t);else{g.globalAlpha*=Math.min(1,(a-1050)/200);lfSide(M.k,o,t,f)}","{if(a>250&&a<520){const q=Math.sin((a-250)/270*Math.PI);g.save();g.scale(1+.06*q,1-.1*q);RBF[M.k](t);g.restore()}else RBF[M.k](t);M.dir='front'}")
rep("M.aa=t+800;","M.aa=t+800;M.aat=t;")
rep("M.hp-=d;num(me.x,me.y-100,'-'+d,'#ffb070',.9);","M.hp-=d;M.hitT=t;num(me.x,me.y-100,'-'+d,'#ffb070',.9);")
rep("M.sh>t?1:0]:0,E&&","M.sh>t?1:0,M.act&&t-M.act.t0<700?M.act.i:M.aat&&t-M.aat<420?3:-1,M.act&&t-M.act.t0<700?(t-M.act.t0)|0:M.aat?(t-M.aat)|0:0]:0,E&&")
rep("o._lfk.sh=a[5]?t+500:0}","o._lfk.sh=a[5]?t+500:0;{const ai=+a[6];if(ai>=0&&ai<=3){const t0=t-(+a[7]||0);if(ai===3){if(!o._lfk.aat||Math.abs(o._lfk.aat-t0)>200)o._lfk.aat=t0}else if(!o._lfk.act||o._lfk.act.i!==ai||Math.abs(o._lfk.act.t0-t0)>200)o._lfk.act={i:ai,t0}}}}")
rep("const VER='0.9.41',NEWSD='11 ธ.ค.',NEWSN=28;","const VER='0.9.42',NEWSD='11 ธ.ค.',NEWSN=29;")
rep("ดรอปชิ้นส่วนจักรกลไว้ปลดล็อกจักรกลจันทรา'];","ดรอปชิ้นส่วนจักรกลไว้ปลดล็อกจักรกลจันทรา','🤖 จักรกลจันทราขยับเท่ขึ้น: เดินลงเห็นหน้าตรง เดินขึ้นเห็นด้านหลัง เดินซ้ายขวามีขาก้าวจริง ทุกสกิลมีท่าโจมตีของตัวเอง โดนตีตัวสั่น ยืนนิ่งมีไอน้ำพ่น'];")
open(P,'w').write(s);print('ok')
