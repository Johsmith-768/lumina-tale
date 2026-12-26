# hitches on entering maps and changing gear: python3 en.py PAGE RATE
import asyncio,sys
sys.path.insert(0,'/tmp')
import h
from h import page,sv
from playwright.async_api import async_playwright
PG,RATE=sys.argv[1],int(sys.argv[2])
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();h.U='http://localhost:8765/%s.html'%PG
    e=[];ctx=await b.new_context(viewport={'width':360,'height':648},device_scale_factor=2);await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js');await ctx.add_init_script('window.__noent=0')
    A=await page(ctx,e,'A',sv('m','rk',120,'main',[],900000,70));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q)
    await E("(me.tut=9,fpWarm=()=>true,0)");await A.wait_for_timeout(6000)
    c=await ctx.new_cdp_session(A);await c.send('Emulation.setCPUThrottlingRate',{'rate':RATE})
    print(await E("""(()=>{try{window.FQ_=[];window.CU_=null;const wrap=(n,f)=>function(...a){if(!CU_)return f.apply(this,a);const t=performance.now(),p=CU_.p;CU_.p=[0];const r=f.apply(this,a);const d=performance.now()-t,s=d-CU_.p[0];CU_.p=p;p[0]+=d;const q=CU_[n]=CU_[n]||[0,0];q[0]++;q[1]+=s;return r};
      window.WN_=[];for(const n of ['setMap','warp','grdTile','grdPat','voidPat','mapPic','miniMap','drawMini','propSprite','tpSprite','npcFrame','npcSprite','mobSprite','tsBake','sfcGet','hStore','pcFrame','trimCv','label','drawGround','scnTufts','edgeBack','edgeFront','edgeRim','roadDraw','drawDeco','drawMob','drawChar','drawPlayer','xmTree','logic','hostTick','netTick','updMe','atmo','ambient','ambOver','darkness','emiPass','iconURL','renderBar','hud','save','equip','der','xmGround','bakeDeco','genDeco','cpPush','tpPush','plotPush','drawNpcBody','npcTag','drawPet','cpSprite','warpGate','drawWarp','scArt','propDraw','tsLive','tsWarm','spawnAll','fillMobs','sceneGen','mapGen','edgeGen','woodsGen'])try{eval(n+'=wrap(n,'+n+')');WN_.push(n)}catch(e){}
      const P=CanvasRenderingContext2D.prototype;for(const k of['getImageData','createPattern','putImageData'])P[k]=wrap(k,P[k]);
      const d0=draw0;draw0=function(){CU_={p:[0]};const t=performance.now();try{return d0()}finally{const d=performance.now()-t,o=CU_;CU_=null;delete o.p;FQ_.push([+d.toFixed(1),t,o,+getComputedStyle(fadeEl).opacity])}};return WN_.length}catch(e){return String(e)}})()"""))
    Q="""(()=>{const A=FQ_.splice(0),L=A.filter(x=>x[3]<.97);const dk=A.filter(x=>x[3]>=.97),dark=dk.length?Math.round(dk[dk.length-1][1]-dk[0][1]):0;if(!L.length)return'none';const t0=window.TW_||L[0][1],s=L.map(x=>x[0]).sort((a,b)=>a-b);return{dark,n:L.length,med:s[s.length>>1],over50:s.filter(x=>x>50).length,sumOver:Math.round(s.filter(x=>x>32).reduce((a,b)=>a+b,0)),worst:L.sort((a,b)=>b[0]-a[0]).slice(0,5).map(x=>'@'+Math.round(x[1]-t0)+' '+x[0]+'ms: '+Object.entries(x[2]).sort((a,b)=>b[1][1]-a[1][1]).slice(0,6).map(v=>v[0]+'x'+v[1][0]+'='+v[1][1].toFixed(0)).join(' '))}})()"""
    def show(t,r):print(t,{k:r[k] for k in('dark','n','med','over50','sumOver')});[print('    ',w) for w in r['worst']]
    for mp in (sys.argv[3].split(',') if len(sys.argv)>3 else ['forest','desert','volcano','starfall','abyss','mfactory','icecastle','cathedral']):
      await E("(FQ_.length=0,0)");d=await E("(()=>{me.hp=9e4;me.lfk=null;window.TW_=performance.now();const a=MAPS['%s'].arrive;warp('%s',a.x,a.y);return 1})()"%(mp,mp))
      await A.wait_for_timeout(5000);r=await E(Q);print('== enter',mp,'setMap',d,end=' ');show('',r)
    await E("(FQ_.length=0,0)");print(await E("""(()=>{const o=Object.keys(IT),f=q=>o.filter(k=>q(IT[k])&&canJob(IT[k],me.c)&&(IT[k].lv||0)<=120).slice(-1)[0];const t=performance.now();for(const k of[f(I=>I.wt==='sword'),f(I=>I.sl==='armor'),f(I=>I.sl==='wing')])if(k){const x={u:'q'+Math.random(),id:k,n:1,q:1,r:10};me.inv.push(x);equip(x)}return performance.now()-t})()"""))
    await A.wait_for_timeout(5000);show('== gear',await E(Q))
    print(e[:3]);await b.close()
asyncio.run(m())
