# v0.99677 small messages: kinds by words (Thai and English), three at once, newest lowest and at one height, renewed in place, nothing covered, long ones fit
import sys;sys.path.insert(0,'/tmp')
from h import *
ok=bad=0
def T(n,c,x=''):
    global ok,bad
    ok+=bool(c);bad+=not c;print('ok ' if c else 'BAD',n,'' if c else str(x)[:500])
K={'get':['🌱 ได้ปากกาขนนกเปื้อนดิน','🧪 ได้ยาวิเศษแล้ว เปิดกระเป๋าเพื่อดื่ม','Base Level Up! Lv 5 — ได้แต้มสเตตัส','ขาย หมวก x2 ได้ 40 z'],'ok':['คัดลอกแล้ว วางในแชทได้เลย','☁️ ต่อออนไลน์ได้แล้ว เซฟขึ้นคลาวด์ให้แล้ว','แลกของสำเร็จ!','🔒 ล็อกเป้าแล้ว'],'no':['SP ไม่พอ — นั่งพักหรือกินยาฟ้า','ขยับไม่ได้!','ร้านนี้ปิดแล้ว','⚠️ ร้านส่งของไม่ตรงกับที่ซื้อ ไม่รับของ คืนเงินแล้ว','เลือกสกิลก่อน แล้วแตะช่องเพื่อวาง','เปิดร้านได้เฉพาะในเมือง'],'tip':['🧭 ตามลูกศรไป ป่านิลวัน','💾 ไม่ได้สำรองเซฟมา 9 วันแล้ว — เมนู','เคล็ดลับ: แตะพื้นแล้วลาก = เดิน','ยกเลิกการร่าย']}
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[]
    ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=2,locale='th-TH');A=await page(ctx,e,'A',sv('m','kn',99,'main',[],3000));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q)
    await E("(me.tut=9,me.god=1,hostTick=()=>{},0)");await A.wait_for_timeout(5000)
    clr="(TSLV.slice().forEach(tsEnd),$('#toast').textContent='',0)"
    for k,L in K.items():
      for s in L:
        await E(clr);r=await E(f"(toast({json.dumps(s)}),[$('#toast .tst').className,$('#toast').textContent])");T(f'{k}: {s[:28]}',r[0]=='tst '+k,r)
    T('the emoji in front is gone',await E("(toast('🌱 ได้ปากกา'),$('#toast').lastChild.textContent)")=='ได้ปากกา')
    await E(clr);box="[...document.querySelectorAll('#toast .tst:not(.out)')].map(x=>{const r=x.getBoundingClientRect();return[Math.round(r.top),Math.round(r.bottom),Math.round(r.left),Math.round(r.right),x.textContent]})"
    await E("(toast('ขยับไม่ได้!'),0)");await A.wait_for_timeout(300);one=await A.evaluate(box)
    await E("(toast('ได้ปากกาขนนก'),toast('คัดลอกแล้ว'),toast('ภารกิจต่อไป'),0)");await A.wait_for_timeout(300);r=await A.evaluate(box);T('at most three, the newest lowest',len(r)==3 and r[2][4]=='ภารกิจต่อไป' and r[0][1]<r[1][0]<r[2][0],r);T('the newest always at one height',abs(r[2][1]-one[0][1])<=1,[one,r]);await A.screenshot(path='/tmp/o/ts1.png')
    await E(clr);await E("(toast('ดาบ พร้อมในอีก 2.4 วิ'),toast('ดาบ พร้อมในอีก 1.1 วิ'),toast('ได้ EXP 20'),toast('ได้ EXP 30'),0)");await A.wait_for_timeout(300);r=[x[4] for x in await A.evaluate(box)];T('renewed in place; things you got stay apart',r==['ดาบ พร้อมในอีก 1.1 วิ','ได้ EXP 20','ได้ EXP 30'],r)
    await A.wait_for_timeout(3200);r=await A.evaluate("[document.querySelectorAll('#toast .tst').length,document.querySelector('#toast').className]");T('they go away',r==[0,''],r)
    await E("(toast('🐢 เบราว์เซอร์หยุดใช้การ์ดจอ เกมใช้โหมดเบาให้ชั่วคราว · ปิดแท็บที่ไม่ใช้ แล้วปิดเบราว์เซอร์ให้สนิทและเปิดใหม่ จะลื่นเหมือนเดิม'),0)");await A.wait_for_timeout(250);r=(await A.evaluate(box))[0];T('a long one fits the screen',r[2]>=12 and r[3]<=348 and r[1]-r[0]<110,r);await A.wait_for_timeout(3300);T('and stays longer',len(await A.evaluate(box))==1)
    await E(clr);await E("(gmBanner('ทดสอบประกาศ',9000),toast('ขยับไม่ได้!'),0)");await A.wait_for_timeout(500);r=await A.evaluate("[document.querySelector('#gmBan').getBoundingClientRect().bottom,document.querySelector('#toast .tst').getBoundingClientRect().top]");T('below the announcement',r[1]>=r[0],r);await A.screenshot(path='/tmp/o/ts2.png');await E("(document.querySelector('#gmBan').click(),0)");await A.wait_for_timeout(400)
    await E(clr);await E("(me.inv.length,renderBar(),toast('<b>x</b> ไม่พอ'),0)");T('words are never read as html',await A.evaluate("document.querySelector('#toast b')===null"))
    await A.set_viewport_size({'width':780,'height':360});await A.wait_for_timeout(300);r=(await A.evaluate(box))[-1:] or [[0,0,0,0]];T('on its side: inside the screen',r[0][0]>=0 and r[0][1]<=360,r);await ctx.close()
    ctx=await b.new_context(viewport={'width':360,'height':748},locale='en-US');A=await page(ctx,e,'en',sv('m','kn',99,'main',[],3000));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q)
    M={'SP ไม่พอ':'no','คัดลอกแล้ว':'ok','ขยับไม่ได้!':'no','เงินไม่พอ':'no','ได้รับการชุบชีวิต!':'get','ไม่มีมอนสเตอร์ใกล้ ๆ':'no','แลกของสำเร็จ!':'ok','ร้านนี้ปิดแล้ว':'no'};D=json.load(open('/home/claude/src/proj/i18n/en.json'));n=0;o=[]
    for s,k in M.items():
      t=D.get(s) or D.get(s.rstrip('!'));g=t and await E(f"tsKind({json.dumps(t)})");n+=g==k;o.append([t,g,k])
    T('English kinds',n>=6,o);print('   ',o);T('no page errors',not e,e[:2]);print(f'{ok}/{ok+bad}');await b.close()
asyncio.run(main())
