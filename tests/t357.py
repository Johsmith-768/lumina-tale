# v0.9.9914 smith window: buttons never move, risky try asks, last crystal, no result spoiler, slot tab, every item draws on the anvil, staff MATK, outfits out + refund, other windows keep their size
import asyncio,sys
sys.path.insert(0,'/tmp')
from h import page,sv
from playwright.async_api import async_playwright
ok=n=0
def chk(c,t):
    global ok,n;n+=1;ok+=bool(c);print('OK ' if c else 'BAD',t)
B="()=>JSON.stringify([...document.querySelectorAll('#dB .xr button')].map(b=>{const r=b.getBoundingClientRect();return[r.x,r.y,r.width,r.height].map(Math.round)}))"
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    for vw,vh in((360,648),(390,844),(360,560)):
        errs=[];ctx=await b.new_context(viewport={'width':vw,'height':vh},device_scale_factor=2,locale='th-TH');await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
        A=await page(ctx,errs,'A',sv('มะลิ','kn',90,'main',[],100));E=lambda s:A.evaluate("s=>__g['(('+s+'))']",s);W=A.wait_for_timeout;await W(1500)
        await E("(()=>{const n=NPC.find(n=>n.k==='refine');me.x=me.tx=n.x;me.y=me.ty=n.y+45;me.z=9e6;addItem('claymore' in IT?'claymore':Object.keys(IT).find(k=>IT[k].n==='ดาบยักษ์'),1);const w=me.inv.find(x=>IT[x.id].n==='ดาบยักษ์');w.r=6;addItem('smithc',1);refSel=w.u;window.__w=w;RF.prot=1;openNpc(n)})()")
        await W(200);P=[await A.evaluate(B)];fit=await A.evaluate("()=>{const r=document.querySelector('.rfx');return r.scrollHeight-r.clientHeight}")
        bad="(()=>{const k=RATE.slice();RATE.fill(-99);%s;RATE.splice(0,10,...k)})()";good="(()=>{const k=RATE.slice();RATE.fill(100);%s;RATE.splice(0,10,...k)})()"
        await A.click('#dB .xr .m');await W(150);P.append(await A.evaluate(B));chk(await E("RF.ph")=='hit','a tap starts the timing game')
        for i in range(2):await A.dispatch_event('#dB .xr .m','pointerdown');await W(150);P.append(await A.evaluate(B))
        await E("(RF.hits=[3,2,3],0)");await E(bad%"rfResolve(false)");await W(120);P.append(await A.evaluate(B));t=await A.inner_text('#dB')
        chk('มี 1 ก้อน' in t and 'หมดแล้ว' not in t and '+6' in t,'the used crystal is not shown before the result');chk(await E("invCount('smithc')")==0 and await E("invFind(refSel).r")==6,'the crystal kept +6')
        await E("(rfShow(),0)");await W(60);P.append(await A.evaluate(B));t=await A.inner_text('#dB');chk('ผลึกช่วยไว้' in t and 'หมดแล้ว' in t,'result: crystal used, none left')
        chk(await E("(RF.lk=now()+500,document.querySelector('#dB .xr .m').click(),RF.ph)")=='res','taps rest right after a result');await W(560)
        await E(good%"rfStart(true)");await E("(rfShow(),0)");await W(560);P.append(await A.evaluate(B));chk(await E("invFind(refSel).r")==7,'+7');z=await E("me.z")
        await A.click('#dB .xr .m');await W(300);P.append(await A.evaluate(B));t=await A.inner_text('#dB');chk('แตะอีกครั้ง' in t and await E("RF.ph")=='res' and await E("me.z")==z,'+8 without a crystal asks first, nothing spent')
        await A.click('#dB .xr .m');await W(120);chk(await E("RF.ph")=='hit','the second tap goes');await E("(RF.hits=[],0)");await E(bad%"rfResolve(true)");await E("(rfShow(),0)");await W(560);P.append(await A.evaluate(B));t=await A.inner_text('#dB')
        chk(await E("invFind(refSel).r")==0 and '%' in t and '105%' not in t and '100%' in t,'broken to +0, chance never above 100%')
        await E("(invFind(refSel).r=7,RF.ph='prep',addItem('smithc',2),RF.prot=0,refineUI(dlgNpc))");await A.click('#dB .xr .q');await W(300);chk('ปิดผลึกอยู่' in await A.inner_text('#dB') or 'แตะอีกครั้ง' in await A.inner_text('#dB'),'quick asks too');P.append(await A.evaluate(B))
        await A.click('#dB .rfopt');await W(80);chk(await E("RF.prot")==1 and await E("RF.cf")is None,'crystal switch on: no question');await A.screenshot(path='/tmp/t357_%d.png'%vh)
        await A.click('[data-rftab=slot]');await W(120);P.append(await A.evaluate(B));await E("(()=>{addItem('smithc',30);for(let i=0;i<30&&!invFind(refSel).xs;i++){RF.lk=0;document.querySelector('#doSlot').click()}})()");await W(120);P.append(await A.evaluate(B));t=await A.inner_text('#dB')
        chk(await E("invFind(refSel).xs")==1 and 'เจาะสำเร็จ' in t,'slot added in its tab: %s'%('เจาะไม่ได้' in t))
        chk(len(set(P))==1,'%dx%d buttons stay in place in %d states %s'%(vw,vh,len(P),set(P)));print('   rows over the frame by',fit,'px')
        await E("(me.inv.push({u:'zz',id:'red',q:1,r:0,c:[]}),0)");await E("(openNpc(NPC.find(n=>n.k==='quest')),0)");await W(150);chk(not await A.evaluate("()=>document.querySelector('#dlg').classList.contains('rfxd')"),'other windows keep their own size');await E("(closeDlg(),0)");chk(not errs,'no page errors %s'%errs[:2])
        if vh==648:
            r=await E("""(()=>{const bad=[],c=document.createElement('canvas');c.width=332;c.height=200;const x=c.getContext('2d');for(const[k,I]of Object.entries(IT)){if(I.k!=='eq'||RFX.includes(I.sl))continue;for(const lv of[0,10]){x.setTransform(1,0,0,1,0,0);x.clearRect(0,0,332,200);x.setTransform(1,0,0,1,166,100);const i0=icon;let fb=0;const di=x.drawImage;rfArt(x,k,lv,5200);const d=x.getImageData(0,0,332,200).data;let a=0,e=0;for(let y=0;y<200;y+=2)for(let X=0;X<332;X+=2){const v=d[(y*332+X)*4+3];if(v>150){a++;if(X<4||X>326)e++}}if(a<350||e)bad.push(I.n+' '+lv+' '+a+' '+e)}}return bad})()""");chk(not r,'every item draws on the anvil %s'%r)
            r=await E("(()=>{const o=[];for(const[k,w,c]of[['rod','staff','wz'],['mace','mace','pr'],['sword','sword','kn']]){const id=Object.keys(IT).find(i=>IT[i].wt===w&&canJob(IT[i],c)&&!!rfMg(i)===(w!=='sword')),p=Object.assign(JSON.parse(JSON.stringify(ser())),{c,st:{str:1,agi:1,vit:1,int:90,dex:1,luk:1},inv:[{u:'w',id,q:1,r:0,c:[]}],eq:{weapon:'w'}});const a=der(p).matk;p.inv[0].r=10;p._eb=null;o.push(Math.round(der(p).matk/a*1000)/10)}return o})()");print(r);chk(108<r[0]<=110.5 and 108<r[1]<=110.5 and r[2]==100,'staff and holy mace +10: about +10% MATK, sword none')
            r=await E("(()=>{const s=JSON.parse(JSON.stringify(ser()));s.z=100;s.inv.push({u:'k1',id:'sk_knb',q:1,r:10,c:[]});const m=migrate(s),m2=migrate(JSON.parse(JSON.stringify(m))),st=storClean0({inv:[{u:'k2',id:'sk_knc',q:1,r:5,c:[]}],z:7});return[m.z,m.inv.find(x=>x.u==='k1').r,m.rfb,m2.z,st.z,st.inv[0].r]})()");chk(r==[31400,0,31300,31400,3307,0],'outfit levels come back as zeny once %s'%r)
            r=await E("(()=>{me.inv.push({u:'k9',id:'sk_knb',q:1,r:0,c:[]});me.eq.skin='k9';me._eb=null;const a=der(me).def;invFind('k9').r=10;me._eb=null;const b=der(me).def;return[a===b,rfList().some(x=>x.id==='sk_knb')]})()");chk(r==[True,False],'an outfit gives no DEF and is not in the list')
            chk(await E("new Set(['starmor','stcape','stboots','darmor','fcape','dboots'].map(i=>iconURL(i))).size")==6,'six new icons')
        await ctx.close()
    # storage with a refined outfit loads at start (table must exist by then)
    errs=[];ctx=await b.new_context(viewport={'width':360,'height':648},locale='th-TH');await ctx.add_init_script(path='/tmp/fake3.js');A=await page(ctx,errs,'A',sv('มะลิ','kn',90,'main',[],100));K=await A.evaluate("()=>__g.STK");await A.evaluate("k=>localStorage.setItem(k,JSON.stringify({inv:[{u:'a',id:'sk_knb',q:1,r:4,c:[],o:'x',on:'y'},{u:'b',id:'red',q:9}],z:50,ts:Date.now()+9e9}))",K)
    r=await A.evaluate("()=>{const s=__g['((storClean(JSON.parse(localStorage.getItem(STK)))))'];return[s.inv.length,s.z]}");await A.reload();await A.wait_for_timeout(1500);r2=await A.evaluate("()=>[__g['((STOR.inv.length))'],__g['((STOR.z))']]");chk(r==[2,2050] and r2==[2,2050],'shared storage survives the start %s %s'%(r,r2))
    print('%d/%d'%(ok,n));await b.close()
asyncio.run(m())
