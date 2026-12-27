# v0.9.9960 edge by numbers = the old layers; every pose of a fight comes from the shelf; a hit flashes without a drawing of its own
import asyncio,sys
sys.path.insert(0,'/tmp')
from h import page,sv
from playwright.async_api import async_playwright
EQ="""(()=>{let mx=0,seen=0;const mk=()=>{const c=document.createElement('canvas');c.width=300;c.height=380;return c.getContext('2d',{willReadFrequently:true})};const R0=Math.random;Math.random=()=>.5;try{for(const S of[1.44,1.04])for(const c of['rk','gx','ab'])for(const k of[0,1,2]){const D=[];for(const z of[1,0]){const x=mk();x.setTransform(S,0,0,S,150,300);const g0=g,o=Object.assign(meO(4e6),{c,wr:7,atkA:k===1?4e6:-1e9,mv:k===2,wk:1.3});g=x;const q=isCpu;EDO=z;if(z)cpuCx.set(x,0);try{drawChar0(c,o,4e6+240)}finally{g=g0;EDO=0}D.push(x.getImageData(0,0,300,380).data)}
 for(let i=0;i<D[0].length;i+=4){const a=D[0][i+3],b=D[1][i+3];if(a>60)seen++;mx=Math.max(mx,Math.abs(a-b));for(let j=0;j<3;j++)mx=Math.max(mx,Math.abs(D[0][i+j]*a-D[1][i+j]*b)/255)}}}finally{Math.random=R0}return[mx,seen]})()"""
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[];ok=n=0
    def T(t,c,x=''):
      nonlocal ok,n;n+=1;ok+=bool(c);print('OK  ' if c else 'FAIL',t,'' if c else x)
    ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=3,locale='th-TH',has_touch=True,is_mobile=True);await ctx.add_init_script("localStorage.setItem('lumina-lang','th')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,e,'A',sv('ลูน่า','rk',120,'main',[],900000,42));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q);await A.wait_for_timeout(2500)
    r=await E(EQ);T('same picture as the layers',r[0]<=8 and r[1]>50000,r)
    await E("""(()=>{me.tut=9;overW=()=>false;['hsp','ib','thq','end','prov','bash','bb','pierce'].forEach((k,i)=>{me.sk[k]=10;me.hot[i]=k});const o=Object.keys(IT).filter(k=>IT[k].sl==='weapon'&&canJob(IT[k],me.c)&&(IT[k].lv||0)<=120).slice(-1)[0];addItem(o,1,{r:7});me.eq.weapon=me.inv.find(x=>x.id===o).u;const w=Object.keys(IT).filter(k=>IT[k].sl==='wing').slice(-1)[0];addItem(w,1);me.eq.wing=me.inv.find(x=>x.id===w).u;me._eb=null;setMap('starfall');me.x=me.tx=WS/2;me.y=me.ty=WS/2;renderBar();return 0})()""");await A.wait_for_timeout(4000)
    await E("""(()=>{window.TY_=[...new Set([...mobs.values()].map(m=>m.t))].slice(0,4);window.LV_=[];window.FL_=0;const h0=hStore,d0=drawChar0,f0=drawCharFlash;let c=0,dp=0;hStore=function(){c++;try{return h0.apply(this,arguments)}finally{c--}};drawCharFlash=function(){FL_++;return f0.apply(this,arguments)};drawChar0=function(k,o,t){if(!(t-o.chT<1100)&&!dp&&!c&&!HWM&&o.slot==null&&(o.name===me.n||o.n===me.n))LV_.push([(o.atkA&&now()-o.atkA<500?'atk':'')+(o.castP!=null?'cast':'')+(o.huT&&now()-o.huT<380?'hit':'')+(o.mv?'mv':'')]);dp++;try{return d0.apply(this,arguments)}finally{dp--}};
      window.FT_=setInterval(()=>{me.chT=0;gpFight();let n=0;for(const m of mobs.values())if(!m.dead&&Math.hypot(m.x-me.x,m.y-me.y)<260)n++;for(let i=n;i<5;i++)spawnMob(TY_[i%TY_.length],me.x+R()*240-120,me.y+R()*200-100)},150);return 1})()""");await A.wait_for_timeout(8000);await A.evaluate("LV_.length=0")
    n0=await E("HFN");await A.wait_for_timeout(16000);r=await A.evaluate("()=>{const T={};for(const x of LV_)T[x]=(T[x]||0)+1;return[T,FL_]}");v=sum(r[0].values())/16;T('16 s of fighting: under .6 drawings a second beside the shelf (before 3-5)',v<.6,r);T('no drawing of its own for the flash',r[1]==0,r);print('   beside the shelf a second',round(v,2),r[0],'| new kept poses a second',round((await E("HFN")-n0)/16,1))
    await E("(clearInterval(FT_),me.at=0,mobs.clear(),0)");await A.wait_for_timeout(1500)
    LUM="()=>{const c=document.querySelector('#cv'),x=document.createElement('canvas').getContext('2d',{willReadFrequently:true}),k=c.width/360;x.canvas.width=60;x.canvas.height=60;x.drawImage(c,c.width/2-30*k,c.height/2-50*k,60*k,60*k,0,0,60,60);const d=x.getImageData(0,0,60,60).data;let s=0;for(let i=0;i<d.length;i+=4)s+=d[i]+d[i+1]+d[i+2];return s/d.length}"
    a=await A.evaluate(LUM);await E("(me.cast={id:'hsp',t0:now(),end:now()+3000},me.huT=now(),0)");q=[]
    for i in range(4):q.append(await A.evaluate("l=>new Promise(f=>requestAnimationFrame(()=>f((0,eval)('('+l+')')())))",LUM))
    T('hit while casting still flashes',max(q)>a*1.03,[a,q]);await E("(me.cast=null,0)")
    T('test tool puts the edge back',await E("(gpSet({eo:1}),EDO===1)") and await E("(gpSet({}),EDO===0)"))
    r=await E("(()=>{const o=[];for(const[gx,lr]of[[2,0],[2,1],[0,0]]){GFX=gx;GPLR=lr;resize();let bad=0,n=0;const f0=CanvasRenderingContext2D.prototype.fill;CanvasRenderingContext2D.prototype.fill=function(){n++;if(!isCpu(this))bad++;return f0.apply(this,arguments)};try{const cv=document.createElement('canvas');hRend(cv,DPR*Z,meOpts(),()=>drawChar0(me.c,meOpts(),4e6),HB1);o.push([n>20,bad,cv.width>50])}finally{CanvasRenderingContext2D.prototype.fill=f0}}GFX=2;GPLR=0;resize();return o})()");T('poses drawn by the processor at every size and setting',all(x==[True,0,True] for x in r),r)
    r=await E("(()=>{const D=[];for(const z of[1,0]){const cv=document.createElement('canvas');EDO=z;const R0=Math.random;Math.random=()=>.5;try{hRend(cv,.72,meOpts(),()=>drawChar0(me.c,meOpts(),4e6),HB1)}finally{EDO=0;Math.random=R0}const x=document.createElement('canvas').getContext('2d');x.canvas.width=cv.width;x.canvas.height=cv.height;x.drawImage(cv,0,0);D.push(x.getImageData(0,0,cv.width,cv.height).data)}let m=0,s=0;for(let i=3;i<D[0].length;i+=4){m=Math.max(m,Math.abs(D[0][i]-D[1][i]));s+=D[1][i]>60}return[m,s]})()");T('small poses look the same',r[0]<=12 and r[1]>800,r)
    T('no page errors',not e,e[:2]);print(f'{ok}/{n}');await b.close()
asyncio.run(m())
