# which poses of the own character are drawn anew in a long fight, and why (store key made / not storable): python3 tools/bench_poses.py PAGE map [seconds] [ref] [job]
import asyncio,sys
sys.path.insert(0,'/tmp')
import h
from h import page,sv
from playwright.async_api import async_playwright
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();h.U='http://localhost:8765/%s.html'%sys.argv[1];SEC=int(sys.argv[3]) if len(sys.argv)>3 else 45;RF=sys.argv[4] if len(sys.argv)>4 else '10';JB=sys.argv[5] if len(sys.argv)>5 else 'rk'
    e=[];ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=3,has_touch=True,is_mobile=True,locale='th-TH');await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,e,'A',sv('m',JB,120,'main',[],900000,70,None,{'str':99,'agi':80,'vit':90,'int':20,'dex':80,'luk':20}));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q)
    await E("(()=>{me.tut=9;overW=()=>false;const S={rk:['hsp','ib','thq','end','prov','bash','bb','pierce'],gx:['cxi','rct','dil','snb','grm','epo','env','hide']}[me.c]||['bash'];S.forEach((k,i)=>{me.sk[k]=10;me.hot[i]=k});const o=Object.keys(IT).filter(k=>IT[k].sl==='weapon'&&canJob(IT[k],me.c)&&(IT[k].lv||0)<=120).slice(-1)[0];addItem(o,1,{r:%s});me.eq.weapon=me.inv.find(x=>x.id===o).u;const w=Object.keys(IT).filter(k=>IT[k].sl==='wing').slice(-1)[0];addItem(w,1);me.eq.wing=me.inv.find(x=>x.id===w).u;me._eb=null;setMap('%s');me.x=me.tx=WS/2;me.y=me.ty=WS/2;renderBar();return 0})()"%(RF,sys.argv[2]));await A.wait_for_timeout(5000)
    await E("""(()=>{window.TY_=[...new Set([...mobs.values()].map(m=>m.t))].slice(0,4);window.PL_=[];let cur=null;const h0=hStore,d0=drawChar0;const st=o=>{const t=now();return(o.mv?'walk ':'')+(o.atkA&&t-o.atkA<500?'atk ':'')+(o.huT&&t-o.huT<380?'hit ':'')+(o.castP!=null?'cast ':'')+(o.sit?'sit ':'')+(o.chT&&t-o.chT<1100?'chant ':'')+(o.emo&&t-o.et<3000?'emo ':'')||'idle'};
      hStore=function(c,o,t,S,atk,busy,wq,mine,id,x){const z=cur;cur=[mine?'me':'other','store'];try{const r=h0.apply(this,arguments);if(!r&&mine)cur=null;return r}finally{cur=z}};let dep=0;drawChar0=function(c,o,t){if(!dep&&(o.name===me.n||o.n===me.n||o===me||o.slot!=null||cur))PL_.push([performance.now(),(cur?'store ':'live ')+(HWM?'warm ':'')+st(o)]);dep++;try{return d0.apply(this,arguments)}finally{dep--}};
      window.HK_={};window.FT_=setInterval(()=>{gpFight();let n=0;for(const m of mobs.values())if(!m.dead&&Math.hypot(m.x-me.x,m.y-me.y)<260)n++;for(let i=n;i<5;i++)spawnMob(TY_[i%%TY_.length],me.x+R()*240-120,me.y+R()*200-100)},150);return 1})()""".replace('%%','%'))
    for k in range(3):
      await A.evaluate('PL_.length=0');await A.wait_for_timeout(SEC*1000/3);r=await A.evaluate("()=>{const T={};for(const x of PL_)T[x[1]]=(T[x[1]]||0)+1;return Object.entries(T).sort((a,b)=>b[1]-a[1])}")
      print('part',k+1,'a second:',{a:round(v/(SEC/3),1) for a,v in r},'| shelf',await E("[HFS.size,Math.round(HFB/1e6)]"))
    print(e[:1]);await b.close()
asyncio.run(m())
