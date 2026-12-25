import asyncio,json
from playwright.async_api import async_playwright
U='http://localhost:8765/dbg.html'
def sv(n,c,lv,code,inv,z,jlv=50,sk=None,st=None):return json.dumps({'slots':[{'n':n,'c':c,'lv':lv,'exp':0,'jlv':jlv,'jexp':0,'skp':0,'sk':sk or {'basic':9,'aid':1},'hot':[],'hr':2,'st':st or {'str':60,'agi':40,'vit':40,'int':60,'dex':50,'luk':5},'free':0,'z':z,'inv':inv,'eq':{},'code':code,'ts':9},None,None],'sel':0})
async def page(ctx,errs,tag,data):
    P=await ctx.new_page();P.on('pageerror',lambda e:errs.append(tag+' '+str(e)+' @@ '+(e.stack or '')[:300]))
    await P.add_init_script("if(!sessionStorage.getItem('__ld')){sessionStorage.setItem('__ld','1');localStorage.setItem('lumina-online-v2',"+json.dumps(data)+");localStorage.removeItem('lumina-storage');}")
    await P.goto(U);await P.wait_for_timeout(400);await P.click('#sxTitle');await P.click('#bEnter');await P.click('[data-sx=lcode]');await P.fill('#lbCode',[x for x in json.loads(data)['slots'] if x][0].get('code') or 'main');await P.click('[data-sx=lcodego]');await P.wait_for_timeout(600);return P
