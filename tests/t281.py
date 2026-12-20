# v0.9.89 pets: pen (store/swap, catch with a pet moves old one to the pen), pet book, closeness-900 skills (heal, bite), 6 new species, save keeps pens.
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
    ctx=await b.new_context(viewport={'width':390,'height':780},locale='th-TH');await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,errs,'A',sv('เลี้ยง','kn',60,'main',[],100))
    E=lambda e:A.evaluate("e=>__g['('+e+')']",e)
    chk('VER 0.9.89+',await E("VER>='0.9.89'"))
    r=json.loads(await E("JSON.stringify(['hopshr','smoth','gsprite','teagle','jelly','rdrone'].map(d=>petMT(d)>=0&&!!PETS[d]))"));chk('6 new species drawable '+str(r),all(r))
    chk('18 species',await E("Object.keys(PETS).length")==18)
    await E("(me.pet={d:'wolf',n:'โฮ่ง',cl:950,hu:80},me.pens=[],me.pdex={wolf:1},PSKT.n=1e15,0)")
    await E("(petUI(),0)");await A.wait_for_timeout(300)
    h=await A.evaluate("document.querySelector('#dB').innerText")
    chk('pet window shows pen + book + skill',('คอกสัตว์เลี้ยง' in h or 'Pet Pen' in h) and ('ช่วยตี' in h) and ('ใช้งานอยู่' in h) and ('1/18' in h))
    await A.screenshot(path='/tmp/t281a.png')
    await E("(penStore(),0)");chk('store → pen 1, no pet',await E("!me.pet&&me.pens.length===1"))
    await E("(penSwap(0),0)");chk('take out → pet back, pen empty',await E("me.pet&&me.pet.n==='โฮ่ง'&&me.pens.length===0"))
    # catch slime with a pet out -> old pet into pen
    await E("(closeDlg(),0)")
    got=0
    for i in range(25):
        res=await A.evaluate("""()=>{const ms=[...__g.mobs.values()].filter(m=>__g['(MT)'][m.t].d==='slime'&&m.hp>0);if(!ms.length)return 'none';const m=ms[0];const me=__g.me;me.x=m.rx+40;me.y=m.ry;me.tx=me.x;me.ty=me.y;me.at=m.id;__g['(petLure())'];return me.pet.d}""")
        if res=='slime':got=1;break
        if res=='none':break
        await A.wait_for_timeout(150)
    print('lure',res)
    chk('caught slime, wolf moved to pen, book 2',got and await E("me.pens.length===1&&me.pens[0].d==='wolf'&&pdexN()===2"))
    # heal skill
    await E("(me.pet.cl=950,PSKT.n=0,me.hp=Math.round(der(me).mhp*.5),0)");h0=await E("me.hp")
    await A.wait_for_timeout(1200);h1=await E("me.hp");mh=await E("der(me).mhp");print('heal',h0,h1,mh)
    chk('heal skill restores ~4% HP',h1-h0>=mh*.035)
    # bite skill
    await E("(me.pet={d:'wolf',n:'โฮ่ง',cl:950,hu:80},PSKT.n=0,0)")
    hp=await A.evaluate("""()=>{const ms=[...__g.mobs.values()].filter(m=>m.hp>0&&!__g['(MT)'][m.t].boss);const m=ms[0];const me=__g.me;me.x=m.rx+60;me.y=m.ry;me.tx=me.x;me.ty=me.y;me.at=m.id;me.atkA=__g['(now())'];window.__bm=m;return m.hp}""")
    await A.wait_for_timeout(700);hp2=await A.evaluate("window.__bm.hp");print('bite',hp,hp2)
    chk('bite skill hits the target',hp2<hp)
    await E("(me.pet.cl=500,0)");chk('no skill under 900',await E("!petSkOn(me.pet)"))
    await E("(me.pens=[{d:'jelly',n:'วุ้น',cl:300,hu:50}],save(true),0)");await A.wait_for_timeout(300)
    s=await A.evaluate("Object.keys(localStorage).map(k=>localStorage.getItem(k)||'').find(v=>v.includes('\"pens\"'))||''")
    chk('save holds pens + pdex','"jelly"' in s and '"pdex"' in s)
    chk('no page errors '+str(errs[:2]),not errs)
    await b.close()
  print(f'{ok}/{ok+bad}')
asyncio.run(main())
