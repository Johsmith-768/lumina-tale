# v0.9.67 glow batching: blur passes per character, picture parity vs the old per-part glow, safety, probe rows
import asyncio,io,json
from PIL import Image,ImageChops
from playwright.async_api import async_playwright
exec(open('/tmp/t16.py').read().split('async def main')[0])
T=open('/tmp/t80.py').read();exec(T[T.find('async def page2'):T.find('async def main():')])
ok=[];bad=[]
def ck(c,m):(ok if c else bad).append(m);print(('PASS ' if c else 'FAIL ')+m)
CNT=r"""(ov)=>{const P=CanvasRenderingContext2D.prototype,M=__g.main,ops=['fill','stroke','fillRect','drawImage','fillText','strokeText'],orig={};let n=0;
 for(const k of ops){orig[k]=P[k];P[k]=function(){if(this.shadowBlur>0)n++;return orig[k].apply(this,arguments)}}
 const o=Object.assign({},__g.me,{mv:false,wk:0,f:1,atkA:-1e9,castP:null,sit:false,dead:false,ey:'',ws:'',skn:'',hv:'',wr:0,ar:0},ov);const sv=__g.g;__g.PCOFF=1;
 try{__g.g=M;M.save();M.setTransform(2,0,0,2,200,400);__g.drawChar(o.c,o,1234);M.restore()}finally{__g.g=sv;__g.PCOFF=0;for(const k of ops)P[k]=orig[k]}return [n,__g.g===M,__g.GB.st.length]}"""
