# v0.9.946 new slots under the doll: wings (moved out of the eye slot), helper item (lantern), NPC card (coming). Old saves, looks for me and a friend, lantern life-save rule, layout size.
import asyncio,sys,json
sys.path.insert(0,'/tmp')
from h import page,sv
from playwright.async_api import async_playwright
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[];ok=0;n=0
    ctx=await b.new_context(viewport={'width':390,'height':780},locale='th-TH',device_scale_factor=2);await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
    def chk(c,msg):
      nonlocal ok,n;n+=1;ok+=bool(c);print('OK ' if c else 'FAIL',msg)
    A=await page(ctx,errs,'A',sv('มะลิ','kn',110,'hs',[],100));B=await page(ctx,errs,'B',sv('บี','kn',90,'hs',[],100));EA=lambda s:A.evaluate("s=>__g['(('+s+'))']",s);EB=lambda s:B.evaluate("s=>__g['(('+s+'))']",s);W=A.wait_for_timeout;await W(1500)
    await EA("(gUser=true,me.tut=9,me.n='เอ',window.__duskT=0,setInterval(()=>mobs.clear(),30),me.x=me.tx=TOWN.x+760,me.y=me.ty=TOWN.y+15,0)");await EB("(gUser=true,me.tut=9,window.__duskT=0,me.x=me.tx=TOWN.x+760,me.y=me.ty=TOWN.y+165,0)")
    chk(await EA("Object.values(IT).filter(I=>I.ic==='pwing').length===16&&Object.values(IT).every(I=>I.ic!=='pwing'||(I.sl==='wing'&&WEV[I.ev]))&&Object.values(IT).every(I=>I.sl!=='eye'||!WEV[I.ev])"),'all 16 wings use the wing slot, glasses stay in the eye slot')
    r=await EA("(()=>{const o=JSON.parse(JSON.stringify(ser()));o.inv=[{u:'w1',id:'wseraph',q:1,r:0,c:[]},{u:'g1',id:'shades',q:1,r:0,c:[]}];o.eq={eye:'w1'};delete o.hlp;const L=lookOf(o),a=migrate(JSON.parse(JSON.stringify(o)));o.eq={eye:'g1'};const b=migrate(JSON.parse(JSON.stringify(o)));o.eq={eye:'w1',wing:'g1'};const c=migrate(JSON.parse(JSON.stringify(o)));return{l:L.ey,a:[a.eq.wing,a.eq.eye],b:[b.eq.wing,b.eq.eye],n:a.inv.length,h:a.hlp}})()")
    chk(r['a']==['w1',None] and r['b']==[None,'g1'] and r['n']==2 and r['l']=='ws' and r['h']=='ln',f'old saves: worn wings move over, glasses stay {r}')
    b0=await EA("(me.eq={weapon:null,shield:null,head:null,armor:null,garment:null,shoes:null,acc1:null,acc2:null,eye:null,mouth:null,skin:null,wing:null},me._eb=null,[der(me).s.int,der(me).s.agi])")
    await EA("(equip(addItem('wseraph',1)),equip(addItem('shades',1)),me._eb=null,0)");await W(1500)
    r=await EA("[me.eq.wing&&invFind(me.eq.wing).id,me.eq.eye&&invFind(me.eq.eye).id,der(me).s.int,der(me).s.agi,lookEv(me),lookGy(me)]");chk(r==['wseraph','shades',b0[0]+2,b0[1]+1,'ws','sg'],f'wings and glasses together, both stats {r}')
    r=await EB("[...others.values()].map(o=>[o.p.ey,o.p.gy])[0]");chk(r==['ws','sg'],f'a friend gets both {r}')
    # glasses drawn on the face with wings on
    r=await EA("(()=>{const og=g,D=o=>{const c=document.createElement('canvas');c.width=c.height=300;g=c.getContext('2d');g.translate(150,260);g.scale(2.4,2.4);try{drawChar0('kn',Object.assign({f:1,hair:'#c86b2a',hs:1,wk:0,atkA:-1e9,hv:'cap'},o),0)}finally{g=og}return c.getContext('2d').getImageData(0,0,300,300).data};const a=D({ey:'ws'}),b=D({ey:'ws',gy:'sg'}),c=D({ey:'sg'});let ab=0,bc=0;for(let i=0;i<a.length;i+=4){if(Math.abs(a[i]-b[i])+Math.abs(a[i+3]-b[i+3])>40)ab++;if(Math.abs(c[i]-b[i])+Math.abs(c[i+3]-b[i+3])>40)bc++}return[ab,bc]})()");chk(r[0]>40 and r[1]<10,f'glasses show under wings, same as without wings {r}')
    # window
    await EA("(me.ln={s:5,t:Date.now(),n:'เอ',cd:0,off:0,u:0},me._eb=null,invTab='use',invSel='',invUI(),0)");await W(700);await A.screenshot(path='/tmp/t307_a.png')
    r=await A.evaluate("()=>{const x=document.querySelector('#dB .xsl'),c=[...x.children],h=document.querySelector('#dB .pcol .pc').offsetHeight;return{n:c.length,H:x.offsetHeight,h,ov:c.some(e=>e.scrollWidth>e.clientWidth+1),t:c.map(e=>e.innerText.replace(/\\s+/g,' ').trim()),im:!!x.querySelector('.xi')}}");chk(r['n']==3 and r['H']<=r['h']+6 and not r['ov'] and r['im'],f'one row of 3 cells, as low as a normal cell {r}')
    await A.click('#dB .xsl .xw');await W(300);chk(await A.evaluate("()=>!!document.querySelector('#dB .isheet [data-iuneq=wing]')"),'tap the wings → sheet with take off');await A.click('#dB [data-iuneq=wing]');await W(300)
    r=await EA("[me.eq.wing,lookEv(me),lookGy(me)]");chk(r==[None,'sg',''],f'wings off, glasses stay {r}');await A.click('#dB .xsl .xw');await W(200);chk(await EA("invTab==='eq'"),'tap the empty wing slot → equipment tab')
    # lantern
    hp0=await EA("der(me).mhp");await A.click('#dB .xsl .xh');await W(400);await A.screenshot(path='/tmp/t307_b.png');await A.click('#dB [data-lneq]');await W(300)
    r=await EA("[me.hlp,der(me).mhp,lnSave(der(me))]");chk(r==['',hp0,False],f'taken out: HP bonus stays, no life-save {r}')
    chk(await EA("(()=>{const m=migrate(JSON.parse(JSON.stringify(ser())));return m.hlp===''})()"),'the choice is kept in the save')
    await A.click('#dB [data-lneq]');await W(200);r=await EA("[me.hlp,lnSave(der(me))]");chk(r==['ln',True],f'put back: saves your life {r}')
    await EA("(me.ln=null,me._eb=null,invUI(),0)");await W(300);r=await A.evaluate("()=>document.querySelector('#dB .xsl .xh').innerText");chk('ว่าง' in r,'no lantern → empty cell')
    await EA("(equip(addItem('wg_cel',1)),me._eb=null,me.ln={s:3,t:Date.now(),n:'เอ',cd:0,off:0,u:0},invUI(),0)");await W(900);await A.screenshot(path='/tmp/t307_c.png')
    await EA("(addItem('sk_x',1),0)")if 0 else None
    r=await EA("Object.keys(SKN).filter(k=>SKN[k].wg)[0]||''")
    if r:
      r=await EA("(()=>{const o={c:'kn',skn:'%s',ey:'ws',gy:'sg',f:1,hair:'#c86b2a',hs:1,atkA:-1e9,name:'q',hp:1,mhp:1};const og=g,c=document.createElement('canvas');c.width=c.height=200;g=c.getContext('2d');try{drawPlayer(o,100,160,0,false)}finally{g=og}return o.ey})()"%r);chk(r=='sg',f'outfit with its own wings hides ours, glasses stay ({r})')
    chk(not errs,'no page errors %s'%errs[:3]);print(f'{ok}/{n}');await b.close()
asyncio.run(m())
