# v0.9.92 ดาบขนนกอรุณ lu_sword: unique mysterious item, signature look, luas speeds attacks (×0.94) and turns into ATK% at the 250 ms cap, butterfly proc hits + heals, chance +4 with full Lumina set.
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
    A=await page(ctx,errs,'A',sv('ขนนก','kn',99,'main',[],100))
    E=lambda e:A.evaluate("e=>__g['('+e+')']",e)
    chk('VER 0.9.92+',await E("VER>='0.9.92'"))
    chk('item unique, sword, no source',await E("(()=>{const I=IT.lu_sword;return I&&I.uq&&I.nt&&I.wt==='sword'&&!I.two&&I.lv===120&&!JSON.stringify(MT).includes('lu_sword')})()"))
    await A.evaluate("()=>{const m=__g.me;m.inv.push({u:'t_sw',id:'lu_sword',q:1});m.eq.weapon='t_sw';m.eq.shield=null;m._eb=null}")
    chk('signature look',await E("wsOf(me)")=='lu_sword')
    r=json.loads(await E("(()=>{const s0={...me.st};me.st.agi=1;me.st.dex=1;me._eb=null;const a=der(me).delay;IT.lu_sword.luas=0;me._eb=null;const b=der(me).delay;IT.lu_sword.luas=6;me._eb=null;me.st.agi=99;me.st.dex=99;me._eb=null;const D1=der(me);IT.lu_sword.luas=0;me._eb=null;const D0=der(me);IT.lu_sword.luas=6;me._eb=null;Object.assign(me.st,s0);return JSON.stringify([a,b,D1.delay,D1.atk,D0.atk])})()"))
    print(r)
    chk('attack delay ×0.94 below the cap',abs(r[0]/r[1]-0.94)<0.01)
    chk('at the cap: delay 250 and ATK higher',r[2]==250 and r[3]>r[4])
    hp=await A.evaluate("""()=>{const ms=[...__g.mobs.values()].filter(m=>m.hp>0&&!__g['(MT)'][m.t].boss);const m=ms[0];const me=__g.me;me.x=m.rx+50;me.y=m.ry;me.tx=me.x;me.ty=me.y;window.__m=m;return m.hp}""")
    await E("(IT.lu_sword.lusw=100,me._eb=null,me.hp=Math.round(der(me).mhp*.5),0)");h0=await E("me.hp")
    await A.evaluate("()=>{__g['(cardProc)'](window.__m,10)}");await A.wait_for_timeout(700)
    hp2=await A.evaluate("window.__m.hp");h1=await E("me.hp");print('proc',hp,hp2,h0,h1)
    chk('butterfly proc damages + heals',hp2<hp and h1>h0)
    await E("(IT.lu_sword.lusw=8,me._eb=null,0)")
    chk('no page errors '+str(errs[:2]),not errs)
    await A.evaluate("()=>{const m=__g.me;for(const k of [...__g.mobs.keys()])__g.mobs.delete(k);m.x=1265;m.y=1340;m.tx=m.x;m.ty=m.y;m.c='kn';m.hp=99999}");await A.wait_for_timeout(1500)
    await A.screenshot(path='/tmp/t283w.png',clip={'x':135,'y':280,'width':120,'height':140})
    await A.keyboard.press('i');await A.wait_for_timeout(500);await A.screenshot(path='/tmp/t283i.png')
    await b.close()
  print(f'{ok}/{ok+bad}')
asyncio.run(main())
