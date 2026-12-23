# v0.9.945 six mysterious wings: items + stats, not obtainable outside the GM panel, drawn for me and for a friend, icons, drawing cost, no line around the wings.
import asyncio,sys,json
sys.path.insert(0,'/tmp')
from h import page,sv
from playwright.async_api import async_playwright
from PIL import Image
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[];ok=0;n=0
    ctx=await b.new_context(viewport={'width':390,'height':780},locale='th-TH',device_scale_factor=2.5);await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
    def chk(c,msg):
      nonlocal ok,n;n+=1;ok+=bool(c);print('OK ' if c else 'FAIL',msg)
    A=await page(ctx,errs,'A',sv('มะลิ','kn',90,'hx',[],100));B=await page(ctx,errs,'B',sv('บี','kn',90,'hx',[],100));EA=lambda s:A.evaluate("s=>__g['(('+s+'))']",s);EB=lambda s:B.evaluate("s=>__g['(('+s+'))']",s);W=A.wait_for_timeout;await W(1500)
    ids=['wg_ser','wg_cel','wg_ast','wg_obs','wg_jet','wg_aby']
    chk(await EA("%s.every(k=>IT[k]&&IT[k].sl==='wing'&&IT[k].uq&&WNG[WEV[IT[k].ev]]&&EVS.includes(IT[k].ev))"%json.dumps(ids)),'six items with a look')
    src=await A.evaluate("()=>document.documentElement.outerHTML");r=await EA("%s.filter(k=>MT.some(T=>[...(T.dr||[]),...(T.mvp||[])].some(e=>e[0]===k)))"%json.dumps(ids));chk(not r and all(src.count("'"+k+"'")==0 for k in ids),f'no drop, shop, recipe or event gives them {r}')
    await EA("(gUser=true,me.tut=9,window.__duskT=0,me.n='เอ',setInterval(()=>mobs.clear(),30),me.x=me.tx=TOWN.x+760,me.y=me.ty=TOWN.y+15,me.gm=true,gmUI&&0,0)") if False else await EA("(gUser=true,me.tut=9,window.__duskT=0,me.n='เอ',setInterval(()=>mobs.clear(),30),me.x=me.tx=TOWN.x+760,me.y=me.ty=TOWN.y+15,0)")
    await EB("(gUser=true,me.tut=9,window.__duskT=0,me.x=me.tx=TOWN.x+760,me.y=me.ty=TOWN.y+165,0)")
    base=await EA("[der(me).atk,der(me).def,der(me).mhp,der(me).s.str,der(me).s.int]");seen=[];slow=[];sh=[]
    for k in ids:
      await EA("(equip(addItem('%s',1)),me._eb=null,0)"%k);await W(1300)
      seen.append(await EB("[...others.values()].map(o=>o.p.ey)[0]"));c=await EA("(()=>{const og=g,c=document.createElement('canvas');c.width=c.height=500;g=c.getContext('2d');g.translate(80,300);g.scale(2.5,2.5);const W=WNG[WEV[IT['%s'].ev]],t0=performance.now();for(let i=0;i<20;i++)W.draw(i*90,false);g.getImageData(0,0,1,1);g=og;return(performance.now()-t0)/20})()"%k);slow.append(round(c,2))
      await A.screenshot(path=f'/tmp/t306_{k}.png');sh.append(f'/tmp/t306_{k}.png')
    chk(seen==['6a','6b','6c','6d','6e','6f'],f'a friend sees each pair {seen}');chk(max(slow)<12,f'drawing one frame once (then cached), ms {slow}')
    r=await EA("[der(me).s.str,der(me).s.int]");chk(r[0]==base[3]+3 and r[1]==base[4]+3,f'stats apply {base[3:]} → {r}')
    r=await EA("%s.map(k=>{const c=icon(k),d=c.getContext('2d').getImageData(0,0,c.width,c.height).data;let q=0;for(let i=3;i<d.length;i+=4)if(d[i]>60)q++;return q/(c.width*c.height)})"%json.dumps(ids));chk(all(.06<x<.8 for x in r),f'inventory icons {[round(x,2) for x in r]}')
    # layer: nothing left outside the cleared part after a big wing was drawn before a small one
    r=await EA("(()=>{const og=g,c=document.createElement('canvas');c.width=c.height=1400;const x=c.getContext('2d');g=x;try{for(const s of[4,1.6]){x.setTransform(1,0,0,1,0,0);x.clearRect(0,0,1400,1400);x.setTransform(s,0,0,s,700,900);drawWings('w6d',{mv:false,f:1,fl:.05,bs:0},900,true)}}finally{g=og}const d=x.getImageData(700+113*1.6|0,300,12,800).data;let q=0;for(let i=3;i<d.length;i+=4)if(d[i]>0)q++;return q})()");chk(r==0,f'no line at the edge of the wing layer {r}')
    await EA("(save(true),0)");chk(await EA("(()=>{const m=migrate(JSON.parse(JSON.stringify(ser())));return %s.every(k=>m.inv.some(x=>x.id===k))})()"%json.dumps(ids)),'kept in the save');chk(not errs,'no page errors %s'%errs[:3])
    await EA("(()=>{const c=document.createElement('div');c.id='zz';c.style.cssText='position:fixed;z-index:999;left:0;top:0;background:#fff;padding:8px;display:flex;gap:6px';c.innerHTML=%s.map(k=>ico({id:k,q:1,u:''})).join('');document.body.appendChild(c);return 1})()"%json.dumps(ids));await W(300);await A.screenshot(path='/tmp/t306_ico.png',clip={'x':0,'y':0,'width':390,'height':70})
    o=Image.new('RGB',(1530,1150),'white')
    for i,f in enumerate(sh):o.paste(Image.open(f).convert('RGB').crop((237,600,737,1090)),(i%3*512,i//3*492))
    o.paste(Image.open('/tmp/t306_ico.png').convert('RGB').resize((975,175)),(0,985));o.save('/tmp/t306_sheet.png');print(f'{ok}/{n}');await b.close()
asyncio.run(m())
