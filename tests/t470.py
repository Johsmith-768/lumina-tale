# v0.99680 the bar that keeps the close button, and taps that open a window do not press what appears under them
import sys,re;sys.path.insert(0,'/tmp')
import h
from h import *
if len(sys.argv)>1:h.U=f'http://localhost:8765/{sys.argv[1]}.html'
ok=bad=0
def T(n,c,x=''):
    global ok,bad
    ok+=bool(c);bad+=not c;print('ok ' if c else 'BAD',n,'' if c else str(x)[:400])
OP={'settings':"soundUI()",'stats':"statUI()",'skills':"skillUI()",'quests':"sqUI()",'board':'quest','storage':'stor','job':'job','achievements':"achUI()",'salon':'hair','guild':'guild','stars':"starUI()"}
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[]
    for lang,vw,uz in(('th',(360,640),0),('en',(320,568),0),('th',(360,640),2),('th',(740,360),0)):
      tag=f'{lang} {vw[0]}x{vw[1]} text{uz}';ctx=await b.new_context(viewport={'width':vw[0],'height':vw[1]},device_scale_factor=2,has_touch=True,is_mobile=True,locale='th-TH');await ctx.add_init_script(f"localStorage.setItem('lumina-lang','{lang}')")
      A=await page(ctx,e,'A',sv('m','kn',99,'main',[],90000));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q);W=A.wait_for_timeout;await E("(me.tut=9,me.god=1,0)");await W(800)
      if uz:await E(f"(uzSet({uz}),0)")
      R=[];n=0
      for k,f in OP.items():
        await E("(closeDlg(),0)")
        if '(' not in f:await E(f"(me.x=me.tx=NPC.find(n=>n.k==='{f}').x,me.y=me.ty=NPC.find(n=>n.k==='{f}').y+50,0)");await W(150);f=f"openNpc(NPC.find(n=>n.k==='{f}'))"
        await E(f"({f},0)");await W(250);s0=await A.evaluate("()=>document.querySelector('.dbr').hidden");c=await A.evaluate("()=>{const d=document.querySelector('#dlg');const m=d.scrollHeight-d.clientHeight;d.scrollTop=Math.min(m,260);return m}");await W(120)
        if c<60:continue
        n+=1
        r=await A.evaluate("""()=>{const d=document.querySelector('#dlg').getBoundingClientRect(),B=document.querySelector('.dbr'),x=B.querySelector('.dbx').getBoundingClientRect(),r=B.getBoundingClientRect(),t=B.querySelector('b'),hit=document.elementFromPoint(x.left+x.width/2,x.top+x.height/2);return{vis:!B.hidden,top:Math.abs(r.top-d.top)<3,wide:r.left>=d.left-1&&r.right<=d.right+1&&r.width>d.width-24,in:x.right<=innerWidth&&x.width>=36,hit:!!hit&&!!hit.closest('.dbx'),name:t.textContent.length>1&&t.scrollWidth<=t.clientWidth+1,txt:B.innerText}}""")
        t=r.pop('txt')
        if not(s0 and all(r.values())):R.append([k,s0,r,t])
        if lang=='en' and re.search('[ก-๙]',t):R.append([k,'Thai',t])
        if k in('stats','storage'):await A.screenshot(path=f'/tmp/o/wb_{lang}{vw[0]}{uz}{k}.png')
        x=await A.evaluate("()=>{const x=document.querySelector('.dbx').getBoundingClientRect();return[x.left+x.width/2,x.top+x.height/2]}");await A.touchscreen.tap(*x);await W(120)
        if not await E("$('#dlg').hidden"):R.append([k,'did not close'])
      T(f'{tag}: {n} long windows keep name and close button, and it closes',n>=5 and not R,R)
      if vw==(360,640) and not uz:
        await E("(me.x=me.tx=NPC.find(n=>n.k==='stor').x,me.y=me.ty=NPC.find(n=>n.k==='stor').y+50,0)");await W(300);await E("(openNpc(NPC.find(n=>n.k==='stor')),kv='warp',storUI(NPC.find(n=>n.k==='stor')),0)");await W(300);m=await A.evaluate("()=>{const d=document.querySelector('#dlg');d.scrollTop=300;return d.scrollTop}");await W(150)
        if m>60:T('a page with a way back keeps it',await A.is_visible('.dbr .dbk'));await A.tap('.dbr .dbk');await W(200);T('and it goes back',await E("kv")=='hub',await E("kv"))
        await E("(closeDlg(),soundUI(),0)");await W(200);await A.evaluate("()=>{document.querySelector('#dlg').scrollTop=300}");await W(150);await A.evaluate("()=>{document.querySelector('#dlg').scrollTop=0}");await W(150);T('back at the top the bar is gone',not await A.is_visible('.dbr'));await E("(closeDlg(),0)")
        await E("(me.tut=3,me.free=0,statUI(),0)");await W(200);await A.evaluate("()=>{document.querySelector('#dlg').scrollTop=250}");await W(150);T('the guide for beginners points at the button in sight',await E("gsX().className")=='dbx');await E("(me.tut=9,closeDlg(),0)")
        # taps
        cd=await ctx.new_cdp_session(A)
        async def tap(x,y,hold=40):
          await cd.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':x,'y':y}]});await W(hold);await cd.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]})
        await E("(openNpc(NPC.find(n=>n.k==='stor')),0)");await W(300);Z=await A.evaluate("()=>[...document.querySelectorAll('.ktl .tl')].map(b=>{const r=b.getBoundingClientRect();return[b.dataset.kv,r.left+r.width/2,r.top+r.height/2]})");r=[]
        for late in(60,200,340):
          for kv,x,y in Z:
            await E("(closeDlg(),0)");await W(120);await E("(me.npc=NPC.find(n=>n.k==='stor'),0)");await A.wait_for_function("()=>!document.querySelector('#dlg').hidden",timeout=3000);await W(late);await tap(x,y);await W(200);k2=await E("$('#dlg').hidden?'closed':kv")
            if k2!='hub':r.append([late,kv,k2])
        T('Lumi: an impatient second tap stays on her first page',not r,r);await W(600);x=next(z for z in Z if z[0]=='pts');await tap(x[1],x[2]);await W(200);T('a tap of your own goes through',await E("kv")=='pts',await E("kv"))
        # the same finger: down on the world, the window opens, then it goes up
        await E("(closeDlg(),0)");await W(500);await A.evaluate("()=>{window.LG=[];for(const t of['pointerdown','pointerup','click'])addEventListener(t,e=>LG.push([t,Math.round(performance.now()),e.detail,e.isTrusted,e.target.id||e.target.className||e.target.tagName]),true)}");x=next(z for z in Z if z[0]=='pts');await cd.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':x[1],'y':x[2]}]});await E("(me.npc=NPC.find(n=>n.k==='stor'),0)");await A.wait_for_function("()=>!document.querySelector('#dlg').hidden",timeout=3000);await W(80);await cd.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]});await W(250);T('the finger that opened it presses nothing',await E("$('#dlg').hidden?'closed':kv")=='hub',[await E("[kv,DG.o,DG.pt,DG.cv,DG.bad]"),await A.evaluate('()=>LG')])
        await E("(closeDlg(),0)");await W(900);await E("(statUI(),0)");await W(60);r=await E("me.free");await E("(closeDlg(),soundUI(),0)");await A.tap('#dlg .kx');await W(100);T('a window from the menu answers at once',await E("$('#dlg').hidden"))
      await ctx.close()
    T('no page errors',not e,e[:2]);print(f'{ok}/{ok+bad}');await b.close()
asyncio.run(main())
