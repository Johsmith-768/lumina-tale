# fights at quarter CPU speed: every third job with +10 gear and all its skills in a crowd, then a boss and the hunter. python3 tools/bench_fight.py PAGE [jobs] ; frames over 33 ms and why
import asyncio,sys,json
sys.path.insert(0,'/tmp')
import h
from h import page,sv
from playwright.async_api import async_playwright
PG=sys.argv[1];JOBS=sys.argv[2].split(',') if len(sys.argv)>2 else ['rk','wl','rg','ab','gx','sc','mt','jm'];RATE=4
WRAP="""(()=>{window.CU_=null;window.FQ_=[];const wrap=(n,f)=>function(...a){if(!CU_)return f.apply(this,a);const t=performance.now(),p=CU_.p;CU_.p=[0];try{return f.apply(this,a)}finally{const d=performance.now()-t,s=d-CU_.p[0];CU_.p=p;p[0]+=d;const q=CU_[n]=CU_[n]||[0,0];q[0]++;q[1]+=s}};
 for(const n of ['hostTick','netTick','updMe','useSk','begin','swing','onKill','doDrop','renderBar','save','toast','hud','der','sfx','num','addFx','playFx','drawMob','mobSprite','hStore','hWarm','hRend','pcFrame','drawChar0','holdDraw','drawWings','label','npcTag','vDrawLayer','vTick','vClip','ambOver','ambient','drawGround','magicCircle','drawWarn','bGround','scnTufts','edgeBack','edgeFog','propDraw','drawDeco','tsBake','trimCv','sfcGet','iconURL','icon','tgIcons','bbPic','logAdd','sys','questTick','gainExp','lvBack','drawPlayer','drawChar','cardGet','rbSparks','hatSparks','groundAura','hAu','bodyLayer','drawCharFlash','hurtPic','vBake','vGet','fxDraw','drawStatue','ahOver','emiPass','logic','presence','updTarget','tgUI','bBar','bossHud','bgmTick','slotrow','hudPort','exec','exec0','kOut'])try{eval(n+'=wrap(n,'+n+')')}catch(e){}
 const P=CanvasRenderingContext2D.prototype;for(const k of['getImageData','createPattern','measureText','fillText','strokeText','drawImage'])P[k]=wrap(k,P[k]);
 const d0=draw0;let L=0;draw0=function(){CU_={p:[0]};const t=performance.now();try{return d0()}finally{const d=performance.now()-t,o=CU_;CU_=null;delete o.p;FQ_.push([d,t-L,o,t]);L=t}};return 1})()"""
