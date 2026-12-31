# a player whose program sends markup in every text field (presence of the room and of the lobby): nothing of it may become page elements at the others
import asyncio,sys,json
sys.path.insert(0,'/tmp')
from h import page,sv
from playwright.async_api import async_playwright
EV=r"""(()=>{const P='"><i data-xss>',M=window.__evm;const w=(v,k,d)=>{if(typeof v==='string'){if(d===1&&['v','c','by','sid','ac'].includes(k)&&M!=='all')return v;return M==='app'?(v+P).slice(-60):P}if(Array.isArray(v))return v.map(x=>w(x,k,d+1));if(v&&typeof v==='object'){const o={};for(const q in v)o[q]=w(v[q],q,d+1);return o}return v};
const ex={fid:P,fq:null,tl:P,gd:[P,P,3,P,1],pt:['poring',P,0,0],ln:P,skn:P,cc:P};
const u0=window.claude.use;window.claude.use=async n=>{const r=await u0(n);if(n!=='room'||!r)return r;const j0=r.join;return{join:async q=>{const m=await j0(q);if(m.__ev)return m;m.__ev=1;const p0=m.presence;m.presence=async patch=>{let o=w(patch,'',0);if('n'in patch)Object.assign(o,{fid:P,gd:[P,P,3,P,1],tl:P,wt:M==='all'?P:patch.wt,fq:window.__fq||o.fq,wh:window.__wh||o.wh,iv:window.__iv||o.iv,gs:o.gs,vd:window.__vd||o.vd,rm:window.__rm||o.rm,gi:window.__gi||o.gi,tr:window.__tr||o.tr,va:window.__va||o.va,ss:0});if(JSON.stringify(o).length>3900){delete o.m;delete o.fx;delete o.h}return p0(o)};return m}}}})()"""
async def m():
  bad=0
  async with async_playwright() as p:
    b=await p.chromium.launch()
    for mode in('app','all'):
      errs=[];ctx=await b.new_context(viewport={'width':390,'height':780},locale='th-TH');await ctx.add_init_script(path='/tmp/fake3.js')
      A=await page(ctx,errs,'A',sv('เหยื่อ','kn',90,'main',[],99999));EA=lambda s:A.evaluate("s=>__g['(('+s+'))']",s)
      c2=ctx;await A.wait_for_timeout(1200)
      B=await ctx.new_page();B.on('pageerror',lambda e:errs.append('B '+str(e)));await B.add_init_script("window.__evm='%s'"%mode);await B.add_init_script(EV)
      await B.add_init_script("if(!sessionStorage.getItem('__ld')){sessionStorage.setItem('__ld','1');localStorage.setItem('lumina-online-v2',"+json.dumps(sv('ร้าย','kn',90,'main',[],99999))+")}")
      import h;await B.goto(h.U);await B.wait_for_timeout(500);await B.click('#sxTitle');await B.click('#bEnter');await B.click('[data-sx=lcode]');await B.fill('#lbCode','main');await B.click('[data-sx=lcodego]');await B.wait_for_timeout(2500)
      EB=lambda s:B.evaluate("s=>__g['(('+s+'))']",s);fid=await EA('frId()');me6=await EA('my6()')
      seen=set()
      async def look(w):
        n=await A.evaluate("()=>[...document.querySelectorAll('[data-xss]')].map(e=>{let t=e.parentElement;return(t?t.outerHTML:'').slice(0,160)})")
        for x in n[:2]:
          if (w) not in seen:seen.add(w);print('XSS',mode,w,'|',x.replace('\n',' '))
        await A.evaluate("()=>document.querySelectorAll('[data-xss]').forEach(e=>e.remove())")
      P='"><i data-xss>'
      # friend request, whisper, room invitation, guild invitation, trade, shop, room list entry
      await B.evaluate("([f,m,P])=>{const e=[[Date.now()%1e6,f,P,P,P]];window.__fq=[[91,f]];window.__wh=[[92,f,P,P,P]];window.__iv=[[93,f,P,P,P]];window.__gi={w:m,k:P,g:[P,P,1,P,0],t:1};window.__rm={k:P,t:P,by:P,pv:0,ml:0,mx:20,mp:P,h:P};window.__vd={n:P,t:P,it:[[P,'red',3,0,[P],5],['z1','red',3,0,[],5]]};window.__va=[[1,m,P,P,P]];window.__tr={w:m,s:'req',k:P,o:[],z:0}}",[fid,me6,P])
      await EB('(globPush(),netTick(true),0)');await A.wait_for_timeout(1500);await look('incoming')
      k=await EA("[...others.keys()][0]||''");print(mode,'peer seen',bool(k),await EA("JSON.stringify([...others.values()].map(o=>[o.p.n,o.p.fid,o.p.tl,!!o.p.vd]))"))
      q=json.dumps(k)
      for w,js in[('player',"playerUI(%s)"%q),('friends','friendUI()'),('shop',"typeof vdOpen==='function'?vdOpen(%s):0"%q),('party','partyUI&&partyUI()'),('guild','guildUI()'),('mod','(cloud.gm=true,modUI())'),('gmtools',"typeof gmUI==='function'?gmUI():0"),('ledger',"typeof lgUI==='function'?lgUI():0"),('online',"typeof onlineUI==='function'?onlineUI():0"),('rank',"typeof rankUI==='function'?rankUI():0"),('menu',"menuUI&&menuUI()"),('chat',"chatAll&&chatAll()")]:
        try:await EA('(closeDlg(),%s,0)'%js)
        except Exception as x:pass
        await A.wait_for_timeout(350);await look(w)
        for _ in range(14):
          await A.evaluate("()=>{const L=[...document.querySelectorAll('#dlg button:not([disabled])')].filter(e=>e.offsetParent&&!/ออกจาก|ลบบัญชี|แบน/.test(e.textContent));if(L.length)L[Math.random()*L.length|0].click()}");await A.wait_for_timeout(60);await look(w+'+tap')
      # lobby
      for s in('#sxTitle','#bEnter'):pass
      C=await page(ctx,errs,'C',sv('ดู','kn',90,'other',[],9)) if 0 else None
      L=await ctx.new_page();await L.goto(h.U);await L.wait_for_timeout(500);await L.click('#sxTitle');await L.click('#bEnter');await L.wait_for_timeout(1500);n=await L.evaluate("()=>[...document.querySelectorAll('[data-xss]')].map(e=>(e.parentElement||{}).outerHTML.slice(0,200))")
      if n:print('XSS',mode,'lobby',n[:3]);seen.add('lobby')
      await L.close()
      print(mode,'places',sorted(seen),'errors',[e for e in errs][:4]);bad+=len(seen);await ctx.close()
    await b.close()
  print('PASS' if not bad else 'FAIL',bad)
asyncio.run(m())
