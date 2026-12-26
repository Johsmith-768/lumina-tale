"""Script cost on a slow phone processor: python3 tools/bench_weak.py PAGE [gfx,gfx] [rate]   (page = an _L copy in /tmp/srv)
Scenes: field alone, fight in starfall, town 8 people by day / night, forest walk. Prints script ms of draw / other frame work, slow frames, and the biggest functions."""
import asyncio,sys,collections
sys.path.insert(0,'/tmp')
import h
from h import page,sv
from playwright.async_api import async_playwright
PG=sys.argv[1];GF=(sys.argv[2] if len(sys.argv)>2 else '2,0').split(',');RATE=int(sys.argv[3]) if len(sys.argv)>3 else 6
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();h.U='http://localhost:8765/%s.html'%PG
    for gf in GF:
      e=[];ctx=await b.new_context(viewport={'width':360,'height':648},device_scale_factor=1);await ctx.add_init_script("localStorage.setItem('lumina-gfx','%s')"%gf);await ctx.add_init_script(path='/tmp/fake3.js')
      A=await page(ctx,e,'A',sv('m','rk',120,'main',[],900000,70,{'basic':9,'aid':1,'hsp':10,'bb':10,'bash':10,'mag':10}));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q)
      await E("(()=>{me.tut=9;me.god=1;overW=()=>false;window.D_=[];window.L_=[];const d0=draw0;draw0=function(){const t=performance.now();try{return d0()}finally{D_.push(performance.now()-t)}};const l0=logic;logic=function(){const t=performance.now();try{return l0()}finally{L_.push(performance.now()-t)}};return 1})()")
      c=await ctx.new_cdp_session(A)
      for name,setup in(('field',"(window.__duskT=0,setMap('field'),me.x=me.tx=1500,me.y=me.ty=1500,0)"),('fight',"(setMap('starfall'),me.x=me.tx=1300,me.y=me.ty=1300,window.FI=setInterval(()=>{me.hp=1e5;me.sp=1e4;const L=[...mobs.values()].filter(m=>!m.dead).sort((a,b)=>Math.hypot(a.x-me.x,a.y-me.y)-Math.hypot(b.x-me.x,b.y-me.y));if(!L[0])return;for(const m of L)m.hp=1e7;me.at=L[0].id;window.fk=(window.fk|0)+1;try{useSk(['bb','mag','hsp','bash'][fk%4])}catch(e){}},650),0)"),
        ('town8',"(clearInterval(window.FI),me.at=null,setMap('field'),me.x=me.tx=TOWN.x,me.y=me.ty=TOWN.y+150,(()=>{const C=['rk','kn','pr','wz','hu','as','bs','wl'],wk=Object.keys(WEV);for(let i=0;i<8;i++){const c=C[i],pr={n:'เพื่อน'+i,c,lv:60+i,hr:i%6,hs:i%8,wr:i%4===0?10:0,ar:i%3===0?8:0,wt:DEFW[c]||'sword',ey:i%2?wk[i%wk.length]:'',hp:80,mhp:100,x:TOWN.x+(i%4-1.5)*70,y:TOWN.y+60+(i/4|0)*110};others.set('zz'+i+'abcdef',{p:pr,by:null,lu:now()+1e9,rx:pr.x,ry:pr.y,s:{},f:1,wk:i,bub:'',bt:0,atkA:0,shout:null,emo:'',et:0})}window.OI=setInterval(()=>{let i=0;for(const o of others.values()){i++;if(i%3===0){if(now()-o.atkA>700)o.atkA=now()}else if(i%3===1){o.p.mv=o.mv=true;o.wk+=.15;o.p.x=o.rx=TOWN.x+(i%4-1.5)*70+Math.sin(now()/900+i)*30}}},16)})(),0)"),
        ('night8',"(window.__duskT=1,0)"),('forest',"(window.__duskT=0,clearInterval(window.OI),others.clear(),setMap('forest'),me.x=me.tx=1600,me.y=me.ty=1600,setInterval(()=>{const t=now()/4000;me.x=me.tx=1600+Math.sin(t)*600;me.y=me.ty=1600+Math.cos(t)*600},16),0)")):
        await c.send('Emulation.setCPUThrottlingRate',{'rate':1});await E(setup);await A.wait_for_timeout(9000);await c.send('Emulation.setCPUThrottlingRate',{'rate':RATE});await A.wait_for_timeout(3000)
        await E("(D_.length=0,L_.length=0,0)");await c.send('Profiler.enable');await c.send('Profiler.setSamplingInterval',{'interval':400});await c.send('Profiler.start');await A.wait_for_timeout(7000)
        pr=(await c.send('Profiler.stop'))['profile'];r=await E("(()=>{const q=(a,p)=>{const s=[...a].sort((x,y)=>x-y);return +(s[Math.floor(s.length*p)]||0).toFixed(1)};return[D_.length,q(D_,.5),q(D_,.9),q(D_,.99),q(L_,.5),q(L_,.95),DRS,CROWD,GFX,DPR]})()")
        N={n['id']:n for n in pr['nodes']};par={x:n['id'] for n in pr['nodes'] for x in n.get('children',[])};I=collections.Counter();O=collections.Counter();tot=0
        for s in pr['samples']:
          fn=[];k=s
          while k in N:fn.append(N[k]['callFrame']['functionName'] or '?');k=par.get(k)
          if fn[0] in('(idle)','(program)','(garbage collector)'):O[fn[0]]+=1;continue
          if 'draw0' in fn:
            tot+=1
            for x in set(fn):I[x]+=1
          else:O[(fn[:-1] or ['?'])[-1]+'>'+(fn[:-2] or ['?'])[-1]]+=1
        S=len(pr['samples']);print(f"gfx{gf} {name:7} frames {r[0]} draw p50/90/99 {r[1:4]} logic {r[4:6]} drs/crowd/gfx/dpr {r[6:]}",flush=True)
        print('     draw:',' '.join(f'{k}={v*100//max(1,tot)}' for k,v in I.most_common(34) if k not in('draw0','(root)','draw','?')));print('     rest %:',' '.join(f'{k}={v*100/S:.1f}' for k,v in O.most_common(7)),flush=True)
      print(e[:2]);await ctx.close()
    await b.close()
asyncio.run(m())
