"""v0.9.4: livelier flying — body bobs with the wing beat, legs dangle/trail back and sway, arms drift (no more stiff standing pose in the air)."""
import sys,os
D=os.path.dirname(os.path.abspath(__file__))
P=sys.argv[1] if len(sys.argv)>1 else os.path.join(D,'..','index.html')
s=open(P).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:100],s.count(a));s=s.replace(a,b)
# wing beat bob + remember the flying state for drawChar (also used by the dusk glow redraws in the same frame)
rep("const sit=!!o.sit,fy=sit?4:21+st.am*(2.6*Math.sin(t/820)+.8*Math.sin(t/1370+1.3)),ln=st.ln+(mv?0:.02*Math.sin(t/1100));",
    "const sit=!!o.sit,wb=Math.sin(t/(mv?150:330)+1.1),fy=sit?4:21+st.am*(2.6*Math.sin(t/820)+.8*Math.sin(t/1370+1.3))+(mv?2.4:1.6)*wb,ln=st.ln*1.5+(mv?.04*wb:.025*Math.sin(t/1100));if(!sit&&!o.dead){o.__flyT=t;o.__flyM=st.am<.8?1:0;o.__flyB=wb}")
# legs: dangle and trail back while flying; back arm drifts
rep("const mv=o.mv,ph=o.wk,bob=mv?Math.abs(Math.sin(ph))*2.5:Math.sin(t/420)*.8,sit=o.sit?7:0;\n if(o.sit){",
    "const mv=o.mv,ph=o.wk,fly=WFLY&&!o.sit&&!o.dead&&t-(o.__flyT||-1e9)<250,bob=fly?0:mv?Math.abs(Math.sin(ph))*2.5:Math.sin(t/420)*.8,sit=o.sit?7:0;\n if(fly){const fm=o.__flyM?1:0;[[-4,0],[3,1.7]].forEach(([x,p],i)=>{g.save();g.translate(x,-12);g.rotate(.12+fm*.42+.14*Math.sin(t/(fm?300:560)+p)+(i?.08:0));cP(-2.5,0,5,12,2);cF(J.lg,-2.5,0,2.5,12);g.translate(0,7);g.rotate(.22+fm*.18+.1*Math.sin(t/480+p));cP(-2.9,0,5.8,5,1.6);cF(J.bt,-2.9,0,2.9,5);g.restore()})}\n else if(o.sit){")
rep("g.save();g.translate(-8.4,-31);g.rotate(PZ&&PZ.arm!=null?PZ.arm:.12+(mv?Math.sin(ph)*.25:0));",
    "g.save();g.translate(-8.4,-31);g.rotate(PZ&&PZ.arm!=null?PZ.arm:fly?.3+(o.__flyM?.25:0)+.18*Math.sin(t/(o.__flyM?300:620)+.6):.12+(mv?Math.sin(ph)*.25:0));")
rep("const VER='0.9.3',NEWSD='5 ธ.ค.',NEWSN=1;","const VER='0.9.4',NEWSD='5 ธ.ค.',NEWSN=1;")
NEWS=["🪽 ตอนใส่ปีกบิน ตัวละครขยับเป็นธรรมชาติขึ้น: ตัวลอยขึ้นลงตามจังหวะกระพือปีก ขาห้อยแกว่งและเอนไปข้างหลังตอนบินไปข้างหน้า แขนแกว่งเบา ๆ"]
i=s.index("NEWS=[");j=s.index("'];",i)
s=s[:j]+"','"+"','".join(NEWS)+s[j:]
open(P,'w').write(s);print('ok')
