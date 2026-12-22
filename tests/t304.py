# v0.9.943: the gold story arrow shows only while a chapter is accepted; Lumi carries "!" (chapter waiting) or "?" (report back).
import asyncio,sys
sys.path.insert(0,'/tmp')
from h import page,sv
from playwright.async_api import async_playwright
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[];ok=0;n=0
    ctx=await b.new_context(viewport={'width':390,'height':780},locale='th-TH',device_scale_factor=2);await ctx.add_init_script(path='/tmp/fake3.js')
    def chk(c,msg):
      nonlocal ok,n;n+=1;ok+=bool(c);print('OK ' if c else 'FAIL',msg)
    A=await page(ctx,errs,'A',sv('มะลิ','sw',20,'hx',[],999,20,{'basic':9}));EA=lambda s:A.evaluate("s=>__g['(('+s+'))']",s);W=A.wait_for_timeout;await W(1500)
    await EA("(gUser=true,me.tut=9,window.__duskT=0,0)")
    # what the real functions draw: count fills in the arrow colour, record emotes
    ST="(()=>{const o=g;let a=0;g=new Proxy(document.createElement('canvas').getContext('2d'),{get:(t,k)=>typeof t[k]==='function'?t[k].bind(t):t[k],set:(t,k,v)=>{if(k==='fillStyle'&&v==='#ffd86a')a++;t[k]=v;return true}});try{drawSqArrow(900)}finally{g=o}return[a,sqMark()]})()"
    S=lambda q,x='':EA("(()=>{me.sq=%s;%s;const T=sqTarget();me.x=me.tx=T?T.x-160:me.x;me.y=me.ty=T?T.y+70:me.y;return 1})()"%(q,x))
    await S("{c:1,s:0,n:0,g:0,nd:1,nv:1}");chk(await EA(ST)==[0,'!'],'chapter not accepted: no arrow, "!" over Lumi');await W(700);await A.screenshot(path='/tmp/t304_a.png')
    await EA("(sqTalk(),0)");chk(await EA("sqS().s")==1,'talking to Lumi accepts it');await W(100);r=await EA(ST);chk(r==[1,''],f'accepted: arrow on, no mark {r}');await EA("(me.x=me.tx=me.x-200,0)");await W(700);await A.screenshot(path='/tmp/t304_b.png')
    await S("{c:1,s:1,n:0,g:0,nd:1,nv:0}");chk(await EA(ST)==[0,''],'the switch in the quest book still turns it off')
    await S("{c:1,s:4,n:0,g:0,nd:1,nv:1}");chk(await EA(ST)==[1,'?'],'time to report: arrow on, "?" over Lumi');await W(700);await A.screenshot(path='/tmp/t304_c.png')
    await EA("(sqTalk(),0)");r=await EA("[sqS().c,sqS().s]");chk(r==[2,0] and await EA(ST)==[0,'!'],f'chapter done: arrow gone, "!" for the next one {r}')
    await S("{c:5,s:0,n:0,g:0,nd:1,nv:1}");chk(await EA(ST)==[0,''],'next chapter still locked by level: nothing')
    await S("{c:9,s:0,n:0,g:0,nd:1,nv:1}");chk(await EA(ST)==[0,''],'story finished: nothing')
    chk(await EA("(()=>{me.sq={c:1,s:0,n:0,g:0,nd:1,nv:1};me.tut=2;const r=sqMark();me.tut=9;return r===''})()"),'no mark during the first lessons')
    chk(await EA("(()=>{me.sq={c:2,s:0,n:0,g:0};me.lv=10;sqS();return me.sq.nv===1&&sqMark()===''})()"),'new players still get the guide by default')
    chk(not errs,'no page errors %s'%errs[:3]);print(f'{ok}/{n}');await b.close()
asyncio.run(m())
