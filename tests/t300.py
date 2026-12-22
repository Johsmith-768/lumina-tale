# v0.9.939 ยาวิเศษ: GM and owner only, four tiers from มือใหม่ to a 3rd job through the normal job master, save check, icons.
import asyncio,sys,json
sys.path.insert(0,'/tmp')
from h import page,sv
from playwright.async_api import async_playwright
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[];ok=0;n=0
    ctx=await b.new_context(viewport={'width':390,'height':780},locale='th-TH',device_scale_factor=2);await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
    def chk(c,msg):
      nonlocal ok,n;n+=1;ok+=bool(c);print('OK ' if c else 'FAIL',msg)
    A=await page(ctx,errs,'A',sv('มะลิ','nv',3,'hx',[],100,2,{'basic':1,'aid':1},{'str':1,'agi':1,'vit':1,'int':1,'dex':1,'luk':1}));EA=lambda s:A.evaluate("s=>__g['(('+s+'))']",s);W=A.wait_for_timeout
    await W(1500);await EA("(gUser=true,me.tut=9,window.__duskT=0,cloud.gm=false,me.gm=0,me.skp=0,addItem('mp1',1),0)")
    ST="[me.lv,me.jlv,me.skp,me.free,me.c,invCount('mp1')]"
    s=await EA(ST);await EA("(useItem('mp1'),0)");chk(await EA("dlgKind")!='mp' and await EA(ST)==s,'a normal player cannot drink');await EA("(mpDrink('mp1'),0)");chk(await EA(ST)==s,'not even by calling it');await EA("(document.body.insertAdjacentHTML('beforeend','<button id=zz data-mpget=all></button>'),0)");await A.evaluate("document.getElementById('zz').click()");chk(await EA("invCount('mp4')")==0,'nor get bottles')
    # the owner on a real character
    await EA("(cloud.gm=true,0)");await A.evaluate("document.getElementById('zz').click()");chk(await EA("[1,2,3,4].every(k=>invCount('mp'+k)>=1)"),'owner gets the full set')
    await EA("(gmTab='gift',gmUI2(),0)");t=await A.inner_text('#dB');chk('หยาดอรุณ' in t and await A.evaluate("![...document.querySelectorAll('#gmGi option')].some(o=>/^mp\\d/.test(o.value))"),'owner tools list them, gifts to players do not');await A.screenshot(path='/tmp/t300_owner.png')
    await EA("(me.potCd=0,useItem('mp2'),0)");chk(await EA("dlgKind")!='mp','wrong bottle is refused');chk('หยาดอรุณ' in await EA("mpWhy(2)"),'and says which one to use')
    await EA("(me.potCd=0,toggleDlg('inv'),0)");await W(500);await A.screenshot(path='/tmp/t300_inv.png')
    async def drink(k):
      await EA("(me.potCd=0,useItem('mp%d'),0)"%k);await W(250);kd=await EA("dlgKind");txt=await A.inner_text('#dB');await A.screenshot(path=f'/tmp/t300_ask{k}.png');q=await EA("invCount('mp%d')"%k);await A.click('[data-mpgo="mp%d"]'%k);await W(450);await A.screenshot(path=f'/tmp/t300_fx{k}.png');return kd=='mp' and q-await EA("invCount('mp%d')"%k)==1,txt
    r,t=await drink(1);chk(r and 'ตัวเล่นจริง' in t,'asks first, warns on a real character');chk(await EA("me.lv===40&&me.jlv===10&&me.sk.basic===9&&me.skp===0&&me.c==='nv'&&me.free+spentSt(me.st)===ptsFor(40)"),'bottle 1: Lv 40, Job 10, basic skill, legal points, still a novice')
    chk(await EA("mpWhy(1)")=='เลเวลและจ๊อบเต็มแล้ว','no second drink')
    await EA("(jobUI(NPC.find(n=>n.k==='job')),0)");chk('นักดาบ' in await A.inner_text('#dB'),'job master opens the 1st jobs');await EA("(changeJob('sw'),closeDlg(),0)")
    FILL="(()=>{let g=0;while(me.skp>0&&g++<400){const id=Object.keys(SKL).find(k=>!SKL[k].free&&canLearn(SKL[k])&&reqOk(SKL[k])&&L(me,k)<SKL[k].max);if(!id)break;me.sk[id]=(me.sk[id]|0)+1;me.skp--}return skDone()})()"
    r,t=await drink(2);chk(r and await EA("me.lv===70&&me.jlv===50&&me.skp===49&&me.c==='sw'"),'bottle 2: Lv 70, Job 50, 49 points to spend by hand');chk(not await EA("(()=>{changeJob('jy');return me.c==='jy'})()"),'points must be used first');chk(await EA(FILL) and await EA("(()=>{changeJob('jy');closeDlg();return me.c==='jy'})()"),'then the job master makes a swordmaster')
    r,t=await drink(3);chk(r and await EA("me.lv===99&&me.jlv===50&&me.skp===49&&me.c==='jy'"),'bottle 3: Lv 99, Job 50')
    r=await EA("(()=>{const s=JSON.parse(JSON.stringify(ser())),a=JSON.stringify([s.lv,s.jlv,s.free,s.skp,s.sk]);const m2=migrate(s);const w=saneSave(m2);return[w.length,a===JSON.stringify([m2.lv,m2.jlv,m2.free,m2.skp,m2.sk])]})()");chk(r==[0,True],f'the save check finds nothing wrong {r}')
    await EA("(me.c='kn',me._eb=null,0)");await EA(FILL);chk(await EA("(()=>{changeJob('rk');closeDlg();return me.c==='rk'})()"),'2nd → 3rd job as usual');r,t=await drink(4);chk(r and await EA("me.lv===120&&me.jlv===50"),'bottle 4: Lv 120, Job 50')
    # level never drops
    await EA("(me.c='mg',me.lv=88,me.jlv=3,me.skp=0,addItem('mp2',1),0)");await drink(2);chk(await EA("me.lv===88&&me.jlv===50&&me.skp===47"),'a higher level is kept')
    # GM character
    await EA("(cloud.gm=false,me.gm=1,gmUI(),0)");chk(await A.evaluate("!!document.querySelector('[data-mpget=\"3\"]')"),'GM menu has the bottles');await A.evaluate("document.querySelector('[data-mpget=\"3\"]').scrollIntoView()");await W(150);await A.screenshot(path='/tmp/t300_gm.png');c=await EA("invCount('mp3')");await A.click('[data-mpget="3"]');chk(await EA("invCount('mp3')")==c+1 and await EA("mpOk()"),'GM gets and may use them')
    chk(await EA("[1,2,3,4].every(k=>IT['mp'+k].nt&&iconURL('mp'+k).length>3000)"),'bound, with icons');chk(not errs,'no page errors %s'%errs[:2]);print(f'{ok}/{n}');await b.close()
asyncio.run(m())
