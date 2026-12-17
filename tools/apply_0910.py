"""v0.9.10: at night a +7 character is drawn once into a layer and that layer is reused for the night glow redraw;
optional 30 fps cap (☰ → ตั้งค่า)."""
import sys,os
D=os.path.dirname(os.path.abspath(__file__))
P=sys.argv[1] if len(sys.argv)>1 else os.path.join(D,'..','index.html')
s=open(P).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:100],s.count(a));s=s.replace(a,b)
# emissive items queued while drawing into the body layer keep their main-canvas position
rep("function emiPush(a){if(LK>0&&!EMIN&&!EMH&&g===main&&EMQ.length<400){a.M=g.getTransform();a.A=g.globalAlpha;EMQ.push(a)}}",
    "let EMLG=null,EMX=0,EMY=0;const EBC=[];let EBI=0;\nfunction emiPush(a){if(LK>0&&!EMIN&&!EMH&&(g===main||g===EMLG)&&EMQ.length<400){a.M=g.getTransform();if(g===EMLG){a.M.e+=EMX;a.M.f+=EMY}a.A=g.globalAlpha;EMQ.push(a)}}\n"
    "const chLv=o=>Math.max(o.wr|0,o.ar|0,o.hrf|0,+String(o.sd||'').slice(1)||0);\n"
    "/* draw the body once into a device-pixel layer, blit it now and again in emiPass */\n"
    "function bodyLayer(e,c,o,t){const M=e.M;let x0=1e9,y0=1e9,x1=-1e9,y1=-1e9;for(const[x,y]of[[-75,-140],[75,-140],[-75,40],[75,40]]){const X=M.a*x+M.c*y+M.e,Y=M.b*x+M.d*y+M.f;x0=Math.min(x0,X);y0=Math.min(y0,Y);x1=Math.max(x1,X);y1=Math.max(y1,Y)}\n"
    " x0=Math.floor(x0);y0=Math.floor(y0);const w=Math.ceil(x1-x0),h=Math.ceil(y1-y0);if(w<2||h<2||w>1800||h>1800)return null;const cv=EBC[EBI]||(EBC[EBI]=document.createElement('canvas'));EBI++;if(cv.width<w||cv.height<h){cv.width=Math.max(cv.width,w);cv.height=Math.max(cv.height,h)}\n"
    " const q=cv.getContext('2d'),og=g,oe=EMLG;q.setTransform(1,0,0,1,0,0);q.globalAlpha=1;q.globalCompositeOperation='source-over';q.clearRect(0,0,w,h);q.setTransform(M.a,M.b,M.c,M.d,M.e-x0,M.f-y0);g=q;EMLG=q;EMX=x0;EMY=y0;try{drawChar0(c,o,t)}finally{g=og;EMLG=oe}return{cv,x0,y0,w,h}}")
rep("function drawChar(c,o,t){emiPush({k:'body',c,o});const rp=RIMON;RIMON=GFX>0&&!NORIM?1:0;try{drawChar0(c,o,t)}finally{RIMON=rp}}",
    "function drawChar(c,o,t){const e={k:'body',c,o};emiPush(e);const rp=RIMON;RIMON=GFX>0&&!NORIM?1:0;try{if(e.M&&g===main&&!o.dead&&!(o.sit&&o.vd)&&chLv(o)>=7){const L=bodyLayer(e,c,o,t);if(L){e.ly=L;g.save();g.setTransform(1,0,0,1,0,0);g.drawImage(L.cv,0,0,L.w,L.h,L.x0,L.y0,L.w,L.h);g.restore();return}}drawChar0(c,o,t)}finally{RIMON=rp}}")
rep("g.globalCompositeOperation='source-over';g.globalAlpha=.62*L*k;const ns=NOSH,wf=WFLY;NOSH=1;WFLY=1;try{drawChar(e.c,o,t)}finally{NOSH=ns;WFLY=wf}",
    "g.globalCompositeOperation='source-over';g.globalAlpha=.62*L*k;if(e.ly){const Y=e.ly;g.save();g.setTransform(1,0,0,1,0,0);g.drawImage(Y.cv,0,0,Y.w,Y.h,Y.x0,Y.y0,Y.w,Y.h);g.restore()}else{const ns=NOSH,wf=WFLY;NOSH=1;WFLY=1;try{drawChar(e.c,o,t)}finally{NOSH=ns;WFLY=wf}}")
rep("LK=lightK();EMQ.length=0;","LK=lightK();EMQ.length=0;EBI=0;")
# 30 fps cap
rep("function draw(){const pt0=PERF?performance.now():0;PF.p=pt0;try{draw0()}",
    "let FPSC=0,FPL=0;try{FPSC=localStorage.getItem('lumina-fps')==='30'?1:0}catch(e){}\nfunction draw(){if(FPSC){const n=performance.now();if(n-FPL<29){requestAnimationFrame(draw);return}FPL=n}const pt0=PERF?performance.now():0;PF.p=pt0;try{draw0()}")
rep("<p style=\"margin:12px 0 6px\"><b>เอฟเฟกต์กลางคืน (พลบค่ำที่ทุ่งลูมินา)</b></p>",
    "<p style=\"margin:12px 0 6px\"><b>เฟรมเรต</b></p><div class=\"ia\" style=\"gap:6px\"><button data-fpsc=\"0\" class=\"${FPSC?'':'sel'}\" style=\"flex:1\">เต็มที่ (สูงสุด 60)</button><button data-fpsc=\"1\" class=\"${FPSC?'sel':''}\" style=\"flex:1\">30 FPS (ประหยัดแบต)</button></div><p class=\"note\" style=\"margin:4px 0 0\">30 FPS: ภาพนิ่งสม่ำเสมอ เครื่องร้อนน้อยลง เหมาะกับมือถือที่เฟรมแกว่ง</p><p style=\"margin:12px 0 6px\"><b>เอฟเฟกต์กลางคืน (พลบค่ำที่ทุ่งลูมินา)</b></p>")
rep("  else if(d.ngt){setNight(d.ngt);soundUI()}","  else if(d.ngt){setNight(d.ngt);soundUI()}\n  else if(d.fpsc!=null){FPSC=d.fpsc==='1'?1:0;try{localStorage.setItem('lumina-fps',FPSC?'30':'60')}catch(e){}soundUI()}")
rep("const VER='0.9.9',NEWSD='5 ธ.ค.',NEWSN=1;","const VER='0.9.10',NEWSD='5 ธ.ค.',NEWSN=2;")
NEWS=["⚡ ตอนกลางคืน ตัวละครที่ตีบวก +7 ขึ้นไปวาดครั้งเดียวแล้วใช้ซ้ำตอนเรืองแสง ลื่นขึ้น","🎞️ ตั้งค่าเฟรมเรตได้: เต็มที่ หรือ 30 FPS (ประหยัดแบต เครื่องร้อนน้อยลง) ที่ ☰ → ตั้งค่า"]
i=s.index("NEWS=[");j=s.index("'];",i)
s=s[:j]+"','"+"','".join(NEWS)+s[j:]
open(P,'w').write(s);print('ok')
