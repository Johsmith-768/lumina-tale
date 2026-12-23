import asyncio,sys
sys.path.insert(0,'/tmp')
import h
from h import page,sv
from playwright.async_api import async_playwright
from PIL import Image,ImageDraw,ImageFont
D='/home/claude/mock/scene/'
s=open('/tmp/srv/dbg.html').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]);s=s.replace(a,b)
Q0="/* ===== v0.9.963 Lunar Frames"
r(Q0,open(D+'art.js').read()+open(D+'ground.js').read()+"\n"+Q0)
r("function drawDeco0(d){","function drawDeco0(d){if(window.__new){const k=d.k==='rock'&&MAP.theme==='sand'?'rock_s':d.k;if(SCART[k]){propDraw(k,d.x,d.y,d.s,xmSnowOn());return}}")
r("g.fillStyle=xmSnowOn()?xmPatX():grass;","g.fillStyle=window.__new&&['grass','forest','sand','ice','lava'].includes(MAP.theme)?(MAP._np||(MAP._np=grdPat(MAP.theme))):xmSnowOn()?xmPatX():grass;")
r("for(const f of flw)if(vis(f.x,f.y)){if(f.c==='snow'){","for(const f of flw)if(vis(f.x,f.y)){if(window.__new&&f.c!=='crack'){if(f.c==='snow')propDraw('drift',f.x,f.y,f.s);else if(f.c==='dune')propDraw('dune',f.x,f.y,f.s);else if(f.c==='lava')propDraw('pool',f.x,f.y,f.s);else propDraw('flowers',f.x,f.y,1)}else if(f.c==='snow'){")
r("function xmGround(t){if(!xmSnowOn())return;","function xmGround(t){if(!xmSnowOn())return;if(window.__new){const C=150;for(let cx=Math.floor((cam.x-W/Z/2-80)/C);cx<=(cam.x+W/Z/2+80)/C;cx++)for(let cy=Math.floor((cam.y-H/Z/2-80)/C);cy<=(cam.y+H/Z/2+80)/C;cy++){const h=xmHash(cx,cy);if(h>.6)continue;propDraw('drift',cx*C+xmHash(cy,cx)*C,cy*C+xmHash(cx+7,cy)*C,.7+h*1.1)}return}")
r('xmSnowOn=()=>XMA===1&&','xmSnowOn=()=>!window.__ns&&XMA===1&&')
open('/tmp/srv/sc.html','w').write(s);h.U='http://localhost:8765/sc.html'
MP=[('field','ทุ่งลูมินา',1000,2300),('forest','ป่านิลวัน',1100,1700),('desert','ทะเลทรายสุริยา',1500,1600),('icecastle','ปราสาทน้ำแข็ง',900,1500),('volcano','ภูเขาไฟอัคนี',1400,1500)]
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[];ctx=await b.new_context(viewport={'width':390,'height':780},device_scale_factor=2,locale='th-TH');await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,errs,'A',sv('มะลิ','kn',90,'main',[],100));EA=lambda q:A.evaluate("s=>__g['(('+s+'))']",q)
    await EA("(gUser=true,me.tut=9,window.__duskT=0,me.gm=1,me.god=1,XMA=%s,0)"%('1' if 'snow' in sys.argv else '0'));fo=ImageFont.truetype('/home/claude/src/proj/Mitr.ttf',34) if False else None
    for k,n,x,y in MP:
      if len(sys.argv)>1 and sys.argv[1]!='all' and k not in sys.argv[1:]:continue
      await A.evaluate('v=>{window.__ns=v}',0 if 'snow' in sys.argv else 1);await EA("(setMap('%s'),me.x=me.tx=%d,me.y=me.ty=%d,XMA=%s,0)"%(k,x,y,'1' if 'snow' in sys.argv else '0'));await A.wait_for_timeout(1500);await A.add_style_tag(content='body>*:not(canvas):not(#game){visibility:hidden!important}');T=Image.new('RGB',(1580,1560),(255,255,255))
      for i in(0,1):
        await A.evaluate("v=>{window.__new=v}",i);await EA("(mobs.forEach(m=>{m.tg=''}),me.x=me.tx=%d,me.y=me.ty=%d,0)"%(x,y));await A.wait_for_timeout(1500);await A.screenshot(path='/tmp/s.png');T.paste(Image.open('/tmp/s.png').convert('RGB'),(i*800,0))
      T.save(D+k+('_snow' if 'snow' in sys.argv else '')+'.png')
    if 'ms' in sys.argv:print(await EA("(()=>{const o={};for(const t of['grass','forest','sand','ice','lava']){delete GRD[t];const a=performance.now();grdTile(t);o[t]=Math.round(performance.now()-a)}return o})()"))
    if 'sheet' in sys.argv:
      u=await EA('''(()=>{const R=[['tree','bush','fence','stump','hay','rock'],['ftree','fern','log','mush','glowshroom'],['cactus','rock_s','ruin','bigskull','bone'],['snowpine','icespire','crystal','statue','bluefire'],['obsid','vrock','vent','sulfur']],T=['grass','forest','sand','ice','lava'],c=document.createElement('canvas');c.width=1600;c.height=1900;const q=c.getContext('2d'),og=g;g=q;R.forEach((r,j)=>{q.setTransform(1,0,0,1,0,j*380);const p=q.createPattern(grdTile(T[j]),'repeat');q.fillStyle=p;q.fillRect(0,0,1600,380);const L=r.flatMap(k=>SCART[k].map((_,v)=>[k,v])),wd=L.map(([k,v])=>propSprite(k,v,0).w+4),S=Math.min(3,1580/wd.reduce((a,b)=>a+b));let x=(1600-wd.reduce((a,b)=>a+b)*S)/2;L.forEach(([k,v],i)=>{q.setTransform(S,0,0,S,x-propSprite(k,v,0).x*S+2*S,j*380+330);SCART[k][v](0);x+=wd[i]*S})});g=og;return c.toDataURL('image/png')})()''')
      import base64;open(D+'props.png','wb').write(base64.b64decode(u.split(',')[1]))
    print(errs[:3]);await b.close()
asyncio.run(m())
