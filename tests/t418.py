# v0.99621: behind a big window the scene is drawn every second frame, logic goes on; window hiccups do not count; 'win' line in the log
import sys,asyncio,json;sys.path.insert(0,'/tmp')
from h import *
ok=bad=0
def T(n,c,x=''):
    global ok,bad
    if c:ok+=1
    else:bad+=1
    print('ok ' if c else 'BAD',n,'' if c else x)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();errs=[];ctx=await b.new_context(viewport={'width':360,'height':748})
        P=await page(ctx,errs,'x',sv('t','bs',99,'main',[],1000,50,{'basic':9,'aid':1}))
        E=lambda q:P.evaluate("s=>__g['(('+s+'))']",q)
        await P.wait_for_timeout(9000)
        await E("(()=>{me.tut=9;me.god=1;window.C_=[0,0];const d=draw0,l=logic;draw0=function(){C_[0]++;return d.apply(this,arguments)};logic=function(){C_[1]++;return l.apply(this,arguments)};smoStart();return 0})()")
        async def cnt(ms=3000):
            await P.evaluate("()=>{C_[0]=C_[1]=0}");await P.wait_for_timeout(ms);return await P.evaluate("()=>[...C_]")
        a=await cnt();T('no window: every frame is drawn',a[0]>=a[1]*.9,a)
        await E("(skillUI(),0)");a=await cnt();T('skills open: half the frames drawn, logic every frame',.4<=a[0]/max(1,a[1])<=.62,a)
        T('window counts as open',await E("winOpen()"))
        await E("(closeDlg(),0)");a=await cnt();T('closed: every frame again',a[0]>=a[1]*.9 and not await E("winOpen()"),a)
        await E("(mvT=0,me.mv=true,skillUI(),0)")
        T('walking: not halved',await E("(()=>{me.mv=true;let n=0;for(let i=0;i<6;i++)n+=bhWin()?1:0;me.mv=false;return n===0})()"))
        t=await E("JSON.stringify(SMOD.w||0)");T('log knows the window',"skill" in t,t)
        T('no errors',not errs,errs[:2]);await b.close()
    print(f'{ok}/{ok+bad}')
asyncio.run(main())
