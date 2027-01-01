# v0.99656 quest marks above the roofs and the night; one light picture for the village the same as the single lamps; the picnic place only without the Christmas tree
import sys;sys.path.insert(0,'/tmp')
from h import *
ok=bad=0
def T(n,c,x=''):
    global ok,bad
    ok+=bool(c);bad+=not c;print('ok ' if c else 'BAD',n,'' if c else x)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[];ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=2,locale='th-TH');await ctx.add_init_script("window.__inM=17;window.__duskT=1")
    A=await page(ctx,e,'x',sv('คุณ','kn',60,'main',[],1000,50));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q);X=lambda q:A.evaluate("s=>__g[s]",q);W=A.wait_for_timeout
    await E("(me.tut=9,xmCalc=()=>0,xmApply(),setInterval(()=>mobs.clear(),30),me.x=me.tx=1900,me.y=me.ty=1980,0)");await W(4000)
    r=await X("(async()=>{const L=[],e0=emote;emote=function(s,x,y,p){L.push([s,Math.round(x),Math.round(y)]);e0(s,x,y,p)};await new Promise(r=>setTimeout(r,300));emote=e0;const n=NPC.find(n=>n.k==='mkt');return[suqNew(),L.find(q=>q[1]===Math.round(n.x+18)),n.y,VQM.length]})()");T('the mark of the broker is over his roof',r[0] and r[1] and r[2]-r[1][2]>112,r);T('no marks left over',r[3]==0)
    r=await X("(async()=>{const n=NPC.find(n=>n.k==='mkt');await new Promise(r=>requestAnimationFrame(r));const M=main.getTransform?0:0,X=DPR*(W/2+(n.x+12-cam.x)*Z),Y=DPR*(H/2+(n.y-120-cam.y)*Z);const d=main.getImageData(X-12,Y-6,24,12).data;let m=0;for(let i=0;i<d.length;i+=4)m=Math.max(m,Math.min(d[i],d[i+1],d[i+2]+40));return m})()");T('bright at night',r>215,r)
    r=await X("(()=>{const mk=f=>{const c=document.createElement('canvas');c.width=720;c.height=1496;const q=c.getContext('2d',{willReadFrequently:true}),o=g;q.fillStyle='#203040';q.fillRect(0,0,720,1496);q.setTransform(2*Z,0,0,2*Z,2*(W/2-cam.x*Z),2*(H/2-cam.y*Z));g=q;q.globalCompositeOperation='lighter';f();g=o;return q.getImageData(0,0,720,1496).data};const out=[];for(const[x,y]of[[1600,1700],[1900,1980],[1350,1400]]){cam.x=x;cam.y=y;const a=mk(()=>{g.globalAlpha=.5;for(const[a,b,r]of tpLights())g.drawImage(TPG,a-r,b-r,r*2,r*2)}),b=mk(()=>vlLights(.5,0,()=>true));let s=0,m=0;for(let i=0;i<a.length;i+=4){const d=Math.abs(a[i]-b[i]);s+=d;m=Math.max(m,d)}out.push([+(s/a.length*4).toFixed(2),m])}return out})()");T('the same light as lamp by lamp',all(x[0]<3 and x[1]<40 for x in r),r)
    T('a bench where the tree will stand',await E("TP.filter(p=>p.xm).length")==1);await E("(xmCalc=()=>1,xmApply(),0)");await W(1500);r=await X("(()=>{const L=[];tpPush(L,now(),()=>true);return[XMA,TP.filter(p=>p.xm&&p._e&&L.includes(p._e)).length]})()");T('with the tree: no bench in it',r[0]==1 and r[1]==0,r)
    T('draw errors none',await E("ERRL.length")==0,await E("JSON.stringify(ERRL).slice(0,400)"));T('no page errors',not e,e[:2]);print(f'{ok}/{ok+bad}');await b.close()
asyncio.run(main())
