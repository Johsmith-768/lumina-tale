# perf of a crowd: python3 cr.py PAGE RATE people|mobs
import asyncio,sys,collections
sys.path.insert(0,'/tmp')
import h
from h import page,sv
from playwright.async_api import async_playwright
PG,RATE,MODE=sys.argv[1],int(sys.argv[2]),sys.argv[3]
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();h.U='http://localhost:8765/%s.html#'%PG+(sys.argv[5] if len(sys.argv)>5 else '0')
    e=[];ctx=await b.new_context(viewport={'width':360,'height':648},device_scale_factor=2);await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,e,'A',sv('m','rk',120,'main',[],900000,70,{'basic':9,'aid':1,'hsp':10,'thq':10,'bb':10,'bash':10,'mag':10},{'str':99,'agi':60,'vit':90,'int':30,'dex':80,'luk':20}));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q)
    print(await E("""(()=>{try{fpWarm=()=>true;me.tut=9;overW=()=>false;window.__duskT=+(location.hash.slice(1)||0),window.PEOPLE=%d;setMap(PEOPLE?'field':'starfall');me.x=me.tx=PEOPLE?TOWN.x:1300;me.y=me.ty=PEOPLE?TOWN.y+150:1300;
      if(PEOPLE){const C=['rk','kn','pr','wz','hu','as','bs','wl','ab','gx','mt','cr'].filter(c=>CLS[c]),wk=Object.keys(WEV),wt=c=>DEFW[c]||'sword';for(let i=0;i<PEOPLE;i++){const c=C[i%%C.length],id='zz'+i+'abcdef',pr={n:'เพื่อน'+i,c,lv:60+i,hr:i%%6,hs:i%%8,wr:i%%4===0?10:i%%4===1?7:0,ar:i%%3===0?8:0,wt:wt(c),ey:i%%2?wk[i%%wk.length]:'',hp:80,mhp:100,x:TOWN.x+(i%%5-2)*62,y:TOWN.y+60+Math.floor(i/5)*62};
        const o={p:pr,by:null,lu:now(),rx:pr.x,ry:pr.y,s:{},f:i%%2?1:-1,wk:i,bub:'',bt:0,atkA:0,shout:null,emo:'',et:0};others.set(id,o)}
       setInterval(()=>{let i=0;for(const o of others.values()){o.lu=now();o.p.hp=80;i++;const k=i%%4,t=now();if(k===0){o.mv=false;if(t-o.atkA>700)o.atkA=t}else if(k===1){o.p.mv=true;o.mv=true;o.wk+=.15;o.f=Math.sin(t/900+i)>0?1:-1;o.p.x=o.rx=TOWN.x+(i%%5-2)*62+Math.sin(t/900+i)*30}else if(k===2){if(!o.huT||t-o.huT>900)o.huT=t}}},16)}
      else{setInterval(()=>{me.hp=1e5;me.sp=1e4;const L=[...mobs.values()].filter(m=>!m.dead);for(const m of L)m.hp=1e7;},50);window.MB=()=>{const ids=MT.map((T,i)=>i).filter(i=>MT[i]&&!MT[i].boss&&!MT[i].mini&&MT[i].lv>=100&&MT[i].lv<=116).slice(0,7);let i=0;for(let k=0;k<22;k++){const a=k/22*6.283,r=60+k%%3*50,m=spawnMob(ids[k%%ids.length],1300+Math.cos(a)*r,1300+Math.sin(a)*r);m.tg=my6()}return ids.map(i=>MT[i].n)};}
      return [others.size,mobs.size]}catch(e){return String(e)}})()"""%(int(sys.argv[4]) if len(sys.argv)>4 else 16 if MODE=='people' else 0)))
    await A.wait_for_timeout(12000)
    c=await ctx.new_cdp_session(A);await c.send('Emulation.setCPUThrottlingRate',{'rate':RATE})
    if MODE=='mobs':
      print(await E("MB()"));await E("(()=>{let k=0;setInterval(()=>{const L=[...mobs.values()].filter(m=>!m.dead).sort((a,b)=>Math.hypot(a.x-me.x,a.y-me.y)-Math.hypot(b.x-me.x,b.y-me.y));if(!L[0])return;me.at=L[k%5%L.length].id;k++;try{useSk(['bb','mag','hsp','bb','bash'][k%5])}catch(e){}},650);return 1})()")
      await A.wait_for_timeout(6000)
    await E("""(()=>{window.FR_=[];window.CN_={};window.RS_={};window.SF_={};const sg0=sfcGet;sfcGet=function(k){const had=SFC.has(k+'@'+arguments[1]),r=sg0.apply(null,arguments);if(!had&&r)SF_[k]=(SF_[k]||0)+1;return r};const hs0=hStore;hStore=function(c,o,t,S,atk,busy,wq,mine,id){const n=HFN,r=hs0.apply(null,arguments);if(!HWM){const w=(mine?'me ':'')+(o.huT&&t-o.huT<380?'hurt ':'')+(atk?'atk ':'')+(o.castP!=null?'cast ':'')+(o.mv?'mv ':'')+(o.chT&&t-o.chT<1100?'ch':'');const q=RS_[w]=RS_[w]||[0,0,0];q[0]++;if(!r)q[1]++;else if(HFN>n)q[2]++}return r};window.PH_=[[],[],[],[],[]];const P=CanvasRenderingContext2D.prototype;window.NC_=0;for(const k of Object.getOwnPropertyNames(P)){const d=Object.getOwnPropertyDescriptor(P,k);if(typeof d.value!=='function')continue;const o=P[k];P[k]=function(...a){NC_++;CN_[k]=(CN_[k]||0)+1;return o.apply(this,a)}}
      PERF=1;const pf=pfm;pfm=i=>{PH_[i].push(performance.now()-PF.p);return pf(i)};const d0=draw0;draw0=function(){const t=performance.now(),n=NC_;try{return d0()}finally{FR_.push([performance.now()-t,NC_-n,t])}};return 1})()""")
    await A.wait_for_timeout(9000)
    print(await E("""(()=>{const q=(a,p)=>{const s=[...a].sort((x,y)=>x-y);return +(s[Math.floor(s.length*p)]||0).toFixed(1)};const f=FR_.splice(0),n=f.length,G=f.slice(1).map((x,i)=>x[2]-f[i][2]);return JSON.stringify({frames:n,draw:[q(f.map(x=>x[0]),.5),q(f.map(x=>x[0]),.9),q(f.map(x=>x[0]),.98)],gap:[q(G,.5),q(G,.9)],calls:q(f.map(x=>x[1]),.5),phases_logic_ground_objects_fx_ui:PH_.map(a=>[q(a,.5),q(a,.95)]),top:Object.entries(CN_).map(([k,v])=>k+' '+(v/n).toFixed(0)).sort((a,b)=>b.split(' ')[1]-a.split(' ')[1]).slice(0,14),others:others.size,mobs:mobs.size,fxs:fxs.length,crowd:CROWD,DRS,HOB:(HOB/1048576).toFixed(1),HFO:HFO.size})})()"""))
    print('store asked/refused/made',await A.evaluate('RS_'));print('sfc',await A.evaluate('Object.entries(SF_).sort((a,b)=>b[1]-a[1]).slice(0,8).concat([Object.keys(SF_).length])'),await E('SFC.size'))
    await c.send('Profiler.enable');await c.send('Profiler.setSamplingInterval',{'interval':250});await c.send('Profiler.start');await A.wait_for_timeout(8000)
    pr=(await c.send('Profiler.stop'))['profile'];N={n['id']:n for n in pr['nodes']};par={}
    for n in pr['nodes']:
      for x in n.get('children',[]):par[x]=n['id']
    S=collections.Counter();I=collections.Counter();tot=0
    for sid in pr['samples']:
      fn=[];k=sid
      while k in N:fn.append(N[k]['callFrame']['functionName'] or '('+str(N[k]['callFrame']['lineNumber'])+')');k=par.get(k)
      if 'draw0' not in fn:continue
      tot+=1;S[fn[0]]+=1
      for x in set(fn):I[x]+=1
    print('self',[(k,round(v*100/tot,1)) for k,v in S.most_common(20)]);print('incl',[(k,round(v*100/tot,1)) for k,v in I.most_common(75)])
    await A.screenshot(path='/tmp/cr_%s.png'%MODE);print(e[:3]);await b.close()
asyncio.run(m())
