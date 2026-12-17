"""v0.9.5: smooth flight. One continuous flap phase per player (speed and amplitude ease between hover and flying),
so wings/body/legs never jump when the character starts or stops moving; softer body bob."""
import sys,os
D=os.path.dirname(os.path.abspath(__file__))
P=sys.argv[1] if len(sys.argv)>1 else os.path.join(D,'..','index.html')
s=open(P).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:100],s.count(a));s=s.replace(a,b)
# flap parameters per wing: [period moving, period hover, amp moving, amp hover] (same numbers as each WNG.fl)
rep("function drawHeadNew(h,t){","""const WFP={seraph:[150,330,.42,.3],dragon:[200,460,.36,.24],luna:[110,260,.06,.06],astral:[220,480,.2,.14],phoenix:[150,330,.42,.3],prism:[150,330,.42,.3],frost:[150,330,.4,.28]};
/* v0.9.5: continuous flight state — k eases 0 (hover) → 1 (flying), the flap phase only ever moves forward */
function flyStep(st,k,mv,dt){const tg=mv?1:0,d=tg-st.k;st.k+=Math.sign(d)*Math.min(Math.abs(d),dt*2.6);const e=st.k*st.k*(3-2*st.k),p=WFP[k]||WFP.seraph;
 st.ph=((st.ph||0)+dt*1000*((1-e)/p[1]+e/p[0]))%(Math.PI*2000);st.e=e;st.fl=Math.sin(st.ph)*(p[3]+(p[2]-p[3])*e);st.bs=Math.sin(st.ph);return e}
function drawHeadNew(h,t){""")
rep("function wingPlayer(o,x,y,t,draw,hi){const k=WEV[o.ey],mv=!!o.mv,f=o.f||1,key=o.name||'?',st=WST[key]||(WST[key]={ln:0,am:1,lt:t}),dt=Math.min(.1,Math.max(0,(t-st.lt)/1000));st.lt=t;",
    "function wingPlayer(o,x,y,t,draw,hi){const k=WEV[o.ey],mv=!!o.mv,f=o.f||1,key=o.name||'?',st=WST[key]||(WST[key]={ln:0,am:1,lt:t,k:mv?1:0,ph:0}),dt=Math.min(.1,Math.max(0,(t-st.lt)/1000));st.lt=t;const fe=flyStep(st,k,mv,dt);")
rep("st.ln+=((mv?.1*f:0)-st.ln)*Math.min(1,dt*6);st.am+=((mv?.45:1)-st.am)*Math.min(1,dt*4);",
    "st.ln+=((mv?.1*f:0)-st.ln)*Math.min(1,dt*4);st.am+=((mv?.45:1)-st.am)*Math.min(1,dt*3);")
rep("const sit=!!o.sit,wb=Math.sin(t/(mv?150:330)+1.1),fy=sit?4:21+st.am*(2.6*Math.sin(t/820)+.8*Math.sin(t/1370+1.3))+(mv?2.4:1.6)*wb,ln=st.ln*1.5+(mv?.04*wb:.025*Math.sin(t/1100));if(!sit&&!o.dead){o.__flyT=t;o.__flyM=st.am<.8?1:0;o.__flyB=wb}",
    "const sit=!!o.sit,wb=Math.sin(st.ph-.9),fy=sit?4:21+st.am*(2.6*Math.sin(t/820)+.8*Math.sin(t/1370+1.3))+(1+.4*fe)*wb,ln=st.ln*1.4+.015*wb*fe+.02*(1-fe)*Math.sin(t/1100);if(!sit&&!o.dead){o.__flyT=t;o.__flyM=fe;o.__flyB=wb}")
rep("g.rotate(ln);g.translate(0,24);drawWings(k,{mv,f},t,hi);","g.rotate(ln);g.translate(0,24);drawWings(k,{mv,f,fl:st.fl,bs:st.bs},t,hi);")
# drawWings: use the continuous flap when given
rep("emiPush({k:'wing',w:k,o:{mv:o.mv,f:o.f}});const fl=W.fl(t,!!o.mv),","emiPush({k:'wing',w:k,o:{mv:o.mv,f:o.f,fl:o.fl,bs:o.bs}});const fl=o.fl!=null?o.fl:W.fl(t,!!o.mv),")
rep("beat=1-.08*Math.max(0,Math.sin(t/(o.mv?150:330)));","beat=1-.08*Math.max(0,o.bs!=null?o.bs:Math.sin(t/(o.mv?150:330)));")
# legs / arm: one period, amplitude eases with the flight blend
rep("if(fly){const fm=o.__flyM?1:0;[[-4,0],[3,1.7]].forEach(([x,p],i)=>{g.save();g.translate(x,-12);g.rotate(.12+fm*.42+.14*Math.sin(t/(fm?300:560)+p)+(i?.08:0));",
    "if(fly){const fm=+o.__flyM||0;[[-4,0],[3,1.7]].forEach(([x,p],i)=>{g.save();g.translate(x,-12);g.rotate(.12+fm*.4+(.1+.03*fm)*Math.sin(t/520+p)+(i?.08:0));")
rep("g.rotate(.22+fm*.18+.1*Math.sin(t/480+p));","g.rotate(.22+fm*.16+.08*Math.sin(t/520+p-.7));")
rep("fly?.3+(o.__flyM?.25:0)+.18*Math.sin(t/(o.__flyM?300:620)+.6)","fly?.3+.22*(+o.__flyM||0)+.14*Math.sin(t/600+.6)")
rep("const VER='0.9.4',NEWSD='5 ธ.ค.',NEWSN=1;","const VER='0.9.5',NEWSD='5 ธ.ค.',NEWSN=1;")
NEWS=["🪽 บินนุ่มขึ้น: ตอนเริ่มบินหรือหยุด ปีกจะค่อย ๆ เร่งหรือชะลอจังหวะ ไม่กระตุก ตัวลอยขึ้นลงเบาลง ขาและแขนแกว่งช้า ๆ ต่อเนื่อง"]
i=s.index("NEWS=[");j=s.index("'];",i)
s=s[:j]+"','"+"','".join(NEWS)+s[j:]
open(P,'w').write(s);print('ok')
