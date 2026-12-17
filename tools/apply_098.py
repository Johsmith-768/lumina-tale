"""v0.9.8: owner perf bar shows where each frame's time goes (logic / ground / objects / effects / UI / left for the GPU+browser)."""
import sys,os
D=os.path.dirname(os.path.abspath(__file__))
P=sys.argv[1] if len(sys.argv)>1 else os.path.join(D,'..','index.html')
s=open(P).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:100],s.count(a));s=s.replace(a,b)
rep("const PF={fr:0,ms:0,mx:0,lg:0,t0:0,ft:[],el:null,last:0};",
    "const PF={fr:0,ms:0,mx:0,lg:0,t0:0,ft:[],el:null,last:0,s:[0,0,0,0,0],p:0,ob:0};\nfunction pfm(i){if(!PERF)return;const n=performance.now();PF.s[i]+=n-PF.p;PF.p=n}")
rep("function draw(){const pt0=PERF?performance.now():0;try{draw0()}","function draw(){const pt0=PERF?performance.now():0;PF.p=pt0;try{draw0()}")
rep("g=main;if(PERF)perfFrame(performance.now()-pt0);requestAnimationFrame(draw)}","g=main;if(PERF){pfm(4);perfFrame(performance.now()-pt0)}requestAnimationFrame(draw)}")
rep("SPB=1;logic();","SPB=1;logic();pfm(0);")
rep("LK=lightK();EMQ.length=0;","pfm(1);if(PERF)PF.ob+=Ls.length;LK=lightK();EMQ.length=0;")
rep("g.shadowBlur=0}}tpOver(t,vis);","g.shadowBlur=0}}pfm(2);tpOver(t,vis);")
rep("try{emiPass(t)}catch(err){EMQ.length=0;drawErr(err,'emi')}lowHp(t);","try{emiPass(t)}catch(err){EMQ.length=0;drawErr(err,'emi')}lowHp(t);pfm(3);")
rep("${mem!=null?` · ${mem}MB`:''}`;\n PF.fr=PF.ms=PF.mx=PF.lg=0;PF.t0=t}",
    """${mem!=null?` · ${mem}MB`:''}`+(PF.fr?(()=>{const f=PF.fr,a=PF.s.map(v=>v/f),gpu=Math.max(0,1000/Math.max(fps,1)-avg),nm=['ลอจิก','พื้น','วัตถุ','เอฟเฟกต์','UI'];
  const sp=i=>`<span style="color:${c(a[i],3,6)}">${nm[i]} ${a[i].toFixed(1)}</span>`;return `\\n`+[0,1,2].map(sp).join(' · ')+` (${Math.round(PF.ob/f)} ชิ้น)\\n`+[3,4].map(sp).join(' · ')+` · <span style="color:${c(gpu,10,25)}">การ์ดจอ/อื่น ${gpu.toFixed(0)}</span> ms`})():'');
 PF.fr=PF.ms=PF.mx=PF.lg=0;PF.s.fill(0);PF.ob=0;PF.t0=t}""")
rep("const VER='0.9.7',NEWSD='5 ธ.ค.',NEWSN=1;","const VER='0.9.8',NEWSD='5 ธ.ค.',NEWSN=1;")
NEWS=["📊 (เจ้าของเกม) แถบวัดความลื่นแสดงเวลาที่ใช้แยกส่วน: ลอจิก พื้น วัตถุ เอฟเฟกต์ UI และเวลาที่เหลือของการ์ดจอ"]
i=s.index("NEWS=[");j=s.index("'];",i)
s=s[:j]+"','"+"','".join(NEWS)+s[j:]
open(P,'w').write(s);print('ok')
