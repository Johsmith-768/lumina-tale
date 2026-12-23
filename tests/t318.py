# v0.9.957 friendship cards round 3: nine requests played through (town + three far maps), cards, stats, nine perks, victory pose, saves, English.
import asyncio,sys,json,base64
sys.path.insert(0,'/tmp')
from h import page,sv
from playwright.async_api import async_playwright
K=['quest','guild','hair','tower','craft','arena','cpq','mwq','fq'];MP={'cpq':'cathedral','mwq':'mushwood','fq':'mfactory'}
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[];ok=0;n=0
    ctx=await b.new_context(viewport={'width':390,'height':780},locale='th-TH',device_scale_factor=2);await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
    def chk(c,msg):
      nonlocal ok,n;n+=1;ok+=bool(c);print('OK ' if c else 'FAIL',msg)
    A=await page(ctx,errs,'A',sv('มะลิ','kn',120,'n9',[],200000));EA=lambda s:A.evaluate("s=>__g['(('+s+'))']",s);W=A.wait_for_timeout;await W(1200);print('level',await EA('[me.lv,maxLv(me)]'));await EA("(gUser=true,me.lv=120,me.tut=9,window.__duskT=0,setInterval(()=>mobs.clear(),30),0)")
    async def go(k):
      mp=MP.get(k,'field')
      if await EA("MAP.id")!=mp:await EA(f"(setMap('{mp}'),0)");await W(400)
      await EA("(()=>{const n=NPCS.find(n=>n.k==='%s'||('%s'==='stor'&&n.k==='kout'));me.x=me.tx=n.x;me.y=me.ty=n.y+40;openNpc(n);return 1})()"%(k,k));await W(120)
    chk(await EA("NCK.length")==16 and await EA("NCK.every(k=>NCQ[k]&&NCQ[k].st.length===3&&NCD[k].s.length===2&&NCD[k].p)"),'16 people, all complete')
    chk(await EA("NCK.every(k=>NCQ[k].st.every(S=>S.ty==='talk'?NCK.includes(S.to):ncWhere(S)))"),'every step can be done')
    r=await EA("(()=>{const o=[];for(const k of NCK)for(const S of NCQ[k].st)if(S.ty==='kill')o.push([k,MT[S.m].n,MT[S.m].lv-NCQ[k].lv]);return o})()");print(r);chk(all(a[2]<=16 for a in r),'no kill step far above its level')
    for k in K:
      z0=await EA("me.z");await go(k);chk(not await A.evaluate("()=>document.getElementById('ncTb').hidden"),f'tab on {k}');await A.click('#ncTb');await W(120);await A.click('[data-ncq="go:%s"]'%k);bad=[]
      for s in(1,2,3):
        S=await EA("ncStep('%s')"%k)
        if await EA("ncReady('%s')"%k):bad.append(f'{s} early')
        if S['ty']=='bring':await EA("(NCQ['%s'].st[%d].need.forEach(([i,n])=>addItem(i,n)),0)"%(k,s-1))
        elif S['ty']=='talk':
          await go(S['to']);await W(100);t=await A.inner_text('#ncTb')
          if 'ของฝากจาก' not in t:bad.append('no delivery '+t)
          await A.click('#ncTb');await W(120);await A.click('[data-ncq="talk:%s"]'%k)
        else:await EA("(()=>{for(let j=0;j<%d;j++)ncKill(%d);return 1})()"%(S['n'],S['m']))
        await go(k);await W(100);await A.click('#ncTb');await W(100)
        if k=='cpq' and s==3:await A.screenshot(path='/tmp/t318_q.png')
        await A.click('[data-ncq="give:%s"]'%k);await W(120)
      r=await EA("[!!me.nc.h['%s'],me.z-%d]"%(k,z0));chk(r==[True,21000] and not bad,f'{k}: 3 steps → card {r} {bad}')
      if k in('hair','fq'):await W(400);await A.screenshot(path=f'/tmp/t318_{k}.png')
      await EA("(closeDlg(),0)")
    wear=lambda k:EA("(me.nc.e='%s',me._eb=null,0)"%k)
    # stats arrive
    r=await EA("(()=>{const base=(()=>{me.nc.e='';me._eb=null;return JSON.parse(JSON.stringify(der(me).eb||{}))})(),o={};for(const k of%s){me.nc.e=k;me._eb=null;const e=der(me).eb;o[k]=Object.entries(NCD[k].b).every(([a,v])=>Math.abs((e[a]||0)-(base[a]||0)-v)<.01)}return o})()"%json.dumps(K));chk(all(r.values()),f'stats of all nine {r}')
    # perks
    r=await EA("(()=>{const o=[];for(const k of['','quest']){me.nc.e=k;genQuests();const q=me.qd.list[0];q.ty='kill';q.have=q.need;q.exp=1000;q.jx=1000;me.exp=0;const e0=me.exp;dlgNpc=NPC.find(n=>n.k==='quest');questClaim(0);o.push(me.exp-e0)}closeDlg();return o})()");chk(r==[1000,1100],f'daily quest exp {r}')
    r=await EA("""(()=>{const T=MT.findIndex(T=>T.n==='อัศวินดารา'),o=[],oD=rollDrops,oc=[];const ot={p:{x:me.x,y:me.y,c:'kn',n:'B',dead:0}};for(const k of['','guild'])for(const n of[1,2]){me.nc.e=k;me._eb=null;me.lv=120;me.exp=0;seenK.clear();const ps=[my6()];if(n>1)ps.push('zzzzzz');onKill(9000+o.length,T,me.x,me.y,ps,'',0);o.push(me.exp)}return o})()""");chk(r[0]==r[2] and abs(r[3]/r[1]-1.03)<.005,f'exp alone / together, without and with the flag {r}')
    r=await EA("(()=>{me.hairFree=1;me.z=100000;const o=[],nh=()=>{hairSel={hr:(me.hr+1)%5,hs:me.hs|0};dlgNpc=NPC.find(n=>n.k==='hair');const z=me.z;hairOk();return z-me.z};me.nc.e='';o.push(nh());me.nc.e='hair';o.push(nh(),nh());me.nc.hd='old';o.push(nh());closeDlg();return o})()");chk(r==[3000,0,3000,0],f'hair: free once a day {r}')
    r=await EA("(()=>{const o=[];for(const k of['','tower']){me.nc.e=k;const a=invCount('tcoin');etClear(10);o.push(invCount('tcoin')-a);const b=invCount('tcoin');etClear(100);o.push(invCount('tcoin')-b)}return o})()") if await EA("typeof etClear==='function'") else None;chk(r==[7,25,8,28],f'tower coins {r}')
    r=await EA("(()=>{const i=CRR.findIndex(r=>r[0]==='green'),R=CRR[i],o=[],or=Math.random;for(const k of['','craft'])for(const v of[.05,.5]){me.nc.e=k;const a=invCount(R[2][0][0]);window.Math.random=()=>v;ncCraft(R);window.Math.random=or;o.push(invCount(R[2][0][0])-a)}me.nc.e='craft';let c=0;const p=CRR.filter(r=>['prism','coin'].includes(r[4]));for(let j=0;j<400;j++)if(ncCraft(p[j%p.length]))c++;return o.concat(c)})()");print('craft',r);chk(r[0]==0 and r[1]==0 and r[4]==0,'no refund without the card, none for prism and coin recipes')
    r=await EA("(()=>{me.nc.e='craft';const R=CRR.find(r=>r[0]==='green');let c=0;for(let j=0;j<4000;j++)if(ncCraft(R))c++;return c/4000})()");chk(.08<r<.12,f'refund rate {r}')
    r=await EA("(()=>{const o={};for(const k of['','fq','mwq']){me.nc.e=k;o[k]=['mpart','mwcap','mwfur','mwhat','orange'].map(ncDrop)}return o})()");chk(r=={'':[1]*5,'fq':[1.15,1,1,1,1],'mwq':[1,1.15,1.15,1,1]},f'drops {r}')
    r=await EA("(()=>{const o=[];const T=Object.assign({},MT[0],{rc:'x',el:'n'});for(const mp of['cathedral','field'])for(const k of['','cpq']){setMap(mp);me.nc.e=k;me._eb=null;const D=der(me);me.hp=D.mhp;delete me.buffs.kyrie;me.lfInv=0;const a=me.hp;hurtMe(1000,T,null);o.push(a-me.hp)}return o})()");chk(r==[1000,920,1000,1000],f'cathedral guard {r}')
    # victory pose
    await EA("(setMap('field'),me.hp=der(me).mhp,me.dead=false,0)");await W(500);await wear('guild');await EA("(me.emo='',ncWin(),0)");await W(500);chk(await EA("me.emo!==EMO['/win']"),'no pose without the card worn')
    await wear('arena');await EA("(pvFeed([0,my6(),'zzzzzz']),0)");await W(700);r=await EA("[me.emo===EMO['/win'],myChat&&myChat[2],me.pvk]");chk(r[0] and r[1]=='/win',f'plays by itself after a win {r}');await A.screenshot(path='/tmp/t318_win.png')
    r=await EA("(()=>{const h=me.nc.h;me.nc.h={};me.emo='';chat('/win');const a=me.emo;me.nc.h=h;chat('/win');return[a,me.emo]})()");chk(r[0]=='' and r[1]=='ชนะแล้ว!','the command needs the card')
    # save
    r=await EA("(()=>{me.nc.hd='2026-1-1';const m=migrate(JSON.parse(JSON.stringify(ser()))).nc;return[m.hd,Object.keys(m.h).length,m.e]})()");chk(r[0]=='2026-1-1' and r[1]==9 and r[2]=='arena',f'saved {r}')
    # list
    await EA("(ncUI(),0)");await W(300);r=await A.evaluate("()=>[document.querySelectorAll('#dB .ncr').length,document.querySelector('#dB').scrollWidth<=document.querySelector('#dB').clientWidth+1]");chk(r==[16,True],f'list {r}');r=await EA("ncOrd().map(k=>me.nc.e===k?0:me.nc.h[k]?1:2)");chk(r==sorted(r) and r[0]==0 and len(r)==16,'worn first, then owned');await A.screenshot(path='/tmp/t318_list.png');await EA("(closeDlg(),0)")
    if len(sys.argv)>1:
      await A.evaluate("document.fonts.load('600 20px Mitr','กA★')")
      u=await EA("(()=>{const c=document.createElement('canvas');c.width=1080;c.height=1650;const x=c.getContext('2d');x.fillStyle='#3a3870';x.fillRect(0,0,1080,1650);%s.forEach((k,i)=>ncCard(x,k,15+i%%3*355,15+(i/3|0)*545,.68));return c.toDataURL()})()"%json.dumps(K));open('/home/claude/mock/npc9_cards.png','wb').write(base64.b64decode(u.split(',')[1]))
    chk(not errs,'no page errors %s'%errs[:3]);print(f'{ok}/{n}');await b.close()
asyncio.run(m())
