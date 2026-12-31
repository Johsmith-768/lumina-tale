# v0.99641 the cover when the game opens: its time counts from the end of the first (slow) frame, and the pictures around you are ready when it opens
import sys;sys.path.insert(0,'/tmp')
import h
from h import *
ok=bad=0
def T(n,c,x=''):
    global ok,bad
    ok+=bool(c);bad+=not c;print('ok ' if c else 'BAD',n,'' if c else x)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[];ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=1,locale='th-TH')
    await ctx.add_init_script("Object.defineProperty(window,'__noent',{get:()=>0,set(){}})")
    A=await ctx.new_page();A.on('pageerror',lambda x:e.append(str(x)[:200]));W=A.wait_for_timeout;E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q)
    await A.add_init_script("if(!sessionStorage.x){sessionStorage.x=1;localStorage.setItem('lumina-online-v2',"+json.dumps(sv('t','gx',120,'main',[],1000,50))+")}")
    await A.goto(h.U);await W(800);await A.click('#sxTitle');await A.click('#bEnter');await A.click('[data-sx=lcode]');await A.fill('#lbCode','main')
    await A.evaluate("""()=>{__g[`((()=>{window.__R=[];const e0=entEnd;entEnd=function(){window.__R.push({n:ENT.n,op:ENT.op,q:BWQ.filter(j=>j[0]!=='b').length,ms:performance.now()-window.__B,tx:fadeEl.textContent});return e0()};const b0=entBegin;entBegin=function(o){window.__B=performance.now();window.__S=1;return b0(o)};const l0=draw0;draw0=function(){if(window.__S){window.__S=0;const t=performance.now();while(performance.now()-t<1000);}return l0.apply(this,arguments)}})())`]}""")
    await A.click('[data-sx=lcodego]');await W(6500);r=await A.evaluate("window.__R")
    T('opening: the cover closed once',len(r)==1,r);r=r[0]
    T('a first frame of 1 s does not use up the time',r['n']>=3 and r['q']==0 and r['op']==1,r);T('the townspeople and monsters near you are ready',r['q']==0 or r['ms']>3500,r);T('not longer than first frame + 2.6 s',r['ms']<4700,r);T('it says what it does',r['tx']=='กำลังเปิดฉาก…',r)
    T('the cover is gone, the game runs',await E("ENT.on===0&&ENT.op===0&&fadeEl.style.opacity==='0'"))
    await A.evaluate("()=>{window.__R=[];__g.warp('forest',1200,2240)}");await W(5000);r=await A.evaluate("window.__R");T('another map: also from the end of the first frame, no words, short',len(r)==1 and r[0]['n']>=3 and r[0]['op']==0 and r[0]['tx']=='' and r[0]['ms']<3800,r)
    await A.evaluate("()=>{window.__R=[];__g['(entTick=()=>{},entBegin(1),0)']}");await W(4000);r=await A.evaluate("window.__R");T('no frames at all (hidden page): opens anyway',len(r)==1 and r[0]['ms']<3300,r)
    T('no page errors',not e,e[:2]);print(f'{ok}/{ok+bad}');await b.close()
asyncio.run(main())
