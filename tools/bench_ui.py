"""First opening of windows and entering the peak, on a 4x slower processor: python3 tools/bench_ui.py PAGE...
Prints ms of the call, how many pictures were turned into data URLs / read back, and the functions that took the time."""
import asyncio,sys,collections
sys.path.insert(0,'/tmp')
import h
from h import page,sv
from playwright.async_api import async_playwright
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    for v in sys.argv[1:]:
      h.U='http://localhost:8765/%s.html'%v;e=[];ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=2);await ctx.add_init_script("localStorage.setItem('lumina-gfx','2');window.CNT={u:0,ut:0,r:0,rt:0};for(const[P,k,a]of[[HTMLCanvasElement.prototype,'toDataURL','u'],[CanvasRenderingContext2D.prototype,'getImageData','r']]){const f=P[k];P[k]=function(){const t=performance.now();try{return f.apply(this,arguments)}finally{CNT[a]++;CNT[a+'t']+=performance.now()-t}}}");await ctx.add_init_script(path='/tmp/fake3.js')
      A=await page(ctx,e,'A',sv('m','rk',120,'main',[],900000,70));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q)
      await E("(()=>{me.tut=9;me.god=1;const o=Object.keys(IT);for(let i=0;i<90;i++){const id=o[(i*37)%o.length],I=IT[id];if(I)me.inv.push({u:'z'+i,id,q:1+i%5,r:I.sl==='weapon'?i%11:0})}return 0})()");await A.wait_for_timeout(9000)
      c=await ctx.new_cdp_session(A);await c.send('Emulation.setCPUThrottlingRate',{'rate':4});await c.send('Profiler.enable');await c.send('Profiler.setSamplingInterval',{'interval':500})
      for n,q in(('inv first',"invUI()"),('inv again',"(closeDlg(),invUI())"),('inv tab 2',"document.querySelectorAll('#dB [data-itab]')[1].click()"),('inv tab 3',"document.querySelectorAll('#dB [data-itab]')[2].click()"),('skill',"(closeDlg(),skillUI())"),('stat',"(closeDlg(),statUI())"),('ach',"(closeDlg(),achUI())"),('album',"(closeDlg(),albumUI())"),('peak',"(closeDlg(),setMap('peak'))"),('peak frame 1',"draw0()"),('peak frame 2',"draw0()"),('field back',"setMap('field')"),('field frame 1',"draw0()")):
        await E("(Object.assign(CNT,{u:0,ut:0,r:0,rt:0}),0)");await c.send('Profiler.start');t=await E("(()=>{const t=performance.now();try{%s}catch(e){return String(e)}return +(performance.now()-t).toFixed(0)})()"%q);pr=(await c.send('Profiler.stop'))['profile'];k=await E("[CNT.u,CNT.ut|0,CNT.r,CNT.rt|0]")
        N={n['id']:n for n in pr['nodes']};par={x:n['id'] for n in pr['nodes'] for x in n.get('children',[])};I=collections.Counter()
        for s in pr['samples']:
          fn=set();z=s
          while z in N:fn.add(N[z]['callFrame']['functionName']);z=par.get(z)
          for x in fn:I[x]+=1
        print(f"{v} {n:13} {t} ms dataURL {k[0]}={k[1]}ms readback {k[2]}={k[3]}ms |",' '.join(f'{a}={b//2}' for a,b in I.most_common(16) if a not in('(root)','','(program)','(idle)','evaluate','get')) if isinstance(t,(int,float)) and t>60 else '',flush=True);await A.wait_for_timeout(700)
      await ctx.close()
    await b.close()
asyncio.run(m())
