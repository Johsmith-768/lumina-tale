# v0.9.84 Lumi (rest point) + Lumina flag inside the Butterfly Garden; Lumi warp to the forest lands in the garden.
import asyncio,sys,json
sys.path.insert(0,'/tmp')
from h import page,sv
from playwright.async_api import async_playwright
ok=0;bad=0
def chk(n,c):
    global ok,bad
    if c:ok+=1
    else:bad+=1
    print(('PASS ' if c else 'FAIL ')+n)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':780},locale='th-TH');await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,errs,'A',sv('สวน','kn',60,'main',[],100))
    chk('VER 0.9.84+',await A.evaluate("__g['(VER)']>='0.9.84'"))
    r=json.loads(await A.evaluate("__g['(JSON.stringify([kOut(MAPS.forest)[0],kOut(MAPS.icecastle)[0],MAPS.icecastle.arrive]))']"));print(r[0],r[1])
    inG=lambda x,y:((x-1200)**2+((y-1200)/.82)**2)<210**2
    chk('forest Lumi inside the garden',inG(r[0]['x'],r[0]['y']))
    chk('forest flag inside the garden',inG(r[0]['x']-46,r[0]['y']-4))
    chk('icecastle Lumi unchanged (by arrive; desert moved to the oasis in 0.9.86)',abs(r[1]['x']-r[2]['x'])<=95 and abs(r[1]['y']-r[2]['y'])<=95)
    # Lumi warp from town to the forest
    await A.evaluate("()=>{const m=__g.me;m.vis=(m.vis||[]).concat(['forest']);m.z=99999;const n=__g.NPC.find(n=>n.k==='stor');m.x=n.x;m.y=n.y+30;m.tx=m.x;m.ty=m.y;__g.openNpc(n)}");await A.wait_for_timeout(500)
    await A.evaluate("()=>{const b=document.createElement('button');b.dataset.kw='forest';b.id='tkw';document.querySelector('#dB').appendChild(b)}")
    await A.click('#tkw');await A.wait_for_timeout(2500)
    q=await A.evaluate("[__g.MAP.id,Math.round(__g.me.x),Math.round(__g.me.y)]");print(q)
    chk('Lumi warp lands in the forest garden',q[0]=='forest' and inG(q[1],q[2]))
    await A.wait_for_timeout(800);await A.screenshot(path='/tmp/t276.png')
    chk('rest Lumi drawn near (on screen)',await A.evaluate("(()=>{const k=__g['(kOut(MAP)[0])'];return Math.hypot(k.x-__g.me.x,k.y-__g.me.y)<260})()"))
    chk('no page errors '+str(errs[:2]),not errs)
    await b.close()
  print(f'{ok}/{ok+bad}')
asyncio.run(main())
