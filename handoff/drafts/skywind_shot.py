import asyncio,base64,sys
sys.path.insert(0,'/tmp')
import h
from h import page,sv
h.U='http://localhost:8765/sky.html'
from playwright.async_api import async_playwright
import os;D=os.path.dirname(os.path.abspath(__file__))
s=open('/tmp/srv/dbg.html').read();j=s.index("/* ---------- window ---------- */");open('/tmp/srv/sky.html','w').write(s[:j]+'{'+''.join(open(D+'/../'+f+'_draft.js').read()+'\n' for f in('cloudland','skysea','skyhunt'))+open(D+'/skywind_draft.js').read()+'}'+"\n"+s[j:])
NM=[('whale','วาฬหลงฟ้า','ตัวใหญ่ที่สุด ขึ้นหลังข้ามแมพได้',dict(s=.84,c=3,x=.56,y=.42)),('manta','กระเบนร่อนลม','ว่ายตามกระแสลมเป็นฝูง',dict(s=1.25,c=5,x=.56,y=.42,r=-.12)),('shark','ฉลามคลื่นลม','หวงถิ่น เข้าใกล้แล้วพุ่งชน',dict(s=1.45,c=7,x=.52,y=.44)),('jelly','แมงกะพรุนจันทร์','มีจันทร์เสี้ยวในตัว แตะแล้วช็อต',dict(s=1.3,c=9,x=.52,y=.34)),('angel','ปลาเทวดาเมฆ','ฝูงเล็ก ตกใจแล้วแตกฝูง',dict(s=1.3,c=11)),('turtle','เต่าแบกเมฆ','เดินช้า เกราะหนา',dict(s=1.8,c=13,x=.48,y=.45)),('horse','ม้าน้ำเกลียวลม','หางเป็นเกลียว พ่นลมหมุน',dict(s=1.35,c=15,x=.5,y=.54)),('dolphin','โลมาสายลม','ขี้เล่น ช่วยฝูงที่โดนตี',dict(s=1.6,c=17,x=.52,y=.45))]
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[];ctx=await b.new_context(viewport={'width':390,'height':780},locale='th-TH');await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js');A=await page(ctx,e,'A',sv('มะลิ','kn',90,'main',[],100));A.set_default_timeout(280000);await A.wait_for_timeout(1500)
    async def shot(n,w,h,s,f,a):
        u=await A.evaluate("([w,h,s,f,a])=>{const c=document.createElement('canvas');c.width=w*s;c.height=h*s;__sky.run(c,s,f,a);return c.toDataURL()}",[w,h,s,f,a]);open('/tmp/o/sky_%s.png'%n,'wb').write(base64.b64decode(u.split(',')[1]))
    q=sys.argv[1] if len(sys.argv)>1 else 'wpc'
    if 'w' in q:await shot('wide',960,540,2,'wide',[960,540,1400])
    if 'p' in q:await shot('phone',420,756,2.6,'phone',[420,756,1400])
    if 'd' in q:await shot('deep_wide',960,540,2,'deepW',[960,540,1400])
    if 'e' in q:await shot('deep_phone',420,756,2.6,'deepP',[420,756,1400])
    if 'm' in q:await shot('plan',420,840,2.6,'plan',[420,840,1400])
    if 'c' in q:
      for k,_,_,o in NM:await shot('c_'+k,300,230,2,'card',[k,300,230,1400,o])
    if 'c' in q:
      im=lambda k:'data:image/png;base64,'+base64.b64encode(open('/tmp/o/sky_c_%s.png'%k,'rb').read()).decode()
      H="<div style='width:1240px;background:#142452;padding:22px;box-sizing:border-box;font-family:Mitr;color:#fff'><div style='font:600 42px Mitr;padding:2px 6px 16px'>สัตว์แห่งขอบฟ้ามหาสมุทร</div><div style='display:grid;grid-template-columns:1fr 1fr;gap:18px'>"+''.join(f"<div style='background:#fff;border-radius:22px;overflow:hidden;color:#1d2f5e'><img src='{im(k)}' style='width:100%;display:block'><div style='padding:12px 20px 16px'><div style='font:600 31px Mitr'>{n}</div><div style='font:400 23px Mitr;color:#4a5f92'>{d}</div></div></div>" for k,n,d,_ in NM)+"</div></div>"
      await A.evaluate("()=>Promise.all(['600 31px Mitr','400 23px Mitr'].map(f=>document.fonts.load(f,'ก')))")
      await A.evaluate("h=>{document.body.innerHTML=h;document.body.style.cssText='margin:0;overflow:visible;position:static;height:auto;width:1240px';document.documentElement.style.cssText='overflow:visible;height:auto'}",H);await A.set_viewport_size({'width':1240,'height':2520});await A.wait_for_timeout(500);el=await A.query_selector('body>div');await el.screenshot(path='/tmp/o/sky_animals.png')
    print(e[:3]);await b.close()
asyncio.run(m())
