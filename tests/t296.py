# v0.9.935 character look v2: every class × state draws without errors, eye shapes, salon (eyes free), creation screen, sync clamp, Lumi outfit, GFX 0, save.
import asyncio,sys,json,base64
sys.path.insert(0,'/tmp')
from h import page,sv,npc
from playwright.async_api import async_playwright
SHEET=r"""()=>{const c=document.createElement('canvas');c.width=1960;c.height=1560;const x=c.getContext('2d');x.fillStyle='#8abf74';x.fillRect(0,0,1960,1560);const C=['nv','sw','kn','rk','tp','mg','wz','wl','ar','ht','rg','ac','pr','ab','th','as','gx','ro','sc','mc','bs','mt'].filter(k=>__g.CLS[k]);const og=__g['g'];let n=0,bad=[];
 const put=(k,o,t)=>{const X=70+(n%14)*138,Y=200+Math.floor(n/14)*255;n++;x.save();x.setTransform(2.3,0,0,2.3,X,Y);try{window.__d(x,k,o,t)}catch(e){bad.push(k+' '+e.message)}x.restore()};
 const B={f:1,wk:0,mv:false,atkA:-1e9,x:0,y:0,hair:'#c8702a',hs:0};C.forEach((k,i)=>put(k,{...B,hs:i%20,hair:__g['HAIR'][i%__g['HAIR'].length]},900+i*50));
 for(const k of['sw','mg','ar','th','ac','mc'])put(k,{...B,hs:6,atkA:5000},5120);put('sw',{...B,castP:1},900);put('sw',{...B,dead:1},900);put('sw',{...B,sit:1},900);put('kn',{...B,f:-1,mv:true,wk:2},900);
 for(const r of[7,9,10])put('nv',{...B,hs:12,wr:r,ar:r,hrf:r,hv:'crown',wt:'sword'},900);put('nv',{...B,hs:3,hv:'cat',ey:'gl'},900);put('nv',{...B,hs:18,hv:'lucrown',ws:'lu_sword',wt:'sword'},900);
 for(const s of Object.keys(__g['SKN']))put('sw',{...B,hs:1,skn:s,wt:s==='lumi'?'none':'sword'},900);
 return{u:c.toDataURL(),bad,n}}"""
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[];ok=0;n=0
    ctx=await b.new_context(viewport={'width':390,'height':780},locale='th-TH',device_scale_factor=2.75);await ctx.add_init_script("try{if(!localStorage.getItem('lumina-gfx'))localStorage.setItem('lumina-gfx','2')}catch(e){}");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,errs,'A',sv('มะลิ','sw',60,'main',[],100))
    def chk(c,msg):
      nonlocal ok,n;n+=1;ok+=bool(c);print('OK ' if c else 'FAIL',msg)
    E=lambda s:A.evaluate("s=>__g['(('+s+'))']",s)
    await A.wait_for_timeout(2500)
    await E("(window.__d=(x,k,o,t)=>{const s=g;g=x;try{drawChar0(k,o,t)}finally{g=s}},0)")
    for q in(2,0):
      await E("(GFX=%d,0)"%q);r=await A.evaluate(SHEET);open(f'/tmp/t296_{q}.png','wb').write(base64.b64decode(r['u'].split(',')[1]));chk(not r['bad'],f"GFX {q}: {r['n']} looks drawn {r['bad'][:2]}")
    await E("(GFX=2,0)")
    chk(await E("me.hs===0"),'old character keeps its style')
    # salon
    await E("(me.hs=2,me.hairFree=1,me.z=50,hairSel=null,me.x=me.tx=NPC.find(n=>n.k==='hair').x,me.y=me.ty=NPC.find(n=>n.k==='hair').y+30,openNpc(NPC.find(n=>n.k==='hair')),0)");await A.wait_for_timeout(200)
    chk(await A.locator('#dB [data-hes]').count()==4 and await A.locator('#dB [data-hes="0"].on').count()==1,'4 eye shapes, round is the default')
    await A.click('#dB [data-hes="2"]');await A.wait_for_timeout(200);await A.screenshot(path='/tmp/t296_salon.png');await A.click('#dB [data-hok]')
    chk(await E("me.hs===12&&me.z===50"),'eyes change for free')
    await A.click('#dB [data-hhs="4"]');await A.click('#dB [data-hok]');chk(await E("me.hs===12"),'hair change still costs')
    await E("(me.z=5000,0)");await A.click('#dB [data-hok]');chk(await E("me.hs===14&&me.z===2000"),'style changes, eye shape stays');await E("(closeDlg(),0)")
    # sprites
    await E("(me.x=TOWN.x+110,me.y=TOWN.y+150,me.tx=me.x,me.ty=me.y,0)");await A.wait_for_timeout(2500);await A.screenshot(path='/tmp/t296_town.png')
    chk(await E("NPC.find(n=>n.k==='stor').skn==='lumi'&&NPCC.stor.key.includes('lumi')"),'Lumi sprite uses her outfit')
    await E("(me.x=me.tx=NPC.find(n=>n.k==='stor').x,me.y=me.ty=NPC.find(n=>n.k==='stor').y+30,openNpc(NPC.find(n=>n.k==='stor')),0)");await A.wait_for_timeout(400);await A.screenshot(path='/tmp/t296_stor.png');await E("(closeDlg(),0)")
    await E("(save(true),0)");await A.wait_for_timeout(300);await A.reload();await A.wait_for_timeout(500);await A.click('#sxTitle');await A.wait_for_timeout(700);await A.screenshot(path='/tmp/t296_sel.png')
    await A.evaluate("()=>{__g['(sxShow(\"new\"),renderNew(),0)']}");await A.wait_for_timeout(300)
    chk(await A.locator('#sxEs button').count()==4,'creation screen has eyes')
    await A.click('[data-ntb=es]');await A.click('#sxEs [data-es="3"]');await A.click('[data-ntb=hs]');await A.click('#sxHs [data-hs="1"]');await A.wait_for_timeout(400);chk(await E("hsel")==16,'creation packs style + eyes');await A.screenshot(path='/tmp/t296_new.png')
    await A.evaluate("()=>{__g['(sxShow(\"sel\"),0)']}");await A.click('#bEnter');await A.click('[data-sx=lcode]');await A.fill('#lbCode','main');await A.click('[data-sx=lcodego]');await A.wait_for_timeout(1000);chk(await E("me.hs")==14,'saved')
    chk(len(errs)==0,'no page errors %s'%errs[:2]);print(f'{ok}/{n}');await b.close()
asyncio.run(m())
