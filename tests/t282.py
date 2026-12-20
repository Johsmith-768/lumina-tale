# v0.9.90 mysterious unique set เซ็ตพรแห่งลูมินา: 5 items (uq nt, no source), set tiers 2/3/4/5, damage reduction, blessing (heal + invuln + 3 min cd), crown look, full-set aura, 2nd player sees aura flag.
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
IDS=[('lu_crown','head'),('lu_robe','armor'),('lu_cape','garment'),('lu_boots','shoes'),('lu_feather','acc1')]
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':780},locale='th-TH');await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,errs,'A',sv('พรลูมินา','kn',120,'main',[],100))
    E=lambda e:A.evaluate("e=>__g['('+e+')']",e)
    chk('VER 0.9.90+',await E("VER>='0.9.90'"))
    r=json.loads(await E("JSON.stringify(['lu_crown','lu_robe','lu_cape','lu_boots','lu_feather'].map(k=>IT[k]&&IT[k].uq&&IT[k].nt&&IT[k].lv===120))"));chk('5 unique items '+str(r),all(r))
    chk('no drop/shop source',await E("!JSON.stringify(MT).includes('lu_')"))
    async def wear(n):
        await A.evaluate("L=>{const m=__g.me;for(const[id,sl]of L){const u='t_'+id;if(!m.inv.find(x=>x.u===u))m.inv.push({u,id,q:1});m.eq[sl]=u}m._eb=null}",IDS[:n])
        await A.wait_for_timeout(300);return json.loads(await E("JSON.stringify(der(me).eb)"))
    e2=await wear(2);chk('2 pcs: all stats + hpP',e2.get('luk',0)>=3 and e2.get('hpP',0)>=6)
    e4=await wear(4);chk('4 pcs: mvs + ludr 5',e4.get('ludr')==5 and e4.get('mvs',0)>=8 and not e4.get('lubl'))
    e5=await wear(5);chk('5 pcs: blessing',e5.get('lubl')==1 and await E("luFull(me)"))
    chk('crown look',await E("lookHv(me)")=='lucrown')
    # blessing
    await E("(me.luT=0,me.lfInv=0,me.hp=Math.round(der(me).mhp*.3),0)")
    m=await E("hurtMe(Math.round(der(me).mhp*.1),MT[0],null,false),0")
    hp=await E("me.hp/der(me).mhp");inv=await E("me.lfInv>now()");print('after',hp,inv)
    chk('blessing heals + invulnerable',hp>0.4 and inv)
    await E("(me.lfInv=0,me.hp=Math.round(der(me).mhp*.3),0)");await E("(hurtMe(Math.round(der(me).mhp*.1),MT[0],null,false),0)")
    chk('cooldown blocks second blessing',await E("me.hp/der(me).mhp<.25"))
    await E("(me.hp=der(me).mhp,0)")
    await A.evaluate("()=>{const m=__g.me;for(const k of [...__g.mobs.keys()])__g.mobs.delete(k);m.x=1500;m.y=1700;m.tx=m.x;m.ty=m.y}");await A.wait_for_timeout(1200)
    await A.screenshot(path='/tmp/t282a.png')
    B=await page(ctx,errs,'B',sv('ดู','sw',60,'main',[],100))
    await B.evaluate("()=>{const m=__g.me;m.x=1540;m.y=1700;m.tx=m.x;m.ty=m.y}");await B.wait_for_timeout(3500)
    seen=await B.evaluate("[...__g.others.values()].some(o=>o.p&&o.p.lus===1)")
    chk('other player gets lus flag',seen)
    await B.screenshot(path='/tmp/t282b.png')
    await A.keyboard.press('i');await A.wait_for_timeout(500);await A.screenshot(path='/tmp/t282c.png');await A.keyboard.press('Escape')
    chk('no page errors '+str(errs[:2]),not errs)
    await b.close()
  print(f'{ok}/{ok+bad}')
asyncio.run(main())
