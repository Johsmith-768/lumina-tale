# v0.9.986 own cards for the tower warden and the flame spirit; a completed album page keeps its bonus
import asyncio,sys,base64
sys.path.insert(0,'/tmp')
from h import page,sv
from playwright.async_api import async_playwright
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[];ctx=await b.new_context(viewport={'width':360,'height':648},device_scale_factor=2,locale='th-TH');await ctx.add_init_script("window.__duskT=0;localStorage.setItem('lumina-lang','th');localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,errs,'A',sv('มะลิ','wz',120,'main',[],50000));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q);ok=n=0
    def T(nm,c,x=''):
      nonlocal ok,n;n+=1;ok+=bool(c);print('ok  ' if c else 'FAIL',nm,x)
    await E("(me.tut=0,me.qd=null,me.god=1,0)");await A.wait_for_timeout(800)
    r=await E("[18,22,26,27].map(i=>[...(MT[i].dr||[]),...(MT[i].mvp||[])].filter(d=>IT[d[0]].k==='card').map(d=>d.join('*')).join()).join('|')");T('each drops only its own card',r=='c_fknight*0.005|c_imp*0.005|c_flame*0.02|c_twkeep*0.04',r)
    r=await E("(()=>{const o={};MT.forEach((T,i)=>(T.dr||[]).forEach(d=>{if(IT[d[0]]&&IT[d[0]].k==='card')(o[d[0]]=o[d[0]]||[]).push(T.n)}));return JSON.stringify(Object.entries(o).filter(e=>e[1].length>1).map(e=>e[0]))})()");T('no other shared card (c_thirst is on purpose)',r=='["c_thirst","pc_c_thirst"]',r)
    T('album pages',await E("albCards().tower.some(c=>c[0]==='c_twkeep'&&c[1]===27)&&albCards().volcano.some(c=>c[0]==='c_flame'&&c[1]===26)&&!albCards().etc.some(c=>/c_twkeep|c_flame/.test(c[0]))"))
    r=await E("""(()=>{const st=()=>{me._eb=null;const D=der(me);return[D.def,D.s.vit,D.eb.de_w||0,D.s.int,D.eb.matkP||0,D.eb.de_f||0]};const X=addItem('starmor',1);me.eq.armor=X.u;const id=Object.keys(IT).find(k=>IT[k].slot==='acc'||IT[k].k==='acc'||(IT[k].sl==='acc'))||'bring',Y=addItem(id,1),sl=Object.keys(me.eq).find(k=>/^acc/.test(k))||'acc';me.eq[sl]=Y.u;const a=st();X.c=['c_twkeep'];Y.c=['c_flame'];const b=st();return JSON.stringify([a.map((v,i)=>b[i]-v),id,sl])})()""");print(r);import json;q=json.loads(r)[0];T('stats as written',q[0]>=6 and q[1]==3 and q[2]==15 and q[3]==2 and q[4]==3 and q[5]==5)
    T('old complete page keeps its bonus',await E("(()=>{const old=albCards().volcano.map(c=>c[0]).filter(c=>c!=='c_flame');const a=albDone({cdx:old,ach:{al_volc:1}},'volcano'),b=albDone({cdx:old,ach:{}},'volcano');return a&&!b})()"))
    await E("(addItem('c_twkeep',1),addItem('c_flame',1),0)");await A.wait_for_timeout(9500);await E("(albTab='tower',albSel='c_twkeep',albumUI(),0)");await A.wait_for_timeout(4000);await A.screenshot(path='/tmp/o/t347_album.png')
    t=await E("(()=>{const c=document.createElement('canvas');c.width=1055;c.height=800;const x=c.getContext('2d');x.fillStyle='#e8e4f4';x.fillRect(0,0,1055,800);['c_twkeep','c_flame'].forEach((id,i)=>mcCard(x,id,20+i*515,20,1));return c.toDataURL('image/png')})()");open('/home/claude/mock/cards986.png','wb').write(base64.b64decode(t.split(',')[1]))
    T('no page errors',not errs);print(errs[:3]);print('%d/%d'%(ok,n));await b.close()
asyncio.run(m())
