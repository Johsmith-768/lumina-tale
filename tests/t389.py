# v0.9.9947 entering maps: peak in small steps, same picture, made ahead near the way up, cover waits for it; nobody reads pictures back from the graphics chip while entering or fighting; icons ahead only while standing still
import asyncio,sys
sys.path.insert(0,'/tmp')
from h import page,sv
from playwright.async_api import async_playwright
ok=bad=0
def T(n,c,x=''):
    global ok,bad
    ok+=bool(c);bad+=not c;print('ok ' if c else 'FAIL',n,x)
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[]
    ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=3);await ctx.add_init_script("""localStorage.setItem('lumina-gfx','2');window.RB={};window.RBP='';for(const[P,k]of[[CanvasRenderingContext2D.prototype,'getImageData'],[HTMLCanvasElement.prototype,'toDataURL']]){const f=P[k];P[k]=function(){const c=k==='toDataURL'?this:this.canvas,q=k==='toDataURL'?this.getContext('2d'):this;if(RBP&&q&&!q.getContextAttributes().willReadFrequently&&c.width*c.height>128*129){const s=RBP+' '+(new Error).stack.split('\\n').slice(2,5).map(x=>(x.trim().match(/^at (?:Object\\.|Array\\.)?([\\w$.]+)/)||[])[1]||'?').join('<');RB[s]=(RB[s]||0)+1}return f.apply(this,arguments)}}""");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,e,'A',sv('m','rk',120,'main',[],900000,70,{'basic':9,'aid':1,'hsp':10,'bb':10}));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q);await E("(me.tut=9,me.god=1,0)")
    await E("(()=>{window.S_=[];const f=PKM.work;PKM.work=function(ms,x,y){const t=performance.now(),r=f(ms,x,y);S_.push([performance.now()-t,ms,r]);return r};return 0})()")
    for mp in('forest','starfall','volcano','field'):
      await A.evaluate("k=>window.RBP=k",mp);await E("(setMap('%s'),0)"%mp);await A.wait_for_timeout(2600)
      await E("(()=>{const m=[...mobs.values()].filter(m=>!m.dead)[0];if(m){me.x=me.tx=m.x-40;me.y=me.ty=m.y;me.at=m.id;me.sp=9e3;try{useSk('bb')}catch(e){}}return 0})()");await A.wait_for_timeout(900)
    r=await A.evaluate("()=>{window.RBP='';return RB}");T('no picture is read back from the chip',r=={},r)
    # ahead of time near the way up
    await E("(()=>{setMap('field');me.at=null;me.x=me.tx=1600;me.y=me.ty=1700;FPA.st=performance.now()-60000;setInterval(()=>{vPerf=16;me.hp=9e4},20);S_.length=0;return 0})()");await A.wait_for_timeout(1500);T('far away: nothing made',await E("S_.length===0&&!PKM.PV"))
    await E("(me.x=me.tx=1600,me.y=me.ty=2700,0)");await A.wait_for_timeout(9000);r=await E("[!!PKM.PV,!!PKM.O,PKM.T.size,Math.max(...S_.map(s=>s[0]))|0,S_.length]");T('near the way up: made in small steps',r[0] and r[1] and r[2]>5 and r[3]<90,r)
    r=await E("(()=>{S_.length=0;warp('peak',MAPS.peak.arrive.x,MAPS.peak.arrive.y);return 1})()");await A.wait_for_timeout(1200);T('then ready on arrival',await E("MAP.id==='peak'&&S_.length>0&&S_[0][2]===true"),await E("S_.slice(0,3)"))
    # straight there: cover waits for the overview and the clouds
    await E("(()=>{setMap('field');me.x=me.tx=1600;me.y=me.ty=1700;PKM.PV=PKM.O=null;PKM.T.clear();PKM.stop();window.__noent=0;warp('peak',MAPS.peak.arrive.x,MAPS.peak.arrive.y);window.O_=null;const iv=setInterval(()=>{if(MAP.id==='peak'&&!warping&&!ENT.on&&O_===null){O_=[!!PKM.PV,!!PKM.O,Math.round(performance.now()-ENT.t0)];clearInterval(iv)}},8);return 0})()");await A.wait_for_timeout(3500);r=await E("O_");T('cover opens when the ground is there',r and r[0] and (r[1] or r[2]>=1390),r)
    await A.wait_for_timeout(3500);T('and all tiles come',await E("S_[S_.length-1][2]"))
    await E("(PKM.PV=null,PKM.O=null,PKM.T.clear(),0)");await E("(setMap('field'),0)");await A.wait_for_timeout(300);T('leaving in the middle does no harm',not e)
    # icons
    await E("(()=>{const o=Object.keys(IT);for(let i=0;i<30;i++){const id=o[(i*53)%o.length];if(IT[id])me.inv.push({u:'y'+i,id,q:1,r:0})}for(const k in iconU)delete iconU[k];invUI();FPA.st=performance.now()-60000;return 0})()");await A.wait_for_timeout(1500);n=await E("(()=>{for(const k in iconU)delete iconU[k];return 0})()");await A.wait_for_timeout(2500);T('window open: none made ahead',await E("Object.keys(iconU).length")==0)
    T('no errors',not e,e[:3]);await b.close()
  print('PASS' if not bad else 'FAILED',ok,'/',ok+bad)
asyncio.run(m())
