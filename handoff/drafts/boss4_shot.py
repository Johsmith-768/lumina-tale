# pictures of the four big bosses: big sheet (game sprites, real outline) and each on its own map beside a player. python3 handoff/drafts/boss4_shot.py
import asyncio,sys,base64,json
sys.path.insert(0,'/tmp')
from h import page,sv
from playwright.async_api import async_playwright
SRC=open('/home/claude/src/proj/handoff/drafts/boss4_draft.js').read()
B=[('bstag','พญากวางพันราก',30,'forest',44,152,46),('btort','เฒ่าเต่าแบกโอเอซิส',38,'desert',50,116,58),('bsnail','นางพญาหอยทากปราสาทเห็ด',48,'mushwood',48,138,58),('blion','ราชสีห์เมฆคำราม',72,'canyon',46,128,50)]
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[];ctx=await b.new_context(viewport={'width':390,'height':700},device_scale_factor=2,locale='th-TH');await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')")
    A=await page(ctx,e,'A',sv('มะลิ','rk',90,'main',[],100));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q)
    await A.evaluate("s=>{window.__src=s;__g['(new Function(\"MK\",\"g\",\"return 0\"),0)'];__g['(eval(window.__src),0)']}",SRC);await E("(me.tut=9,me.gm=1,me.god=1,GFX=2,window.__duskT=0,Object.assign(NMOB,BOSS4),Object.keys(BOSS4).forEach(k=>{GHK.add(k);XHAT[k]=null}),hostTick=()=>{},bAI=()=>{},0)")
    for k,n,lv,mp,r,h,bx in B:await E(f"(MT.push(Object.assign({{}},MT[TWB],{{n:{json.dumps(n)},lv:{lv},d:'fknight',dv:'{k}',bk:'none',r:{r},h:{h},bx:{bx},sc:1.18,raid:0}})),0)")
    for i,(k,n,lv,mp,r,h,bx) in enumerate(B):
      u=await E(f"(()=>{{const ti=MT.findIndex(T=>T.dv==='{k}');MSPR.clear();const c=document.createElement('canvas');c.width=c.height=900;const q=c.getContext('2d');SPB=9;const px=pxScale;pxScale=()=>4;const S=mobSprite(MT[ti],ti,2,0);pxScale=px;MSPR.clear();const z=Math.min(820/S.w,820/S.h);q.drawImage(S.c,450-S.w*z/2,860-S.h*z,S.w*z,S.h*z);return[c.toDataURL('image/png'),S.w,S.h,S.c.width]}})()");open(f'/tmp/o/{k}.png','wb').write(base64.b64decode(u[0].split(',')[1]));print(k,u[1:])
      await E(f"(closeDlg(),warping=false,setMap('{mp}'),me.x=me.tx=MAP.arrive.x+(MAP.arrive.x<MAP.ws/2?420:-420),me.y=me.ty=MAP.arrive.y+(MAP.arrive.y<MAP.ws/2?160:-160),mobs.clear(),0)");await A.wait_for_timeout(700)
      await E(f"(()=>{{const m=spawnMob(MT.findIndex(T=>T.dv==='{k}'),me.x-30,me.y-20,-2);window.__m=m.id;m.f=1;me.x+=96;me.tx=me.x;me.y+=34;me.ty=me.y;me.f=-1;return 0}})()")
      await A.evaluate("()=>{clearInterval(window.__i);window.__i=setInterval(()=>__g['(()=>{for(const k of mobs.keys())if(k!==window.__m)mobs.delete(k);const m=mobs.get(window.__m);if(m){m.f=1;m.tg=0}})()'],60)}");await E("(document.querySelector('#hud').style.visibility='hidden',0)");await A.wait_for_timeout(3500);await A.screenshot(path=f'/tmp/o/{k}_map.png',clip={'x':0,'y':110,'width':390,'height':480})
    print(e[:2]);await b.close()
asyncio.run(m())
