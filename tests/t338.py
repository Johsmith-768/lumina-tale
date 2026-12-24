# v0.9.977 daily quests only from monsters really on maps, old impossible quests swapped, no old EXP letter, help page, hint hidden behind dialogs
import asyncio,sys
sys.path.insert(0,'/tmp')
from h import page,sv
from playwright.async_api import async_playwright
OUT=sys.argv[1] if len(sys.argv)>1 else None
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[];ok=n=0
    def chk(c,l):
      nonlocal ok,n
      n+=1;ok+=bool(c);print('OK ' if c else 'FAIL',l,flush=True)
    ctx=await b.new_context(viewport={'width':390,'height':780},device_scale_factor=2,locale='th-TH');await ctx.add_init_script("localStorage.setItem('lumina-lang','th')");await ctx.add_init_script(path='/tmp/fake3.js');A=await page(ctx,errs,'A',sv('มะลิ','rk',120,'main',[],100));await A.wait_for_timeout(1000);EA=lambda q:A.evaluate("s=>__g['(('+s+'))']",q)
    r=await EA("""(()=>{const nm=me.n,lv=me.lv,ok=new Set(hbSpawn().map(o=>o.i)),R={};for(const L of [1,2,3,5,8,10,12,14,15,20,30,45,60,75,90,100,110,120,130]){let bad=0,thr=0,far=0,cnt=0;for(let i=0;i<300;i++){me.n='p'+i;me.lv=L;try{genQuests();questsToday();const Q=me.qd.list;if(Q.length!==3||new Set(Q.map(q=>q.m)).size!==3)thr++;for(const q of Q){cnt++;const T=MT[q.m];if(!ok.has(q.m)||T.boss||T.minion)bad++;if(T.lv>L+8&&L>3)far++;if(q.ty==='col'&&!IT[q.it])bad++}}catch(e){thr++}}R[L]=[bad,thr,far]}me.n=nm;me.lv=lv;me.qd=null;return R})()""")
    chk(all(v[0]==0 and v[1]==0 for v in r.values()),'300 players x 19 levels: only real monsters, never throws (bad, throws, >8 lv above) %s'%r)
    r=await EA("""(()=>{const mb=MT.findIndex(T=>T.boss||T.minion),pl=MT.findIndex(T=>T.n===_T('ผู้เล่น',0)||(T.dr&&!T.dr.length));genQuests();const g=me.qd.list.map(q=>({...q}));const good={...g[1],have:5};me.qd={day:dayKey(),bonus:0,list:[{...g[0],ty:'kill',m:mb},good,{...g[2],ty:'kill',m:pl<0?mb:pl,cl:1}]};questsToday();const L=me.qd.list;return{a:L[0].m!==mb,b:L[1].m===good.m&&L[1].have>=5,c:!!L[2].cl,v:me.qd.v}})()""")
    chk(r=={'a':True,'b':True,'c':True,'v':2},'impossible quest swapped, progress and sent ones kept %s'%r)
    for L in(1,3,60):
      await EA("(me.lv=%d,me.qd=null,qTab='d',closeDlg(true),me.x=NPC.find(x=>x.k==='quest').x,me.y=NPC.find(x=>x.k==='quest').y+60,questUI(),0)"%L);await A.wait_for_timeout(250);r=await A.evaluate("()=>({q:document.querySelectorAll('#dlg .nwc').length,o:!document.getElementById('dlg').hidden,p:(document.getElementById('dlg').innerText.match(/📍/g)||[]).length})");chk(r['q']==3 and r['p']==3 and r['o'],'Lv%d window opens and names the maps %s'%(L,r))
    if OUT:await A.screenshot(path=OUT+'/quest.png')
    await EA("(statUI(),0)");h=await A.evaluate("()=>{const d=document.getElementById('dlg'),m=document.getElementById('mhint')||Object.assign(document.createElement('div'),{id:'mhint'});if(!m.parentNode)d.parentNode.appendChild(m);const a=getComputedStyle(m).display;__g['(closeDlg(true),0)'];return[a,getComputedStyle(m).display]}");chk(h[0]=='none' and h[1]!='none','hint hidden only while a window is open %s'%h)
    chk(not await EA("(me.mail||[]).some(x=>x.id==='exp0915')"),'no old EXP letter')
    t=await A.evaluate("()=>document.getElementById('sxHelp').textContent");chk('12 ตัวละคร' in t and 'พ่อค้า' in t and 'ลานประลอง' in t and 'มีได้ 6 ' not in t,'help page is current')
    c2=await b.new_context(viewport={'width':390,'height':780},locale='en-US');await c2.add_init_script("localStorage.setItem('lumina-lang','en')");await c2.add_init_script(path='/tmp/fake3.js');B=await page(c2,errs,'B',sv('Mali','rk',120,'main',[],100))
    t=await B.evaluate("()=>document.getElementById('sxHelp').textContent");chk(not any('\u0e00'<=x<='\u0e7f' for x in t),'help page fully English')
    if errs:print(errs[:4])
    print('%d/%d'%(ok,n),'errors',len(errs))
asyncio.run(m())
