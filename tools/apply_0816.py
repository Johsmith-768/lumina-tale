import re
P='/home/claude/work/proj/';F=P+'mockups/fx/'
s=open(P+'index.html').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:90],s.count(a));s=s.replace(a,b)
js=open(F+'mage.js').read()+open(F+'knight.js').read()
# strip test-only toggles
for a,b in [("if(window.__VK!==.5&&vList.length<=28&&vPerf<30){","if(vList.length<=28&&vPerf<30){"),("k=(window.__VK||(DPR>=1.5?(vPerf>24?.4:.5):.75))","k=(DPR>=1.5?(vPerf>24?.4:.5):.75)"),("if(window.__OFF&&__OFF[e.f])continue;","")]:
    assert js.count(a)==1,a;js=js.replace(a,b)
assert 'window.__' not in js
js=js.replace('/* ===== VFX kit (v0.9 mage effects)','/* ===== VFX kit (v0.8.16: mage + knight skill effects)')
rep("function addFx(k,x,y,x2,y2,d,extra){",js+"\nfunction addFx(k,x,y,x2,y2,d,extra){")
rep("\n if(k==='sw'&&(c&2)&&dmg>0){","\n if(MFX[k]){vQual=GFX===0?0:Math.min((o||GFX<2||CROWD)?1:2,vPerf>40?0:vPerf>24?1:2);let r=null;try{r=MFX[k](x1,y1,x2,y2,c,t)}finally{vQual=2}if(r!=null)shownum(r)}\n else if(k==='sw'&&(c&2)&&dmg>0){")
rep("for(let i=fxs.length-1;i>=0;i--){const e=fxs[i],p=(t-e.t0)/e.d;if(p>=1){fxs.splice(i,1);continue}if(p<0)continue;","vTick(t);for(let i=fxs.length-1;i>=0;i--){const e=fxs[i],p=(t-e.t0)/e.d;if(p>=1){fxs.splice(i,1);continue}if(p<0)continue;")
rep("  else if(e.k==='zap')zap(e.x,e.y,1-p);","  else if(e.k==='vfx')vList.push(e,p);\n  else if(e.k==='zap')zap(e.x,e.y,1-p);")
rep("\n ambient(t,x0,x1,y0,y1);","\n vDrawLayer(t);ambient(t,x0,x1,y0,y1);")
rep("for(const e of fxs)if(e.k==='zap'||e.k==='fire'||e.k==='ring')hole(e.x,e.y,120,.6);","for(const e of fxs)if(e.k==='zap'||e.k==='fire'||e.k==='ring'||(e.k==='vfx'&&VLIT[e.f]&&now()>=e.t0))hole(e.x,e.y,e.f==='circle'||e.f==='boom'?160:120,.6);")
rep("const VCIRC=new Map();","const VCIRC=new Map(),VLIT={boom:1,lbolt:1,pillar:1,glow:1,circle:1,trail:1};")
rep("const VER='0.8.15',NEWSD='3 ธ.ค.',NEWSN=4;","const VER='0.8.16',NEWSD='3 ธ.ค.',NEWSN=3;")
NEWS=["✨ เอฟเฟกต์สกิลใหม่! สายนักเวท: ศรเพลิงหางไฟ ศรน้ำแข็งหอกคริสตัล สายฟ้าแตกกิ่ง บอลเพลิงระเบิดโดมไฟ พายุหิมะ ฝนอุกกาบาต หินเพลิงโลกันตร์จอสั่น",
 "⚔️ สายอัศวิน: รอยดาบโค้งแสงทอง หอกแสงแทงทะลุ ดาบระเบิดเพลิงเสาไฟรอบตัว โล่โดมทอง เร่งดาบลมหมุน ระเบิดอัคคีวงเวทสองชั้น",
 "เอฟเฟกต์ปรับรายละเอียดเองตามความเร็วเครื่อง · สกิลของผู้เล่นอื่นแสดงแบบเบากว่าของเรา เพื่อไม่ให้เกมกระตุก"]
i=s.index("NEWS=[");j=s.index("'];",i)
s=s[:j]+"','"+"','".join(NEWS)+s[j:]
open(P+'index.html','w').write(s);print('applied')
