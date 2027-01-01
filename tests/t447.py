# v0.99653 the country village: square safe zone, monsters outside, keepers of the inn take turns, props, fading, night lights, maps, nothing broken
import sys;sys.path.insert(0,'/tmp')
from h import *
ok=bad=0
def T(n,c,x=''):
    global ok,bad
    ok+=bool(c);bad+=not c;print('ok ' if c else 'BAD',n,'' if c else x)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[];ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=2,locale='th-TH')
    await ctx.add_init_script("window.__inM=3;window.__duskT=0")
    A=await ctx.new_page();A.on('pageerror',lambda x:e.append(str(x)[:300]));await A.close()
    A=await page(ctx,e,'x',sv('คุณ','kn',60,'main',[],1000,50));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q)
    await E("(me.tut=9,me.god=1,0)");await A.wait_for_timeout(6000)
    T('square: corner is safe, outside is not',await E("inTown(2030,2030)&&inTown(1170,1170)&&!inTown(2050,1600)&&!inTown(1600,2045)"))
    T('every keeper of the village stands inside',await E("NPC.filter(n=>n.k!=='berk'&&!n.fk&&!inTown(n.x,n.y)).map(n=>n.k).join()")=='')
    T('market plots inside',await E("TPLT.every(q=>inTown(q[0],q[1]))"))
    r=await E("(()=>{let n=0,near=0;for(let i=0;i<3000;i++){const s=pickSpawn(i%3,[]);if(inTown(s.x,s.y))n++;if(inSq(TOWN,s.x,s.y,119))near++}return[n,near]})()");T('3000 births: none in the village, none within 120 of the fence',r[0]==0 and r[1]==0,r)
    r=await E("(()=>{const m=[...mobs.values()].find(m=>!MT[m.t].boss);if(!m)return'no mob';const out=[];for(const[x,y]of[[1600,1500],[2030,2030],[1180,1600],[1600,2020]]){m.x=m.rx=x;m.y=m.ry=y;m.tg=null;hostTick(.016);out.push(inTown(m.x,m.y))}return out.join()})()");T('a monster inside is put outside',r=='false,false,false,false',r)
    r=await E("(()=>{const m=[...mobs.values()].find(m=>!MT[m.t].boss),o=MT[m.t].boss;try{MT[m.t].boss=1;m.x=1600;m.y=2100;m.tg=null;hostTick(.016);return[m.x,m.y]}finally{MT[m.t].boss=o}})()");T('a boss stays 200 from the fence',abs(r[1]-1600)>=630 or abs(r[0]-1600)>=630,r)
    T('no tree of the map in water, fields, farm houses',await E("deco.filter(d=>!d.vl&&(vlBusy(d.x,d.y,0)||inTown(d.x,d.y))).length")==0)
    T('two worlds are the same for everybody',await E("(()=>{const f=()=>deco.map(d=>[d.k,d.x|0,d.y|0]).join();const a=f();genWorld(MAPS.field);edgeGen();return a===f()})()"))
    # keepers
    T('day: the wife only',await E("[NPC.some(n=>n.k==='innw'),NPC.some(n=>n.k==='innm')].join()")=='true,false')
    await E("(me.x=me.tx=1316,me.y=me.ty=1420,0)");await A.evaluate("window.__inM=15.2");await A.wait_for_timeout(4200)
    T('evening change: both, and they talk',await E("NPC.some(n=>n.k==='innw')&&NPC.some(n=>n.k==='innm')&&!!NPC.find(n=>n.k==='innw')._b"))
    await A.screenshot(path='/tmp/o/t447a.png');await A.wait_for_timeout(2200);T('he answers',await E("!!NPC.find(n=>n.k==='innm')._b"))
    await A.evaluate("window.__inM=17;window.__duskT=1");await A.wait_for_timeout(3500);T('night: the husband only, in his place',await E("!NPC.some(n=>n.k==='innw')&&Math.abs(NPC.find(n=>n.k==='innm').x-1316)<2"))
    await A.screenshot(path='/tmp/o/t447b.png')
    await E("(openNpc(NPC.find(n=>n.k==='innm')),0)");await A.wait_for_timeout(500);t=await A.inner_text('#dlg');T('he talks about the rooms',('ห้องพัก' in t or 'rooms' in t),t[:200]);await A.screenshot(path='/tmp/o/t447c.png')
    await A.click('[data-inq]');await A.wait_for_timeout(300);T('another line',await A.inner_text('#dlg')!=t);await E("(closeDlg(),0)")
    await A.evaluate("window.__inM=19.7");await A.wait_for_timeout(6500);T('morning change: both',await E("NPC.filter(n=>/^inn/.test(n.k)).length")==2)
    await A.evaluate("window.__inM=3;window.__duskT=0");await A.wait_for_timeout(3500);T('day again: she alone, list as before',await E("NPC.filter(n=>/^inn/.test(n.k)).map(n=>n.k).join()")=='innw')
    # fading
    await E("(me.x=me.tx=1272,me.y=me.ty=1300,0)");await A.wait_for_timeout(1200);T('the inn fades while I stand behind it',await E("TP.find(p=>p.k==='v_inn')._a<.4"));await A.screenshot(path='/tmp/o/t447d.png')
    await E("(me.x=me.tx=1272,me.y=me.ty=1400,0)");await A.wait_for_timeout(1200);T('and comes back',await E("TP.find(p=>p.k==='v_inn')._a===1"))
    # taps
    for k in('heal','shop','refine','job','eqshop','quest','stor','guild','hair','tower','craft','mkt','berk','arena'):
        r=await E(f"(()=>{{const n=NPC.find(n=>n.k==='{k}');me.x=me.tx=n.x;me.y=me.ty=n.y+40;try{{openNpc(n);const o=!$('#dlg').hidden;closeDlg();return o}}catch(x){{return x.message}}}})()");T('window opens: '+k,r is True,r)
    # maps
    await E("(me.x=me.tx=1600,me.y=me.ty=1720,0)");await A.wait_for_timeout(300);await A.click('#mm');await A.wait_for_timeout(500);await A.click('[data-wm=near]');await A.wait_for_timeout(900);T('near view is the plan of the village',await E("$('#mm').width===720"));await A.screenshot(path='/tmp/o/t447e.png');await E("(WM.pass=1,$('#mm').click(),WM.pass=0,0)")
    # shops on plots
    T('plots free',await E("tpFreeN()")==8)
    # other map and back
    await E("(setMap('forest'),0)");await A.wait_for_timeout(1500);T('props only on the field',await E("TP.length")==0);await E("(setMap('field'),me.x=me.tx=1600,me.y=me.ty=1720,0)");await A.wait_for_timeout(1500);T('back: props again',await E("TP.length")>90)
    T('letter once, saved',await E("(()=>{me.cn.tv=0;const a=me.mail?me.mail.length:0;townMail();const c=me.cn.tv;townMail();return c})()")==1)
    for q in(0,1,2):
        await E(f"(GFX={q},0)");await A.wait_for_timeout(300)
    await A.evaluate("window.__duskT=1");await E("(setNight('light'),0)");await A.wait_for_timeout(700);await A.screenshot(path='/tmp/o/t447f.png')
    T('draw errors none',await E("ERRL.length")==0,await E("JSON.stringify(ERRL).slice(0,500)"));T('no page errors',not e,e[:2]);print(f'{ok}/{ok+bad}');await b.close()
asyncio.run(main())
