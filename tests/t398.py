# v0.9.9958 item icons read by the processor, kept on the device, portraits ready before the bag opens, fight A/B test
import asyncio,sys,json
sys.path.insert(0,'/tmp')
import h
from h import page,sv
from playwright.async_api import async_playwright
IV=[{'id':i,'q':1,'u':f'u{k}','r':0,'c':[]} for k,i in enumerate(['red','orange','blade','flame','saber','tsword','dagger','kris'])]
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[];ok=n=0
    def T(t,c,x=''):
      nonlocal ok,n;n+=1;ok+=bool(c);print('OK  ' if c else 'FAIL',t,'' if c else x)
    ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=2,locale='th-TH',has_touch=True,is_mobile=True);await ctx.add_init_script("localStorage.setItem('lumina-lang','th')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await ctx.new_page();A.on('pageerror',lambda x:e.append(str(x)));d=sv('ลูน่า','rk',120,'main',IV,900000,42)
    await A.add_init_script("if(!sessionStorage.getItem('__ld')){sessionStorage.setItem('__ld','1');localStorage.setItem('lumina-online-v2',"+json.dumps(d)+")}")
    async def enter(w):
      await A.goto(h.U);await A.wait_for_timeout(400);await A.click('#sxTitle');await A.wait_for_timeout(w)
      E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q);r=await E("[PW.err||'',PW.q.length,Object.keys(iconU).length,PORC.size,ICS.n]");await A.click('#bEnter');await A.click('[data-sx=lcode]');await A.fill('#lbCode','main');await A.click('[data-sx=lcodego]');await A.wait_for_timeout(2500);return E,r
    E,r=await enter(9000);T('character list: icons and both portraits made, no error',r[0]==''and r[1]==0 and r[2]>=6 and r[3]>=2,r)
    T('icons are drawn by the processor',await E("icon('red').getContext('2d').getContextAttributes().willReadFrequently===true"))
    k0=await E("PORC.size");await E("(window.DC_=0,window.dc0=drawChar0,me.tut=9,bgTab='wear',0)");await E("(invUI(),0)");await A.wait_for_timeout(400);k1=await E("PORC.size");T('opening the bag draws no new portrait',k1==k0,[k0,k1])
    r=await A.evaluate("()=>{const c=document.querySelector('#ivPor'),d=c.getContext('2d').getImageData(0,0,c.width,c.height).data;let n=0;for(let i=3;i<d.length;i+=4)if(d[i]>60)n++;return n}");T('the portrait is there',r>20000,r);await A.screenshot(path='/tmp/t398_bag.png')
    await E("(closeDlg(),me.hr=(me.hr+1)%HAIR.length,invUI(),0)");await A.wait_for_timeout(500);r=await A.evaluate("()=>{const c=document.querySelector('#ivPor'),d=c.getContext('2d').getImageData(0,0,c.width,c.height).data;let n=0;for(let i=3;i<d.length;i+=4)if(d[i]>60)n++;return n}");T('a new look is drawn after the window opened',r>20000,r)
    u=await E("iconU.red");await A.wait_for_timeout(4500);T('kept: queue empty',await E("ICS.q.length===0"))
    E,r=await enter(1200);T('next start: icons come from the device',r[4]>=6,r);T('the same picture',await E("iconU.red")==u)
    await A.evaluate("()=>new Promise(f=>{const r=indexedDB.open('lumina-icons',1);r.onsuccess=()=>{const s=r.result.transaction('i','readwrite').objectStore('i');s.put('data:image/png;base64,AA','0.1|red');s.put('javascript:1',__g.VER+'|blue').onsuccess=()=>{r.result.close();f()}}})")
    E,r=await enter(1200);k=await A.evaluate("()=>new Promise(f=>{const r=indexedDB.open('lumina-icons',1);r.onsuccess=()=>{const q=r.result.transaction('i').objectStore('i').getAllKeys();q.onsuccess=()=>{r.result.close();f(q.result)}}})");T('old versions are thrown away',not any(x.startswith('0.1') for x in k));T('only pictures are taken',not str(await E("iconU.blue||''")).startswith('java'))
    await E("(()=>{me.tut=9;for(const k of['hsp','bb','thq'])me.sk[k]=10;['hsp','thq','bb'].forEach((k,i)=>me.hot[i]=k);renderBar();warp('desert',1500,1950);return 0})()");await A.wait_for_timeout(3500)
    await E("(window.US_={},window.uo_=useSk,useSk=id=>{US_[id]=(US_[id]||0)+1;return uo_(id)},gpuProbe(1),0)");await A.wait_for_timeout(13000);r=await A.evaluate('US_');T('fight test: uses the blows only',r.get('hsp') and r.get('bb') and not r.get('thq'),r);T('fight test: switches the buttons off and on',await E("GP.ft===1&&GP.base.length>=1"))
    await A.wait_for_timeout(100000);r=await E("[GP.on,GP.res.length,gpText().split('\\n')[0]]");T('fight test ends with 8 lines',r[0]==0 and r[1]==8 and 'fight rk' in r[2],r);T('everything is back',await E("addFx===GP.fx0[0]&&num===GP.fx0[2]&&!document.body.classList.contains('gpNoB')&&!me.god"));print(await E("gpText()"))
    T('no page errors',not e,e[:2]);print(f'{ok}/{n}');await b.close()
asyncio.run(m())
