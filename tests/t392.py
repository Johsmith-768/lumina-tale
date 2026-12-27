"""v0.9.9950: names and damage numbers follow the size setting; nothing overlaps under the feet; pictures cached per size."""
import asyncio,sys
sys.path.insert(0,'/tmp')
import h
from h import page,sv
from playwright.async_api import async_playwright
ok=n=0
def T(c,m):
  global ok,n;n+=1;ok+=bool(c);print('ok ' if c else 'BAD',m)
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();h.U='http://localhost:8765/dbg.html';e=[];ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=3);await ctx.add_init_script("localStorage.setItem('lumina-lang','th')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,e,'A',sv('ลูน่า','rk',90,'main',[],900000,70));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q);await E("(me.tut=9,me.god=1,warp('desert',1500,1650),0)");await A.wait_for_timeout(4500)
    T(await E("FEEL.uz===1&&TXK===1.2"),'medium from the start: +20 %')
    r=await E("(()=>{const o=[];const g0=g;const c=document.createElement('canvas');c.width=600;c.height=300;for(const i of[0,1,2]){uzSet(i);g=c.getContext('2d');g.setTransform(1,0,0,1,0,0);o.push(label('ทดสอบชื่อ',200,100,'#fff',12))}g=g0;uzSet(1);return o})()");T(1.1<r[1]/r[0]<1.3 and 1.3<r[2]/r[0]<1.55,'a name grows 1 / 1.2 / 1.4: %s'%r)
    # what is drawn where under the feet
    r=await E("""(()=>{const o=[];const L0=label,F0=CanvasRenderingContext2D.prototype.fillRect;for(const i of[0,1,2]){uzSet(i);const R=[];label=(s,x,y,c,sz)=>{const w=L0(s,x,y,c,sz);R.push([s,y-(sz||12)*TXK*.95,y+(sz||12)*TXK*.3]);return w};CanvasRenderingContext2D.prototype.fillRect=function(x,y,w,h){if(w===38&&h===5)R.push(['bar',y,y+h]);return F0.apply(this,arguments)};try{drawPlayer({c:me.c,f:1,hair:HAIR[0],name:'มะลิ',ttl:'ผู้พิชิต',hp:50,mhp:100,wt:'',x:0,gd:{n:'กิลด์',cr:'',e:0}},0,0,now(),false)}catch(x){R.push(String(x).slice(0,80))}finally{label=L0;CanvasRenderingContext2D.prototype.fillRect=F0}o.push(R)}uzSet(1);return o})()""")
    for i,R in enumerate(r):
      L=sorted([q for q in R if isinstance(q,list)],key=lambda q:q[1]);T(len(L)>=3 and all(L[k][2]<=L[k+1][1]+3.2 for k in range(len(L)-1)),'size %d: name, bar, title, guild one under another %s'%(i,[(q[0],round(q[1],1),round(q[2],1)) for q in L]))
    r=await E("(()=>{const N=numPut,o=[];for(const i of[0,1,2]){uzSet(i);nums.length=0;const e=num(me.x,me.y,'123','#fff',1,0,{});e.t0=now()-300;let px=0;numPut=(s,c,p)=>{if(s==='123')px=p};try{draw0()}finally{numPut=N}o.push(px)}nums.length=0;uzSet(1);return o})()");T(r==[17,20,24],'damage number sizes %s'%r)
    r=await E("(()=>{uzSet(2);feelSave();return[JSON.parse(localStorage.getItem('lumina-feel')).uz,TXK]})()");T(r==[2,1.4],'kept after closing %s'%r)
    r=await E("(()=>{uzSet(1);LBC.clear();for(let i=0;i<30;i++)draw0();const a=LBCN;for(let i=0;i<30;i++)draw0();return LBCN-a})()");T(r<=2,'names are not made again every frame (%s)'%r)
    T(not e,'no errors %s'%e[:2]);await b.close();print(f'{ok}/{n}')
asyncio.run(m())
