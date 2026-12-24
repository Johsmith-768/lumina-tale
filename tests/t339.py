# v0.9.979 eight windows in the new style: fit on small screens, every action works by real taps
import asyncio,sys
sys.path.insert(0,'/tmp')
from h import page,sv
from playwright.async_api import async_playwright
OUT=sys.argv[1] if len(sys.argv)>1 else None
G="""()=>{const d=document.getElementById('dlg'),R=d.getBoundingClientRect(),bad=[];for(const e of d.querySelectorAll('button,input,b,small,em,span')){const r=e.getBoundingClientRect();if(r.width<1||e.closest('.kch,.ico'))continue;if(r.left<R.left-1||r.right>R.right+1)bad.push(e.className+':'+e.textContent.slice(0,18))}const sm=[...d.querySelectorAll('button')].filter(e=>{const r=e.getBoundingClientRect();return r.width&&(r.height<27||r.width<30)}).length;return{open:!d.hidden,kaf:d.classList.contains('kafd'),w:Math.round(R.width),bot:Math.round(R.bottom)<=innerHeight,sx:d.scrollWidth-d.clientWidth,bad:bad.slice(0,4),sm,por:!!d.querySelector('.kh canvas')}}"""
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[];ok=n=0
    def chk(c,l):
      nonlocal ok,n
      n+=1;ok+=bool(c);print('OK ' if c else 'FAIL',l,flush=True)
    async def mk(lang='th'):
      ctx=await b.new_context(viewport={'width':390,'height':780},device_scale_factor=2,locale='th-TH',has_touch=True,is_mobile=True);await ctx.add_init_script("localStorage.setItem('lumina-lang','%s');localStorage.setItem('lumina-hint-menu','1')"%lang);await ctx.add_init_script(path='/tmp/fake3.js');A=await page(ctx,errs,'A',sv('มะลิ','rk',120,'main',[],3000000));await A.wait_for_timeout(1500)
      await A.evaluate("()=>__g['(cloud.gm=true,me.tut=0,[[\"red\",50],[\"jel\",30],[\"spore\",40],[\"blue\",12],[\"pfood\",3]].forEach(a=>addItem(...a)),0)']");return A
    A=await mk();EA=lambda q:A.evaluate("s=>__g['(('+s+'))']",q)
    async def opn(k,extra=''):
      await EA("(closeDlg(true),0)")
      if k in('quest','craft','guild','tower'):await EA("(()=>{const n=NPC.find(x=>x.k==='%s');me.x=me.tx=n.x;me.y=me.ty=n.y+40;%s;openNpc(n)})()"%(k,extra))
      else:await EA("(()=>{const n=NPC.find(x=>x.k==='quest');me.x=me.tx=n.x;me.y=me.ty=n.y+40;%s;%s()})()"%(extra,k))
      await A.wait_for_timeout(350)
    W=[('quest','qTab="d"','q_d'),('quest','qTab="c"','q_c'),('quest','qTab="w"','q_w'),('quest','qTab="h"','q_h'),('craft','crTab="all"','craft'),('guild','me.gd=null','g_new'),('guildUI','me.gd={id:"g1",n:"แสงดาวลูมินาไนท์",e:4}','g_my'),('tower','twMode="t"','tw_t'),('tower','twMode="e";me.cn.etb=37','tw_e'),('petUI','me.pet=null;me.pens=[]','pet0'),('petUI','me.pet={d:"wolf",n:"เพลิงน้อย",cl:920,hu:20,rc:"g"};me.pens=[{d:"slime",n:"วุ้น",cl:300,hu:50},{d:"moth",n:"ปีก",cl:80,hu:70}];me.pdex={wolf:1,"wolf*":1,slime:1,moth:1}','pet'),('achUI','me.cn.k=640','ach'),('vendSetupUI','','vend')]
    for w,h in((360,648),(320,568),(412,915),(780,360)):
      await A.set_viewport_size({'width':w,'height':h});await A.wait_for_timeout(400);bad=[]
      for k,ex,nm in W:
        await opn(k,ex);r=await A.evaluate(G)
        if OUT and w in(360,320):await A.wait_for_timeout(500);await A.evaluate("()=>{for(const i of['toast'])document.getElementById(i).style.visibility='hidden'}");await A.screenshot(path=OUT+'/w%d_%s.png'%(w,nm))
        if not(r['open'] and r['kaf'] and r['bot'] and r['sx']<=0 and not r['bad'] and not r['sm'] and r['por']):bad.append((nm,r))
      chk(not bad,'%dx%d all 13 windows fit %s'%(w,h,bad[:3]))
    await A.set_viewport_size({'width':360,'height':648});await A.wait_for_timeout(300)
    # quests: hand in + guide
    await EA("(me.qd=null,genQuests(),me.qd.list[0].have=me.qd.list[0].need,me.qd.list.forEach(q=>{if(q.ty==='col')q.ty='kill'}),0)");await opn('quest','qTab="d"');z=await EA("me.z");await A.tap('[data-qdo="0"]');await A.wait_for_timeout(200);r=await EA("[me.qd.list[0].cl,me.z,me.qd.list[0].z]");chk(r[0]==1 and r[1]==z+r[2],'hand in pays %s'%r)
    await A.tap('[data-wnav="1"]');await A.wait_for_timeout(300);r=await EA("[!!QNV,$('#dlg').hidden,!!qNavT(),(()=>{const q=me.qd.list[1],m=qPool().find(o=>o.i===q.m).map,t=qNavT();const h=mapHop(MAP.id,m),p=MAP.portals.find(p=>p.to===(h||m));return p&&p.x===t.x&&p.y===t.y})()]");chk(all(r),'guide points to the portal toward the monster map %s'%r)
    await EA("(me.qd.list[1].have=999,0)");chk(await EA("qNavT()===null&&QNV===null"),'guide stops when the quest is full')
    # craft several
    await opn('craft','crTab="all"');i=await EA("CRR.findIndex(r=>r[0]==='green')");await A.tap('[data-wcs="%d"]'%i);await A.wait_for_timeout(150);await A.tap('[data-wcn="1"]');await A.tap('[data-wcn="1"]');await A.wait_for_timeout(120);b4=await EA("[invCount('green'),invCount('spore'),me.z]");await A.tap('[data-crm="%d"]'%i);await A.wait_for_timeout(200);af=await EA("[invCount('green'),invCount('spore'),me.z]");chk(af[0]-b4[0]>=15 and b4[1]-af[1]==12 and b4[2]-af[2]==300,'craft x3 uses 3x materials and zeny %s %s'%(b4,af))
    await A.tap('[data-wcn=max]');await A.wait_for_timeout(120);await A.tap('[data-crm="%d"]'%i);await A.wait_for_timeout(200);r=await EA("[invCount('spore'),craftDo(%d,99),invCount('spore')]"%i);chk(r[0]<4 and r[2]==r[0],'craft max stops at the materials %s'%r)
    # guild
    await opn('guild','me.gd=null');await A.fill('#gName','ลูมินาไนท์');await A.tap('[data-gem="2"]');r=await A.evaluate("()=>[document.querySelector('#wGp b').textContent,document.querySelector('#wGp').style.getPropertyValue('--gc'),document.querySelectorAll('.nwg8 .sel').length]");chk(r==['ลูมินาไนท์','#f6c744',1],'guild preview %s'%r);await A.tap('[data-gmk]');await A.wait_for_timeout(300);chk(await EA("me.gd&&me.gd.n==='ลูมินาไนท์'&&me.gd.e===2"),'guild made')
    await opn('guildUI');await A.tap('[data-wgc]');await A.wait_for_timeout(200);chk(await A.evaluate("()=>document.getElementById('chatIn').value==='/g '&&!document.getElementById('chatbox').hidden"),'guild chat button');await EA("(toggleChat(false),0)")
    await opn('guildUI');await A.tap('[data-gleave]');await A.wait_for_timeout(100);x=await EA("!!me.gd");await A.tap('[data-gleave]');await A.wait_for_timeout(200);chk(x and await EA("!me.gd"),'leaving asks twice')
    # pets
    await EA("(me.pet={d:'wolf',n:'เพลิงน้อย',cl:300,hu:20},me.pens=[{d:'slime',n:'วุ้น',cl:300,hu:50}],0)");await opn('petUI');await A.tap('[data-pfeed]');await A.wait_for_timeout(150);chk(await EA("me.pet.hu>40&&invCount('pfood')===2"),'feeding');await A.tap('[data-wpp="0"]');await A.wait_for_timeout(120);await A.tap('[data-ppen="0"]');await A.wait_for_timeout(150);chk(await EA("me.pet.d==='slime'&&me.pens[0].d==='wolf'"),'pen swap');await A.tap('[data-wpd="bee"]');await A.wait_for_timeout(120);chk('AGI' in (await A.inner_text('#dB')).upper(),'pet book shows the bonus');await A.tap('[data-pstore]');await A.wait_for_timeout(120);chk(await EA("!me.pet&&me.pens.length===2"),'into the pen');await A.wait_for_timeout(1500);chk(await A.evaluate("()=>[...document.querySelectorAll('#dB .nwg6 img')].every(i=>i.src.startsWith('data:'))"),'all pictures loaded')
    # titles
    await EA("(me.ach={k100:1},me.ttl='',0)");await opn('achUI','wA="all"');await A.tap('[data-ttl="k100"]');await A.wait_for_timeout(150);x=await EA("me.ttl");await A.tap('.nwbn [data-ttl=""]');await A.wait_for_timeout(150);chk(x=='k100' and await EA("me.ttl===''"),'title on and off')
    for f in('got','near','no'):await A.tap('[data-waf=%s]'%f);await A.wait_for_timeout(100)
    chk(await A.evaluate("()=>document.querySelectorAll('#dB .nwc').length>5"),'filters')
    # towers
    await opn('tower','twMode="t"');await A.tap('[data-twm=e]');await A.wait_for_timeout(200);chk(await A.evaluate("()=>document.querySelectorAll('[data-etgo]').length>=3"),'endless tab with start floors')
    # vending
    await opn('vendSetupUI');u=await EA("[invFind,me.inv.find(x=>x.id==='red').u,me.inv.find(x=>x.id==='blue').u].slice(1)");await A.tap('[data-wvs="%s"]'%u[0]);await A.wait_for_timeout(120);await A.fill('#wVq','7');await A.fill('#wVp','55');await A.tap('[data-wvs="%s"]'%u[1]);await A.wait_for_timeout(120);await A.tap('[data-wvn="-1"]');await A.wait_for_timeout(120);await A.fill('#vTitle','ร้านมะลิ');await A.tap('[data-wvs="%s"]'%u[0]);await A.wait_for_timeout(120);r=await A.evaluate("()=>[document.getElementById('wVq').value,document.getElementById('wVp').value,document.getElementById('vTitle').value]");chk(r==['7','55','ร้านมะลิ'],'amount, price and name stay when choosing another item %s'%r)
    await EA("(me.gm=0,0)");await A.tap('[data-vstart]');await A.wait_for_timeout(300);r=await EA("me.vd&&[me.vd.n,me.vd.it.length,me.vd.it.find(e=>e.u==='%s')]"%u[0]);chk(r and r[0]=='ร้านมะลิ' and r[1]==2 and r[2]['q']==7 and r[2]['pr']==55,'shop opened %s'%r);await EA("(vendClose(),0)")
    B=await mk('en');EB=lambda q:B.evaluate("s=>__g['(('+s+'))']",q);bad=[]
    for k in('quest','craft','guild','tower'):
      for t in('d','c','w','h') if k=='quest' else ('t','e') if k=='tower' else ('',):
        await EB("(()=>{closeDlg(true);qTab='%s';twMode='%s';const n=NPC.find(x=>x.k==='%s');me.x=me.tx=n.x;me.y=me.ty=n.y+40;openNpc(n)})()"%(t or 'd',t or 't',k));await B.wait_for_timeout(250);x=await B.inner_text('#dB');th=[l for l in x.split('\n') if any('\u0e00'<=c<='\u0e7f' for c in l)];r=await B.evaluate(G)
        if th or r['bad'] or r['sx']>0:bad.append((k,t,th[:3],r['bad']))
    chk(not bad,'English windows %s'%bad)
    if errs:print(errs[:4])
    print('%d/%d'%(ok,n),'errors',len(errs))
asyncio.run(m())
