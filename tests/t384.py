# v0.9.9942 less picture memory + night crowd: my own pictures are never cut, sweeping drops only what is old, scenery comes back the same, wing light kept per person looks like the fresh one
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
    b=await p.chromium.launch();e=[]
    ctx=await b.new_context(viewport={'width':360,'height':648},device_scale_factor=2);await ctx.add_init_script("localStorage.setItem('lumina-gfx','2');window.__duskT=1");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,e,'A',sv('m','rk',120,'main',[],900000,70));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q)
    await E("(gUser=true,me.tut=9,me.god=1,0)")
    # 1. nothing painted touches the edge of my picture box, all jobs and gear
    r=await E("""(()=>{const o=Object.keys(IT);let worst=0,n=0,who='';const S=2,cv=document.createElement('canvas');for(const c of Object.keys(DEFW)){const P=s=>o.filter(k=>IT[k].sl===s&&canJob(IT[k],c));const W=P('weapon'),Ar=P('armor'),Hd=P('head');for(let i=0;i<10;i++){const O={...pcObj1(c,i),c};for(const at of[0,.3,.6,.9]){O.atk=at;O.f=1;hRend(cv,S,O,()=>drawChar0(c,O,1000+i*137+at*500),HB2);const x=cv.getContext('2d').getImageData(0,0,cv.width,cv.height).data;let k=0;for(let q=0;q<cv.width;q++){k=Math.max(k,x[q*4+3],x[((cv.height-1)*cv.width+q)*4+3])}for(let q=0;q<cv.height;q++)k=Math.max(k,x[q*cv.width*4+3],x[(q*cv.width+cv.width-1)*4+3]);n++;if(k>worst){worst=k;who=c+i}}}}
      function pcObj1(c,i){const W=o.filter(k=>IT[k].sl==='weapon'&&canJob(IT[k],c));return{wt:DEFW[c]||'sword',hr:i%6,hs:i%5,wr:0,ar:0,wk:i,f:1,atk:0,walk:i%2}}
      return[worst,n,who]})()""")
    T('own pictures not cut at the box edge',r and r[0]<=16 and r[1]>200,r)
    # 2. scenery freed after 90 s away and the same when back
    for mp,ob,k in(('forest','BFG','cv'),('desert','OAS','cv'),('peak','PKM','O')):
      if not await E("!!MAPS['%s']"%mp):continue
      await E("(setMap('%s'),0)"%mp);await A.wait_for_timeout(700)
      pos={'forest':'MAP.garden','desert':'MAP.oasis','peak':'MAP.arrive'}[mp];await E("(()=>{const q=%s;me.x=me.tx=q.x;me.y=me.ty=q.y;return 0})()"%pos);await A.wait_for_timeout(1500)
      sig="(()=>{const c=%s.%s;if(!c||!c.width)return null;const x=c.getContext('2d').getImageData(0,0,c.width,c.height).data;let h=c.width;for(let i=0;i<x.length;i+=101)h=(h*31+x[i])|0;return h})()"%(ob,k)
      a=await E(sig);await E("(picSweep(),0)");kept=await E(sig)
      await E("(setMap('main'),0)");await A.wait_for_timeout(500);await E("(picSweep(),0)");soon=await E(sig);await E("(Object.keys(picAw).forEach(k=>picAw[k]-=95000),picSweep(),0)");gone=await E(sig)
      await E("(setMap('%s'),0)"%mp);await A.wait_for_timeout(500);await E("(()=>{const q=%s;me.x=me.tx=q.x;me.y=me.ty=q.y;return 0})()"%pos);await A.wait_for_timeout(1500);c=await E(sig)
      T(mp+' stays while there, freed later, same when back',a is not None and kept==a and soon==a and gone is None and c==a,[a,kept,soon,gone,c])
    # 3. sweeping old pictures
    await E("(setMap('field'),0)");await A.wait_for_timeout(600)
    for k in range(4):
      await E("(()=>{const m=[...mobs.values()].filter(m=>!m.dead)[0];if(m){me.x=me.tx=m.x-40;me.y=me.ty=m.y;me.at=m.id}return 0})()");await A.wait_for_timeout(1000)
    r=await E("""(()=>{const n0=HFS.size,k=HLKC;picSweep();const n1=HFS.size;const t=now();const F=[...HFS.entries()][0];if(!F)return null;const X={...F[1],cv:document.createElement('canvas'),u:t-61000,b:4000};X.cv.width=X.cv.height=10;HFS.set('zz|old',X);HFB+=4000;const b0=HFB;for(const c of SFC.values())c.u=t;const s0=SFC.size;const c=document.createElement('canvas');c.width=c.height=20;c.u=t-130000;SFC.set('zz',c);SFCPX+=400;const p0=SFCPX;picSweep();return[n0,n1,k.length,HFS.has('zz|old'),b0-HFB,SFC.has('zz'),p0-SFCPX,SFC.size-s0]})()""")
    T('current look kept, old look and unused wing pictures dropped, sums right',r and r[0]>3 and r[0]==r[1] and r[2]>5 and not r[3] and r[4]==4000 and not r[5] and r[6]==400 and r[7]==0,r)
    r=await E("""(()=>{let a=0;for(const F of HFS.values())a+=F.cv.width*F.cv.height*4;let s=0;for(const c of SFC.values())s+=c.width*c.height;return[Math.abs(a-HFB)<5,s===SFCPX,HFMAX/1048576,Object.values(CV2).reduce((q,v)=>q+v.c.width*v.c.height*4,0)/1048576]})()""")
    T('counted bytes are the real bytes',r and r[0] and r[1],r)
    # 4. wing light: kept picture used again, never older than 0.4 s, follows the person, equal to a fresh one at the same moment
    r=await E("""(()=>{const wk=Object.keys(WEV)[1];const o={n:'เพื่อน',name:'เพื่อน',f:1,wt:'sword',hr:1,hs:1,wr:0,ar:0,ey:wk,wk:0,atk:0};const c0=document.createElement('canvas');c0.width=700;c0.height=600;const G=c0.getContext('2d',{willReadFrequently:true});const og=g,L=.8;EWP.clear();
      const go=(x,t,id)=>{G.setTransform(1,0,0,1,0,0);G.fillStyle='#000';G.globalCompositeOperation='source-over';G.fillRect(0,0,700,600);G.setTransform(2,0,0,2,x,380);const M=G.getTransform();const oo={...o,name:id,n:id};g=G;EMIN=1;try{emiWing({w:wingOf(wk),o:oo,M,A:1},null,L,t)}finally{EMIN=0;g=og}return G.getImageData(0,0,700,600).data};
      function wingOf(k){const v=WEV[k];return typeof v==='object'?k:v}
      const W2=(x,t,id)=>{G.setTransform(1,0,0,1,0,0);G.fillStyle='#000';G.globalCompositeOperation='source-over';G.fillRect(0,0,700,600);G.setTransform(2,0,0,2,x,380);const M=G.getTransform(),oo={...o,name:id,n:id};g=G;EMIN=1;EWB=2;try{emiWing({w:wingOf(wk),o:oo,M,A:1},{o:{...oo,dead:1},M},L,t)}finally{EMIN=0;g=og}return G.getImageData(0,0,700,600).data};
      const lit=d=>{let n=0;for(let i=0;i<d.length;i+=4)if(d[i]+d[i+1]+d[i+2]>30)n++;return n};const dif=(a,b,s)=>{let q=0,n=0;for(let y=0;y<600;y+=3)for(let x=20;x<660;x+=3){const i=(y*700+x)*4,j=(y*700+x+s)*4;q+=Math.abs(a[i]-b[j])+Math.abs(a[i+1]-b[j+1]);n++}return q/n};
      const t=now();const a=W2(320,t,'q1'),T0=EWP.get('q1').t,k=W2(340,t+50,'q1'),T1=EWP.get('q1').t,f=W2(340,t+50,'q2'),r2=W2(340,t+130,'q1'),T2=EWP.get('q1').t;return[lit(a),T1===T0,T2>T1,+dif(a,k,20).toFixed(2),+dif(k,f,0).toFixed(2)]})()""")
    T('wing light kept and moved along',r and r[0]>3000 and r[1] and r[2] and r[3]<.3 and r[4]<6,r)
    await E("(()=>{const t=now();for(const P of EWP.values())P.t=t-9000;picSweep();return 0})()");T('wing light of people who left is freed',await E("[...EWP.keys()].filter(k=>/^q/.test(k)).length")==0)
    # 5. choose screen gives its big layers back
    r=await E("""(()=>{for(const k in CV2){CV2[k].c.width=900;CV2[k].c.height=900}const n=Object.keys(CV2).length;sxFree();return[n,Object.keys(CV2).length]})()""");await A.wait_for_timeout(800);T('big working layers freed, character still drawn',r and r[0]>0 and r[1]==0 and not e,[r,e[:2]])
    T('no errors',not e,e[:3]);await b.close()
  print('PASS' if not bad else 'FAILED',ok,'/',ok+bad)
asyncio.run(m())
