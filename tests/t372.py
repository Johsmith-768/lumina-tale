# v0.9.9930 lighter town objects: same look as the stroke-by-stroke drawing, half the canvas work, nothing made twice, no state left behind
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
    e=[];ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=2);await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,e,'A',sv('m','kn',99,'main',[],3000));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q)
    await E("(me.tut=9,fpWarm=()=>true,setInterval(()=>mobs.clear(),30),me.x=me.tx=TOWN.x,me.y=me.ty=TOWN.y+30,0)")
    await A.evaluate("""window.CMP=null""")
    await E("""(window.K9={},(o=>{tsBake=function(k){const a=TSP.get(k),r=o.apply(null,arguments);if(r&&r!==a)K9[k]=(K9[k]||0)+1;return r}})(tsBake),0)""")
    await A.wait_for_timeout(14000)
    # each small thing: new drawing against the old one (the old one still runs on any canvas that is not the screen)
    r=await E("""(()=>{const mk=()=>{const c=document.createElement('canvas');c.width=520;c.height=420;return c},M=main,k=2,out={};
      const shot=(fn,scr)=>{const c=mk(),q=c.getContext('2d');q.fillStyle='#c9a26a';q.fillRect(0,0,520,420);if(scr){M.save();M.setTransform(1,0,0,1,0,0);M.globalAlpha=1;M.drawImage(c,0,0);M.setTransform(k,0,0,k,260,300);g=M;fn();M.restore();q.drawImage(cv,0,0,520,420,0,0,520,420)}else{q.setTransform(k,0,0,k,260,300);g=q;fn();g=M}return q.getImageData(0,0,520,420).data};
      const cmp=(n,a,b)=>{const x=shot(a,1),y=shot(b,0);let s=0,c=0,w=0;for(let i=0;i<x.length;i+=4){const d=(Math.abs(x[i]-y[i])+Math.abs(x[i+1]-y[i+1])+Math.abs(x[i+2]-y[i+2]))/3;if(y[i]!==201||y[i+1]!==162||y[i+2]!==106){c++;s+=d;if(d>90)w++}}out[n]=[c,+(s/Math.max(1,c)).toFixed(1),+(w*100/Math.max(1,c)).toFixed(1)]};
      const same=(n,f)=>cmp(n,f,f);
      same('bubble',()=>bubble('สวัสดี มาซื้อยาไหม',0,0));same('bubble2',()=>bubble2('ลานตลาดมีที่ว่างนะ มาตั้งร้านสิ ของดีต้องอยู่ถูกที่',0,0));same('emote',()=>emote('!',0,0,1));same('glow',()=>{cGlow(0,-40,50,'140,255,220',.6);cGlow(0,-40,50,'140,255,220',.6)});same('flame',()=>tpFlame(0,0,1.4,5000,3));
      for(const j of['shop','craft','stor','heal','refine'])for(const t of[1234,5000])same(j+t,()=>{SHM=2;TSL[j](t);SHM=0});
      return out})()""")
    for n,(c,d,w) in r.items():T('same look: '+n,c>20 and d<14 and w<6,[c,d,w])
    n=await E("K9");T('each picture made once',all(v==1 for v in n.values()),[(k,v) for k,v in n.items() if v>1][:5])
    r=await E("""(async()=>{const P=CanvasRenderingContext2D.prototype,O={};let on=0,n=0,f=0,d0=[];const N=Object.getOwnPropertyNames(P).filter(k=>typeof Object.getOwnPropertyDescriptor(P,k).value==='function');for(const k of N){O[k]=P[k];P[k]=function(...a){if(on)n++;return O[k].apply(this,a)}}const pf=pfm;PERF=1;pfm=i=>{if(i===1)on=1;if(i===2){on=0;f++;const m=main.getTransform();d0.push([main.globalAlpha,main.globalCompositeOperation,main.shadowBlur,+(m.a/(DPR*Z)).toFixed(3)].join())}return pf(i)};await new Promise(r=>setTimeout(r,2500));pfm=pf;PERF=0;for(const k of N)P[k]=O[k];return[n/f,[...new Set(d0)]]})()""")
    T('canvas calls for objects (was about 1190)',r[0]<760,round(r[0]));T('nothing left behind after the list',r[1]==['1,source-over,0,1'],r[1])
    # an object that breaks does not disturb the others
    r=await E("""(async()=>{const o=drawNpcBody,de=drawErr;let n=0;drawErr=()=>{n++};drawNpcBody=(q,t)=>{g.translate(500,0);g.globalAlpha=.1;throw 1};let s=new Set;const pf=pfm;PERF=1;pfm=i=>{if(i===2){const m=main.getTransform();s.add(main.globalAlpha+'|'+(Math.abs(m.e-DPR*(W/2-cam.x*Z))<30))}return pf(i)};await new Promise(r=>setTimeout(r,600));pfm=pf;PERF=0;drawNpcBody=o;drawErr=de;return[n>0,[...s]]})()""");T('a broken object leaves the rest in place',r==[True,['1|true']],r)
    # props at the rim of the screen are still there: compare the culled frame with everything drawn
    r=await E("""(()=>{let out=0,tot=0;for(let i=0;i<60;i++){const cx=1100+i*17,cy=1200+(i*53)%900,L=[],x0=cx-W/Z/2,x1=cx+W/Z/2,y0=cy-H/Z/2,y1=cy+H/Z/2;const c0={x:cam.x,y:cam.y};cam.x=cx;cam.y=cy;tpPush(L,0,()=>true);cam.x=c0.x;cam.y=c0.y;const S=new Set(L.map(a=>a));for(const p of TP){if(p.fl||p.fg||p.k==='gpost')continue;const s=tpSprite(p),k=1/1.3,X=p.x+s.x*k,Y=p.y+s.y*k,see=X<x1&&X+s.w*k>x0&&Y<y1&&Y+s.h*k>y0;if(see){tot++;if(!p._e||!S.has(p._e))out++}}}return[tot,out]})()""");T('no visible prop left out',r[0]>200 and r[1]==0,r)
    await A.screenshot(path='/tmp/t372.png')
    T('no errors',not e,e[:2]);await b.close()
  print('PASS' if not bad else 'FAILED',ok,'/',ok+bad)
asyncio.run(m())
