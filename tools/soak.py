# long play, speeded up: python3 tools/soak.py PAGE ROUNDS [gfx] ; one round = all maps, fights, gear, windows. After each round (garbage collected): script memory, live canvases and their bytes by maker, page nodes, frame ms
import asyncio,sys,json
sys.path.insert(0,'/tmp')
import h
from h import page,sv
from playwright.async_api import async_playwright
PG,N=sys.argv[1],int(sys.argv[2]);GF=sys.argv[3] if len(sys.argv)>3 else '2'
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--js-flags=--expose-gc','--enable-precise-memory-info']);h.U='http://localhost:8765/%s.html'%PG;e=[]
    ctx=await b.new_context(viewport={'width':360,'height':648},device_scale_factor=3);await ctx.add_init_script("localStorage.setItem('lumina-gfx','%s')"%GF);await ctx.add_init_script(path='/tmp/fake3.js')
    await ctx.add_init_script("""(()=>{const L=window.__cvs=[];const ce=Document.prototype.createElement;Document.prototype.createElement=function(n){const e=ce.apply(this,arguments);if(String(n).toLowerCase()==='canvas'){const s=(new Error).stack.split('\\n').slice(2,7).map(x=>(x.trim().match(/^at (?:Object\\.|Array\\.)?([\\w$.<>]+)/)||[])[1]).filter(x=>x&&x!=='rcv'&&!/^http/.test(x));L.push([new WeakRef(e),s.slice(0,2).join('<')])}return e};
      window.__cv=()=>{const o={};let n=0,b=0;for(let i=L.length-1;i>=0;i--){const c=L[i][0].deref();if(!c){L.splice(i,1);continue}const z=c.width*c.height*4;n++;b+=z;const k=o[L[i][1]]=o[L[i][1]]||[0,0];k[0]++;k[1]+=z}return{n,mb:+(b/1048576).toFixed(1),top:Object.entries(o).sort((a,b)=>b[1][1]-a[1][1]).slice(0,14).map(x=>x[0]+' '+x[1][0]+'/'+(x[1][1]/1048576).toFixed(1))}}})()""")
    A=await page(ctx,e,'A',sv('m','rk',120,'main',[],900000,70,{'basic':9,'aid':1,'hsp':10,'ib':10,'bb':10,'bash':10}));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q);c=await ctx.new_cdp_session(A)
    await E("(gUser=true,me.tut=9,me.gm=1,me.god=1,fpWarm=()=>true,0)");ids=await E("Object.keys(MAPS)")
    await E("""(()=>{let k=0;setInterval(()=>{me.hp=9e4;me.sp=1e4;me.dead=false;const L=[...mobs.values()].filter(m=>!m.dead).sort((a,b)=>Math.hypot(a.x-me.x,a.y-me.y)-Math.hypot(b.x-me.x,b.y-me.y));if(L[0]){if(Math.hypot(L[0].x-me.x,L[0].y-me.y)>200){me.x=me.tx=L[0].x-40;me.y=me.ty=L[0].y}me.at=L[0].id;if(++k%2)try{me.acd=0;useSk(['hsp','ib','bb','bash'][(k>>1)%4])}catch(e){}}},260);
      const o=Object.keys(IT),pick=s=>o.filter(k=>IT[k].sl===s&&canJob(IT[k],me.c)&&(IT[k].lv||0)<=120);window.GEAR=()=>{for(const s of['weapon','armor','wing','head']){const P=pick(s);if(!P.length)continue;const k=P[R()*P.length|0];me.inv=me.inv.filter(x=>Object.values(me.eq).includes(x.u)||x.q>1).slice(-60);const x={u:'q'+Math.random(),id:k,n:1,q:1,r:[0,7,10][R()*3|0]};me.inv.push(x);try{equip(x)}catch(e){}}};return 1})()""")
    WIN=["invUI()","skillUI()","statUI()","bookUI()","achUI()","questUI()","menuUI()","mapUI()","cardUI()","storUI()"]
    for r in range(N):
      for i,mp in enumerate(ids):
        await E("(()=>{setMap('%s');const a=MAP.arrive||{x:WS/2,y:WS/2};me.x=me.tx=a.x;me.y=me.ty=a.y;GEAR();return 1})()"%mp);await A.wait_for_timeout(1700)
        await A.evaluate("s=>{try{__g['(('+s+'))']}catch(e){}}",WIN[i%len(WIN)]);await A.wait_for_timeout(250);await E("(()=>{try{closeDlg()}catch(e){}return 1})()")
      await c.send('HeapProfiler.collectGarbage');await A.wait_for_timeout(300);await c.send('HeapProfiler.collectGarbage')
      q=await E("""(()=>{const L=[];for(let i=0;i<30;i++){const a=performance.now();draw0();L.push(performance.now()-a)}L.sort((a,b)=>a-b);const S={};for(const n of['HFS','HFO','HLD','PC','MSPR','CV2','BBC','GLPC','GLPQ','NUMC','DOTC','GLOP','TSP','TSS','LBC','MFC','SFC','NPCC','BWS','DCACHE','TPC','SIGT','HAU','others','mobs','gi','fxs','nums','kills','seenK','WPIC','HBPIC','JYGS','STB','LBL','UPAC','ICC','iconC']){try{const v=eval(n);S[n]=v instanceof Map||v instanceof Set?v.size:Array.isArray(v)?v.length:Object.keys(v).length}catch(e){}}return{heap:+(performance.memory.usedJSHeapSize/1048576).toFixed(1),ms:+L[15].toFixed(2),dom:document.querySelectorAll('*').length,log:(document.querySelector('#log')||{children:[]}).children.length,S,ls:Object.keys(localStorage).reduce((a,k)=>a+localStorage[k].length,0)>>10}})()""");v=await A.evaluate("()=>__cv()")
      print(r+1,'heap',q['heap'],'MB | canvases',v['n'],v['mb'],'MB | dom',q['dom'],'| draw',q['ms'],'| ls',q['ls'],'KB');print('    ',{k:x for k,x in q['S'].items() if x});print('    ',v['top'],flush=True)
    print(e[:4]);await b.close()
asyncio.run(m())
