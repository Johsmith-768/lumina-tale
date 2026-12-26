import asyncio,sys,json,collections
sys.path.insert(0,'/tmp')
import h
from h import page,sv
from playwright.async_api import async_playwright
RATE=int(sys.argv[2]) if len(sys.argv)>2 else 4
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();h.U='http://localhost:8765/%s.html'%sys.argv[1]
    e=[];ctx=await b.new_context(viewport={'width':360,'height':648},device_scale_factor=2);await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
    sk={'basic':9,'aid':1,'hsp':10,'thq':10,'end':10,'prov':10,'bb':10,'bash':10,'mag':10}
    A=await page(ctx,e,'A',sv('m','rk',120,'main',[],900000,70,sk,{'str':99,'agi':60,'vit':90,'int':30,'dex':80,'luk':20}));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q)
    print(await E("(()=>{try{fpWarm=()=>true;me.tut=9;setMap('starfall');overW=()=>false;const o=Object.keys(IT);const sw=o.filter(k=>IT[k].wt==='sword'&&canJob(IT[k],me.c)&&(IT[k].lv||0)<=120).slice(-1)[0],bo=o.filter(k=>IT[k].sl==='armor'&&canJob(IT[k],me.c)&&(IT[k].lv||0)<=120).slice(-1)[0],wg=o.filter(k=>IT[k].sl==='wing').slice(-1)[0];for(const k of[sw,bo,wg])if(k){const x={u:'q'+Math.random(),id:k,n:1,r:10};me.inv.push(x);equip(x)}return [me.c,sw,bo,wg,JSON.stringify(me.eq).slice(0,300),mobs.size]}catch(e){return String(e)}})()"))
    await A.wait_for_timeout(8000)
    c=await ctx.new_cdp_session(A);await c.send('Emulation.setCPUThrottlingRate',{'rate':RATE})
    print(await E("""(()=>{try{window.QLG_=[];window.QBK_=null;const wrap=(n,f)=>function(...a){const t=performance.now(),r=f.apply(this,a);const d=performance.now()-t;if(QBK_){const q=QBK_[n]=QBK_[n]||[0,0];q[0]++;q[1]+=d}return r};window.WR=wrap;
      const P=CanvasRenderingContext2D.prototype;P.getImageData=wrap('getImageData',P.getImageData);
      for(const n of ['pcFrame','mobSprite','sfcGet','useSk','swing','renderBar','save','toast','logic','drawChar','drawMob','updMobs','drawFx','ambOver','label','tsBake','npcFrame','bodyLayer','lblGet','hud','updHud','doDrop','pickAll','renderHud','hostTick','netTick','updMe','drawDrops','presence','iconURL','sfx','playS','questTick','kOut','onKill'])try{eval(n+'=wrap(n,'+n+')')}catch(e){}
      window.RS_={};const hs0=hStore;hStore=function(c,o,t,S,atk,busy,wq,mine,id){const n=HFN,r=hs0.apply(null,arguments);if(mine){const w=o.huT&&t-o.huT<420?'hurt':o.chT&&t-o.chT<1100?'ch':atk?(o.mv?'atk+mv':o.castP!=null?'atk+cast':(o.h3P&&t-o.h3P.t<460?'atk+h3':'atk')):o.h3P&&t-o.h3P.t<460?'h3':o.castP!=null?(o.mv?'cast+mv':'cast'):o.mv?'mv':'idle';const q=RS_[w]=RS_[w]||[0,0,0];q[0]++;if(!r)q[1]++;else if(HFN>n)q[2]++}return r};window.EV_={n:0};const hd0=hDrop;hDrop=function(){EV_.n++;return hd0.apply(null,arguments)};window.TX_=[];{const P=CanvasRenderingContext2D.prototype;for(const k of['fillText','strokeText','measureText','drawImage','fill','stroke']){const o=P[k];P[k]=function(...a){const t=performance.now(),r=o.apply(this,a),d=performance.now()-t;if(d>4)TX_.push([k,+d.toFixed(1),typeof a[0]==='string'?a[0]:'',(new Error).stack.split(String.fromCharCode(10)).slice(2,5).map(x=>x.trim().split(' ')[1]).join('<')]);return r}}}const d0=draw0;draw0=function(){QBK_={};const t=performance.now();try{return d0()}finally{const d=performance.now()-t;QLG_.push([+d.toFixed(1),t,QBK_]);QBK_=null}};return 1}catch(e){return String(e)}})()"""))
    # idle
    await A.wait_for_timeout(5000)
    q="""(()=>{const L=QLG_.splice(0);const s=L.map(a=>a[0]).sort((a,b)=>a-b),g=[];for(let i=1;i<L.length;i++)g.push(L[i][1]-L[i-1][1]);g.sort((a,b)=>a-b);const at=(a,p)=>+a[Math.floor(a.length*p)].toFixed(1);const T={};for(const x of L)for(const k in x[2]){T[k]=T[k]||[0,0];T[k][0]+=x[2][k][0];T[k][1]+=x[2][k][1]}
      return {n:L.length,draw:[at(s,.5),at(s,.9),at(s,.98),s[s.length-1]],gap:[at(g,.5),at(g,.9),at(g,.98),at(g,.999)],avg:Object.entries(T).map(([k,v])=>[k,+(v[0]/L.length).toFixed(1),+(v[1]/L.length).toFixed(2)]).sort((a,b)=>b[2]-a[2]).slice(0,16),worst:L.sort((a,b)=>b[0]-a[0]).slice(0,10).map(x=>[x[0],Object.entries(x[2]).sort((a,b)=>b[1][1]-a[1][1]).slice(0,7).map(v=>v[0]+'x'+v[1][0]+'='+v[1][1].toFixed(1)).join(' ')])}})()"""
    def show(t,r):
      print(t,{k:r[k] for k in('n','draw','gap')});print('  avg',r['avg']);[print('   ',w) for w in r['worst']]
    show('idle',await E(q))
    print(await E("""(()=>{let k=0;window.FT=setInterval(()=>{me.hp=1e5;me.sp=1e4;let n=0;const L=[...mobs.values()].filter(m=>!m.dead).sort((a,b)=>Math.hypot(a.x-me.x,a.y-me.y)-Math.hypot(b.x-me.x,b.y-me.y));if(!L.length)return;const m=L[0];if(Math.hypot(m.x-me.x,m.y-me.y)>220){me.x=me.tx=m.x-30;me.y=me.ty=m.y}try{me.tgt=m.id}catch(e){}k++;const s=['hsp','bb','thq','end','bash','mag'][k%6];try{useSk(s)}catch(e){}},700);return 1})()"""))
    await c.send('Profiler.enable');await c.send('Profiler.setSamplingInterval',{'interval':250});await c.send('Profiler.start')
    await A.wait_for_timeout(16000)
    pr=(await c.send('Profiler.stop'))['profile'];show('fight',await E(q));print('store [asked, refused, newly made]',await A.evaluate('RS_'));print('evicted',await A.evaluate('EV_.n'),await E('[HFS.size,HFB,Z,DPR,HFMAX]'));print('slow calls',await A.evaluate('TX_.slice(0,40)'));print(await E("[me.x|0,me.y|0,mobs.size,kills,me.exp,DRS,GFX]"))
    N={n['id']:n for n in pr['nodes']};par={}
    for n in pr['nodes']:
      for x in n.get('children',[]):par[x]=n['id']
    S=collections.Counter();I=collections.Counter();tot=0
    for sid in pr['samples']:
      fn=[];k=sid
      while k in N:fn.append(N[k]['callFrame']['functionName'] or '('+str(N[k]['callFrame']['lineNumber'])+':'+str(N[k]['callFrame']['columnNumber'])+')');k=par.get(k)
      if fn[0]=='(idle)':continue
      tot+=1;S[fn[0]]+=1
      for x in set(fn):I[x]+=1
    print('self',[(k,round(v*100/tot,1)) for k,v in S.most_common(26)]);print('incl',[(k,round(v*100/tot,1)) for k,v in I.most_common(70)])
    await A.screenshot(path='/tmp/cb.png');print(e[:3]);await b.close()
asyncio.run(m())
