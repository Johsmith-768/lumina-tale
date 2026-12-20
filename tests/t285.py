# v0.9.922 rare pets: rare colour forms (bonus ×1.5, book ✨, save, net flag), ผีเสื้อแสงจันทร์ (garden, night only) + จิ้งจอกทรายตะวัน (oasis, caravan only) spawn/despawn, catch, fox dig.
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
NIGHT="()=>{if(!window.__dn0)window.__dn0=Date.now;const r=window.__dn0,x=r(),off=x-(x%1200000)+16*60000-x;Date.now=()=>r()+off}"
DAY="()=>{const r=window.__dn0,x=r(),off=x-(x%1200000)+2*60000-x;Date.now=()=>r()+off}"
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':780},locale='th-TH',device_scale_factor=2);await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,errs,'A',sv('หายาก','kn',80,'main',[],100))
    E=lambda e:A.evaluate("e=>__g['('+e+')']",e)
    chk('VER 0.9.922+',await E("VER>='0.9.922'"))
    chk('20 species, new pets keyed by pk',await E("Object.keys(PETS).length===20&&MT[petMT('mmoth')].pk==='mmoth'&&MT[petMT('sfox')].pk==='sfox'&&!MT[petMT('smoth')].pk&&!MT[petMT('wolf')].pk"))
    r=json.loads(await E("(()=>{me.pet={d:'wolf',n:'a',cl:600,hu:80};me._eb=null;const a=JSON.stringify(eqBonus(me));me.pet.rc='g';me._eb=null;const b=JSON.stringify(eqBonus(me));return JSON.stringify([a,b])})()"))
    a,bb=json.loads(r[0]),json.loads(r[1]);k=[x for x in a if a[x]];print(a,bb)
    chk('rare form bonus ×1.5',all(bb.get(x,0)>=round(a[x]*1.5)-1 and bb.get(x,0)>a[x] for x in k if x in('atk','agi','atkP')) and len(k)>0)
    await E("(pdexAdd('wolf','g'),petUI(),0)");await A.wait_for_timeout(200);h=await A.evaluate("document.querySelector('#dB').innerText")
    chk('pet window shows rare form + book ✨',('ร่างสีหายาก' in h) and ('สีหายาก 1' in h) and ('✨' in h))
    await E("(closeDlg(),0)")
    chk('all forms draw',await E("(()=>{for(const rc of['g','s','l',0])for(const d of Object.keys(PETS))drawPet(200,200,d,1,'x',performance.now(),1,null,0,rc);return true})()"))
    await E("(me.pet.rc='l',save(true),0)");await A.wait_for_timeout(300)
    s=await A.evaluate("Object.keys(localStorage).map(k=>localStorage.getItem(k)||'').find(v=>v.includes('\"pens\"'))||''")
    chk('save keeps rc + rare book key','"rc":"l"' in s and '"wolf*"' in s)
    # garden at night
    await A.evaluate(NIGHT);await A.evaluate("__g.warp('forest',1200,1330)");await A.wait_for_timeout(3500)
    n=await E("[...mobs.values()].filter(m=>MT[m.t].pk==='mmoth').length");print('mmoth',n)
    chk('moonlight butterfly spawns in the garden at night',n>=1)
    await E("(PETS.mmoth.c=100,me.pet=null,me.pens=[],0)")
    got=None
    for i in range(20):
        got=await A.evaluate("""()=>{const ti=__g['(MT.findIndex(T=>T.pk==="mmoth"))'];const m=[...__g.mobs.values()].find(m=>m.t===ti);if(!m)return 'none';m.hp=1;const me=__g.me;me.x=m.rx+40;me.y=m.ry;me.tx=me.x;me.ty=me.y;me.at=m.id;__g['(petLure())'];return me.pet?me.pet.d:''}""")
        if got=='mmoth' or got=='none':break
        await A.wait_for_timeout(200)
    chk('catch moonlight butterfly',got=='mmoth')
    await A.wait_for_timeout(600);await A.screenshot(path='/tmp/t285a.png')
    await A.evaluate(DAY);await A.wait_for_timeout(2500)
    chk('it leaves when day comes',await E("[...mobs.values()].filter(m=>MT[m.t].pk==='mmoth').length")==0)
    # oasis + caravan
    await A.evaluate("()=>{window.__cvOn=true;__g.warp('desert',1200,1450)}");await A.wait_for_timeout(3500)
    chk('sand fox appears with the caravan',await E("[...mobs.values()].filter(m=>MT[m.t].pk==='sfox').length")>=1)
    await A.evaluate("()=>{const ti=__g['(MT.findIndex(T=>T.pk===\"sfox\"))'];const m=[...__g.mobs.values()].find(m=>m.t===ti);const me=__g.me;me.x=m.rx-70;me.y=m.ry+20;me.tx=me.x;me.ty=me.y;me.pet={d:'drake',n:'ทองคำ',cl:600,hu:80,rc:'g'}}")
    await A.wait_for_timeout(1500);await A.screenshot(path='/tmp/t285b.png')
    await A.evaluate("()=>{window.__cvOn=false}");await A.wait_for_timeout(2500)
    chk('fox leaves with the caravan',await E("[...mobs.values()].filter(m=>MT[m.t].pk==='sfox').length")==0)
    # dig
    await E("(me.pet={d:'sfox',n:'จิ้งจอก',cl:300,hu:80},0)");c0=await E("invCount('orange')+invCount('blue')")
    for i in range(25):
        await A.evaluate("()=>{const me=__g.me;me.fdT=1;me.tx=me.x+(me.tx>me.x?-300:300)}");await A.wait_for_timeout(250)
        if await E("invCount('orange')+invCount('blue')")>c0:break
    chk('sand fox digs things up while walking',await E("invCount('orange')+invCount('blue')")>c0)
    chk('no page errors '+str(errs[:2]),not errs)
    await b.close()
  print(f'{ok}/{ok+bad}')
asyncio.run(main())
