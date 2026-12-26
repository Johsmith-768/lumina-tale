# smoothness of every map: standing (5 spots) and walking across; python3 tools/bench_all.py PAGE [map,map] ; writes /tmp/bench_PAGE.json
import asyncio,sys,json
sys.path.insert(0,'/tmp')
import h
from h import page,sv
from playwright.async_api import async_playwright
PG=sys.argv[1];ONLY=sys.argv[2].split(',') if len(sys.argv)>2 else None
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();h.U='http://localhost:8765/%s.html'%PG;e=[];out={}
    ctx=await b.new_context(viewport={'width':360,'height':648},device_scale_factor=3);await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,e,'A',sv('m','rk',120,'main',[],900000,70));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q)
    await E("(gUser=true,me.tut=9,me.gm=1,me.god=1,fpWarm=()=>true,0)");ids=await E("Object.keys(MAPS)")
    print(await E("[DPR,Z,DRS,GFX,W,H]"),ids)
    await E("""(()=>{window.CU_=null;const wrap=(n,f)=>{const w=function(...a){if(!CU_)return f.apply(this,a);const t=performance.now(),p=CU_.p;CU_.p=[0];try{return f.apply(this,a)}finally{const d=performance.now()-t,s=d-CU_.p[0];CU_.p=p;p[0]+=d;const q=CU_[n]=CU_[n]||[0,0];q[0]++;q[1]+=s}};return w};
     for(const n of ['logic','drawDeco','drawMob','drawPlayer','drawChar','drawGround','edgeBack','edgeRim','edgeFog','roadDraw','xmGround','scnClouds','ambOver','darkness','emiPass','tpOver','grdTile','grdPat','mapPic','miniMap','drawMini','propSprite','tsBake','sfcGet','mobSprite','trimCv','label','npcTag','drawNpcBody','mfProps','cnProps','pkGround','pkOver','mwProps','gateDraw','flwPut','renderBar','hud','drawTown','drawPet','bfgProps','oasProps','bfgOver','oasOver','ahOver','vTick','tsWarm','drawWarn','lightK','atmo','cpPush','tpPush','drawStatue','drawGoddessLumi','lumiSpark','npcLife','hStore','hRend','bodyLayer','npcFrame','resize','edgeTile','drawPeak','drawStall','tpDraw','tsPush'])try{eval(n+'=wrap(n,'+n+')')}catch(e){}
     const P=CanvasRenderingContext2D.prototype;for(const k of['getImageData','createPattern','putImageData'])P[k]=wrap(k,P[k]);return 1})()""")
    for mp in ids:
      if ONLY and mp not in ONLY:continue
      try:
        await E("(()=>{const a=MAPS['%s'].arrive||{x:WS/2,y:WS/2};setMap('%s');me.x=me.tx=a.x;me.y=me.ty=a.y;me.hp=9e4;me.dead=false;return 1})()"%(mp,mp));await A.wait_for_timeout(3500)
        if await E("MAP.id")!=mp:print(mp,'not entered');continue
        r=await E("""(()=>{const S=[],F=[],T={};let n=0;const run=(k)=>{const c=CU_={p:[0]};const a=performance.now();draw0();const j=performance.now()-a;CU_=null;delete c.p;for(const q in c){T[q]=T[q]||[0,0];T[q][0]+=c[q][0];T[q][1]+=c[q][1]}n++;let f=0;if(k){g.getImageData(0,0,1,1);f=performance.now()-a}return[j,f,c]};
          const at=(a,p)=>+a.slice().sort((x,y)=>x-y)[Math.min(a.length-1,Math.floor(a.length*p))].toFixed(1);const spots=[];for(const[u,v]of[[.5,.5],[.28,.3],[.72,.3],[.28,.72],[.72,.72]]){me.x=me.tx=WS*u;me.y=me.ty=WS*v;for(let i=0;i<14;i++)run(1);const J=[],G=[];for(let i=0;i<14;i++){const r=run(1);J.push(r[0]);G.push(r[1])}spots.push([at(J,.5),at(G,.5)])}
          for(const k in T)delete T[k];n=0;const W=[],bad=[];me.x=me.tx=WS*.2;me.y=me.ty=WS*.25;for(let i=0;i<20;i++)run(0);for(let i=0;i<420;i++){const q=i/420,x=q<.5?WS*(.2+.6*q*2):WS*(.8-.6*(q-.5)*2),y=WS*(.25+.5*q);me.x=me.tx=x;me.y=me.ty=y;const r=run(1);W.push(r[1]);if(r[0]>14)bad.push([+r[0].toFixed(0),i,Object.entries(r[2]).sort((a,b)=>b[1][1]-a[1][1]).slice(0,4).map(v=>v[0]+'x'+v[1][0]+'='+v[1][1].toFixed(0)).join(' ')])}
          return{spots,walk:[at(W,.5),at(W,.9),at(W,.99),at(W,1)],top:Object.entries(T).map(([k,v])=>[k,+(v[0]/n).toFixed(1),+(v[1]/n).toFixed(2)]).sort((a,b)=>b[2]-a[2]).slice(0,9),bad:bad.sort((a,b)=>b[0]-a[0]).slice(0,5),nb:bad.length,mobs:mobs.size,deco:deco.length}})()""")
        out[mp]=r;print(f"{mp:12} stand {[s[1] for s in r['spots']]} js {[s[0] for s in r['spots']]} walk {r['walk']} hitch {r['nb']} mobs {r['mobs']}")
        print('     ',' '.join(f'{a[0]}x{a[1]}={a[2]}' for a in r['top']));[print('      !',x) for x in r['bad'][:3]]
      except Exception as x:print(mp,'ERR',str(x)[:300])
    json.dump(out,open('/tmp/bench_%s.json'%PG,'w'));print(e[:4]);await b.close()
asyncio.run(m())
