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
document.querySelectorAll('.ncs').forEach(e=>e.remove());const p=document.querySelector('#dB .pdoll'),H0=p.offsetHeight;
const T=[['การ์ด NPC','#e0708e','#fff0f3','ป้าพยาบาล'],['ปีก','#4a8ae0','#eef5ff','เซราฟหกปีก'],['ช่วยเหลือ','#d8982a','#fff7e2','ตะเกียงลูมินา']];
const cell=(k,r)=>{const q=T[k],b=document.createElement('button');b.className='eqs pc ncs'+(r?' r':'');b.style.cssText=`border-color:${q[1]}!important;background:linear-gradient(${r?270:90}deg,${q[2]},#fff)!important`;b.innerHTML=`<img src="${im[k]}" style="width:32px;height:32px;border-radius:8px;flex:none;border:1.5px solid ${q[1]};background:#fff;box-sizing:border-box"><span class="pt"><small style="color:${q[1]}">${q[0]}</small><b>${q[3]}</b></span>`;return b};
if(!on){const d=document.createElement('div');d.className='ncs';d.style.cssText='display:grid;grid-template-columns:1fr 1fr 1fr;gap:5px;margin-bottom:6px';for(const k of[0,1,2]){const c=cell(k,0);c.classList.remove('ncs');d.append(c)}p.after(d)}
else{const C=p.querySelectorAll('.pcol');C[0].append(cell(1,0));C[1].append(cell(2,1));const sk=p.querySelector('.skc'),c=document.createElement('button');c.className='eqs ncs';c.style.cssText=`width:84px;min-height:40px;display:flex;align-items:center;gap:4px;padding:3px;border-radius:10px;border:1px solid ${T[0][1]};background:${T[0][2]};margin-top:4px`;c.innerHTML=`<img src="${im[0]}" style="width:30px;height:30px;border-radius:7px;flex:none"><span style="font-size:9px;line-height:1.15;text-align:left;color:#1e2a48;grid-column:auto;white-space:normal"><small style="display:block;font-size:8.5px;color:${T[0][1]}">การ์ด NPC</small>ป้าพยาบาล</span>`;sk.after(c)}
const e=document.querySelectorAll('#dB .pcol .pc')[1];e.innerHTML='<span class="pe" style="filter:none;opacity:1">🕶️</span><span class="pt"><small>ตา</small><b>แว่นดารา</b></span>';window.__e=[H0,p.offsetHeight,(document.querySelector('div.ncs')||{}).offsetHeight];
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
from PIL import Image,ImageDraw,ImageFont
import glob
a,b=[Image.open(f'/tmp/slot{i}.png').convert('RGB').crop((20,290,764,1420)) for i in(0,1)];o=Image.new('RGB',(a.width*2+24,a.height),'#2b2f63');o.paste(a,(0,0));o.paste(b,(a.width+24,0));o.save('/home/claude/mock/slots3b.png')