SHOT=r"""(a)=>{const [ov,off]=a;__g.GBOFF=off;__g.NOGLW=0;const M=__g.main,cv=M.canvas,sv=__g.g;__g.PCOFF=1;
 const o=Object.assign({},__g.me,{mv:false,wk:0,f:1,atkA:-1e9,castP:null,sit:false,dead:false,ey:'',ws:'',skn:'',hv:'',wr:0,ar:0},ov);
 __g.g=M;M.save();M.setTransform(1,0,0,1,0,0);M.fillStyle='#24324a';M.fillRect(0,0,420,420);M.setTransform(3,0,0,3,210,300);__g.drawChar(o.c,o,1234);M.restore();__g.g=sv;__g.PCOFF=0;__g.GBOFF=0;
 const c=document.createElement('canvas');c.width=c.height=420;c.getContext('2d').drawImage(cv,0,0,420,420,0,0,420,420);return c.toDataURL()}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2);await ctx.add_init_script(path='/tmp/fake3.js')
    await ctx.add_init_script("try{localStorage.setItem('lumina-lang','th');localStorage.setItem('lumina-gfx','2');localStorage.setItem('lumina-cvop','1')}catch(e){}")
    A=await page2(ctx,errs,'A',sv('Glow','rk',120,'roomGL',[],1000,jlv=70))
    await A.wait_for_timeout(2500);E=A.evaluate
    r=await E("()=>__g.GBOFF");ck(r==1,'default glow is the old per-part one')
    r=await E("()=>[__g.main.getContextAttributes().alpha,localStorage.getItem('lumina-cvop')]")
    ck(r==[True,None],'opaque canvas flag ignored + cleared '+str(r))
    for c,wt in [('rk','sword'),('hu','bow')]:
      for lab,ov in [('wr10',{'c':c,'wt':wt,'wr':10}),('wr7',{'c':c,'wt':wt,'wr':7}),('lumina',{'c':c,'skn':'lumina'})]:
        await E("()=>{__g.NOGLW=0;__g.GBOFF=1}");old=await E(CNT,ov);await E("()=>{__g.NOGLW=0;__g.GBOFF=0}");new=await E(CNT,ov)
        ck(((new[0]<=old[0]) if wt=='bow' and lab!='lumina' else (new[0]<=8 and old[0]>=4*new[0])) and new[1] and new[2]==0,'%s %s blur passes %d -> %d, g back on screen'%(c,lab,old[0],new[0]))
    # picture parity
    ims=[]
    for lab,ov in [('wr10',{'c':'rk','wr':10}),('lumina',{'c':'rk','skn':'lumina'}),('bow wr9',{'c':'hu','wt':'bow','wr':9})]:
      pair=[]
      for off in [1,0]:
        u=await E(SHOT,[ov,off]);import base64;pair.append(Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGB'))
      d=ImageChops.difference(pair[0],pair[1]).convert('L');mean=sum(d.getdata())/(d.width*d.height)
      ck(mean<4,'%s looks the same (mean diff %.2f)'%(lab,mean));ims.append(pair)
    W=420;out=Image.new('RGB',(W*2+10,W*len(ims)+10*(len(ims)-1)),(10,10,20))
    for i,(a,b2) in enumerate(ims):out.paste(a,(0,i*(W+10)));out.paste(b2,(W+10,i*(W+10)))
    out.save('/tmp/t257_parity.png')
    # cost: 10 glowing characters, old vs new (software render here, relative only)
    r=await E("""()=>{const M=__g.main,sv=__g.g;const run=off=>{__g.GBOFF=off;__g.PCOFF=1;const t0=performance.now();for(let f=0;f<20;f++)for(let i=0;i<10;i++){const o=Object.assign({},__g.me,{c:'rk',wr:10,mv:true,wk:f*.3,f:1,atkA:-1e9,castP:null,sit:false,dead:false,skn:''});__g.g=M;M.save();M.setTransform(2,0,0,2,40+i*30,300);__g.drawChar('rk',o,1000+f*33);M.restore()}__g.g=sv;__g.PCOFF=0;__g.GBOFF=0;return (performance.now()-t0)/20};run(0);return [run(1),run(0)]}""")
    print('ms per frame for 10 glowing chars: old %.2f new %.2f'%tuple(r))
    ck(True,'(software render timing is informative only: %.2f -> %.2f ms)'%tuple(r))
    # default is the old glow; auto-quality step 1 = glow off
    await E("()=>{__g.NOGLW=1}");n=await E(CNT,{'c':'rk','wt':'sword','wr':10});await E("()=>{__g.NOGLW=0}")
    ck(n[0]==0 and n[1] and n[2]==0,'glow off: no blur passes at all '+str(n))
    await E("()=>{__g.NOGLW=1;__g.cloud.gm=true;__g.PERF=true;__g.perfTick()}");await A.wait_for_timeout(1300)
    r=await E("()=>{const e=__g.PF.el;return e&&e.textContent}");await E("()=>{__g.NOGLW=0}")
    ck(r and 'เงาเรืองปิด' in r,'perf bar says glow off')
    # safety: an unclosed batch is cleared by the next frame
    await E("()=>{__g.g=__g.main;__g.gbBegin('#fff',6)}");await A.wait_for_timeout(200)
    r=await E("()=>[__g.g===__g.main,__g.GB.st.length]")
    ck(r==[True,0],'unclosed batch reset by the frame loop')
    # live: me with +10 weapon walks around, no errors
    await E("()=>{const me=__g.me;me.tut=0;__g.wep=()=>({r:10})}");await A.wait_for_timeout(1500)
    await A.screenshot(path='/tmp/t257_live.png')
    # probe rows
    r=await E("()=>__g.GPC.map(x=>x[0])")
    ck(len(r)==9 and r[1]=='เงาแบบรวม' and r[-1]=='ปกติ (ซ้ำ)','probe rows: batched glow + normal again '+str(r))
    await E("()=>{__g.cloud.gm=true;__g.PERF=true;__g.gmTab='say';__g.gmUI2()}");await A.wait_for_timeout(300)
    r=await E("()=>[!!document.querySelector('[data-gmgpu]'),!!document.querySelector('[data-gmcvop]')]")
    ck(r==[True,False],'GM: test button kept, opaque button gone')
    ck(not errs,'page errors: %d %s'%(len(errs),errs[:2]))
    await b.close()
  print('pass %d/%d'%(len(ok),len(ok)+len(bad)))
asyncio.run(main())
