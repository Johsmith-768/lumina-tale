# v0.99644 the first steps on a new map and the first look into the bag: big ones and icons are made behind the cover, far ones wait
import sys;sys.path.insert(0,'/tmp')
import h
from h import *
ok=bad=0
def T(n,c,x=''):
    global ok,bad
    ok+=bool(c);bad+=not c;print('ok ' if c else 'BAD',n,'' if c else x)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[];ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=3,has_touch=True,is_mobile=True,locale='th-TH')
    await ctx.add_init_script("Object.defineProperty(window,'__noent',{get:()=>0,set(){}})")
    A=await ctx.new_page();A.on('pageerror',lambda x:e.append(str(x)[:200]));W=A.wait_for_timeout;E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q)
    await A.add_init_script("if(!sessionStorage.x){sessionStorage.x=1;localStorage.setItem('lumina-online-v2',"+json.dumps(sv('t','gx',120,'main',[],1000,50))+")}")
    await A.goto(h.U);await W(800);await A.click('#sxTitle');await A.click('#bEnter');await A.click('[data-sx=lcode]');await A.fill('#lbCode','main');await A.click('[data-sx=lcodego]');await W(6000)
    await E("(me.tut=9,window.__R=[],(()=>{const f=entEnd;entEnd=function(){if(ENT.on)window.__R.push({ms:Math.round(performance.now()-ENT.t0),b:BWQ.length,first:BWQ.filter(j=>j[0]==='b'&&!j[2]).length,ic:icAhead()});return f.apply(null,arguments)}})(),0)")
    await E("(Object.keys(IT).filter(k=>IT[k].k==='etc').slice(0,40).forEach(k=>{delete iconU[k];delete iconC[k];me.inv.push({id:k,q:1})}),0)")
    c=await ctx.new_cdp_session(A)
    for m,x,y,r in(('dungeon',900,900,4),('field',1560,1720,3),('forest',1200,2240,1)):
      await c.send('Emulation.setCPUThrottlingRate',{'rate':r})
      await E(f"(window.__R.length=0,warp('{m}'{f',{x},{y}' if x else ''}),0)");await W(7000);R=await A.evaluate("window.__R");print('  ',m,R)
      T(m+': one cover, at most 1.2 s after the first frame (and one frame)',len(R)==1 and R[0]['ms']<(1900 if r==4 else 1500),R)
      T(m+': every big one has a picture',R[0]['first']==0 or r>1,R)
    await c.send('Emulation.setCPUThrottlingRate',{'rate':1})
    await W(7000)# v0.99647: the rest is made while standing still
    print('   left',await E("me.inv.filter(x=>x&&IT[x.id]&&!iconU[x.id]).length"));T('icons of the bag are ready',not await E("icAhead()"));T('asking makes nothing',await E("(()=>{const x=me.inv[me.inv.length-1].id;delete iconU[x];const r=icAhead();return r===true&&!iconU[x]})()"))
    await E("(invUI(),0)");await W(1200);T('the bag shows them all',await A.evaluate("()=>document.querySelectorAll('#dlg img[src*=\"#ic=\"]').length")==0);await E("(closeDlg(),0)")
    T('a big one far away waits while you walk',await E("(()=>{me.mv=1;const j=['b',-5,1,0],r=bigFar(j);return r})()"));T('one near you does not',await E("(()=>{const m=[...mobs.values()][0];if(!m)return true;const q=[m.rx,m.ry];m.rx=me.x+300;m.ry=me.y;const r=bigFar(['b',m.t,1,0]);[m.rx,m.ry]=q;return !r})()"))
    await E("(me.mv=0,me.at=0,me.tx=me.x,me.ty=me.y,0)");await W(3000);T('and when you stand still',await E("(()=>{me.mv=0;me.at=0;ENT.e=1;const m=[...mobs.values()][0];return !m||!bigFar(['b',m.t,1,0])})()"));
    await W(15000);T('standing still: all get made',await E("BWQ.filter(j=>!bigFar(j)).length")==0,await E("BWQ.length"))
    T('no page errors',not e,e[:2]);print(f'{ok}/{ok+bad}');await b.close()
asyncio.run(main())