Q="""(()=>{const A=FQ_.splice(0);if(A.length<5)return null;const s=A.map(x=>x[0]).sort((a,b)=>a-b),at=p=>+s[Math.min(s.length-1,Math.floor(s.length*p))].toFixed(1),B=A.filter(x=>x[0]>33),C={},T={};for(const x of B){const e=Object.entries(x[2]).sort((a,b)=>b[1][1]-a[1][1]);const k=e[0]?e[0][0]:'?';C[k]=(C[k]||0)+1;for(const[n,v]of e)T[n]=(T[n]||0)+v[1]}
 return{n:A.length,js:[at(.5),at(.9),at(.99),at(1)],over33:B.length,by:Object.entries(C).sort((a,b)=>b[1]-a[1]).slice(0,6).map(x=>x.join(' ')).join(', '),ms:Object.entries(T).sort((a,b)=>b[1]-a[1]).slice(0,7).map(x=>x[0]+' '+Math.round(x[1])).join(', '),worst:B.sort((a,b)=>b[0]-a[0]).slice(0,4).map(x=>x[0].toFixed(0)+': '+Object.entries(x[2]).sort((a,b)=>b[1][1]-a[1][1]).slice(0,5).map(v=>v[0]+'x'+v[1][0]+'='+v[1][1].toFixed(0)).join(' '))}})()"""
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();h.U='http://localhost:8765/%s.html'%PG;tot={}
    for job in JOBS:
      e=[];ctx=await b.new_context(viewport={'width':360,'height':648},device_scale_factor=2);await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
      A=await page(ctx,e,'A',sv('m',job,120,'main',[],900000,70,None,{'str':99,'agi':80,'vit':90,'int':90,'dex':80,'luk':20}));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q)
      try:
        r=await E("""(()=>{me.tut=9;gUser=true;me.gm=1;setMap('volcano');overW=()=>false;const o=Object.keys(IT),f=q=>o.filter(k=>q(IT[k])&&canJob(IT[k],me.c)&&(IT[k].lv||0)<=120).slice(-1)[0];for(const k of[f(I=>I.sl==='weapon'),f(I=>I.sl==='armor'),f(I=>I.sl==='wing'),f(I=>I.sl==='head')])if(k){const x={u:'q'+Math.random(),id:k,n:1,q:1,r:10};me.inv.push(x);equip(x)}
          const js=new Set([me.c]);let c=me.c;for(let i=0;i<4;i++){const p=Object.keys(NEXT).find(k=>[].concat(NEXT[k]).includes(c));if(!p)break;js.add(p);c=p}if(CLS[me.c].base)js.add(CLS[me.c].base);window.SK_=[];for(const k in SKL){const s=SKL[k];if([].concat(s.j||[]).some(j=>js.has(j))){me.sk[k]=s.max||10;if(!s.pas)SK_.push(k)}}me.x=me.tx=1500;me.y=me.ty=1500;cam.x=1500;cam.y=1474;return[[...js].join('>'),SK_.length,!!me.eq.weapon,!!me.eq.wing]})()""")
        await A.wait_for_timeout(5000);c=await ctx.new_cdp_session(A);await c.send('Emulation.setCPUThrottlingRate',{'rate':RATE});await E(WRAP)
        await E("""(()=>{let k=0;window.TY_=[...new Set([...mobs.values()].map(m=>m.t))].slice(0,5);window.FT_=setInterval(()=>{me.hp=9e4;me.sp=1e4;me.dead=false;let near=0;for(const m of mobs.values())if(!m.dead&&Math.hypot(m.x-me.x,m.y-me.y)<260)near++;for(let i=near;i<9;i++){const a=R()*6.28;spawnMob(TY_[i%TY_.length],me.x+Math.cos(a)*(70+R()*140),me.y+Math.sin(a)*(70+R()*140))}const L=[...mobs.values()].filter(m=>!m.dead).sort((a,b)=>Math.hypot(a.x-me.x,a.y-me.y)-Math.hypot(b.x-me.x,b.y-me.y));if(L[0])me.at=L[0].id;k++;if(k%2)try{me.acd=0;useSk(SK_[(k>>1)%SK_.length])}catch(e){}},650);return 1})()""")
        for ph in('first 12 s','next 12 s'):
          await A.wait_for_timeout(12000);q=await E(Q);print(f"{job} {ph}",r[1] if ph[0]=='f' else '',{k:q[k] for k in('n','js','over33')});print('   by',q['by'],'| ms',q['ms']);[print('     ',w) for w in q['worst'][:3]];tot[job+ph[0]]=[q['over33'],q['js'][2],q['js'][3],q['n']]
        if job==JOBS[0]:
          await E("clearInterval(FT_)");
          if await E("typeof ahWarn==='function'"):
            await E("(mobs.clear(),FQ_.length=0,ahWarn(),AH.t=now(),0)");await E("(()=>{window.F2_=setInterval(()=>{me.hp=9e4;me.sp=1e4;me.at=AHID;try{useSk(SK_[(performance.now()/900|0)%SK_.length])}catch(e){}},900);return 1})()");await A.wait_for_timeout(14000);q=await E(Q);print('hunter',{k:q[k] for k in('n','js','over33')});print('   by',q['by'],'| ms',q['ms']);[print('     ',w) for w in q['worst']];await E("(clearInterval(F2_),0)");tot['hunter']=[q['over33'],q['js'][2],q['js'][3],q['n']]
          bs=await E("(()=>{try{ahEnd('x')}catch(e){};const k=(Array.isArray(MT)?[...MT.keys()]:Object.keys(MT)).filter(i=>MT[i]&&MT[i].boss);return k.slice(0,40)})()")
          for bk in bs[-2:]:
            await E("(()=>{mobs.clear();FQ_.length=0;const m=spawnMob(%s,me.x+120,me.y);window.F3_=setInterval(()=>{me.hp=9e4;me.sp=1e4;const m=[...mobs.values()].find(m=>!m.dead);if(m){me.at=m.id;m.hp=MT[m.t].hp}try{useSk(SK_[(performance.now()/900|0)%%SK_.length])}catch(e){}},900);return 1})()"%json.dumps(bk));await A.wait_for_timeout(12000);q=await E(Q);print('boss',await E("MT[%s].n"%json.dumps(bk)),{k:q[k] for k in('n','js','over33')});print('   by',q['by'],'| ms',q['ms']);[print('     ',w) for w in q['worst']];await E("(clearInterval(F3_),0)");tot['boss%s'%bk]=[q['over33'],q['js'][2],q['js'][3],q['n']]
      except Exception as x:print(job,'ERR',str(x)[:400])
      if e:print(e[:2])
      await ctx.close()
    print(json.dumps(tot));await b.close()
asyncio.run(m())
