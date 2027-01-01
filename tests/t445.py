# v0.99651 bag and storage grids: first the screen, the rest in steps; same place, same height, nothing lost
import sys;sys.path.insert(0,'/tmp')
import h
from h import *
ok=bad=0
def T(n,c,x=''):
    global ok,bad
    ok+=bool(c);bad+=not c;print('ok ' if c else 'BAD',n,'' if c else x)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[];ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=3,has_touch=True,is_mobile=True);A=await page(ctx,e,'x',sv('t','kn',130,'main',[],1000,50));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q)
    await E("(me.tut=9,me.god=1,me.inv=[],Object.keys(IT).filter((k,i)=>i%4==0).slice(0,203).forEach((k,i)=>me.inv.push({u:'z'+i,id:k,q:1,r:0})),0)");W=A.wait_for_timeout
    N="()=>[document.querySelectorAll('#bgGrid .kc').length,document.querySelector('#bgGrid').getBoundingClientRect().height,document.querySelectorAll('#bgGrid .lzt,#bgGrid .lzb').length]"
    full=await E("bgList().length");a=await A.evaluate("()=>{const G=__g;G.invUI();return("+N+")()}");await W(900);z=await A.evaluate(N)
    T('first only what is on the screen',a[0]<90 and a[2]==1,a);T('then all',z[0]==full and z[2]==0,[z,full]);T('the height never changes',abs(a[1]-z[1])<1,[a,z])
    U="()=>[...document.querySelectorAll('#bgGrid .kc')].map(e=>e.dataset.bgi).join()"
    T('in the right order',await A.evaluate(U)==await E("bgList().map(x=>x.u).join()"))
    # far down: tap one; the place stays and it is there at once
    r=await A.evaluate("""async()=>{const d=document.querySelector('#dlg');d.scrollTop=1200;await new Promise(r=>setTimeout(r,100));const R=d.getBoundingClientRect(),c=[...document.querySelectorAll('#bgGrid .kc')].find(e=>{const q=e.getBoundingClientRect();return q.top>R.top+200}),u=c.dataset.bgi,y=c.getBoundingClientRect().top,s=d.scrollTop;c.click();const e=document.querySelector('#bgGrid [data-bgi="'+u+'"]'),n=document.querySelectorAll('#bgGrid .kc').length,o=[!!e,e&&e.classList.contains('sel'),e&&e.getBoundingClientRect().top-y,d.scrollTop-s,n,document.querySelectorAll('#bgGrid .lzt').length];await new Promise(r=>setTimeout(r,900));const f=document.querySelector('#bgGrid [data-bgi="'+u+'"]');return[...o,f.getBoundingClientRect().top-y,document.querySelectorAll('#bgGrid .kc').length]}""")
    T('a tap far down: same place, now and when all is there',r[0] and r[1] and abs(r[2])<1.5 and abs(r[3])<1 and r[4]<=full and abs(r[6])<1.5 and r[7]==full,r);T('order kept with both blocks',await A.evaluate(U)==await E("bgList().map(x=>x.u).join()"))
    r=await A.evaluate("()=>{const q=()=>[document.querySelectorAll('#bgGrid .sel').length,document.querySelectorAll('.kb>.kdet').length],a=q(),c=[...document.querySelectorAll('#bgGrid .kc')],d=()=>document.querySelector('.kb>.kdet').innerHTML;c[3].click();const b=q(),h=d();__g.invUI();const same=h===d();document.querySelector('[data-iclose]').click();return[...a,...b,same,...q(),document.querySelectorAll('#bgGrid .kc').length>50]}")
    T('another item, then closed: one frame, one sheet, the same as built anew',r==[1,1,1,1,True,0,0,True],r);await A.evaluate("()=>document.querySelectorAll('#bgGrid .kc')[8].click()");await W(600)
    await A.screenshot(path='/tmp/o/bag.png')
    await E("(bgQ='zzzz',0)");await A.evaluate("()=>{const g=document.querySelector('#bgGrid');g.innerHTML=__g.bgGrid()}");T('nothing found still says so',await A.evaluate("()=>!!document.querySelector('#bgGrid .note')"));await E("(bgQ='',closeDlg(),0)")
    # storage
    await E("(STOR.inv=me.inv.slice(0,120).map(x=>({...x,u:'s'+x.u})),0)")
    r=await A.evaluate("""async()=>{const G=__g,d=document.createElement('div');d.className='kaf';d.innerHTML='<div class="kgrid" id="kGrid"></div>';document.querySelector('#dB').innerHTML='';document.querySelector('#dB').append(d);document.querySelector('#dlg').hidden=false;G['((kSide="stor",kCat="all",kQ="",dlgKind="stor"))'];const g=document.querySelector('#kGrid');g.innerHTML=G.kGrid();const a=[g.children.length,g.offsetHeight];await new Promise(r=>setTimeout(r,800));return[...a,g.querySelectorAll('.kc').length,g.offsetHeight,g.querySelectorAll('.lzt,.lzb').length]}""")
    T('storage too',r[0]<90 and r[2]==120 and r[4]==0 and abs(r[1]-r[3])<=1,r)
    T('no page errors',not e,e[:2]);print(f'{ok}/{ok+bad}');await b.close()
asyncio.run(main())
