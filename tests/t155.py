import asyncio,json
exec(open('/tmp/t80.py').read().split('\nasync def main')[0])
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':412,'height':735},device_scale_factor=2,has_touch=True,is_mobile=True);await ctx.add_init_script(path='/tmp/fake3.js');await ctx.add_init_script("localStorage.setItem('lumina-lang','th');localStorage.setItem('lumina-hint-menu','1')")
    inv=[{'u':'w','id':'jur','q':1,'r':5,'c':[]},{'u':'ik','id':'ikatar','q':1}]
    d=json.loads(sv('ลูมิน่า','as',80,'roomWS2',inv,5000,jlv=45));s=d['slots'][0];s['map']='volcano';s['eq']={'weapon':'w'}
    P=await page2(ctx,errs,'A',json.dumps(d));await P.wait_for_timeout(2500);await P.evaluate("()=>{for(const e of document.querySelectorAll('[id^=tut]'))e.remove()}")
    W=lambda:P.evaluate("()=>[__g.me.eq.weapon,__g.me.eq.shield]")
    print('btn before sets:',await P.evaluate("()=>{const b=document.getElementById('wsB');return b?!b.hidden:'none'}"))
    await P.evaluate("()=>document.querySelector('[data-act=inv]').click()");await P.wait_for_timeout(200);await P.click('[data-bgt=wear]');await P.wait_for_timeout(200)
    await P.click('[data-wssave=a]');await P.wait_for_timeout(200)
    await P.evaluate("()=>{__g.equip(__g.me.inv.find(x=>x.u==='ik'))}");await P.wait_for_timeout(100)
    await P.evaluate("()=>invUI()");await P.wait_for_timeout(200);await P.click('[data-wssave=b]');await P.wait_for_timeout(200)
    await P.evaluate("()=>{__g.equip(__g.me.inv.find(x=>x.u==='w'));invUI()}");await P.wait_for_timeout(300)
    await P.screenshot(path='/tmp/el/w_inv.png')
    print('ws saved:',await P.evaluate("JSON.stringify(__g.me.ws)"),'cur weapon',await W())
    print('btn hidden while dlg open:',await P.evaluate("()=>{const b=document.getElementById('wsB');return b?b.hidden:'none'}"))
    await P.evaluate("()=>__g.closeDlg()");await P.wait_for_timeout(300)
    # target fire mob
    await P.evaluate("""()=>{const me=__g.me,X=me.x,Y=me.y;let m=[...__g.mobs.values()].find(q=>__g.MT[q.t].n==='ซาลาแมนเดอร์');if(!m){const ti=__g.MT.findIndex(T=>T.n==='ซาลาแมนเดอร์');__g.spawnMob(ti,X+130,Y-20,-2);m=[...__g.mobs.values()].filter(q=>q.t===ti).pop()}for(const q of __g.mobs.values())if(q!==m){q.x=q.rx=q.sx=q.dx=X+3000}
      window.__pin=setInterval(()=>{for(const k of['x','rx','sx','dx'])m[k]=X+130;for(const k of['y','ry','sy','dy'])m[k]=Y-20;m.tg='';m.hp=__g.MT[m.t].hp;me.x=X;me.y=Y;me.tx=X;me.ty=Y;me.at=m.id;me.atkA=0;me.huT=window.__hu||0},30)}""")
    await P.wait_for_timeout(500)
    print('btn:',await P.evaluate("()=>{const b=document.getElementById('wsB'),t=document.getElementById('wsTag');return[!b.hidden,b.className,b.textContent,t&&!t.hidden&&t.textContent]}"))
    await P.screenshot(path='/tmp/el/w_glow.png')
    bb=await P.locator('#wsB').bounding_box();cx=bb['x']+bb['width']/2;cy=bb['y']+bb['height']/2
    await P.mouse.click(cx,cy);await P.wait_for_timeout(200)
    print('after tap (out of combat):',await W())
    await P.wait_for_timeout(300);await P.screenshot(path='/tmp/el/w_cd.png')
    await P.mouse.click(cx,cy);await P.wait_for_timeout(200);print('tap during cooldown:',await W())
    await P.wait_for_timeout(3000)
    await P.evaluate("()=>{window.__hu=performance.now()+600000}");await P.wait_for_timeout(100)
    await P.mouse.click(cx,cy);await P.wait_for_timeout(350)
    r=await P.evaluate("()=>{const a0=__g.me.atkA;__g.basic([...__g.mobs.values()][0]);return [!!__g.me.wsD,__g.me.atkA===a0]}");print('in combat: drawing,basic blocked:',r,await W())
    print('DOM during draw:',await P.evaluate("document.getElementById('wsB').innerHTML.slice(0,400)"));await P.screenshot(path='/tmp/el/w_draw.png')
    await P.wait_for_timeout(700);print('after draw:',await W())
    # cast block
    await P.wait_for_timeout(3100);await P.evaluate("()=>{__g.me.cast={t0:performance.now(),end:performance.now()+5000,id:'x'}}");await P.mouse.click(cx,cy);await P.wait_for_timeout(300);print('during cast:',await W(),await P.evaluate("!!__g.me.wsD"));await P.evaluate("()=>{__g.me.cast=null}")
    # persistence + missing item
    await P.evaluate("()=>{window.__hu=0;__g.save&&0}");await P.evaluate("()=>{const m=__g.me;m.inv=m.inv.filter(x=>x.u!=='ik');if(m.eq.weapon==='ik')m.eq.weapon='w'}");await P.wait_for_timeout(3100)
    await P.mouse.click(cx,cy);await P.wait_for_timeout(300);print('missing item swap:',await W(),await P.evaluate("JSON.stringify(__g.me.ws)"))
    print('ERR',errs[:4]);await b.close()
asyncio.run(main())
