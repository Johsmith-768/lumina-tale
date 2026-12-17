"""v0.9.11: frame pacing. Default frame-rate mode 'auto': if the phone can't hold ~50 fps, draw at an even 30 fps
(uneven 35–45 fps on a 60 Hz screen shows every other frame twice → flying/walking looks jerky); re-checks every 3 minutes."""
import sys,os
D=os.path.dirname(os.path.abspath(__file__))
P=sys.argv[1] if len(sys.argv)>1 else os.path.join(D,'..','index.html')
s=open(P).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:100],s.count(a));s=s.replace(a,b)
rep("let FPSC=0,FPL=0;try{FPSC=localStorage.getItem('lumina-fps')==='30'?1:0}catch(e){}\nfunction draw(){if(FPSC){",
    """let FPM='auto',FPSC=0,FPL=0;try{const v=localStorage.getItem('lumina-fps');if(v==='30'||v==='60')FPM=v}catch(e){}FPSC=FPM==='30'?1:0;
const FPA={t0:0,n:0,cap:0,probe:0,test:0,slow:0,st:0};
function fpsAuto(n){if(FPM!=='auto'||document.hidden||(navigator.webdriver&&!window.__fpaT)){FPA.t0=0;FPA.n=0;return}if(!FPA.st)FPA.st=n;if(n-FPA.st<6000||!me)return;if(!FPA.t0){FPA.t0=n;FPA.n=0;return}FPA.n++;if(n-FPA.t0<3000)return;const f=FPA.n*1000/(n-FPA.t0);FPA.t0=n;FPA.n=0;
 if(FPA.test){FPA.test=0;if(f<50){FPA.cap=1;FPA.probe=n+180000}}else if(!FPA.cap){FPA.slow=f<50?FPA.slow+1:0;if(FPA.slow>=2){FPA.cap=1;FPA.slow=0;FPA.probe=n+180000}}else if(n>FPA.probe){FPA.cap=0;FPA.test=1}FPSC=FPA.cap}
function setFpm(v){FPM=v;try{localStorage.setItem('lumina-fps',v)}catch(e){}FPA.t0=0;FPA.cap=0;FPA.test=0;FPSC=v==='30'?1:0}
function draw(){if(FPM==='auto')fpsAuto(performance.now());if(FPSC){""")
# when a frame is skipped it is not counted by fpsAuto: count only drawn frames
rep("if(n-FPL<29){requestAnimationFrame(draw);return}FPL=n}","if(n-FPL<29){if(FPM==='auto')FPA.n--;requestAnimationFrame(draw);return}FPL=n}")
rep("""<div class="ia" style="gap:6px"><button data-fpsc="0" class="${FPSC?'':'sel'}" style="flex:1">เต็มที่ (สูงสุด 60)</button><button data-fpsc="1" class="${FPSC?'sel':''}" style="flex:1">30 FPS (ประหยัดแบต)</button></div><p class="note" style="margin:4px 0 0">30 FPS: ภาพนิ่งสม่ำเสมอ เครื่องร้อนน้อยลง เหมาะกับมือถือที่เฟรมแกว่ง</p>""",
    """<div class="ia" style="gap:6px;flex-wrap:wrap">${[['auto','อัตโนมัติ'],['60','เต็มที่ (สูงสุด 60)'],['30','30 FPS (ประหยัดแบต)']].map(([k,n])=>`<button data-fpsc="${k}" class="${FPM===k?'sel':''}" style="flex:1">${n}</button>`).join('')}</div><p class="note" style="margin:4px 0 0">อัตโนมัติ: ถ้าเครื่องวิ่งไม่ถึง ~50 FPS จะวาดที่ 30 FPS สม่ำเสมอแทน ภาพเคลื่อนที่นุ่มกว่าเฟรมที่แกว่ง${FPM==='auto'&&FPA.cap?' (ตอนนี้: 30)':''} · 30 FPS: ประหยัดแบต เครื่องร้อนน้อยลง</p>""")
rep("else if(d.fpsc!=null){FPSC=d.fpsc==='1'?1:0;try{localStorage.setItem('lumina-fps',FPSC?'30':'60')}catch(e){}soundUI()}",
    "else if(d.fpsc!=null){setFpm(d.fpsc==='1'?'30':d.fpsc==='0'?'60':d.fpsc);soundUI()}")
# perf bar: show the frame-rate mode
rep("ภาพ ${Math.round(DRS*100)}% ${['ต่ำ','กลาง','สูง'][GFX]||''}","ภาพ ${Math.round(DRS*100)}% ${['ต่ำ','กลาง','สูง'][GFX]||''}${FPSC?' · ล็อก30':''}")
rep("const VER='0.9.10',NEWSD='5 ธ.ค.',NEWSN=2;","const VER='0.9.11',NEWSD='5 ธ.ค.',NEWSN=1;")
NEWS=["🎞️ บิน/เดินนุ่มขึ้นบนมือถือที่เฟรมแกว่ง: เฟรมเรตแบบอัตโนมัติ (ค่าเริ่มต้น) จะวาดที่ 30 FPS สม่ำเสมอถ้าเครื่องวิ่งไม่ถึง ~50 FPS"]
i=s.index("NEWS=[");j=s.index("'];",i)
s=s[:j]+"','"+"','".join(NEWS)+s[j:]
open(P,'w').write(s);print('ok')
