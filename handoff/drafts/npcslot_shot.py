import asyncio,sys,json
sys.path.insert(0,'/tmp')
import h
from h import page,sv
from playwright.async_api import async_playwright
s=open('/tmp/srv/dbg.html').read();j=s.index("/* ---------- window ---------- */")
open('/tmp/srv/nc.html','w').write(s[:j]+open('/home/claude/mock/npccard_draft.js').read()+"\n"+s[j:])
h.U='http://localhost:8765/nc.html'
INJ="""on=>{const c=document.createElement('canvas');c.width=c.height=132;const x=c.getContext('2d');x.scale(132/300,132/300);__nc.card(x,'heal',-100,-150,1);const p=document.querySelector('#dB .pdoll');document.querySelectorAll('.ncs').forEach(e=>e.remove());const d=document.createElement('div');d.className='ncs';
d.innerHTML=on?`<img src="${c.toDataURL()}" style="width:44px;height:44px;border-radius:10px;border:2px solid #e8b13a;flex:none"><span style="flex:1;min-width:0"><small style="display:block;font-size:10px;color:#a8740f">♥ ช่องมิตรภาพ</small><b style="font-size:13px;font-weight:600;color:#1e2a48">การ์ดป้าพยาบาล</b><small style="display:block;font-size:10.5px;color:#5a6785">VIT +3 · ฮีลแรงขึ้น 8% · ฟื้นด้วย HP เต็ม</small></span><b style="font-size:12px;font-weight:600;background:#f1b532;border-radius:14px;padding:7px 12px;color:#3a2a08">เปลี่ยน</b>`:`<span style="width:44px;height:44px;border-radius:10px;border:2px dashed #e0b04a;display:grid;place-items:center;font-size:20px;color:#d9a63a;flex:none;background:#fffaf0">♥</span><span style="flex:1"><small style="display:block;font-size:10px;color:#a8740f">♥ ช่องมิตรภาพ</small><b style="font-size:13px;font-weight:500;color:#8a93ab">ว่าง · แตะเพื่อเลือกการ์ด</b></span><b style="font-size:20px;color:#d9a63a;padding-right:8px">＋</b>`;
d.style.cssText='display:flex;align-items:center;gap:9px;padding:6px 8px;margin-bottom:6px;border-radius:14px;border:2px solid #e8b13a;background:linear-gradient(90deg,#fff4d2,#fff);text-align:left;box-shadow:0 0 0 4px rgba(232,177,58,.25)';p.after(d)}"""
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[];ctx=await b.new_context(viewport={'width':390,'height':780},locale='th-TH',device_scale_factor=2);await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,errs,'A',sv('มะลิ','kn',90,'main',[],100));await A.wait_for_timeout(800)
    await A.evaluate("(()=>{for(const i of ['tsword105','starmor','stcape','stboots','stamulet','wseraph','stcrown']){const x=__g['addItem'](i,1);if(x)__g['equip'](x)}})()")
    print(await A.evaluate("(()=>{for(const q of ['#bInv','#bBag','[data-m=inv]','[data-open=inv]','[data-w=inv]'])if(document.querySelector(q)){document.querySelector(q).click();return q}const b=[...document.querySelectorAll('button')].find(b=>/กระเป๋า/.test(b.textContent+b.title+b.ariaLabel));if(b){b.click();return b.outerHTML.slice(0,150)}return 0})()"))
    await A.evaluate("(()=>{__g['invSel']='';__g['invUI']()})()");await A.wait_for_timeout(900);print(await A.evaluate("(document.querySelector('#dB')||{}).innerHTML?.slice(0,300)"))
    for i,on in enumerate((0,1)):
      await A.evaluate(INJ,on);await A.wait_for_timeout(350);await A.screenshot(path=f'/tmp/slot{i}.png')
    print(errs[:2]);await b.close()
asyncio.run(m())
from PIL import Image
a,b=Image.open('/tmp/slot0.png').convert('RGB'),Image.open('/tmp/slot1.png').convert('RGB');o=Image.new('RGB',(a.width*2+24,a.height),'#2b2f63');o.paste(a,(0,0));o.paste(b,(a.width+24,0));o.save('/home/claude/mock/npcslot.png')
