# v0.9.9910 knight outfits: own look, two special outfits and their unlocks, hats, wings, poses, save, other player, icons, swordmaster sleeve with closed helm, drawing time
import asyncio,sys,json,base64
sys.path.insert(0,'/tmp')
from h import page,sv
from playwright.async_api import async_playwright
SHEET=r"""()=>{const c=document.createElement('canvas');c.width=2000;c.height=2040;const x=c.getContext('2d');x.fillStyle='#86b873';x.fillRect(0,0,2000,2040);const bad=[];
const D=(cls,o,t,X,Y,S)=>{x.save();x.setTransform(S,0,0,S,X,Y);try{window.__d(x,cls,Object.assign({f:1,wk:0,mv:false,atkA:-1e9,hair:'#5a3a28',hs:1,wt:'sword',x:0},o),t)}catch(e){bad.push(cls+' '+JSON.stringify(o)+' '+e)}x.restore()};
[['kn',''],['rk',''],['kn','knB'],['rk','rkB'],['kn','knC'],['rk','rkC']].forEach(([cl,k],j)=>{const Y=300+j*330;
 [{},{mv:true,wk:1.2},{atkA:900},{sit:true},{hv:'cap'},{hv:'hz_sol'},{ey:'ws'},{sd:'g7'},{dead:true},{f:-1,hs:3}].forEach((o,i)=>D(cl,{...o,skn:k},i===2?1000:1400,100+i*196,Y,3.3))});
return{u:c.toDataURL(),bad}}"""
ok=n=0
def chk(c,m):
    global ok,n
    n+=1;ok+=bool(c);print('OK ' if c else 'FAIL',m)
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[];ctx=await b.new_context(viewport={'width':390,'height':780},locale='th-TH');await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,errs,'A',sv('มะลิ','kn',90,'main',[],9999));E=lambda s:A.evaluate("s=>__g['(('+s+'))']",s);W=A.wait_for_timeout;await W(1500);await E("(me.tut=9,window.__duskT=0,window.__d=(x,k,o,t)=>{const s=g;g=x;try{drawChar(k,o,t)}finally{g=s}},0)")
    r=await A.evaluate(SHEET);open('/tmp/t353_sheet.png','wb').write(base64.b64decode(r['u'].split(',')[1]));chk(not r['bad'],'every look, pose, hat, wing and shield draws %s'%r['bad'][:2])
    # unlocks through the real kill message
    KL="(k=>{const t=MT.findIndex(k);onKill('z'+Math.random(),t,me.x,me.y,[my6()],'',false);return t})"
    await E("(me.knb=48,0)");chk(await E(KL+"(T=>T.boss&&T.bk!=='adragon'&&!T.wb)")>=0 and await E("me.knb===49&&!jyHas('sk_knb')"),'a boss counts');await E(KL+"(T=>!T.boss&&T.lv>3)");chk(await E("me.knb")==49,'a normal monster does not')
    await E("(jobUI(NPC.find(n=>n.k==='job')),0)");t=await A.inner_text('#dB');chk('49/50' in t and 'เกล็ดมรกต' in t,'job master shows the progress');await A.screenshot(path='/tmp/t353_job.png');await E("(closeDlg(),0)")
    await E(KL+"(T=>T.boss&&T.bk!=='adragon'&&!T.wb)");chk(await E("jyHas('sk_knb')&&!jyHas('sk_knc')"),'50th boss: Iron Rose');await E(KL+"(T=>T.boss&&T.bk!=='adragon'&&!T.wb)");chk(await E("me.inv.filter(x=>x.id==='sk_knb').length")==1,'only once')
    await E("(onKill('zz',WBT,me.x,me.y,['nobody'],'',false),0)");chk(not await E("jyHas('sk_knc')"),'the dragon beaten by others does not count');await E("(onKill('zy',WBT,me.x,me.y,[my6()],'',false),0)");chk(await E("jyHas('sk_knc')"),'Ancient Dragon: Emerald Scale')
    # wearing
    chk(await E("(()=>{equip(me.inv.find(x=>x.id==='sk_knb'));const a=sknOf(me);me.c='rk';const b=sknOf(me);me.c='kn';return a+b})()")=='knBrkB','the outfit grows with the job');await E("(addItem('cap',1),equip(me.inv.find(x=>x.id==='cap')),0)")
    px="(()=>{const f=o=>{const c=document.createElement('canvas');c.width=120;c.height=260;const x=c.getContext('2d');x.translate(60,220);x.scale(3,3);const s=g;g=x;try{drawChar0('kn',Object.assign({f:1,wk:0,mv:false,atkA:-1e9,hair:'#5a3a28',hs:0,wt:'none',ar:0,x:0},o),1400)}finally{g=s}return c.toDataURL()};return[f({skn:'knB'})!==f({skn:'knB',hv:'cap'}),f({skn:'jB2'})===f({skn:'jB2',hv:'cap'})]})()"
    chk(await E(px)==[True,True],'hats show on knight outfits, other special outfits as before')
    chk(await E("['sw','mg','tp','jy','kn','rk'].map(c=>canJob(IT.sk_knb,c)).join()")=='false,false,false,false,true,true','knights only');await W(600);await A.screenshot(path='/tmp/t353_town.png')
    # sleeve of the swordmaster with a closed helm: arm() runs
    chk(await E("['jA2','jB2','jC2','jA3','jB3','jC3'].every(k=>typeof SKN[k].arm==='function')&&(()=>{let n=0;const a=CLK.jy.arm;CLK.jy.arm=t=>{n++;a.call(CLK.jy,t)};const c=document.createElement('canvas');const s=g;g=c.getContext('2d');try{drawChar0('jy',{f:1,wk:0,hair:'#333',hs:0,wt:'none',hv:'hz_sol',atkA:-1e9},900)}finally{g=s;CLK.jy.arm=a}return n===1})()"),'swordmaster keeps the front sleeve under a closed helm')
    # save and load
    await E("(save(true),0)");chk(await E("JSON.parse(localStorage.getItem('lumina-online-v2')).slots.find(Boolean).knb")>=51,'progress saved');chk(await E("migrate(Object.assign(JSON.parse(JSON.stringify(ser())),{knb:'x'})).knb")==0,'a broken number is cleaned')
    # another player sees it
    B=await page(ctx,errs,'B',sv('เรด','sw',70,'main',[],10));await B.wait_for_timeout(2500);chk(await B.evaluate("()=>[...__g.others.values()].some(o=>o.p.skn==='knB')"),'another player sees the outfit')
    # icons and the item page
    chk(await E("[...new Set(['sk_knb','sk_knc'].map(i=>iconURL(i)))].length")==2,'two icons');await E("(me.eq.skin=null,0)")
    r=await E("(()=>{const f=(c,k)=>{const o={f:1,wk:0,mv:true,atkA:-1e9,hair:'#5a3a28',hs:1,wt:'sword',ar:0,x:0,skn:k},cv=document.createElement('canvas');cv.width=300;cv.height=400;const s=g;g=cv.getContext('2d');g.translate(150,300);g.scale(2.6,2.6);const t=performance.now();try{for(let i=0;i<60;i++){o.wk=i*.3;drawChar(c,o,1000+i*33)}g.getImageData(0,0,1,1)}finally{g=s}return+((performance.now()-t)/60).toFixed(2)};f('kn','');return{kn:f('kn',''),rk:f('rk',''),rkB:f('rk','rkB'),rkC:f('rk','rkC'),jm:f('jm',''),jmB:f('jm','jB3'),lu:f('lu','')}})()");print('ms per drawing',r);chk(max(r['rk'],r['rkB'],r['rkC'])<max(r['jm'],r['jmB'])*2.2,'drawing time near the other third jobs')
    chk(not errs,'no page errors %s'%errs[:2]);print('%d/%d'%(ok,n));await b.close()
asyncio.run(m())
