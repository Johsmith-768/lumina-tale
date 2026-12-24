# v0.9.984 tower keeper cards: drops, art, stats, slots, album page, old set bonus kept
import asyncio,sys
sys.path.insert(0,'/tmp')
from h import page,sv
from playwright.async_api import async_playwright
C=['c_twgate','c_twfurn','c_twstar']
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[];ctx=await b.new_context(viewport={'width':360,'height':648},device_scale_factor=2,locale='th-TH');await ctx.add_init_script("window.__duskT=0;localStorage.setItem('lumina-lang','th');localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,errs,'A',sv('มะลิ','kn',120,'main',[],50000));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q);ok=n=0;W=A.wait_for_timeout
    def T(nm,c,x=''):
      nonlocal ok,n;n+=1;ok+=bool(c);print('ok  ' if c else 'FAIL',nm,x)
    await E("(me.tut=0,me.qd=null,me.god=1,0)");await W(800)
    T('each keeper drops its own card',await E("[TWB1,TWB3,TWB4].map(i=>MT[i].dr.filter(d=>IT[d[0]].k==='card').map(d=>d[0]).join()).join('|')")=='|'.join(C))
    T('card shows its keeper, boss tier',await E("(iconCardMob(),%s.every((c,i)=>cardMob[c]===[TWB1,TWB3,TWB4][i]&&cardTier(c)==='b'))"%C))
    a=await E("albCards().tower.map(c=>c[0]).join()");T('album page has the four',a=='c_twgate,c_twkeep,c_twfurn,c_twstar',a);T('not in the "others" page',await E("!albCards().etc.some(c=>%s.includes(c[0]))"%C))
    T('old "others" set still complete with old cards',await E("(()=>{const p={cdx:Object.keys(IT).filter(i=>IT[i].k==='card'&&![...%s,'c_twkeep','c_flame'].includes(i))};return albDone(p,'etc')&&!albDone(p,'tower')})()"%C))
    T('album names the keeper and the chance',await E("albCards().tower.filter(c=>c[0]!=='c_twkeep').every((c,i)=>c[1]===[TWB1,TWB3,TWB4][i]&&c[2]===.04)"))
    # worn effects
    r=await E("""(()=>{const wear=(id,sl)=>{const x=addItem(id,1);me.eq[sl]=x.u;return x};const o={},st=()=>{me._eb=null;return der(me)};const S=wear('stshield','shield'),H=wear('stcrown','head'),B=wear('stboots','shoes');let D=st();const a=[D.def,D.eb.res_stun||0,D.s.str,D.atk,D.mhp,D.msp,D.eb.de_f||0,D.eb.mvs||0];S.c=['c_twgate'];H.c=['c_twfurn'];B.c=['c_twstar'];D=st();return a.map((v,i)=>[v,[D.def,D.eb.res_stun||0,D.s.str,D.atk,D.mhp,D.msp,D.eb.de_f||0,D.eb.mvs||0][i]])})()""")
    print(r);T('stats as written',r[0][1]-r[0][0]>=6 and r[1][1]-r[1][0]==25 and r[2][1]-r[2][0]==3 and r[3][1]>r[3][0]*1.05 and r[4][1]>r[4][0]*1.07 and r[5][1]-r[5][0]==120 and r[6][1]-r[6][0]==15 and r[7][1]-r[7][0]==5)
    T('fits the right slot',await E("%s.map(c=>IT[c].for).join()"%C)=='shield,head,shoes')
    await E("(me.cdx=[],me._eb=null,0)");k=await E("der(me).atk");await E("([...%s,'c_twkeep'].forEach(c=>addItem(c,1)),me._eb=null,0)"%C);await W(300);T('full set bonus',await E("albDone(me,'tower')") and await E("der(me).atk")>k)
    await W(6500);await E("(albTab='tower',albSel='c_twfurn',albumUI(),0)");await W(3500);await A.screenshot(path='/tmp/o/t345_album.png')
    T('album window has the tower tab',await A.locator('[data-alt=tower]').count()==1)
    t=await A.evaluate("""s=>__g['(('+s+'))']""","(()=>{const c=document.createElement('canvas');c.width=1560;c.height=800;const x=c.getContext('2d');x.fillStyle='#e8e4f4';x.fillRect(0,0,1560,800);%s.forEach((id,i)=>mcCard(x,id,20+i*515,20,1));return c.toDataURL('image/png')})()"%C)
    import base64;open('/tmp/o/t345_cards.png','wb').write(base64.b64decode(t.split(',')[1]))
    T('three pictures differ',await E("new Set(%s.map(c=>MT[cardMob[c]].dv)).size"%C)==3);T('saves and loads',await E("(()=>{const m=migrate(JSON.parse(JSON.stringify(ser())));return %s.every(c=>m.inv.some(x=>x.id===c)&&m.cdx.includes(c))})()"%C))
    T('no page errors',not errs);print(errs[:3]);print('%d/%d'%(ok,n));await b.close()
asyncio.run(m())
