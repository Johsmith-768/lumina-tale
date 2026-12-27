# every map at quarter processor speed (phone 360x748, graphics high): fight for 14 s (gpFight, 7 monsters near), then a straight walk 8 s.
# add 'js' to leave the painting out (here the processor paints; on a phone the graphics chip does): only the game's own work
# python3 tools/bench_maps.py PAGE map,map|all [in|fight|walk = what to profile] ; the first line (volcano) only fills the shelf of the character's poses.
# script ms a frame (mean, 90 %, 99 %), frames of script over 30 ms, and what took the time
import asyncio,sys,json
sys.path.insert(0,'/tmp')
import h
from h import page,sv
from playwright.async_api import async_playwright
async def m():
  JS='js' in sys.argv;sys.argv=[a for a in sys.argv if a!='js'];PG=sys.argv[1];DT=sys.argv[3] if len(sys.argv)>3 else ''
  async with async_playwright() as p:
    b=await p.chromium.launch();h.U='http://localhost:8765/%s.html'%PG;first=1;MP=sys.argv[2]
    ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=3,has_touch=True,is_mobile=True,locale='th-TH');await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js');e=[]
    A=await page(ctx,e,'A',sv('m','rk',120,'main',[],900000,70,None,{'str':99,'agi':80,'vit':90,'int':20,'dex':80,'luk':20}));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q)
    if MP=='all':MP=','.join(await E("Object.keys(MAPS).filter(k=>!MAPS[k].tower&&!MAPS[k].arena&&!MAPS[k].endless)"))
    await E("(()=>{me.tut=9;overW=()=>false;['hsp','ib','thq','end','prov','bash','bb','pierce'].forEach((k,i)=>{me.sk[k]=10;me.hot[i]=k});const o=Object.keys(IT).filter(k=>IT[k].sl==='weapon'&&canJob(IT[k],me.c)&&(IT[k].lv||0)<=120).slice(-1)[0];addItem(o,1,{r:7});me.eq.weapon=me.inv.find(x=>x.id===o).u;const w=Object.keys(IT).filter(k=>IT[k].sl==='wing').slice(-1)[0];addItem(w,1);me.eq.wing=me.inv.find(x=>x.id===w).u;me._eb=null;renderBar();return 0})()")
    await E("(window.__noent=0,0)") # the cover of a map change as players see it
    await E("""(()=>{window.FR_=[];const d0=draw;let l=0;draw=function(ts){const t=performance.now();try{return d0.apply(this,arguments)}finally{const n=performance.now();FR_.push([n-t,t-l]);l=t}};return 0})()""")
    await E("""(()=>{window.WMP_={};for(const k in MAPS){const P=MAPS[k].portals||[];WMP_[k]=[MAPS[k].ws/2,MAPS[k].ws/2]}for(const k in MAPS)for(const p of MAPS[k].portals||[])if(p.to&&p.tx)WMP_[p.to]=[p.tx,p.ty];return 0})()""")
    if JS:await E("(()=>{const P=CanvasRenderingContext2D.prototype,d=P.drawImage,f=P.fillRect,c0=cv,k=VL,j=dk;P.drawImage=function(){if(this.canvas===c0||this.canvas===k||this.canvas===j)return;return d.apply(this,arguments)};P.fillRect=function(){if(this.canvas===c0||this.canvas===k||this.canvas===j)return;return f.apply(this,arguments)};for(const n of['fill','stroke','fillText','strokeText']){const q=P[n];P[n]=function(){if(this.canvas===c0||this.canvas===k||this.canvas===j)return;return q.apply(this,arguments)}}return 0})()")
    c=await ctx.new_cdp_session(A);await c.send('Emulation.setCPUThrottlingRate',{'rate':4})
    if DT:await c.send('Profiler.enable');await c.send('Profiler.setSamplingInterval',{'interval':500})
    ST="()=>{const s=FR_.splice(0).map(x=>x[0]);const n=s.length;const m=s.reduce((a,b)=>a+b,0)/n;s.sort((a,b)=>a-b);return[n,m,s[n*.9|0],s[n*.99|0],s.filter(x=>x>30).length].map(x=>+x.toFixed(1))}"
    for mp in ['volcano']+MP.split(','):
      try:
        await E("(clearInterval(window.FT_),clearInterval(window.WI_),me.at=0,me.cast=null,warping=false,warp('%s',WMP_['%s'][0],WMP_['%s'][1]),0)"%(mp,mp,mp))
        for _ in range(40):
          await A.wait_for_timeout(100)
          if await E("MAP.id==='%s'&&!ENT.on&&!warping"%mp):break
        await A.evaluate('FR_.length=0')
        if DT=='in':await c.send('Profiler.start')
        await A.wait_for_timeout(5000);r0=await A.evaluate(ST)
        if DT=='in':P=(await c.send('Profiler.stop'))['profile']
        await E("(()=>{const m=[...mobs.values()].find(m=>!m.dead);const q=m?[m.x,m.y]:[WS/2,WS/2];me.x=me.tx=cl(q[0],300,WS-300);me.y=me.ty=cl(q[1],300,WS-300);window.TY_=[...new Set([...mobs.values()].map(m=>m.t))].filter(t=>!MT[t].boss).slice(0,5);return 0})()")
        await E("(()=>{window.FT_=setInterval(()=>{me.chT=0;gpFight();let n=0;for(const m of mobs.values())if(!m.dead&&Math.hypot(m.x-me.x,m.y-me.y)<300)n++;for(let i=n;i<7&&TY_.length;i++)spawnMob(TY_[i%TY_.length],me.x+R()*300-150,me.y+R()*260-130)},150);return 1})()");await A.wait_for_timeout(6000);await A.evaluate('FR_.length=0')
        if DT=='fight':await c.send('Profiler.start')
        await A.wait_for_timeout(12000);r1=await A.evaluate(ST)
        if DT=='fight':P=(await c.send('Profiler.stop'))['profile']
        await E("(()=>{clearInterval(FT_);me.at=0;me.cast=null;me.pend='';const D=[[1,0],[0,1],[-1,0],[0,-1]];let k=0;const x0=me.x<WS/2?1:-1;window.WI_=setInterval(()=>{me.hp=9e4;me.at=0;me.tx=cl(me.x+x0*300,80,WS-80);me.ty=cl(me.y+60,80,WS-80)},200);return 0})()");await A.evaluate('FR_.length=0');
        if DT=='walk':await c.send('Profiler.start')
        await A.wait_for_timeout(8000);r2=await A.evaluate(ST)
        if DT=='walk':P=(await c.send('Profiler.stop'))['profile']
        print(f"{mp:11s} in {r0[1]:5} >30:{r0[4]:3} | fight mean {r1[1]:5} p90 {r1[2]:5} p99 {r1[3]:5} >30:{r1[4]:3} | walk {r2[1]:5} p99 {r2[3]:5} >30:{r2[4]:3}",flush=True)
        if DT:
          # only the frames whose script took over 30 ms: runs of samples inside draw
          N={n['id']:n for n in P['nodes']};par={c_:n['id'] for n in P['nodes'] for c_ in n.get('children',[])};anc={}
          def up(x):
            if x not in anc:
              q=N[x]['callFrame']['functionName'] or '?';anc[x]=((up(par[x]) if x in par else ())+(q,))
            return anc[x]
          runs=[];cur=None
          for s_,d in zip(P['samples'],P['timeDeltas']):
            a=up(s_)
            if 'draw0' in a:
              if cur is None:cur=[0,{},{}];runs.append(cur)
              cur[0]+=d/1000
              for q in set(a[a.index('draw0')+1:]):cur[1][q]=cur[1].get(q,0)+d/1000
            elif a[-1] not in('(garbage collector)','(program)'):cur=None
            elif cur is not None:
              cur[0]+=d/1000;cur[1][a[-1]]=cur[1].get(a[-1],0)+d/1000
          big=[r for r in runs if r[0]>30];T={}
          for r in big:
            for q,v in r[1].items():T[q]=T.get(q,0)+v/max(1,len(big))
          print('   frames over 30:',len(big),'of',len(runs),'mean',round(sum(r[0] for r in big)/max(1,len(big)),1),[(k,round(v,1)) for k,v in sorted(T.items(),key=lambda x:-x[1])[:34]])
      except Exception as x:print(mp,'ERR',str(x)[:200])
    print(e[:2]);await b.close()
asyncio.run(m())
