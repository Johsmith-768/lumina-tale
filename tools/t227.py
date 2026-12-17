import asyncio,json,sys
from playwright.async_api import async_playwright
exec(open('/tmp/t16.py').read().split('async def main')[0])
T=open('/tmp/t80.py').read();exec(T[T.find('async def page2'):T.find('async def main():')])
ok=[];bad=[]
def ck(c,m):(ok if c else bad).append(m);print(('PASS ' if c else 'FAIL ')+m)
SHOT=len(sys.argv)<2
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':900,'height':1200},device_scale_factor=1);await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page2(ctx,errs,'A',sv('Johstar','sw',60,'roomPZ',[],1000,jlv=20))
    await A.wait_for_timeout(1500);E=A.evaluate
    r=await E("""()=>{const C=['nv','kn','rk','wz','wl','ht','rg','pr','ab','th','as','gx','ro','sc','mc','bs','mt'],S=['idle','walk1','walk2','atk'];const cv=document.createElement('canvas');cv.width=C.length*80;cv.height=S.length*100+20;const x=cv.getContext('2d');x.fillStyle='#5d9a4a';x.fillRect(0,0,cv.width,cv.height);const t=performance.now();let err=[];
      C.forEach((c,i)=>S.forEach((s,j)=>{const o={c,f:1,wk:s==='walk1'?.8:s==='walk2'?2.6:0,mv:s.startsWith('walk'),sit:s==='sit',dead:s==='dead',dq:1,hair:'#6a3a22',hs:1,wt:__g.DEFW?__g.DEFW[c]:undefined,ax:[],atkA:s==='atk'?t-120:-1e9,skn:s==='skin'?'sk_sol':'',dtT:s==='dead'?t-5000:0};try{__g.drawCharTo(x,c,o,t,40+i*80,90+j*100,1.15)}catch(e){err.push(c+'/'+s+':'+e.message)}}));
      window.__pz=cv.toDataURL('image/png');return err}""")
    ck(r==[],f'all poses draw {r[:3]}')
    if SHOT:
      import base64;d=await E("()=>window.__pz");open('/tmp/pz2.png','wb').write(base64.b64decode(d.split(',')[1]))
    r=await E("""()=>{const cv=document.createElement('canvas');cv.width=cv.height=200;const x=cv.getContext('2d');const C=['sw','mg','ar','ac','kn','wl'];const t0=performance.now();let n=0;while(performance.now()-t0<1500){for(const c of C){__g.drawCharTo(x,c,{c,f:1,wk:n*.3,mv:true,hair:'#6a3a22',hs:1,ax:[],atkA:-1e9},t0,100,170,1);n++}}return Math.round(n/1.5)}""")
    print('draws/sec',r)
    r=await E("()=>JSON.stringify(__g.ERRL)");ck(r=='[]',f'no draw errors {r[:200]}')
    ck(not errs,f'no page errors {errs[:2]}')
    await b.close()
  print(f'\n{len(ok)} pass, {len(bad)} fail');print('ERR',bad)
asyncio.run(main())
