# markup in every text field that the database rules let another player write (guilds, requests, storage, log, market): nothing may become page elements
import asyncio,sys,json,time
sys.path.insert(0,'/tmp')
from h import sv
from playwright.async_api import async_playwright
P='"><i data-xss>';now=int(time.time()*1000);D=86400000
async def m():
  bad=0
  async with async_playwright() as p:
    b=await p.chromium.launch();er=[];ctx=await b.new_context(viewport={'width':360,'height':760},locale='th-TH')
    A=await ctx.new_page();A.on('pageerror',lambda e:er.append(str(e)))
    mem=lambda r,n:{'r':r,'n':n,'c':'">','lv':90,'p':2000,'j':now-20*D,'s':now-1000,'pt':now-D}
    o=json.dumps([P,1,0,[P],0]);L='LTAAAAAA'
    t={'guilds':{'g1':{'info':{'n':P,'k':P,'cr':(P+'|'+P+'|1|'+P)[:60],'ld':'uB','t':now-30*D,'op':True},'x':50000,'m':{'uA':dict(mem(3,'me'),c='kn'),'uB':mem(4,P),'uC':mem(1,P)},'a':{'uD':{'n':P,'c':'">','lv':20,'ms':P,'t':now}},'nt':{'s':P*5,'n':P,'t':now}}},
     'glist':{'g1':{'n':P,'cr':P,'c':3,'ld':P,'t':now,'op':True,'lv':3},'g2':{'n':P,'cr':'x'+P,'c':3,'ld':P,'t':now,'op':True}},'guser':{'uA':{'g':'g1'}},
     'gst':{'g1':{'000':{'it':P,'q':3,'r':0,'c':'["'+'x'+'"]','xs':0,'n':P},'001':{'it':'red','q':3,'r':0,'c':json.dumps([P]),'xs':0,'n':P},'002':{'it':'w4swd','q':1,'r':7,'c':json.dumps([P]),'xs':0,'n':P,'sn':P[:8]}}},'gbank':{'g1':500},
     'glog':{'g1':{'log00001':{'k':'in','u':'uB','n':P,'t':now,'i':'000','it':'red','q':3,'r':0,'c':json.dumps([P]),'xs':0},'log00002':{'k':'out','u':'uB','n':P,'t':now,'i':'000','it':P,'q':3,'r':0,'c':P,'xs':0}}},
     'gwk':{'g1':{'uB':{'w':now-((now-320400000)%604800000),'q':9,'b':9,'f':9,'n':P,'t':now}}},
     'mkt':{'uB_%d'%i:{'u':'uB','n':P,'lv':50,'l':P[:16]+str(i),'o':json.dumps([it,1,0,[P],0]),'it':it,'r':0,'q':1,'p':100,'g':95,'t':now-1000} for i,it in enumerate(['red',P,'w4swd'])},
     'msold':{'red':{'s1':{'p':100,'q':1,'r':0,'t':now,'k':P}}}}
    await A.add_init_script("window.__fakeUid='uA';window.__fakeAutoLogin=1;window.__nokick=1;if(!localStorage.getItem('lumina-online-v2')){localStorage.setItem('lumina-lang','th');localStorage.setItem('lumina-online-v2',"+json.dumps(sv('มะลิ','kn',90,'main',[],90000))+");localStorage.setItem('fakefb-tree',"+json.dumps(json.dumps(t))+")}")
    await A.goto('http://localhost:8765/fbt.html');await A.wait_for_timeout(900);await A.click('#sxTitle');await A.wait_for_timeout(200)
    for s in('#bEnter','[data-sx=lcode]'):await A.click(s);await A.wait_for_timeout(150)
    await A.fill('#lbCode','main');await A.click('[data-sx=lcodego]');E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q);await A.wait_for_timeout(7000);print(await E("[GU.on,!!GU.d,G2.on,typeof mkUI]"))
    seen=[]
    async def look(w):
      nonlocal bad
      r=await A.evaluate("()=>[...document.querySelectorAll('[data-xss]')].map(e=>{const s=(e.parentElement||{}).outerHTML||'';e.remove();return s.slice(0,220)})")
      if r and w not in seen:seen.append(w);bad+=1;print('XSS',w,r[0].replace('\n',' '))
    for tb in('o','w','s','m','r'):
      await E("(guildUI(),GU.tab='%s',GU.sel='',GU.ed=0,guildUI(),0)"%tb);await A.wait_for_timeout(900);await look('guild '+tb)
      if tb=='s':
        for s in('l','z','i'):await E("(G2.sub='%s',guildUI(),0)"%s);await A.wait_for_timeout(300);await look('storage '+s)
        for k in('000','001','002'):await E("(G2.sel='%s',guildUI(),0)"%k);await A.wait_for_timeout(200);await look('storage item '+k)
      if tb=='m':
        for u in('uB','uC'):await E("(GU.sel='%s',guildUI(),0)"%u);await A.wait_for_timeout(200);await look('member')
    await E("(GU.sel='',guildUI(),GU.ed=1,guildUI(),0)");await A.wait_for_timeout(200);await look('manage')
    await E("(closeDlg(),me.gx='-',me.gd=null,guPick(),(n=>openNpc(n))(NPC.find(n=>n.k==='guild')),0)");await A.wait_for_timeout(1500);await look('find')
    await E("(closeDlg(),(n=>{me.x=me.tx=n.x;me.y=me.ty=n.y+40;openNpc(n)})(NPCS.find(n=>n.k==='mkt')),0)");await A.wait_for_timeout(2500);await look('market')
    for _ in range(40):
      await A.evaluate("()=>{const L=[...document.querySelectorAll('#dlg button:not([disabled]),#cfS button')].filter(e=>e.offsetParent);if(L.length)L[Math.random()*L.length|0].click()}");await A.wait_for_timeout(120);await look('market+tap')
    print('PASS' if not bad else 'FAIL',bad,'errors',er[:4]);await b.close()
asyncio.run(m())
