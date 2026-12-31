# bug hunt v2 (31 Dec 2026): every exception counts, also the ones a try/catch swallows (CDP). For each class: every skill cast at a mob, on several maps; every item used / worn / its panel; random taps through every window. python3 hunt.py classes|items|windows [seed]
import asyncio,sys,json,collections,random
sys.path.insert(0,'/tmp')
from h import page,sv
from playwright.async_api import async_playwright
MODE=sys.argv[1];random.seed(int(sys.argv[2]) if len(sys.argv)>2 else 1);LG=sys.argv[3] if len(sys.argv)>3 else 'th'
SKIP=('setPointerCapture','Failed to load because no supported source','AbortError','play()','The user aborted')
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[];C=collections.Counter();W1={};stage=['start']
    ctx=await b.new_context(viewport={'width':390,'height':780},locale='th-TH');await ctx.add_init_script("localStorage.setItem('lumina-gfx','1');localStorage.setItem('lumina-lang','%s')"%LG);await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,errs,'A',sv('มะลิ','jm',110,'hx',[],999999,50,{'basic':9,'aid':1}));E=lambda s:A.evaluate("s=>__g['(('+s+'))']",s);W=A.wait_for_timeout;await W(1500)
    cdp=await ctx.new_cdp_session(A)
    def paused(e):
      d=(e.get('data') or {}).get('description','')[:140].split('\n')[0];f=[c['functionName']+':'+str(c['location']['lineNumber']+1)+':'+str(c['location'].get('columnNumber')) for c in e['callFrames'][:4]]
      if e.get('reason') in('exception','promiseRejection') and not any(s in d for s in SKIP) and 'eval' not in f[0]:
        k=(d,' < '.join(f));C[k]+=1;W1.setdefault(k,stage[0])
      asyncio.ensure_future(cdp.send('Debugger.resume'))
    cdp.on('Debugger.paused',paused);await cdp.send('Debugger.enable');await cdp.send('Debugger.setPauseOnExceptions',{'state':'all'})
    async def T(name,js,w=120):
      stage[0]=name
      try:return await asyncio.wait_for(E(js),10)
      except Exception as x:print('!!',name,str(x)[:160].replace('\n',' '))
      finally:await W(w)
    await T('init',"(gUser=true,me.tut=9,window.__duskT=0,window.__hh=setInterval(()=>{if(me&&!me.dead){me.hp=99999;me.sp=9999;me.ap=200}},60),0)")
    NAN="(()=>{const b=[],D=der(me);for(const k in D)if(typeof D[k]==='number'&&!isFinite(D[k]))b.push('der.'+k);for(const k of['x','y','hp','sp','z','exp','jexp'])if(!isFinite(me[k]))b.push(k);for(const o of mobs.values())if(!isFinite(o.x+o.y+o.hp)){b.push('mob '+MT[o.t].n);break}return b})()"
    if MODE=='classes':
      maps=await E("Object.keys(MAPS).filter(m=>!/arena|tower/.test(m))");cls=await E("Object.keys(CLS)");print(len(cls),'classes');C2={}
      for i,c in enumerate(cls):
        mp=maps[i%len(maps)];await T('warp '+mp,"(me.c=%s,me.sk={basic:9,aid:1},me.fk={},Object.keys(SKL).forEach(s=>{const K=SKL[s];if(K.j===me.c||(typeof jobLine==='function'?jobLine(me.c).includes(K.j):0))me.sk[s]=K.max||10}),me._eb=null,me._jbk='',setMap(%s),me.x=me.tx=900,me.y=me.ty=900,0)"%(json.dumps(c),json.dumps(mp)),900)
        sk=await E("Object.keys(SKL).filter(s=>SKL[s].j===%s||s==='aid')"%json.dumps(c))
        for s in sk:
          await T('skill %s/%s on %s'%(c,s,mp),"(()=>{me.cast=null;me.acd=0;me.cds={};me.cd={};me.sit=false;const w=Object.keys(IT).filter(id=>IT[id].k==='eq'&&IT[id].sl==='weapon'&&(!IT[id].j||IT[id].j.includes(me.c)));const id0=(/^(snb|grm)$/.test(%s)&&w.find(id=>IT[id].wt==='katar'))||w[Math.random()*w.length|0];me.inv=me.inv.filter(x=>!/^zz/.test(x.u));if(id0){me.inv.push({u:'zz1',id:id0,q:1,r:4,c:[]});me.eq.weapon='zz1';me.eq.shield=null;me._eb=null;me._jbk=''}me.hid=%s==='raid'?now()+9999:0;me.inv.push({u:'zza',id:'arrow',q:500,r:0,c:[]});const o=[...mobs.values()].filter(o=>!o.dead).sort((a,b)=>Math.hypot(a.x-me.x,a.y-me.y)-Math.hypot(b.x-me.x,b.y-me.y))[0];if(o){me.x=me.tx=o.x+40;me.y=me.ty=o.y;me.tgt=o.id;if(typeof target!=='undefined')try{target=o.id}catch(e){}}const K=SKL[%s];if(K&&!K.pas)useSk(%s);if(me.pend)castAt(me.pend,(o||me).x,(o||me).y);return 0})()"%((json.dumps(s),)*4),170)
          C2[c]=C2.get(c,[0,0]);C2[c][1]+=1;C2[c][0]+=1 if await E('!!me.cast||me.acd>now()-2000||me.atkA>now()-2000') else 0
          bad=await E(NAN)
          if bad:print('NaN',c,s,bad)
        await T('jobUI '+c,"(jobUI(NPC.find(n=>n.k==='job')),0)");await T('close',"(closeDlg(),0)",60)
      print('cast',C2)
    if MODE=='items':
      ids=await E("Object.keys(IT)");print(len(ids),'items')
      for i in ids:
        q=json.dumps(i)
        await T('item '+i,"(()=>{me.inv.splice(0);me.eq={};me._eb=null;const x={u:'zz',id:%s,q:1,r:IT[%s].k==='eq'?7:0,c:[]};me.inv.push(x);ico(x);itemPanel(x);return 0})()"%(q,q),15)
        await T('use '+i,"(()=>{const x=me.inv[0];if(!x)return;closeDlg();if(IT[x.id].k==='eq'){me.lv=300;equip(x)}else if(typeof useItem==='function')useItem(x.id);der(me);return 0})()",45)
        if i==ids[0]:print('fn',await E("[typeof itemPanel,typeof equip,typeof useItem,typeof useInv]"))
        bad=await E(NAN)
        if bad:print('NaN item',i,bad)
        await E("(me.dead&&document.querySelector('#bRes').click(),closeDlg(),0)")
    if MODE=='windows':
      await T('stuff',"(['red','blue','sword','cotton','c_gloop','wood','spore','smithc','fly','bfly'].forEach((id,i)=>me.inv.push({u:'w'+i,id,q:5,r:0,c:[]})),0)")
      n=await E('NPCS.length')
      for r in range(int(sys.argv[4]) if len(sys.argv)>4 else 700):
        k=random.random();stage[0]='step %d'%r
        try:
          if k<.10:
            i=random.randrange(n);await T('npc %d'%i,"!NPCS[%d]?0:(closeDlg(),me.x=me.tx=NPCS[%d].x,me.y=me.ty=NPCS[%d].y+45,openNpc(NPCS[%d]),0)"%(i,i,i,i))
          elif k<.18:
            ks=await A.evaluate("()=>{const L=[...document.querySelectorAll('#menu button,[data-tab],[data-m],#hud button')].filter(e=>e.offsetParent&&!/ออก|Exit|log ?out|ลบ/i.test(e.textContent));if(!L.length)return'';const e=L[Math.random()*L.length|0];e.click();return e.outerHTML.slice(0,80)}");stage[0]='menu '+ks
          elif k<.24:await T('warp',"(closeDlg(),setMap(%s),me.x=me.tx=900,me.y=me.ty=900,0)"%json.dumps(random.choice(['field','field','forest','peak','canyon','mushwood','field'])),500)
          else:
            ks=await A.evaluate("()=>{const L=[...document.querySelectorAll('#dlg button:not([disabled]),#dlg [data-u],#dlg input[type=checkbox]')].filter(e=>e.offsetParent&&!/ลบบัญชี|ออกจากเกม|ออกจากห้อง|โหลดหน้า|English|ไทย|รีโหลด/i.test(e.textContent)&&!e.dataset.lang);if(!L.length)return'';const e=L[Math.random()*L.length|0];e.click();return e.outerHTML.slice(0,140)}");stage[0]='tap '+ks
          await W(140)
          if r%20==0:
            bad=await E(NAN)
            if bad:print('NaN window',r,bad)
        except Exception as x:print('!!',r,stage[0][:120],str(x)[:120].replace('\n',' '));await W(500)
    print('--- exceptions, first place');[print(v,k[0],'|',k[1],'|',W1[k][:150]) for k,v in C.most_common(60)];print('page errors',len(errs),errs[:4]);await b.close()
asyncio.run(m())
