P='/home/claude/work/proj/'
s=open(P+'index.html').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:100],s.count(a));s=s.replace(a,b)
rep("function cShield(sd,c,o,t){",open(P+'tools/v0826.js').read()+"function cShield(sd,c,o,t){")
rep("if(c==='as'||c==='gx')cMaskAs(c,J);drawHead(o.hv,t)}","if(c==='as'||c==='gx')cMaskAs(c,J);hatGlowOn(o.hrf|0,t);drawHead(o.hv,t);glowOff();hatSparks(o.hrf|0,t)}")
rep(" g.translate(0,sit-bob);\n cBack(c,o,t);"," g.translate(0,sit-bob);\n if(o.hv&&!o.dead&&o.hrf>=10)hatHalo(o.hrf|0,t);\n cBack(c,o,t);")
i=s.index('function cShield(');j=s.index('\nfunction',i+5)
seg=s[i:j];assert seg.endswith("\n g.restore()}");seg=seg[:-len(" g.restore()}")]+" glowOff();shSheen(r,t);shSparks(r,t)\n g.restore()}";s=s[:i]+seg+s[j:]
# presence + draw objects
rep("hv:lookHv(me),ey:lookEv(me),mo:lookMv(me),sd:shOf(me),we:","hv:lookHv(me),hrf:hrfOf(me),ey:lookEv(me),mo:lookMv(me),sd:shOf(me),we:")
rep("wr:cl(p.wr|0,0,10),sd:typeof p.sd==='string'","wr:cl(p.wr|0,0,10),hrf:cl(p.hrf|0,0,10),sd:typeof p.sd==='string'")
rep("wr:(wep(b)||{}).r|0,sd:shOf(b),","wr:(wep(b)||{}).r|0,hrf:hrfOf(b),sd:shOf(b),")
rep("wr:(wep(me)||{}).r|0,sd:shOf(me),","wr:(wep(me)||{}).r|0,hrf:hrfOf(me),sd:shOf(me),",n=s.count("wr:(wep(me)||{}).r|0,sd:shOf(me),"))
rep("wr:w?w.r|0:0,sd:shOf(s),","wr:w?w.r|0:0,hrf:hrfOf(s),sd:shOf(s),")
rep("const VER='0.8.25',NEWSD='4 ธ.ค.',NEWSN=1;","const VER='0.8.26',NEWSD='4 ธ.ค.',NEWSN=2;")
NEWS=["👑 หมวกตีบวก +7~+9 เรืองแสงตามขั้น · +10 มีรัศมีรุ้งกระจายจากหลังหัว + ประกายระยิบระยับ","🛡️ โล่ตีบวกแสดงผลเหมือนอาวุธ · +9 แสงวาววิ่งผ่าน · +10 แสงรุ้ง + ประกายหมุนรอบโล่"]
i=s.index("NEWS=[");j=s.index("'];",i)
s=s[:j]+"','"+"','".join(NEWS)+s[j:]
open(P+'index.html','w').write(s);print('applied')
