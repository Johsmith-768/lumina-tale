import asyncio,json
from playwright.async_api import async_playwright
exec(open('/tmp/t16.py').read().split('async def main')[0])
T=open('/tmp/t80.py').read();exec(T[T.find('async def page2'):T.find('async def main():')])
ok=[];bad=[]
def ck(c,m):(ok if c else bad).append(m);print(('PASS ' if c else 'FAIL ')+m)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,locale='th-TH');await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page2(ctx,errs,'A',sv('Mast','kn',90,'roomMS',[],1000,jlv=50));await A.wait_for_timeout(1500);E=A.evaluate
    # 1) hotbar combo + basic button survive a save/load round trip
    r=await E("""()=>{const me=__g.me;me.cmb=[{n:'ทดสอบ',ic:'⚡',s:['bash','bash']},null,null,null];me.hot[3]='c:0';me.hot[4]='a:'+Object.keys(__g.BAC)[0];const d=JSON.parse(JSON.stringify(__g.ser()));const s=__g.migrate(d);return [s.hot[3],s.hot[4]]}""")
    ck(r[0]=='c:0' and r[1].startswith('a:'),f'combo + basic slots kept after load {r}')
    r=await E("""()=>{const d=JSON.parse(JSON.stringify(__g.ser()));d.cmb=[null,null,null,null];return __g.migrate(d).hot[3]}""")
    ck(r=='',f'slot of a deleted combo is cleared {r!r}')
    # 2) mastery
    r=await E("""()=>{const me=__g.me;const id='bash';me.sk[id]=__g.SKL[id].max;me.skp=7;me.skm={};__g.skillUI();const btn=document.querySelector('[data-mst="bash"]');const up=document.querySelector('[data-up="bash"]');return [!!btn,!!up,btn&&btn.disabled]}""")
    ck(r[0] and not r[1] and r[2]==False,f'maxed skill shows ★ button instead of + {r}')
    r=await E("""()=>{const me=__g.me;for(let i=0;i<7;i++){const b=document.querySelector('[data-mst="bash"]');if(b&&!b.disabled)b.click()}return [me.skm.bash,me.skp,document.querySelector('[data-mst="bash"]').disabled]}""")
    ck(r==[5,2,True],f'5 ranks max, points spent, button disabled at 5 {r}')
    r=await E("""()=>{const me=__g.me;const id=Object.keys(__g.SKL).find(k=>__g.SKL[k].pas&&__g.L(me,k)>0);if(id){me.sk[id]=__g.SKL[id].max;__g.skillUI()}return id?!document.querySelector(`[data-mst="${id}"]`):true}""")
    ck(r,'passive skills have no mastery')
    # damage multiplier: average of many casts with mastery 5 vs 0
    js="""async(k)=>{const me=__g.me;me.skm={bash:k};me.god=1;me.sp=1e6;let tot=0,n=0;for(let i=0;i<300;i++){for(const m of [...__g.mobs.values()])__g.mobs.delete(m.id);const ti=__g.MT.findIndex(T=>T.d==='slime');const m=__g.spawnMob(ti,me.x+40,me.y,-1);m.hp=1e9;const h0=m.hp;exec('bash',m,__g.SKL.bash.max);tot+=h0-m.hp;n++}return tot/n}"""
    await E("()=>{window.exec=eval('exec')}") if False else None
    a0=await E(js.replace("exec('bash'","__g.exec('bash'"),0) if await E("()=>!!__g.exec") else None
    if a0 is None:
      s=open('/tmp/srv/mkdbg.py').read();print('no exec hook')
    else:
      a5=await E(js.replace("exec('bash'","__g.exec('bash'"),5);ck(1.06<a5/a0<1.14,f'mastery 5 ≈ +10% skill damage ({a0:.0f} → {a5:.0f}, x{a5/a0:.3f})')
    r=await E("""()=>{const me=__g.me;me.skm={bash:5};me.acd=0;me.at=null;const ti=__g.MT.findIndex(T=>T.d==='slime');const m=__g.spawnMob(ti,me.x+40,me.y,-1);m.hp=1e9;const t=performance.now();__g.begin('bash',m);const d=me.acd-t;me.skm={};me.cast=null;me.acd=0;__g.begin('bash',m);const d0=me.acd-performance.now();me.cast=null;return [Math.round(d),Math.round(d0)]}""")
    ck(r[0]<r[1] and abs(r[0]/r[1]-.9)<.03,f'mastery 5 cuts after-cast delay by 10% {r}')
    # save/load + sanity + reset refund
    r=await E("""()=>{const me=__g.me;me.skm={bash:5};const d=JSON.parse(JSON.stringify(__g.ser()));d.skm.bash=9;d.skm.fakeid=3;d.gm=0;const ns=window.__nosane;window.__nosane=0;__g.saneSave(d);window.__nosane=ns;return d.skm}""")
    ck(r=={'bash':5},f'load clamps mastery to 5 and drops invalid skills {r}')
    r=await E("""()=>{const d=JSON.parse(JSON.stringify(__g.ser()));const cap=__g.skCap(d);let n=0;for(const[id,l]of Object.entries(d.sk))if(!__g.SKL[id].free&&id!=='basic')n+=l|0;d.skp=cap-n;d.gm=0;const ns=window.__nosane;window.__nosane=0;__g.saneSave(d);window.__nosane=ns;return [d.skp,cap-n-5]}""")
    ck(r[0]==r[1],f'mastery points count toward the skill-point cap {r}')
    r=await E("()=>JSON.stringify(__g.ERRL||[])");ck(r=='[]',f'no draw errors {r[:200]}')
    ck(not errs,f'no page errors {errs[:3]}')
    await A.screenshot(path='/home/claude/mastery_ui.jpg',type='jpeg',quality=88)
    await b.close()
  print(f'\n{len(ok)} pass, {len(bad)} fail');print('ERR',bad)
asyncio.run(main())
