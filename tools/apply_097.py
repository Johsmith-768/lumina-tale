"""v0.9.7: night effect setting (auto / full / light / off) + auto switch to light when dusk makes the device slow."""
import sys,os
D=os.path.dirname(os.path.abspath(__file__))
P=sys.argv[1] if len(sys.argv)>1 else os.path.join(D,'..','index.html')
s=open(P).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:100],s.count(a));s=s.replace(a,b)
rep("function duskK(){if(!MAP||MAP.id!=='field')return 0;if(typeof window.__duskT==='number')return window.__duskT;",
    """/* v0.9.7 night effect: NGT = user choice ('auto' default), NLOW = auto-detected slow device during dusk (kept for the session) */
let NGT='auto',NLOW=0,NFS=0,NFN=0,NF0=0,NFL=0;try{const v=localStorage.getItem('lumina-night');if(['auto','full','light','off'].includes(v))NGT=v}catch(e){}
const ngMode=()=>NGT==='auto'?(NLOW?'light':'full'):NGT;
function nightAuto(t,dk){if(NFL&&dk>.3&&!document.hidden){const d=t-NFL;if(d<300){NFS+=d;NFN++}if(!NF0)NF0=t;if(t-NF0>2500){if(NGT==='auto'&&!NLOW&&typeof window.__duskT!=='number'&&NFN>15&&NFS/NFN>38){NLOW=1;toast('เครื่องเริ่มหน่วงตอนกลางคืน เปลี่ยนเป็นเอฟเฟกต์กลางคืนแบบเบาให้แล้ว · ปรับเองได้ที่ ☰ → ตั้งค่า')}NFS=0;NFN=0;NF0=t}}else{NFS=0;NFN=0;NF0=0}NFL=t}
function setNight(v){NGT=v;try{localStorage.setItem('lumina-night',v)}catch(e){}if(v!=='auto')NLOW=0}
function duskK(){if(!MAP||MAP.id!=='field')return 0;if(typeof window.__duskT==='number')return window.__duskT;if(NGT==='off')return 0;""")
# light mode: no emissive redraws at dusk on the field (dark maps unchanged)
rep("function lightK(){if(!MAP||GFX<1||window.__EMI===0)return 0;let k=duskK();","function lightK(){if(!MAP||GFX<1||window.__EMI===0)return 0;let k=ngMode()==='light'?0:duskK();")
# light mode: plain translucent tint instead of the full-screen multiply, lamps only (no fireflies)
rep(" const dk=duskK();if(dk>0&&GFX===0){g.fillStyle=`rgba(40,30,90,${.32*dk})`;g.fillRect(cam.x-W/Z/2-20,cam.y-H/Z/2-20,W/Z+40,H/Z+40)}else if(dk>0){",
    " const dk=duskK();nightAuto(t,dk);const lite=ngMode()==='light';if(dk>0&&(GFX===0||lite)){g.fillStyle=`rgba(40,30,90,${.32*dk})`;g.fillRect(cam.x-W/Z/2-20,cam.y-H/Z/2-20,W/Z+40,H/Z+40);if(lite&&GFX>0){g.save();g.globalCompositeOperation='lighter';if(!TPG){TPG=tpGlow('rgba(255,170,80,1)');TPF=tpGlow('rgba(220,255,140,1)')}g.globalAlpha=.35*dk;for(const[a,b,r]of tpLights()){if(!vis(a,b))continue;g.drawImage(TPG,a-r,b-r,r*2,r*2)}xmTreeNight(t,dk*.7);g.restore()}}else if(dk>0){")
# settings
rep("<p class=\"note\" style=\"margin:4px 0 0\">ต่ำ: ภาพละเอียดน้อยลง ปิดเอฟเฟกต์บรรยากาศและฝุ่น · กลาง: ลดอนุภาคครึ่งหนึ่ง · ถ้ามือถือกระตุกให้ลดลง</p>",
    "<p class=\"note\" style=\"margin:4px 0 0\">ต่ำ: ภาพละเอียดน้อยลง ปิดเอฟเฟกต์บรรยากาศและฝุ่น · กลาง: ลดอนุภาคครึ่งหนึ่ง · ถ้ามือถือกระตุกให้ลดลง</p><p style=\"margin:12px 0 6px\"><b>เอฟเฟกต์กลางคืน (พลบค่ำที่ทุ่งลูมินา)</b></p><div class=\"ia\" style=\"gap:6px;flex-wrap:wrap\">${[['auto','อัตโนมัติ'],['full','เต็ม'],['light','เบา'],['off','ปิด']].map(([k,n])=>`<button data-ngt=\"${k}\" class=\"${NGT===k?'sel':''}\" style=\"flex:1\">${n}</button>`).join('')}</div><p class=\"note\" style=\"margin:4px 0 0\">เต็ม: ฟ้ามืด ไฟเรืองแสง ของตีบวกและปีกส่องแสง · เบา: ฟ้ามืดแบบเบา ไม่มีแสงเรืองบนตัวละคร · ปิด: ไม่มีกลางคืน · อัตโนมัติ: เริ่มแบบเต็ม ถ้าเครื่องหน่วงจะเปลี่ยนเป็นเบาให้${NGT==='auto'&&NLOW?' (ตอนนี้: เบา)':''}</p>")
rep("else if(d.gfx!=null){setGfx(+d.gfx);soundUI()}","else if(d.gfx!=null){setGfx(+d.gfx);soundUI()}\n  else if(d.ngt){setNight(d.ngt);soundUI()}")
rep("const VER='0.9.6',NEWSD='5 ธ.ค.',NEWSN=1;","const VER='0.9.7',NEWSD='5 ธ.ค.',NEWSN=1;")
NEWS=["🌙 ตั้งค่าเอฟเฟกต์กลางคืนได้ (อัตโนมัติ / เต็ม / เบา / ปิด) ที่ ☰ → ตั้งค่า · แบบอัตโนมัติจะเปลี่ยนเป็นแบบเบาให้เองถ้าเครื่องหน่วงตอนพลบค่ำ"]
i=s.index("NEWS=[");j=s.index("'];",i)
s=s[:j]+"','"+"','".join(NEWS)+s[j:]
open(P,'w').write(s);print('ok')
