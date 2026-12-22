import asyncio,sys,json
sys.path.insert(0,'/tmp')
from h import page,sv
from playwright.async_api import async_playwright
C=[('kn','wsword',dict(str=99,agi=66,vit=40,int=1,dex=40,luk=30),['bb'],['thq'],['swm','kmast']),('as','wkatar',dict(str=99,agi=66,vit=40,int=1,dex=40,luk=30),['snb'],[],['ktm','idg']),('jy','wsword',dict(str=99,agi=66,vit=40,int=1,dex=40,luk=30),['jyd','jyp'],['jyb'],['swm','jym'])]
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':780},locale='th-TH');await ctx.add_init_script("localStorage.setItem('lumina-gfx','0')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,errs,'A',sv('มะลิ','sw',99,'hx',[],9999));EA=lambda s:A.evaluate("s=>__g['(('+s+'))']",s);W=A.wait_for_timeout
    await W(1500);await EA("(gUser=true,me.tut=9,warp('canyon',1200,1200),0)");await W(1800)
    for c,w,st,sk,bf,pas in C:
      for mode in('basic','rotation'):
        await EA("(()=>{me.c='%s';me.jlv=50;me._jbk='';me.st=%s;me.inv=[];me.eq={};me._eb=null;const x=addItem('%s',1);x.r=7;equip(x);me.sk={};for(const k of %s)me.sk[k]=10;me.buffs={};me.sts={};me.jyS=0;me.jyC=0;clearInterval(window.__iv);for(const k of[...mobs.keys()])mobs.delete(k);const m=spawnMob(MT.findIndex(T=>!T.boss&&T.lv>=60&&T.lv<75&&!T.mg&&T.el==='n')>=0?MT.findIndex(T=>!T.boss&&T.lv>=60&&T.lv<75&&!T.mg&&T.el==='n'):MT.findIndex(T=>!T.boss&&T.lv>=60&&T.lv<75),me.x+60,me.y,-1);const q=m||[...mobs.values()].pop();q.hp=q.mhp=9e7;window.__m=q.id;me.sp=9999;window.__spu=0;let sp=9999;window.__iv=setInterval(()=>{q.x=q.rx=me.x+(q.rx<me.x?-60:60);q.y=q.ry=me.y;q.hp0=1;me.hp=9999;for(const k of[...mobs.keys()])if(k!==q.id)mobs.delete(k);me.at=q.id;const t=now();if('%s'==='rotation'&&t>=me.acd&&!me.pend){for(const b of %s)if(!act(me,b)&&me.sk[b]){useSk(b);break}for(const s of %s){if(s==='jyd'&&(me.jyC||0)>t)continue;if(s==='jyp'&&(me.jyS|0)<10)continue;useSk(s);break}}window.__spu+=Math.max(0,sp-me.sp);me.sp=9999;sp=9999},25)})()"%(c,json.dumps(st),w,json.dumps(sk+bf+pas),mode,json.dumps(bf),json.dumps(sk)))
        await W(1500);h=await EA("[mobs.get(window.__m).hp,window.__spu]");await W(12000);h2=await EA("[mobs.get(window.__m).hp,window.__spu,der(me).atk,der(me).delay,MT[mobs.get(window.__m).t].n]");print(c,mode,'dps',round((h[0]-h2[0])/12),'sp/s',round((h2[1]-h[1])/12,1),h2[2:])
    print(errs[:2]);await b.close()
asyncio.run(m())
