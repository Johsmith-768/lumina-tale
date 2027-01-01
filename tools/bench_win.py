"""What the browser does when a window opens (CPU 4x slower): python3 tools/bench_win.py PAGE... -> ms of script, style, layout, paint, layers, picture decoding, and the longest frames."""
import asyncio,sys,collections,json
sys.path.insert(0,'/tmp')
import h
from h import page,sv
from playwright.async_api import async_playwright
W=[('quest',"openNpc(NPC.find(n=>n.k==='quest'))"),('inn',"openNpc(NPC.find(n=>/^inn/.test(n.k)))"),('inv',"toggleDlg('inv')"),('shop',"openNpc(NPC.find(n=>n.k==='shop'))"),('stor',"openNpc(NPC.find(n=>n.k==='stor'))"),('skill',"toggleDlg('skill')"),('stat',"toggleDlg('stat')"),('tower',"openNpc(NPC.find(n=>n.k==='tower'))"),('job',"openNpc(NPC.find(n=>n.k==='job'))")]
N=dict(FunctionCall='js',EvaluateScript='js',TimerFire='js',FireAnimationFrame='js',EventDispatch='js',UpdateLayoutTree='style',RecalculateStyles='style',Layout='layout',PrePaint='prepaint',UpdateLayerTree='prepaint',Paint='paint',Layerize='layerize',Commit='commit',ParseHTML='html',HitTest='hit')
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    for v in sys.argv[1:]:
      h.U='http://localhost:8765/%s.html'%v;e=[];ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=3);await ctx.add_init_script("localStorage.setItem('lumina-gfx','2');window.__duskT=0;window.__inM=3;window.LF=[];{let l=0;const f=t=>{if(l)LF.push(t-l);l=t;requestAnimationFrame(f)};requestAnimationFrame(f)}")
      A=await page(ctx,e,'A',sv('m','rk',95,'main',[],900000,70));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q)
      await E("(()=>{me.tut=9;me.god=1;setInterval(()=>mobs.clear(),30);const o=Object.keys(IT);for(let i=0;i<60;i++){const id=o[(i*37)%o.length],I=IT[id];if(I)me.inv.push({u:'z'+i,id,q:1+i%5,r:I.sl==='weapon'?i%11:0})}return 0})()");await A.wait_for_timeout(14000)
      c=await ctx.new_cdp_session(A);await c.send('Emulation.setCPUThrottlingRate',{'rate':4});await A.wait_for_timeout(1500)
      for rnd in(1,2):
        for n,q in W:
          await E("(closeDlg(),0)");await A.wait_for_timeout(700)
          ev=[];f=lambda x:ev.extend(x['value']);done=asyncio.Event();g=lambda x:done.set();c.on('Tracing.dataCollected',f);c.once('Tracing.tracingComplete',g)
          await c.send('Tracing.start',{'categories':'devtools.timeline,disabled-by-default-devtools.timeline','transferMode':'ReportEvents'});await A.evaluate("LF.length=0")
          t=await E("(()=>{const t=performance.now();%s;const a=performance.now();$('#dlg').offsetHeight;return[Math.round(a-t),Math.round(performance.now()-a)]})()"%q);await A.wait_for_timeout(900);lf=await A.evaluate("LF.slice().sort((a,b)=>b-a).slice(0,4).map(Math.round)")
          await c.send('Tracing.end');await done.wait();c.remove_listener('Tracing.dataCollected',f)
          T=collections.Counter();X=collections.Counter()
          for x in ev:
            if x.get('ph')!='X' or 'dur' not in x:continue
            d=x['dur']/1000;k=N.get(x['name'])
            if k and k!='js':T[k]+=d;X[k]=max(X[k],d)
            elif x['name'] in('Decode Image','ImageDecodeTask','Decode LazyPixelRef','RasterTask','Draw LazyPixelRef'):T[x['name']]+=d;X[x['name']]=max(X[x['name']],d)
          print(v,rnd,f'{n:6} call {t[0]:4} +layout {t[1]:3} | frames {lf} | max',' '.join(f'{k} {X[k]:.0f}' for k,_ in X.most_common(7)),'| sum',' '.join(f'{k} {T[k]:.0f}' for k,_ in T.most_common(4)),flush=True)
      await ctx.close()
    await b.close()
if __name__=="__main__":asyncio.run(m())
