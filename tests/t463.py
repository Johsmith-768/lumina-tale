# v0.99673 hunt board in steps: same pictures as the whole way, no long frame; own work does not blur the scene
import sys;sys.path.insert(0,'/tmp')
from h import *
ok=bad=0
def T(n,c,x=''):
    global ok,bad
    ok+=bool(c);bad+=not c;print('ok ' if c else 'BAD',n,'' if c else str(x)[:300])
OP="(()=>{const n=NPC.find(n=>n.k==='quest');me.x=me.tx=n.x;me.y=me.ty=n.y+40;openNpc(n);qTab='h';hbUI(n);return 0})()"
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[];R={}
    for job in(0,1):
      ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=3,locale='th-TH');await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')")
      A=await page(ctx,e,'x',sv('Joh','kn',120,'main',[],90000,50));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q);await E("(me.tut=9,me.god=1,setInterval(()=>mobs.clear(),30),0)");await A.wait_for_timeout(6000)
      if not job:await A.evaluate("()=>{window.__nojob=1}")
      await E(OP+",closeDlg(),Object.keys(HBPIC).forEach(k=>delete HBPIC[k]),0");c=await ctx.new_cdp_session(A);await c.send('Emulation.setCPUThrottlingRate',{'rate':4});await A.wait_for_timeout(1500)
      await A.evaluate("()=>{window.F=[];window.L=[];let l=0;const f=t=>{if(l)F.push(t-l);l=t;requestAnimationFrame(f)};requestAnimationFrame(f);new PerformanceObserver(x=>x.getEntries().forEach(q=>L.push(Math.round(q.duration)))).observe({type:'longtask'})}");t=await A.evaluate("s=>{const a=performance.now();__g['(('+s+'))'];return performance.now()-a}",OP)
      for _ in range(60):
        await A.wait_for_timeout(100)
        if await A.evaluate("()=>{const q=[...document.querySelectorAll('.hbp img')];return q.length===3&&q.every(i=>i.src&&i.complete&&i.naturalWidth&&i.style.opacity!=='0')}"):break
      T(f'{job} three beasts shown',await A.evaluate("()=>[...document.querySelectorAll('.hbp img')].every(i=>i.naturalWidth>60)"));R[job]={'call':round(t),'long':sorted(await A.evaluate("()=>L"))[-5:],'pics':await E("me.hb.b.map(x=>[x.t,HBPIC[x.t].length])")};await A.screenshot(path=f'/tmp/o/hb_step{job}.png')
      d=await E("(async()=>{const o=[];for(const x of me.hb.b){const P=async u=>{const m=new Image();m.src=u;await m.decode();const c=document.createElement('canvas');c.width=m.width;c.height=m.height;const q=c.getContext('2d');q.drawImage(m,0,0);return[m.width,m.height,q.getImageData(0,0,m.width,m.height).data]};const a=await P(HBPIC[x.t]);delete HBPIC[x.t];const b=await P(hbPic(x.t));let n=0;if(a[0]!==b[0]||a[1]!==b[1])n=-1;else for(let i=3;i<a[2].length;i+=4)if(Math.abs(a[2][i]-b[2][i])>40)n++;o.push([a[0]*a[1],n])}return o})()")
      T(f'{job} same picture as made whole',all(0<=x[1]<x[0]*.01 for x in d),d);await ctx.close()
    print(R);T('the call itself is shorter',R[1]['call']<R[0]['call']*.75,R)
    T('no page errors',not e,e[:2]);print(f'{ok}/{ok+bad}');await b.close()
asyncio.run(main())