def npc(k):return "()=>{const n=__g.NPC.find(n=>n.k==='%s');__g.me.x=n.x;__g.me.y=n.y+40;__g.me.tx=__g.me.x;__g.me.ty=__g.me.y;__g.openNpc(n)}"%k
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':780});await ctx.add_init_script(path='/tmp/fake3.js')
    # ---- 3rd job
    A=await page(ctx,errs,'A',sv('เอ','wz',70,'g1',[{'u':'r1','id':'red','q':20},{'u':'s1','id':'blade','q':1,'r':5,'c':['c_wolf']}],20000,sk={'basic':9,'aid':1,'fb':10,'jt':5}))
    await A.evaluate(npc('job'));await A.wait_for_timeout(200);await A.evaluate("__g.changeJob('wl')");await A.wait_for_timeout(300)
    print('job ->',await A.evaluate("[__g.me.c,__g.me.jlv,document.querySelectorAll('#dB .tabs button').length]"))
    await A.evaluate("()=>{__g.me.skp=10;__g.me.lv=99;__g.me.exp=0}");await A.evaluate("__g.gainExp(5e7,1)");print('lv cap ->',await A.evaluate("__g.me.lv"))
    await A.evaluate("()=>{__g.me.sk.crk=5;__g.me.hot.push('crk');__g.renderBar();__g.me.sp=999;__g.me.x=1600;__g.me.y=1100;__g.me.tx=1600;__g.me.ty=1100;for(const m of [...__g.mobs.values()])__g.mobs.delete(m.id);__g.spawnMob(3,1750,1100,0);__g.spawnMob(3,1780,1130,0)}")
    await A.keyboard.press('Escape');await A.wait_for_timeout(200)
    h0=await A.evaluate("[...__g.mobs.values()].map(m=>m.hp)");await A.evaluate("__g.useSk('crk')");await A.wait_for_timeout(2600)
    print('crimson rock: hp',h0,'->',await A.evaluate("[...__g.mobs.values()].map(m=>m.hp)"),'mobs left',await A.evaluate("__g.mobs.size"))
    await A.screenshot(path='/tmp/t3.png')
    # ---- storage
    await A.evaluate(npc('stor'));await A.wait_for_timeout(200)
    await A.click('[data-kv=stor]');await A.wait_for_timeout(300);await A.click('[data-kside=bag]');await A.click('[data-ksel="r1"]');await A.click('[data-kn=all]');await A.click('[data-kmove]');await A.wait_for_timeout(300)
    await A.click('[data-ksel="s1"]');await A.click('[data-kmove]');await A.wait_for_timeout(300);await A.click('.kbk');await A.click('[data-kv=bank]');await A.wait_for_timeout(300);await A.fill('#stZ','5000');await A.click('[data-szput]');await A.wait_for_timeout(300)
    print('stor after put:',await A.evaluate("[__g.STOR.inv.map(x=>x.id+'x'+x.q+'+'+x.r+x.c.join()),__g.STOR.z,__g.me.z,__g.invCount('red'),JSON.parse(localStorage.getItem('lumina-storage')).inv.length]"))
    await A.click('.kbk');await A.click('[data-kv=stor]');await A.wait_for_timeout(300);await A.click('[data-kside=stor]');await A.click('[data-ksel="s1"]');await A.click('[data-kmove]');await A.wait_for_timeout(300)
    await A.click('#kGrid [data-ksel]');await A.fill('#kNum','1');await A.click('[data-kmove]');await A.wait_for_timeout(300)
    print('stor after get:',await A.evaluate("[__g.STOR.inv.map(x=>x.id+'x'+x.q).join(),__g.me.inv.map(x=>x.id+'x'+x.q+'+'+(x.r|0)+(x.c||[]).join()).join()]"))
    await A.screenshot(path='/tmp/stor.png')
    # ---- guild
    await A.evaluate(npc('guild'));await A.wait_for_timeout(200);await A.fill('#gName','ลูมินาไนท์');await A.click('[data-gucr="0:round"]');await A.click('[data-gmk]')
    print('guild made:',await A.evaluate("[JSON.stringify(__g.me.gd),__g.me.z]"))
    _bd=json.loads(sv('บี','ac',40,'g1',[],100,jlv=30));_bd['slots'][0]['ts']=9e12;B=await page(ctx,errs,'B',json.dumps(_bd))
    await B.evaluate("()=>{const m=__g.me;m.x=1600;m.y=1750;m.tx=m.x;m.ty=m.y}");await A.evaluate("()=>{__g.closeDlg&&0;const m=__g.me;m.x=1650;m.y=1750;m.tx=m.x;m.ty=m.y}");await A.keyboard.press('Escape');await A.wait_for_timeout(1200)
    k=await A.evaluate("[...__g.others.keys()][0]")
    await A.evaluate("k=>{const b=document.createElement('button');b.dataset.ginv=k;document.querySelector('#dB').appendChild(b);b.click()}",k)
    await B.wait_for_timeout(1000);await B.click('[data-gacc]');await B.wait_for_timeout(300)
    print('B guild:',await B.evaluate("JSON.stringify(__g.me.gd)"))
    await A.fill('#chatIn','x') if False else None
    await A.evaluate("()=>{document.querySelector('#chatIn')}")
    await A.keyboard.press('Enter');await A.keyboard.type('/g สวัสดีชาวกิลด์');await A.keyboard.press('Enter');await B.wait_for_timeout(1500)
    print('B log has guild chat:',await B.evaluate("document.querySelector('#log').innerText.includes('สวัสดีชาวกิลด์')"))
    await B.evaluate("()=>{__g.me.x=1640;__g.me.y=1150}");await B.wait_for_timeout(600);await B.screenshot(path='/tmp/guild.png')
    await B.click('[data-act=menu]');await B.click('[data-act=stat]');await B.click('[data-gui]');await B.wait_for_timeout(200);print('B guild window:',(await B.inner_text('#dB'))[:120].replace('\n',' | '))
    await B.screenshot(path='/tmp/guildui.png');await B.keyboard.press('Escape')
    # ---- tower (both enter)
    for P in (A,B):await P.evaluate("()=>{__g.me.lv=Math.max(__g.me.lv,30);__g.warp('tower',700,1180)}")
    await A.wait_for_timeout(3500)
    print('tower state A',await A.evaluate("[__g.MAP.id,JSON.stringify(__g.TW),__g.isHost()]"),'B',await B.evaluate("[__g.MAP.id,JSON.stringify(__g.TW),__g.isHost()]"))
    H=A if await A.evaluate("__g.isHost()") else B
    await H.evaluate("()=>{__g.TW.t=0}");await H.wait_for_timeout(800)
    for f in range(5):
        print(' floor',f+1,'mobs',await H.evaluate("__g.mobs.size"),await H.evaluate("JSON.stringify(__g.TW)"))
        if f==4:await H.screenshot(path='/tmp/tboss.png')
        for _ in range(6):
            await H.evaluate("()=>{for(const m of [...__g.mobs.values()])__g.hostHit(m.id,9e9,'zz',0,0,0)}");await H.wait_for_timeout(400)
        await H.wait_for_timeout(400);await H.evaluate("()=>{if(__g.TW.s===3)__g.TW.t=0}");await H.wait_for_timeout(700)
    await B.wait_for_timeout(1200)
    for P,n in ((A,'A'),(B,'B')):print(n,'end',await P.evaluate("[JSON.stringify(__g.TW),__g.me.twT>0,document.querySelector('#log').innerText.split('\\n').filter(s=>s.includes('หีบ')).join('|')]"))
    await B.screenshot(path='/tmp/tower.png')
    print('ERR',errs,await A.evaluate("window.__perr"));await b.close()
asyncio.run(main())
