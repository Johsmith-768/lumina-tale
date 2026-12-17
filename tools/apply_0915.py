"""v0.9.15: new base EXP curve. Levels 1–20 unchanged; from Lv 20 the bar follows checkpoints (log-interpolated) built so a level takes
about this many kills of same-level monsters: Lv20 ~8, Lv40 ~12, Lv50 ~15, Lv80 ~35, Lv99 ~70, Lv120 ~150 (was 2–7 everywhere past Lv 50).
need() never goes below the old formula. Everything scaled from need() (death −3%, 8% bonus rewards, bars) follows automatically."""
import sys,os
D=os.path.dirname(os.path.abspath(__file__))
P=sys.argv[1] if len(sys.argv)>1 else os.path.join(D,'..','index.html')
s=open(P).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:100],s.count(a));s=s.replace(a,b)
rep("const need=lv=>Math.floor((18*lv**1.75+30)*(lv>=99?1+(lv-98)*.25:1));",
"""const need0=lv=>Math.floor((18*lv**1.75+30)*(lv>=99?1+(lv-98)*.25:1));
const NXP=[[20,3800],[30,11200],[40,27000],[50,75700],[60,162500],[70,255000],[80,630000],[90,1082800],[99,1897700],[105,3094000],[110,6540000],[115,9035700],[120,10350000]];
const need=lv=>{let v=0;if(lv>20){v=NXP[NXP.length-1][1];for(let i=0;i<NXP.length-1;i++){const a=NXP[i],b=NXP[i+1];if(lv<=b[0]){const f=(lv-a[0])/(b[0]-a[0]);v=Math.exp(Math.log(a[1])*(1-f)+Math.log(b[1])*f);break}}}return Math.max(need0(lv),Math.floor(v))};""")
rep("const VER='0.9.14',NEWSD='10 ธ.ค.',NEWSN=3;","const VER='0.9.15',NEWSD='10 ธ.ค.',NEWSN=4;")
i=s.find("const NEWS=[");j=s.find("];",i)
s=s[:j]+",'ปรับสูตร EXP: Lv 1–20 เท่าเดิม ตั้งแต่ Lv 20 ขึ้นไปหลอด EXP ยาวขึ้นตามลำดับ (เลเวลที่มีอยู่ไม่ลด) ให้การเก็บเลเวลช่วงปลายมีความหมายมากขึ้น'"+s[j:]
open(P,'w').write(s)
print('ok v0.9.15')
