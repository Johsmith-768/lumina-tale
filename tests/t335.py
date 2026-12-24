# v0.9.974 slim boss panel (place, open, hide), quiet in town, bosses keep away from town and do not start on beginners
import asyncio,sys
sys.path.insert(0,'/tmp')
from h import page,sv
from playwright.async_api import async_playwright
OUT=sys.argv[1] if len(sys.argv)>1 else None
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[];ok=n=0
    def chk(c,l):
      nonlocal ok,n
      n+=1;ok+=bool(c);print('OK ' if c else 'FAIL',l,flush=True)
    ctx=await b.new_context(viewport={'width':360,'height':780},device_scale_factor=2,locale='th-TH');await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,errs,'A',sv('มะลิ','kn',60,'main',[],100));await A.set_viewport_size({'width':360,'height':648});EA=lambda q:A.evaluate("s=>__g['(('+s+'))']",q)
    await EA("(gUser=true,me.god=1,me.gm=1,me.tut=9,setMap('dungeon'),me.x=me.tx=1350,me.y=me.ty=300,0)");await A.wait_for_timeout(1500)
    await EA("(()=>{mobs.clear();const q=spawnMob(MT.findIndex(q=>q.n==='ราชาโครงกระดูก'),me.x+120,me.y+60,-1);window.__q=q.id;window.__hold=setInterval(()=>{const b=mobs.get(window.__q);if(b){b.x=b.rx=me.x+(window.__dx||120);b.y=b.ry=me.y+60}},8);return 0})()")
    BX="""()=>{const B=s=>{const e=document.querySelector(s);if(!e||e.hidden||getComputedStyle(e).display==='none')return null;const r=e.getBoundingClientRect();return r.height?[r.left,r.top,r.right,r.bottom].map(Math.round):null};return{p:B('#tgF'),info:B('#info'),buffs:B('#buffs'),hint:B('#mhint'),side:B('#side')}}"""
    hit=lambda a,c:a and c and a[0]<c[2] and c[0]<a[2] and a[1]<c[3] and c[1]<a[3]
    for w,hh in((360,648),(390,780),(320,568),(780,390)):
      await A.set_viewport_size({'width':w,'height':hh});await A.wait_for_timeout(900);r=await A.evaluate(BX);P=r['p'];cw,ch=w/2,hh/2
      chk(P and P[0]>=0 and P[2]<=w and P[3]<=hh and not any(hit(P,r[k]) for k in('info','buffs','hint','side')) and P[3]-P[1]<=56 and not(P[0]<cw<P[2] and P[1]<ch-20<P[3]),'%dx%d: slim, covers nothing %s'%(w,hh,P))
    await A.set_viewport_size({'width':360,'height':648});await A.wait_for_timeout(1800)
    if OUT:await A.screenshot(path=OUT+'/p1.png')
    await A.click('#tgF .th');await A.wait_for_timeout(300);r=await A.evaluate(BX);t=await A.evaluate("()=>document.getElementById('tgF').textContent");chk('ข้อมูล' in t and 'ซ่อน' in t and 'อันเดด' in t and not hit(r['p'],r['side']),'tap opens the details %s'%r['p'])
    if OUT:await A.screenshot(path=OUT+'/p2.png')
    await A.click('#tgF [data-tg=i]');await A.wait_for_timeout(400);chk(await A.evaluate("()=>!document.getElementById('dlg').hidden"),'info button opens the monster page');await EA("(closeDlg(true),0)");await A.wait_for_timeout(300)
    await A.click('#tgF [data-tg=h]');await A.wait_for_timeout(500);chk(not (await A.evaluate(BX))['p'],'hide works')
    await EA("(TGHID=0,0)");await A.wait_for_timeout(300);await A.click('#tgF .th');await A.wait_for_timeout(300);chk('ซ่อน' not in await A.evaluate("()=>document.getElementById('tgF').textContent"),'tap again closes the details')
    await EA("(window.__dx=600,0)");await A.wait_for_timeout(500);a=(await A.evaluate(BX))['p'];await EA("(me.at=window.__q,0)");await A.wait_for_timeout(300);c=(await A.evaluate(BX))['p'];chk(not a and c,'far boss: only when targeted');await EA("(clearInterval(window.__hold),me.at=0,0)")
    # town map: distance to town over simulated host time, with a beginner / a strong player right outside
    r=await EA("""(()=>{setMap('field');mobs.clear();filled=true;const run=(lv,hitIt)=>{for(const k of[...mobs.keys()])mobs.delete(k);me.lv=lv;me.hid=0;me.dead=false;me.x=me.tx=WBX;me.y=me.ty=WBY-60;const q=spawnMob(WBT,WBX,WBY,9);let mn=1e9,tg=0;wbHourDone=-1;const P=wbPhase;wbPhase=()=>({h:1,active:true,next:0,left:600});if(hitIt)q.tg=my6();for(let i=0;i<900;i++){hostTick(.05);if(q.tg)tg++;mn=Math.min(mn,dist(q.x,q.y,TOWN.x,TOWN.y))}wbPhase=P;mobs.delete(q.id);return[Math.round(mn),tg]};const o=me.lv,a=run(1,0),b=run(60,0),c=run(1,1);const Y0=WBY;me.lv=60;for(const k of[...mobs.keys()])mobs.delete(k);me.x=me.tx=TOWN.x;me.y=me.ty=TOWN.y+300;const q=spawnMob(WBT,WBX,TOWN.y+600,9);let mn=1e9;q.tg=my6();for(let i=0;i<600;i++){hostTick(.05);mn=Math.min(mn,dist(q.x,q.y,TOWN.x,TOWN.y))}const d=[Math.round(mn),1];mobs.delete(q.id);me.lv=o;return{a,b,c,d,r:TOWN.r}})()""");print('  ',r)
    chk(min(r[k][0] for k in'abcd')>=r['r']+199,'the world boss keeps %d px from the edge of town'%(min(r[k][0] for k in'abcd')-r['r']));chk(r['a'][1]==0,'it leaves a Lv1 player alone');chk(r['b'][1]>0,'it still attacks strong players');chk(r['c'][1]>0,'it answers when a beginner hits it')
    # in town: no panel, no banner
    await EA("(me.lv=60,me.x=me.tx=TOWN.x,me.y=me.ty=TOWN.y+200,mobs.clear(),bSeen.clear(),window.__b0=0,(()=>{const o=bBanner;bBanner=(...a)=>{window.__b0++;return o(...a)};const q=spawnMob(WBT,TOWN.x,TOWN.y+520,9);window.__q=q.id})(),0)");await A.wait_for_timeout(900);r=await A.evaluate(BX);chk(not r['p'] and await A.evaluate("()=>window.__b0")==0,'in town: no panel and no banner')
    chk(not errs,'no page errors %s'%errs[:2]);print('%d/%d'%(ok,n));await b.close()
asyncio.run(m())
