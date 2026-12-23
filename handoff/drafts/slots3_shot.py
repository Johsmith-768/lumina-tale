import asyncio,sys,json
sys.path.insert(0,'/tmp')
import h
from h import page,sv
from playwright.async_api import async_playwright
s=open('/tmp/srv/dbg.html').read();j=s.index("/* ---------- window ---------- */")
open('/tmp/srv/nc.html','w').write(s[:j]+open('/home/claude/mock/npccard_draft.js').read()+"\n"+s[j:])
h.U='http://localhost:8765/nc.html'
INJ="""on=>{const cv=(f)=>{const c=document.createElement('canvas');c.width=c.height=156;const x=c.getContext('2d');f(x);return c.toDataURL()};
const im=[cv(x=>{x.scale(156/300,156/300);__nc.card(x,'heal',-100,-150,1)}),cv(x=>{const og=__g['g'];__g['g']=x;x.translate(78,96);x.scale(.82,.82);try{const W=__g['WNG']['wg_ser']||Object.values(__g['WNG'])[0];for(const s of[-1,1]){x.save();x.scale(s*.8,.8);W.draw(700,s<0);x.restore()}}catch(e){window.__e=''+e}__g['g']=og}),cv(x=>{const og=__g['g'];__g['g']=x;x.translate(78,84);x.scale(2.4,2.4);try{__g['lnDraw'](5,700)}catch(e){window.__e2=''+e}__g['g']=og})];
document.querySelectorAll('.ncs').forEach(e=>e.remove());const p=document.querySelector('#dB .pdoll'),d=document.createElement('div');d.className='ncs';d.style.cssText='display:grid;grid-template-columns:1fr 1fr 1fr;gap:6px;margin-bottom:6px';
const T=[['การ์ด NPC','♥','#e0708e','#fff0f3','ป้าพยาบาล','ฟื้น HP เต็ม'],['ปีก','🪽','#4a8ae0','#eef5ff','เซราฟหกปีก','ฮีลแรงขึ้น 10%'],['ของช่วยเหลือ','✚','#d8982a','#fff7e2','ตะเกียงลูมินา','กันตาย 1 ครั้ง/30 น.']];
T.forEach((q,i)=>{d.innerHTML+=`<div style="border:2px solid ${q[2]};background:linear-gradient(${q[3]},#fff);border-radius:14px;padding:5px 4px 6px;text-align:center;min-width:0"><small style="display:block;font-size:11px;font-weight:600;color:${q[2]}">${q[0]}</small>${on?`<img src="${im[i]}" style="width:54px;height:54px;border-radius:10px;margin:3px auto;display:block;background:${i?'radial-gradient(#fff,'+q[3]+')':'none'}">`:`<span style="width:54px;height:54px;margin:3px auto;border-radius:10px;border:2px dashed ${q[2]};display:grid;place-items:center;font-size:23px;color:${q[2]};opacity:.65;box-sizing:border-box">${q[1]}</span>`}<b style="display:block;font-size:11.5px;font-weight:600;color:${on?'#1e2a48':'#9aa3b8'};white-space:nowrap">${on?q[4]:'ว่าง'}</b><small style="display:block;font-size:9.5px;color:#5a6785;white-space:nowrap">${on?q[5]:'แตะเพื่อเลือก'}</small></div>`});p.after(d);
if(on){const e=document.querySelectorAll('#dB .pcol .pc')[1];e.innerHTML='<span class="pe" style="filter:none;opacity:1">🕶️</span><span class="pt"><small>ตา</small><b>แว่นดารา</b></span>'}else{const e=document.querySelectorAll('#dB .pcol .pc')[1];e.innerHTML='<span class="pe">👓</span><span class="pt"><small>ตา</small><b class="emp">ว่าง</b></span>'}
return [window.__e,window.__e2]}"""
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[];ctx=await b.new_context(viewport={'width':390,'height':780},locale='th-TH',device_scale_factor=2);await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,errs,'A',sv('มะลิ','kn',90,'main',[],100));await A.wait_for_timeout(800)
    await A.evaluate("(()=>{for(const i of ['tsword105','starmor','stcape','stboots','stamulet','wseraph','stcrown']){const x=__g['addItem'](i,1);if(x)__g['equip'](x)}})()")
    print(await A.evaluate("(()=>{for(const q of ['#bInv','#bBag','[data-m=inv]','[data-open=inv]','[data-w=inv]'])if(document.querySelector(q)){document.querySelector(q).click();return q}const b=[...document.querySelectorAll('button')].find(b=>/กระเป๋า/.test(b.textContent+b.title+b.ariaLabel));if(b){b.click();return b.outerHTML.slice(0,150)}return 0})()"))
    await A.evaluate("(()=>{__g['invSel']='';__g['invUI']()})()");await A.wait_for_timeout(900);print(await A.evaluate("(document.querySelector('#dB')||{}).innerHTML?.slice(0,300)"))
    for i,on in enumerate((0,1)):
      print(await A.evaluate(INJ,on));await A.wait_for_timeout(2200);await A.screenshot(path=f'/tmp/slot{i}.png')
    print(errs[:2]);await b.close()
asyncio.run(m())
from PIL import Image
a,b=Image.open('/tmp/slot0.png').convert('RGB'),Image.open('/tmp/slot1.png').convert('RGB');o=Image.new('RGB',(a.width*2+24,a.height),'#2b2f63');o.paste(a,(0,0));o.paste(b,(a.width+24,0));o.save('/home/claude/mock/slots3.png')
