# v0.9.9931 fights: the body comes from finished pictures while hit, after a swing and in the three-hit pose; same look as drawn live
import asyncio,sys
sys.path.insert(0,'/tmp')
from h import page,sv
from playwright.async_api import async_playwright
ok=bad=0
def T(n,c,x=''):
    global ok,bad
    ok+=bool(c);bad+=not c;print('ok ' if c else 'FAIL',n,x)
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    e=[];ctx=await b.new_context(viewport={'width':360,'height':648},device_scale_factor=2);await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,e,'A',sv('m','rk',120,'main',[],900000,70,{'basic':9,'aid':1,'hsp':10,'thq':10,'bb':10,'bash':10,'mag':10},{'str':99,'agi':60,'vit':90,'int':30,'dex':80,'luk':20}));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q)
    r=await E("""(()=>{me.tut=9;setMap('starfall');overW=()=>false;const o=Object.keys(IT),f=q=>o.filter(k=>q(IT[k])&&canJob(IT[k],me.c)&&(IT[k].lv||0)<=120).slice(-1)[0];for(const k of[f(I=>I.wt==='sword'),f(I=>I.sl==='armor'),f(I=>I.sl==='wing')])if(k){const x={u:'q'+Math.random(),id:k,n:1,q:1,r:10};me.inv.push(x);equip(x)}return[!!me.eq.weapon,!!me.eq.wing]})()""");T('sword and wings on',r==[True,True],r)
    await E("(setInterval(()=>{for(const m of mobs.values()){m.x+=0}me.hp=9e4},50),window.LK0=1,0)")
    # look (refine 6: the rainbow of +10 runs at its own time in the store): one picture from the store next to the live drawing, same moment
    r=await E("""(()=>{const out={},base={c:'rk',f:1,wk:0,mv:false,sit:false,dead:false,hair:HAIR[2],hs:2,wr:6,hrf:0,sd:'',wt:'sword',ws:weSafe(),ar:0,n:me.n,name:me.n,ax:[]};
      function weSafe(){return isSig('lu_sword')?'lu_sword':''}
      const T0=5e6,cv2=(live,o,t)=>{main.save();main.setTransform(1,0,0,1,0,0);main.globalAlpha=1;main.fillStyle='#5a6a8a';main.fillRect(0,0,400,400);main.setTransform(1.44,0,0,1.44,200,300);g=main;window.__nohold=live?1:0;HMS=0;HMT=-1e9;if(FLC)FLC.sg='';try{drawPlayer(Object.assign({},o),0,0,t,true)}finally{window.__nohold=0}main.restore();return main.getImageData(60,60,280,280).data};
      const cmp=(n,o,t)=>{const s=()=>SIGT.set(me.n,o._g!=null?t-o._g:t-1e5);s();const a=cv2(0,o,t);s();const b=cv2(1,o,t);let q=0,c=0,w=0;for(let i=0;i<a.length;i+=4){const d=(Math.abs(a[i]-b[i])+Math.abs(a[i+1]-b[i+1])+Math.abs(a[i+2]-b[i+2]))/3;if(b[i]!==90||b[i+1]!==106){c++;q+=d;if(d>70)w++}}out[n]=[c,+(q/Math.max(1,c)).toFixed(1),+(w*100/Math.max(1,c)).toFixed(1)]};
      for(const h of[15,75,135,195,255,345])cmp('hit '+h,Object.assign({},base,{huT:T0-h}),T0);
      for(const a of[300,520])cmp('after swing '+a,Object.assign({},base,{_g:a}),T0);for(const a of[650,850])cmp('stance back '+a,Object.assign({},base,{_g:a}),T0);
      for(const a of[45,195,345])cmp('swing '+a,Object.assign({},base,{atkA:T0-a}),T0);
      return out})()""")
    for n,(c,d,w) in (r or {}).items():T('same look: '+n,c>1500 and d<22 and w<9,[c,d,w])
    T('looks compared',r and len(r)==13)
    await A.wait_for_timeout(1500)
    # made ahead while standing in the open
    await E("(HFS.clear(),HFB=0,HWI=0,HWK='',me.x=me.tx=1300,me.y=me.ty=1300,setInterval(()=>{if(window.CALM)mobs.clear()},20),window.CALM=0,0)");await A.wait_for_timeout(9000)
    ks=await E("[...HFS.keys()].map(k=>k.split('|').pop().replace(/^f[01]/,''))");n=lambda c:sum(1 for k in ks if k.startswith(c))
    T('hit and swing pictures made ahead',n('h')>=13 and n('a')>=30,[n('h'),n('a'),n('t')])
    # a fight: nothing is refused, few new pictures, memory under the limit
    r=await E("""(async()=>{const R=[0,0,0],h0=hStore;hStore=function(){const n=HFN,r=h0.apply(null,arguments);if(arguments[7]&&!HWM){R[0]++;if(!r)R[1]++;else if(HFN>n)R[2]++}return r};let k=0;const iv=setInterval(()=>{me.sp=1e4;const L=[...mobs.values()].filter(m=>!m.dead).sort((a,b)=>Math.hypot(a.x-me.x,a.y-me.y)-Math.hypot(b.x-me.x,b.y-me.y)),m=L[0];if(!m)return;if(Math.hypot(m.x-me.x,m.y-me.y)>200){me.x=me.tx=m.x-30;me.y=me.ty=m.y}me.at=m.id;k++;try{useSk(['hsp','bb','thq','bash','mag'][k%5])}catch(e){}if(k%2)me.huT=now()},600);await new Promise(r=>setTimeout(r,10000));clearInterval(iv);hStore=h0;return[...R,HFB<=HFMAX,kills|0]})()""")
    T('refused under 6 %',r[0]>100 and r[1]<r[0]*.06,r);T('new pictures under 15 %',r[2]<r[0]*.15,r);T('memory under the limit',r[3])
    r=await E("(()=>{const o={c:'kn',f:1,wk:1,mv:true,wt:'sword',n:'zz',name:'zz',huT:now()-50,ax:[]};g=main;drawPlayer(o,me.x,me.y,now(),false);o.mv=false;drawPlayer(o,me.x,me.y,now(),false);o.sit=true;drawPlayer(o,me.x,me.y,now(),false);return[HTN,NOSH,HWM]})()");T('hit while walking, standing, sitting draw; flags back to 0',r==[0,0,0],r)
    r=await E("(()=>{const k=[...MT.keys()].find(i=>MT[i]&&!MT[i].boss);g=main;tgIcons(MT[k],k,100,100);const a=Object.assign({},TGR);tgIcons(MT[k],k,160,130);const b=TGR;return[Math.round(b.x0-a.x0),Math.round(b.y1-a.y1),b.ti===k]})()");T('tap area of the monster icons moves with them',r==[60,30,True],r)
    T('no errors',not e,e[:2]);await b.close()
  print('PASS' if not bad else 'FAILED',ok,'/',ok+bad)
asyncio.run(m())
