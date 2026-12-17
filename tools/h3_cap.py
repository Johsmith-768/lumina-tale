import asyncio,json,base64,os
from playwright.async_api import async_playwright
exec(open('/tmp/t16.py').read().split('async def main')[0])
T=open('/tmp/t80.py').read();exec(T[T.find('async def page2'):T.find('async def main():')])
FR=1000/30;NF=60;HITS=[2,15,28]
SC=[('sword','kn'),('bow','ht'),('dagger','th'),('mace','pr'),('katar','as'),('staff','wz')]
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':560,'height':700},device_scale_factor=2,locale='th-TH');await ctx.add_init_script(path='/tmp/fake3.js');await ctx.add_init_script(path='/tmp/clock.js')
    A=await page2(ctx,errs,'A',sv('Hero','kn',99,'roomH3',[],1000,jlv=50,st={'str':80,'agi':60,'vit':50,'int':20,'dex':99,'luk':1}))
    await A.wait_for_timeout(1500);E=A.evaluate
    await E("()=>{const me=__g.me;me.tut=0;me.god=1;__g.setMap('field');me.x=me.tx=700;me.y=me.ty=600}");await A.wait_for_timeout(1200)
    await A.add_script_tag(path='/home/claude/src/proj/tools/h3_draft.js')
    await E("()=>__fakeOn()")
    for w,c in SC:
      await E(f"""()=>{{const me=__g.me;me.c='{c}';me._eb=null;me.tx=me.x;me.ty=me.y;me.f=1;for(const m of [...__g.mobs.values()])__g.mobs.delete(m.id);let ti=-1,br=0;__g.MT.forEach((T,i)=>{{if(!T.boss&&!T.mini&&!T.wb&&T.lv>=25&&T.lv<=70&&(T.r||0)>br&&(T.r||0)<=40){{br=T.r;ti=i}}}});const m=__g.spawnMob(ti,me.x+95,me.y,-1);m.hp=1e9;m.atk=0;window.__m=m;window.__mx=[m.x,m.y];me.at=null}}""")
      for i in range(70):await E(f"()=>{{const m=window.__m;m.x=m.rx=window.__mx[0];m.y=m.ry=window.__mx[1];__step({FR})}}")
      os.makedirs(f'/tmp/h3/{w}',exist_ok=True)
      for i in range(NF):
        if i in HITS[:2]:await E("()=>{__g.me.cd={};__g.basic(window.__m)}")
        if i==HITS[2]:await E(f"()=>{{const me=__g.me,m=window.__m,T=__g.MT[m.t],D=__g.der(me);me.atkA=__g.now();H3['{w}'](m,T,Math.max(1,Math.round(D.atk*1.2-T.lv)))}}")
        await E(f"()=>{{const m=window.__m,me=__g.me;me.at=null;m.x=m.rx=window.__mx[0];m.y=m.ry=window.__mx[1];me.f=1;__g.pinRes();__g.setZ(1.25);__step({FR})}}")
        u=await E("()=>document.getElementById('cv').toDataURL('image/jpeg',.92)")
        open(f'/tmp/h3/{w}/f{i:03d}.jpg','wb').write(base64.b64decode(u.split(',')[1]))
      print(w,await E("()=>[document.getElementById('cv').width,document.getElementById('cv').height]"))
    print(errs[:3]);await b.close()
asyncio.run(main())
