# v0.9.923 travel journal: start entry, menu button, first map, job change, level marks, boss (once each), first death, first friend, first pet + rare, day milestone mail, tabs, save.
import asyncio,sys,json
sys.path.insert(0,'/tmp')
from h import page,sv
from playwright.async_api import async_playwright
ok=0;bad=0
def chk(n,c):
    global ok,bad
    if c:ok+=1
    else:bad+=1
    print(('PASS ' if c else 'FAIL ')+n)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':780},locale='th-TH',device_scale_factor=2);await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,errs,'A',sv('ขอบ','sw',60,'main',[],100))
    E=lambda e:A.evaluate("e=>__g['('+e+')']",e)
    J=lambda:A.evaluate("JSON.stringify(__g.me.jr||[])")
    await A.wait_for_timeout(2600)
    chk('VER 0.9.923+',await E("VER>='0.9.923'"))
    j=json.loads(await J());chk('journal starts',len(j)>=1 and 'เริ่มจด' in j[0]['s'])
    await A.evaluate("()=>{__g.me.jmp=__g.me.jmp.filter(x=>x!=='forest')}");await A.evaluate("__g.warp('forest',1200,1500)");await A.wait_for_timeout(3000)
    chk('first visit to a map',any('ครั้งแรก' in e['s'] and e['k']=='f' and 'มาถึง' in e['s'] for e in json.loads(await J())))
    await E("(me.c='kn',me.lv=99,0)");await A.wait_for_timeout(2300)
    j=json.loads(await J());chk('job change entry',any(e['k']=='j' for e in j));chk('level marks 70/90/99',sum(1 for e in j if e['k']=='l')==3)
    await E("(jrBoss({n:'ราชาทดสอบ'}),jrBoss({n:'ราชาทดสอบ'}),jrBoss({n:'มังกรทดสอบ',wb:1}),0)")
    j=json.loads(await J());bs=[e for e in j if e['k']=='b'];chk('boss entries once each, first is big',len(bs)==2 and bs[0]['b']==1 and 'ตัวแรก' in bs[0]['s'])
    await E("(die(),0)");await A.wait_for_timeout(300);await E("(me.dead=false,me.hp=1000,0)")
    j=json.loads(await J());chk('first death entry + counter',any(e['k']=='x' for e in j) and await E("me.cn.dth")==1)
    await E("(frAdd('zz1',{n:'มะลิ',c:'sw',lv:10}),frAdd('zz2',{n:'ต้น',c:'sw',lv:10}),0)")
    j=json.loads(await J());chk('first friend only',sum(1 for e in j if e['k']=='fr')==1)
    await E("(me.pet={d:'drake',n:'ทองคำ',cl:300,hu:80,rc:'g'},0)");await A.wait_for_timeout(2300)
    j=json.loads(await J());ps=[e for e in j if e['k']=='p'];chk('first pet + rare form',len(ps)==2)
    await E("(me.jdy={n:6,l:'x',g:{}},0)");await A.wait_for_timeout(2300)
    chk('day 7 milestone: entry + mail',await E("me.jdy.n===7&&me.ml.some(m=>m.id==='jr7')") and any(e['k']=='d' for e in json.loads(await J())))
    await A.evaluate("()=>{document.querySelector('[data-act=\"jr\"]').click()}");await A.wait_for_timeout(400)
    h=await A.evaluate("document.querySelector('#dB').innerText");chk('menu opens the journal',('วันที่ผจญภัย' in h) and ('ล้มบอสตัวแรก' in h))
    await A.screenshot(path='/tmp/t286a.png')
    await A.evaluate("()=>{document.querySelector('[data-jrt=\"b\"]').click()}");await A.wait_for_timeout(300)
    h=await A.evaluate("document.querySelector('#dB').innerText");chk('boss tab filters',('ราชาทดสอบ' in h) and ('เพื่อนคนแรก' not in h))
    await E("(save(true),0)");await A.wait_for_timeout(300)
    s=await A.evaluate("Object.keys(localStorage).map(k=>localStorage.getItem(k)||'').find(v=>v.includes('\"pens\"'))||''")
    chk('save keeps the journal','"jr":[' in s and 'ราชาทดสอบ' in s and '"jdy"' in s)
    chk('no page errors '+str(errs[:2]),not errs)
    await b.close()
  print(f'{ok}/{ok+bad}')
asyncio.run(main())
