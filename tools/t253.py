import asyncio,json,base64
from playwright.async_api import async_playwright
exec(open('/tmp/t16.py').read().split('async def main')[0])
T=open('/tmp/t80.py').read();exec(T[T.find('async def page2'):T.find('async def main():')])
ok=[];bad=[]
def ck(c,m):(ok if c else bad).append(m);print(('PASS ' if c else 'FAIL ')+m)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,locale='th-TH');await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page2(ctx,errs,'A',sv('Canyo','kn',62,'roomCY',[],1000,jlv=40));await A.wait_for_timeout(1500);E=A.evaluate
    old=json.load(open('/tmp/mt_old.json'))
    names=await E("()=>__g.MT.map(T=>T.d+'|'+T.lv)")
    ck(len(names)==len(old)+5,f'5 monsters added at the end ({len(old)}→{len(names)})')
    ck(all(names[int(k)]==v['d']+'|'+str(v['lv']) for k,v in old.items()),'every older monster keeps its index')
    r=await E("()=>{const M=__g.MAPS,c=M.canyon;return [!!c,c.portals.map(p=>p.to),M.icecastle.portals.some(p=>p.to==='canyon'),M.volcano.portals.some(p=>p.to==='canyon'),M.icecastle.portals.some(p=>p.to==='volcano')]}")
    ck(r[0] and r[1]==['icecastle','volcano'] and r[2] and r[3] and r[4],f'portals: ice castle ⇄ canyon ⇄ volcano, old ice→volcano link kept {r}')
    r=await E("()=>{const t=__g.MINI.canyon&&__g.MINI.canyon.t,T=__g.MT[t];return T?[T.n,T.lv,!!T.mini,T.dr[0][0],!!__g.IT.c_madillo]:null}")
    ck(r and r[2] and r[1]==69 and r[3]=='c_madillo' and r[4],f'mini-boss {r}')
    await E("()=>{const me=__g.me;me.tut=0;me.god=1;__g.setMap('canyon');me.x=me.tx=1200;me.y=me.ty=1200}");await A.wait_for_timeout(2500)
    r=await E("()=>{const s=new Set();for(const m of __g.mobs.values())s.add(__g.MT[m.t].n);return [[...s],__g.me.vis||[]]}")
    print(r);ck(len([n for n in r[0] if n in ('แพะหินผา','ภูตลมพ่นใบมีด','ตัวนิ่มหินกลิ้ง','อินทรีพายุ')])>=3,f'canyon monsters spawn {r[0]}')
    ck('canyon' in r[1],'entering unlocks the canyon warp')
    r=await E("()=>{__g.ALBM;const C=__g.albCards();return [(C.canyon||[]).map(c=>c[0]),__g.ALBM.includes('canyon')]}")
    ck(r[1] and len(r[0])==5,f'album page has 5 canyon cards {r[0]}')
    # album title is pushed from ALBB when the canyon has cards (checked above)
    r=await E("()=>{__g.me.hb=null;__g.hbGen();return __g.hbToday().b.map(x=>x.n+'@'+x.map)}");print(r);ck(any('canyon' in x for x in r),f'hunt board can pick canyon bills {r}')
    # ranged monster shoots from distance
    r=await E("""async()=>{const me=__g.me;me.god=0;me.hp=__g.der(me).mhp;for(const m of [...__g.mobs.values()])__g.mobs.delete(m.id);const ti=__g.MT.findIndex(T=>T.d===(window.__D||'gsprite'));const m=__g.spawnMob(ti,me.x+190,me.y,-1);m.hp=1e9;const h0=me.hp;let minD=1e9;for(let i=0;i<40;i++){await new Promise(r=>setTimeout(r,100));minD=Math.min(minD,Math.hypot(m.x-me.x,m.y-me.y))}me.god=1;return [h0-me.hp,Math.round(minD)]}""")
    ck(r[0]>0,f'Gale Sprite hits from range (dmg {r[0]}, closest {r[1]} px)')
    r=await E("()=>JSON.stringify(__g.ERRL)");ck(r=='[]',f'no draw errors {r[:200]}')
    ck(not errs,f'no page errors {errs[:3]}')
    await b.close()
  print(f'\n{len(ok)} pass, {len(bad)} fail');print('ERR',bad)
asyncio.run(main())
