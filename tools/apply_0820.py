P='/home/claude/work/proj/'
s=open(P+'index.html').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:100],s.count(a));s=s.replace(a,b)
# ground auras (refine +7..+10, 3rd-class glow) stay on the ground while the body floats
rep("if(o.ar>=7&&!o.dead)groundAura(o.ar,t);if(t3&&!o.dead){","if(o.ar>=7&&!o.dead&&!WFLY)groundAura(o.ar,t);if(t3&&!o.dead&&!WFLY){")
rep("const WEV={ws:'seraph'","let WFLY=0;const WEV={ws:'seraph'")
rep("const sit=!!o.sit,fy=sit?3:13+st.am*(2.6*Math.sin(t/820)+.8*Math.sin(t/1370+1.3)),ln=st.ln+(mv?0:.02*Math.sin(t/1100));\n g.save();g.translate(x,y);const ss=1-(fy-13)*.03;g.fillStyle='rgba(0,0,0,.15)';g.beginPath();g.ellipse(0,0,11*ss,3.8*ss,0,0,7);g.fill();",
    "const sit=!!o.sit,fy=sit?4:21+st.am*(2.6*Math.sin(t/820)+.8*Math.sin(t/1370+1.3)),ln=st.ln+(mv?0:.02*Math.sin(t/1100));\n g.save();g.translate(x,y);const ss=1-(fy-21)*.03;g.fillStyle='rgba(0,0,0,.13)';g.beginPath();g.ellipse(0,0,10*ss,3.4*ss,0,0,7);g.fill();if(!o.dead){if(o.ar>=7)groundAura(o.ar,t);if(CLS[o.c]&&CLS[o.c].t3){const J=CJ[o.c]||CJ.nv;g.save();g.globalAlpha=.22+.12*Math.sin(t/300);g.fillStyle=J.tr;el(0,0,22,8);g.restore()}}")
rep("const ns=NOSH;NOSH=1;try{draw()}finally{NOSH=ns;o.mv=om;o.wk=ow;o.__ln=0}","const ns=NOSH,wf=WFLY;NOSH=1;WFLY=1;try{draw()}finally{NOSH=ns;WFLY=wf;o.mv=om;o.wk=ow;o.__ln=0}")
rep("label(o.name,x,y+18,","label(o.name,x,y+18+(o.__fy||0),")
rep("g.fillRect(x-19,y+22,38,5);g.fillStyle=hp<.3?'#ff5a4a':'#5fe36a';g.fillRect(x-18,y+23,36*hp,3);","g.fillRect(x-19,y+22+(o.__fy||0),38,5);g.fillStyle=hp<.3?'#ff5a4a':'#5fe36a';g.fillRect(x-18,y+23+(o.__fy||0),36*hp,3);")
rep("o.__ln=ln;g.translate(-x,-y);","o.__ln=ln;o.__fy=fy;g.translate(-x,-y);")
rep("o.wk=ow;o.__ln=0}","o.wk=ow;o.__ln=0;o.__fy=0}")
rep("const VER='0.8.19',NEWSD='4 ธ.ค.',NEWSN=1;","const VER='0.8.20',NEWSD='4 ธ.ค.',NEWSN=1;")
NEWS=["ปีก: ตัวละครลอยสูงขึ้นอีกนิด · วงออร่าตีบวก +7 ขึ้นไป แสงอาชีพขั้น 3 ป้ายชื่อและหลอด HP อยู่ที่พื้นแล้ว ไม่ลอยตามตัว"]
i=s.index("NEWS=[");j=s.index("'];",i)
s=s[:j]+"','"+"','".join(NEWS)+s[j:]
open(P+'index.html','w').write(s);print('applied')
