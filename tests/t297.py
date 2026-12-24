# v0.9.936 NPC outfits: all ten looks on town + arena NPCs, refiner forge cycle, portraits, letter stamps, GFX 0.
import asyncio,sys,base64
sys.path.insert(0,'/tmp')
from h import page,sv
from playwright.async_api import async_playwright
SH=r"""()=>{const c=document.createElement('canvas');c.width=1900;c.height=1010;const x=c.getContext('2d');x.fillStyle='#c9a567';x.fillRect(0,0,1900,1010);const bad=[];const D=(k,o,t,X,Y,S)=>{x.save();x.setTransform(S,0,0,S,X,Y);try{window.__d(x,k,o,t)}catch(e){bad.push(k+e.message)}x.restore()};const B={f:1,wk:0,mv:false,atkA:-1e9,x:0,y:0};
 __g.NPC.forEach((n,i)=>D(n.c,{...B,hair:n.hair,hs:n.hs,skn:n.skn,wt:n.wt},640,90+i*170,320,3.2));const r=__g.NPC.find(n=>n.k==='refine');for(let i=0;i<14;i++)D('sw',{...B,f:-1,hair:r.hair,hs:r.hs,skn:r.skn,wt:'none',anv:1,atkA:1400000},1400000+i*100,120+i*128,600,2.4);
 D('ac',{...B,hair:'#7a4a34',hs:1},640,150,950,4);return{u:c.toDataURL(),bad}}"""
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[];ok=0;n=0
    ctx=await b.new_context(viewport={'width':430,'height':780},locale='th-TH',device_scale_factor=2.5);await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,errs,'A',sv('มะลิ','kn',72,'main',[],9999))
    def chk(c,msg):
      nonlocal ok,n;n+=1;ok+=bool(c);print('OK ' if c else 'FAIL',msg)
    E=lambda s:A.evaluate("s=>__g['(('+s+'))']",s)
    await A.wait_for_timeout(1500);await E("(window.__d=(x,k,o,t)=>{const s=g;g=x;try{drawChar0(k,o,t)}finally{g=s}},gUser=true,window.__wbp=null,0)")
    chk(await E("(()=>{const L=NPC.filter(n=>n.k!=='arena'&&n.k!=='santa'&&n.skn);return L.length===12&&new Set(L.map(n=>n.skn)).size===12})()"),'every town NPC has a different look')
    # nothing may be left behind outside the body box (thin line bug of v0.9.935)
    chk(await A.evaluate("""()=>{const c=document.createElement('canvas');c.width=c.height=700;const x=c.getContext('2d');const d=(S,k)=>{x.setTransform(1,0,0,1,0,0);x.clearRect(0,0,700,700);x.setTransform(S,0,0,S,350,400);window.__d(x,k,{f:1,wk:0,mv:false,atkA:-1e9,x:0,y:0,hair:'#a04020',hs:1},640)};let bad=0;for(const S of[3.7,2.4,1.7,2.05]){d(3.9,'wz');d(S,'sw');const y0=Math.ceil(400+8*S),im=x.getImageData(0,y0,700,700-y0).data;for(let i=3;i<im.length;i+=4)if(im[i])bad++}return bad}""")==0,'no stray pixels under the feet')
    chk(await E("ARN.every(n=>SKN[n.skn])"),'arena NPCs too')
    for q in(0,2):
      await E("(GFX=%d,0)"%q);r=await A.evaluate(SH);open(f'/tmp/t297_{q}.png','wb').write(base64.b64decode(r['u'].split(',')[1]));chk(not r['bad'],f"GFX {q} draws {r['bad'][:2]}")
    chk(await E("(()=>{SKO={atkA:0};const a=nAnv(100)[0],b=nAnv(780)[0],c=nAnv(950);return a<.5&&b<0&&c[0]>1.5&&c[1]>0&&Math.abs(nAnv(1399)[0]-nAnv(1400)[0])<.02})()"),'forge cycle winds up, strikes, loops smoothly')
    await E("(me.x=TOWN.x+20,me.y=TOWN.y+60,me.tx=me.x,me.ty=me.y,0)");await A.wait_for_timeout(2500);await A.screenshot(path='/tmp/t297_town.png')
    await E("(addItem('sword1'in IT?'sword1':Object.keys(IT).find(i=>IT[i].sl==='weapon'&&IT[i].jobs==='sw'&&!IT[i].uq),1),0)")
    for k in('shop','eqshop','refine'):
      await E("(()=>{const n=NPC.find(n=>n.k==='%s');me.x=me.tx=n.x;me.y=me.ty=n.y+40;openNpc(n)})()"%k);await A.wait_for_timeout(500);await A.screenshot(path=f'/tmp/t297_{k}.png')
      chk(await A.locator('#rfPor' if k=='refine' else '#shPor').is_visible(),k+' portrait');await E("(closeDlg(),0)")
    await E("(nmGm('nmall'),mailUI(),0)");await A.wait_for_timeout(400);await A.screenshot(path='/tmp/t297_mail.png')
    chk(await E("Object.keys(NMFC).length>=2"),'stamps drawn');chk(not errs,'no page errors %s'%errs[:2]);print(f'{ok}/{n}');await b.close()
asyncio.run(m())
