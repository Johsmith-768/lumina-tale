import asyncio,sys,json
from playwright.async_api import async_playwright
exec(open('/tmp/t16.py').read().split('async def main')[0])
T=open('/tmp/t80.py').read();exec(T[T.find('async def page2'):T.find('async def main():')])
ok=[];bad=[]
def ck(c,m):(ok if c else bad).append(m);print(('PASS ' if c else 'FAIL ')+m)
SH='/tmp/skn/'
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2);await ctx.add_init_script(path='/tmp/fake3.js')
    await ctx.add_init_script("try{localStorage.setItem('lumina-lang','th')}catch(e){}")
    A=await page2(ctx,errs,'A',sv('Johstar','rk',110,'roomSQ5',[],1000,jlv=60))
    await A.wait_for_timeout(1500);E=A.evaluate
    await E("()=>{const me=__g.me;me.tut=0;me.god=1;me.sq={c:5,s:0,n:0,g:0,nv:1}}")
    st=lambda: E("()=>[__g.sqS().c,__g.sqS().s]")
    s0=await E("()=>{const s=__g.der(__g.me).s;return s.str}")
    async def go(x,y,w=400):
      await E(f"()=>{{const me=__g.me;me.x=me.tx={x};me.y=me.ty={y}}}");await A.wait_for_timeout(w)
    usedMini=False
    for ch in range(5,9):
      steps=await E(f"()=>__g.SQC[{ch}].steps.map(s=>({{k:s.k,map:s.map,P:s.P,n:s.n}}))");mp=await E(f"()=>__g.SQC[{ch}].map")
      for i,S in enumerate(steps):
        k=S['k']
        if k=='talk':
          cur=await E("()=>__g.MAP.id")
          if cur!='field': await E("()=>__g.warp('field',1700,1760)");await A.wait_for_timeout(2300)
          await E("()=>{const n=__g.NPCL.find(n=>n.k==='stor');const me=__g.me;me.x=me.tx=n.x-40;me.y=me.ty=n.y+10;__g.storUI(n)}");await A.wait_for_timeout(300)
          await A.click('[data-sqt]');await A.wait_for_timeout(300);await E("()=>{document.querySelector('#dlg').hidden=true}")
        elif k in('spot','order','mural','finale'):
          cur=await E("()=>__g.MAP.id")
          if cur!=S['map']:
            await E(f"()=>__g.warp('{S['map']}',{S['P'][0][0]},{S['P'][0][1]+200})");await A.wait_for_timeout(2300)
          for x,y in S['P']:
            await go(x,y+120,200);await go(x,y,500)
          if k=='mural':
            r=await E("()=>[document.querySelector('#dlg').hidden,document.querySelector('#dT').textContent]");ck(not r[0],f'ch{ch} scene dialog: {r[1]}')
            if ch==6: await A.screenshot(path=SH+'sq6_scene.png')
          await E("()=>{if(window.__keep)return;document.querySelector('#dlg').hidden=false}") if k=='finale' else None
        elif k=='kill':
          await E(f"()=>{{const t=__g.MAPS['{S['map']}'].bands[0].t[0][0];for(let i=0;i<{S['n']};i++)__g.onKill('k{ch}_'+i,t,__g.me.x,__g.me.y,[__g.my6()],'',0)}}")
        elif k=='boss':
          if ch==6:
            await E(f"()=>{{const t=__g.MT.findIndex(T=>T.mini);__g.onKill('mini{ch}',t,__g.me.x,__g.me.y,[__g.my6()],'',0)}}");usedMini=True
          else:
            await E(f"()=>{{__g.onKill('boss{ch}',__g.MAPS['{S['map']}'].boss.t,__g.me.x,__g.me.y,[__g.my6()],'',0)}}")
        s=await st()
        exp=[ch,i+1] if i+1<len(steps) else [ch+1,0]
        if s!=exp:ck(False,f'ch{ch} step {i} {k}: got {s} want {exp}');break
      else: ck(True,f'chapter {ch} complete')
    r=await E("()=>[document.querySelector('#dlg').hidden,document.querySelector('#dT').textContent,__g.invCount('sk_dawn'),!!(__g.me.ach&&__g.me.ach.lumina),__g.ser().sq.c]");print(r)
    ck(r[0]==False and r[2]==1 and r[4]==9,'finale dialog + Dawnlight skin + saved')
    await A.screenshot(path=SH+'sq_finale_dlg.png')
    await E("()=>{document.querySelector('#dlg').hidden=true;const me=__g.me;me.x=me.tx=1700;me.y=me.ty=1800}");await A.wait_for_timeout(1200)
    await A.screenshot(path=SH+'sq_finale_scene.png')
    s1=await E("()=>{__g.me._eb=null;return __g.der(__g.me).s.str}");ck(s1-s0==1,'Lumina blessing: STR +1')
    await E("()=>{const me=__g.me;me.x=me.tx=1690;me.y=me.ty=1720}");await A.wait_for_timeout(800);await A.screenshot(path=SH+'sq_statue_face.png',clip={'x':110,'y':260,'width':200,'height':220})
    await E("()=>__g.sqUI()");await A.wait_for_timeout(300);await A.screenshot(path=SH+'sq_journal_done.png')
    r=await E("()=>{const e=document.querySelector('[data-sqo]');return !!e}");ck(not r,'HUD story line hidden after the end')
    ck(usedMini,'mini-boss accepted for a boss step')
    print('errs',errs[:3]);ck(not errs,'no errors');await b.close()
  print(f'{len(ok)} pass {len(bad)} fail');sys.exit(1 if bad else 0)
asyncio.run(main())
