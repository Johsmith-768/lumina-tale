# canvases in a fight: how many are made, drawn on again after they were shown, and shown for the first time, a second, by place: python3 tools/bench_canvasfight.py PAGE map [seconds] [dpr-setting GPLR]
import asyncio,sys
sys.path.insert(0,'/tmp')
import h
from h import page,sv
from playwright.async_api import async_playwright
IN="""(()=>{const P=CanvasRenderingContext2D.prototype,G=HTMLCanvasElement.prototype.getContext,V=new WeakMap(),S=new WeakMap(),C=new WeakSet();window.EV_=null;
const who=()=>(new Error().stack||'').split('\\n').slice(3,8).map(x=>(x.match(/at (\\S+)/)||[])[1]).filter(x=>x&&!/^(CanvasR|Array|Object\\.)/.test(x)).slice(0,3).join('<');
const cpu=c=>{try{return c.getContextAttributes().willReadFrequently?'cpu':'gpu'}catch(e){return'?'}};const K=new WeakMap();
const add=(k,px)=>{if(EV_)EV_.push([k,px])};
HTMLCanvasElement.prototype.getContext=function(t,o){const c=G.apply(this,arguments);if(t==='2d'&&c&&!C.has(this)){C.add(this);K.set(this,cpu(c));if(EV_)add('made '+K.get(this)+' '+who(),this.width*this.height)}return c};
const touch=q=>{const c=q.canvas;if(c===window.CV_)return;if(S.has(c)&&S.get(c)===(V.get(c)||0)){V.set(c,(V.get(c)||0)+1);add('again '+(K.get(c)||'?')+' '+who(),c.width*c.height)}};
for(const k of['fill','stroke','fillRect','clearRect','fillText','strokeText','putImageData']){const f=P[k];P[k]=function(){touch(this);return f.apply(this,arguments)}}
const d=P.drawImage;P.drawImage=function(s){touch(this);if(s.getContext){const v=V.get(s)||0;if(S.get(s)!==v){if(!S.has(s)&&this.canvas===window.CV_)add('first '+(K.get(s)||'?')+' '+who(),s.width*s.height);S.set(s,v)}}return d.apply(this,arguments)}})()"""
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();h.U='http://localhost:8765/%s.html'%sys.argv[1];SEC=int(sys.argv[3]) if len(sys.argv)>3 else 12;LR=sys.argv[4] if len(sys.argv)>4 else '0'
    e=[];ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=3,has_touch=True,is_mobile=True,locale='th-TH');await ctx.add_init_script(IN);await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,e,'A',sv('m','rk',120,'main',[],900000,70,None,{'str':99,'agi':80,'vit':90,'int':20,'dex':80,'luk':20}));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q)
    await E("(()=>{me.tut=9;window.CV_=cv;overW=()=>false;for(const k of['hsp','ib','thq','end','prov','bb','bash','pierce'])me.sk[k]=10;['hsp','ib','thq','end','prov','bash','bb','pierce'].forEach((k,i)=>me.hot[i]=k);const o=Object.keys(IT).filter(k=>IT[k].sl==='weapon'&&canJob(IT[k],me.c)&&(IT[k].lv||0)<=120).slice(-1)[0];addItem(o,1,{r:10});const x=me.inv.find(x=>x.id===o);if(x)me.eq.weapon=x.u;const w=Object.keys(IT).filter(k=>IT[k].sl==='wing').slice(-1)[0];if(w){addItem(w,1);me.eq.wing=me.inv.find(x=>x.id===w).u}me._eb=null;setMap('%s');me.x=me.tx=WS/2;me.y=me.ty=WS/2;GPLR=%s;resize();renderBar();return 0})()"%(sys.argv[2],LR));await A.wait_for_timeout(5000)
    await E("(()=>{window.TY_=[...new Set([...mobs.values()].map(m=>m.t))].slice(0,4);GP.ci=0;window.FT_=setInterval(()=>{gpFight();let n=0;for(const m of mobs.values())if(!m.dead&&Math.hypot(m.x-me.x,m.y-me.y)<260)n++;for(let i=n;i<5;i++)spawnMob(TY_[i%TY_.length],me.x+R()*240-120,me.y+R()*200-100)},150);return 1})()");await A.wait_for_timeout(8000)
    await A.evaluate('window.EV_=[]');await A.wait_for_timeout(SEC*1000)
    r=await A.evaluate("()=>{const T={},N={};for(const[k,p]of EV_){const q=T[k]=T[k]||[0,0];q[0]++;q[1]+=p;const z=k.split(' ').slice(0,2).join(' ');const y=N[z]=N[z]||[0,0];y[0]++;y[1]+=p}return[N,Object.entries(T).sort((a,b)=>b[1][0]-a[1][0]).slice(0,26)]}")
    print(sys.argv[1:],{k:[round(v[0]/SEC,1),round(v[1]/SEC/1e6,2)] for k,v in r[0].items()},'(a second, Mpx a second)',e[:1]);[print('   ',round(v[0]/SEC,2),'/s',round(v[1]/max(1,v[0])),'px',k[:120]) for k,v in r[1]];await b.close()
asyncio.run(m())
