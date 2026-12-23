import asyncio,sys
sys.path.insert(0,'/tmp')
import h
from h import page,sv
from playwright.async_api import async_playwright
from PIL import Image
D='/home/claude/mock/scene3/'
s=open('/tmp/srv/dbg.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:70]);s=s.replace(a,b)
r("const NEWS=[",open(D+'art3.js').read()+"\nconst NEWS=[")
r("for(const p of MAP.portals)if(vis(p.x,p.y)){if(p.cave){","for(const p of MAP.portals)if(vis(p.x,p.y)){if(window.__new){gateDraw(p,t);continue}if(p.cave){")
r("function drawArenaGround(){","function drawArenaGround(){if(window.__new){arenaFloor();return}")
r("else K[p.k]()}catch(e){}","else if(arenaKit[p.k]){const og=g;g=q;try{arenaKit[p.k](p.v!=null?p.v:p.c)}finally{g=og}}else K[p.k]()}catch(e){}")
r("arena:{pillar:'pillar_t'","arena:{get pillar(){return window.__new?'pillar_a':'pillar_t'}")
r("x:A.x,y:A.y-A.ry-70});","""x:A.x,y:A.y-A.ry-70});if(window.__new){TP=TP.filter(p=>p.k!=='awall'||!(p.y<A.y-A.ry*.72));for(let i=0;i<7;i++){if(i===3)continue;const a=(-148+i*19.4)*Math.PI/180;TP.push({k:'crowd',v:i,x:A.x+Math.cos(a)*(A.rx+66),y:A.y+Math.sin(a)*(A.ry+44)})}for(const a of[-158,-138.3,-118.9,-99.5,-80,-61,-41.6,-22])TP.push({k:'abanner',c:Math.cos(a*Math.PI/180)<0?'r':'b',x:A.x+Math.cos(a*Math.PI/180)*(A.rx+44),y:A.y+Math.sin(a*Math.PI/180)*(A.ry+40)});for(const s of[-1,1]){for(const u of[-78,78])TP.push({k:'abanner',c:s<0?'r':'b',x:A.x+s*(A.rx+26),y:A.y+u});TP.push({k:'rack',x:A.x+s*(A.rx+92),y:A.y-120},{k:'drum',x:A.x+s*70,y:A.y-A.ry-40})}}""")
s=s.replace('xmSnowOn=()=>XMA===1&&','xmSnowOn=()=>!window.__ns&&XMA===1&&')
open('/tmp/srv/sc3.html','w').write(s);h.U='http://localhost:8765/sc3.html'
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[];ctx=await b.new_context(viewport={'width':390,'height':780},device_scale_factor=2,locale='th-TH');await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,errs,'A',sv('มะลิ','kn',90,'main',[],100));EA=lambda q:A.evaluate("s=>__g['(('+s+'))']",q);await EA("(gUser=true,me.tut=9,window.__duskT=0,window.__ns=1,me.gm=1,me.god=1,0)")
    await A.add_style_tag(content='body>*:not(canvas):not(#game){visibility:hidden!important}')
    async def go(mp,x,y,nw):
      await A.evaluate("v=>{window.__new=v}",nw);await EA("(Object.keys(TPC).forEach(k=>delete TPC[k]),DCACHE={},setMap('%s'),me.x=me.tx=%d,me.y=me.ty=%d,0)"%(mp,x,y));await A.wait_for_timeout(1700);await A.screenshot(path='/tmp/s.png');return Image.open('/tmp/s.png').convert('RGB')
    if 'gates' in sys.argv:
      u=await A.evaluate("""()=>{window.__new=1;const G=__g;return G["(()=>{const L=['field','forest','desert','dungeon','icecastle','volcano','canyon','mushwood','abyss','starfall','cathedral','mfactory','tower','peak','arena'],N={field:'ทุ่งลูมินา',forest:'ป่านิลวัน',desert:'ทะเลทรายสุริยา',dungeon:'สุสานใต้ทราย',icecastle:'ปราสาทน้ำแข็ง',volcano:'ภูเขาไฟอัคนี',canyon:'หุบผาวายุ',mushwood:'ป่าเห็ดเรืองแสง',abyss:'ซากเมืองใต้สมุทร',starfall:'วิหารดาราร้าง',cathedral:'มหาวิหาร',mfactory:'โรงงานจักรกล',tower:'หอคอย',peak:'ยอดเขาสายลม',arena:'ลานประลอง'},c=document.createElement('canvas');c.width=1500;c.height=1230;const q=c.getContext('2d'),og=g,op=pxScale;q.fillStyle='#5a9a5a';const pt=q.createPattern(grdTile('grass',1024),'repeat');q.fillStyle=pt;q.fillRect(0,0,1500,1230);g=q;const z=2;L.forEach((k,i)=>{q.setTransform(z,0,0,z,150+(i%5)*300,340+(i/5|0)*400);gateDraw({to:k,x:0,y:0,n:N[k],cave:k==='dungeon'},5200)});g=og;return c.toDataURL()})()"]}""")
      import base64;open(D+'gates.png','wb').write(base64.b64decode(u.split(',')[1]))
    if 'maps' in sys.argv:
      P=await EA("Object.fromEntries(Object.keys(MAPS).map(k=>[k,MAPS[k].portals.map(p=>[p.to,p.x,p.y])]))")
      for mp,to in(('field','forest'),('desert','dungeon'),('icecastle','canyon')):
        x,y=[(a,b_) for t,a,b_ in P[mp] if t==to][0];T=Image.new('RGB',(1580,1100),(255,255,255));dx=60 if x<300 else -60 if x>2000 else 40
        for i in(0,1):T.paste((await go(mp,x+dx,y+90,i)).crop((0,150,780,1250)),(i*800,0))
        T.save(D+'gate_%s_%s.png'%(mp,to))
    if 'arena' in sys.argv:
      T=Image.new('RGB',(1580,1560),(255,255,255))
      for i in(0,1):T.paste(await go('arena',1000,760,i),(i*800,0))
      T.save(D+'arena_top.png')
      await A.set_viewport_size({'width':1500,'height':1300});await A.wait_for_timeout(500)
      for i in(0,1):
        (await go('arena',1000,1000,i)).resize((1500,1300)).save(D+'arena_all_%d.png'%i)
    print(errs[:3]);await b.close()
asyncio.run(m())
