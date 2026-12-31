# v0.99640 who draws a new pose: processor or graphics chip, chosen by what the frames say; both give the same picture
import sys;sys.path.insert(0,'/tmp')
from h import *
ok=bad=0
def T(n,c,x=''):
    global ok,bad
    ok+=bool(c);bad+=not c;print('ok ' if c else 'BAD',n,'' if c else x)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[];ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=3,locale='th-TH')
    A=await page(ctx,e,'x',sv('t','gx',120,'main',[],1000,50));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q);W=A.wait_for_timeout;await E("(me.tut=9,me.god=1,0)");await W(1500)
    await E("(propWarm=()=>{},0)")# the frames of this slow test machine must not vote
    fresh="HPW.key='',HPW.lock=0,HPW.s=[[0,0],[0,0]],HGPU=0,localStorage.removeItem('lumina-pose'),pahPose(16)"
    feed="const F=(n,c,g)=>{for(let i=0;i<n;i++){HPM=1;pahPose(16);pahPose(16);pahPose(((HGPU?g:c)*100|0)>(i*37%100)?70:16);pahPose(16)}}"
    r=lambda q:A.evaluate("s=>{window.__q=null;__g['((()=>{try{'+s+'}catch(e){window.__q=String(e.stack)}})())'];return window.__q}",f"{fresh};{feed};{q}")
    T('a good processor stays',await r("F(80,.1,.9);window.__q=[HGPU,HPW.s[1][0]].join()")=='0,0')
    x=await r("F(60,.9,.05);window.__q=[HGPU,localStorage.getItem('lumina-pose')]");T('processor slow, chip good (his logs of 31 Dec): chip, remembered',x==[1,'{"c":"gx","w":1}'],x)
    x=await r("F(24,.9,.95);const a=HGPU;F(60,.9,.95);window.__q=[a,HGPU,HPW.lock>now()]");T('both slow: back to the processor, no jumping about',x==[0,0,True],x)
    x=await r("F(40,.9,.05);const a=HGPU;F(60,.9,.9);window.__q=[a,HGPU]");T('chip good at first, bad later: back',x==[1,0],x)
    x=await r("F(40,.9,.05);HPW.key='';HGPU=0;pahPose(16);const a=HGPU;F(20,.9,.9);window.__q=[a,HGPU]");T('remembered next time; bad today: back',x==[1,0],x)
    x=await r("F(40,.9,.05);GP.on=1;const c0=GP.cfg;GP.cfg={cl:1};pahPose(16);const a=HGPU;GP.on=0;GP.cfg=c0;pahPose(16);window.__q=[a,HGPU,poseTxt()]");T('the test in the owner menu measures the processor row as before',x[0]==0 and x[1]==1 and 'pose chip' in x[2],x)
    x=await A.evaluate("""()=>{window.__q=null;__g['((()=>{try{const R=[];const S=2.448,cv=()=>document.createElement("canvas");for(const c of["gx","rg","rk","mg","pr"])for(const at of[0,1]){const o={c,f:1,wk:1.2,mv:!at,hair:HAIR[2],hs:1,wt:DEFW[c],atkA:at?3950:-1e9,x:0,name:"q"+c};const P=[];for(const w of[0,1]){HGPU=w;const C=cv();hRend(C,S,o,()=>drawChar0(c,o,4000),HB0);const q=rcv(C.width,C.height).getContext("2d");q.drawImage(C,0,0);P.push(q.getImageData(0,0,C.width,C.height).data)}HGPU=0;let m=0,n=0;for(let i=0;i<P[0].length;i++){const d=Math.abs(P[0][i]-P[1][i]);if(d>24)n++;m+=d}R.push([c,at,+(n/P[0].length*100).toFixed(2),+(m/P[0].length).toFixed(2)])}window.__q=R}catch(e){window.__q=String(e.stack)}})())'];return window.__q}""");T('the same picture both ways',isinstance(x,list) and all(q[2]<1 and q[3]<1 for q in x),x)
    x=await r("GP.base=GP.base||[];GP.bst=GP.bst||[];GP.res=GP.res||[];window.__q=gpText().includes('pose cpu')");T('in the test log',x is True,x);T('no page errors',not e,e[:2]);print(f'{ok}/{ok+bad}');await b.close()
asyncio.run(main())
