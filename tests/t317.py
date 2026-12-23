# v0.9.956 card line on every map monster: nothing lost or cut, edge thinner than the old ring, cost against the old way, warm-up in a real map, picture of all old-art monsters.
import asyncio,sys,base64
sys.path.insert(0,'/tmp')
from h import page,sv
from playwright.async_api import async_playwright
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[];ok=0;n=0
    def chk(c,msg):
      nonlocal ok,n;n+=1;ok+=bool(c);print('OK ' if c else 'FAIL',msg)
    ctx=await b.new_context(viewport={'width':390,'height':780},locale='th-TH',device_scale_factor=2);await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,errs,'A',sv('มะลิ','kn',60,'ln',[],100));EA=lambda s:A.evaluate("s=>__g['(('+s+'))']",s);W=A.wait_for_timeout;await W(1500);await EA("(gUser=true,me.tut=9,0)")
    r=await EA("""(()=>{const o=[],I=[];MT.forEach((T,i)=>{if(T.d&&T.d!=='pvp'&&!T.un&&!T.umn&&i!==AHT)I.push(i)});const med=a=>a.sort((x,y)=>x-y)[a.length>>1];
     for(const i of I){const e=[MT[i].n];for(const old of[1,0]){window.__oldln=old;MSPR.clear();const ts=[];let S;for(let q=0;q<4;q++){SPB=1;const t=performance.now();S=mobSprite(MT[i],i,q,0);ts.push(performance.now()-t)}const w=S.c.width,h=S.c.height,d=S.c.getContext('2d').getImageData(0,0,w,h).data;let dk=0,op=0,ed=0;for(let k=0;k<d.length;k+=4){if(d[k+3]>200){op++;if(d[k]+d[k+1]+d[k+2]<110)dk++}}for(let y=0;y<h;y++){if(d[(y*w)*4+3]>200||d[(y*w+w-1)*4+3]>200)ed++}e.push([+med(ts).toFixed(1),Math.round(S.w),Math.round(S.h),op,+(dk/op).toFixed(3)])}o.push(e)}window.__oldln=0;MSPR.clear();return o})()""")
    chk(len(r)>80,'%d monsters'%len(r));bad=[a[0] for a in r if not(a[2][3]>a[1][3]*.55 and a[2][1]>a[1][1]*.6 and a[2][2]>a[1][2]*.6)];chk(not bad,'nothing lost %s'%[(a[0],a[1],a[2]) for a in r if a[0] in bad]);chk(sum(a[2][4] for a in r)<sum(a[1][4] for a in r)*.85,'less black: %.3f → %.3f'%(sum(a[1][4] for a in r)/len(r),sum(a[2][4] for a in r)/len(r)))
    so=sorted(a[1][0] for a in r);sn=sorted(a[2][0] for a in r);print('ms per first drawing old median %.1f max %.1f | new median %.1f max %.1f'%(so[len(so)//2],so[-1],sn[len(sn)//2],sn[-1]),sorted([(a[2][0],a[0]) for a in r])[-4:]);chk(sn[len(sn)//2]<20 and sn[-1]<90,'cost')
    for mp in('field','abyss','mfactory'):
      await EA(f"(setMap('{mp}'),me.x=MAP.ws/2,me.y=MAP.ws/2+300,me.tx=me.x,me.ty=me.y,me.gm=1,me.god=1,0)");await W(4000)
      f=await A.evaluate("()=>new Promise(r=>{const a=[];let l=performance.now();const k=t=>{const n=performance.now();a.push(n-l);l=n;a.length<90?requestAnimationFrame(k):r(a.sort((x,y)=>x-y))};requestAnimationFrame(k)})");print(mp,'frame median %.1f p95 %.1f'%(f[45],f[85]))
    chk(not errs,'no page errors %s'%errs[:3])
    if len(sys.argv)>1:
      await A.evaluate("document.fonts.load('600 20px Mitr','กA★')")
      u=await EA("""(()=>{const x0=XMA;XMA=0;MSPR.clear();const L=[],s=new Set();MT.forEach((T,i)=>{const k=T.dv||T.d;if(T.un||T.umn||T.d==='pvp'||GHK.has(T.dv)||s.has(k))return;s.add(k);L.push(i)});const R=Math.ceil(L.length/6),c=document.createElement('canvas');c.width=1200;c.height=R*230+10;const x=c.getContext('2d');x.fillStyle='#5f8f5a';x.fillRect(0,0,1200,c.height);x.textAlign='center';L.forEach((i,j)=>{SPB=1;const S=mobSprite(MT[i],i,0,0),k=Math.min(2,165/S.h,185/S.w),X=j%6*200+100,Y=(j/6|0)*230+190;x.fillStyle='rgba(0,0,0,.2)';x.beginPath();x.ellipse(X,Y,Math.min(90,MT[i].r*(MT[i].sc||1)*k),Math.min(26,MT[i].r*.33*k),0,0,7);x.fill();x.drawImage(S.c,X-S.w*k/2,Y+S.y*k,S.w*k,S.h*k);x.fillStyle='#fff';x.font='600 17px Mitr';x.fillText(MT[i].n,X,Y+34)});XMA=x0;MSPR.clear();return c.toDataURL()})()""");open('/home/claude/mock/line_all.png','wb').write(base64.b64decode(u.split(',')[1]))
    await ctx.close();print(f'{ok}/{n}');await b.close()
asyncio.run(m())
