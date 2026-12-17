exec(open('/tmp/t80.py').read().split('\nasync def main')[0])
# v0.8.33: glow-in-the-dark pass — brightness, day off, hidden players stay hidden, dead not lit, GFX0 off, dark map, dialog previews, cost
from PIL import Image,ImageStat
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':700});await ctx.add_init_script("try{localStorage.setItem('lumina-gfx','2')}catch(e){}");await ctx.add_init_script(path='/tmp/fake3.js')
    inv=[{'u':'a1','id':'chainm','q':1,'r':10,'c':[]},{'u':'g1','id':'hood','q':1,'r':10,'c':[]},{'u':'f1','id':'sandal','q':1,'r':10,'c':[]},{'u':'w1','id':'wprism','q':1,'r':0,'c':[]},{'u':'h1','id':'tiara','q':1,'r':10,'c':[]},{'u':'s1','id':'bshield','q':1,'r':10,'c':[]},{'u':'k1','id':'dagger','q':1,'r':10,'c':[]}]
    A=await page2(ctx,errs,'A',sv('Alice','kn',99,'roomT92',inv,1000,jlv=50))
    B=await page2(ctx,errs,'B',sv('Bob','as',99,'roomT92',inv,1000,jlv=50),slot=1)
    await A.wait_for_timeout(1500)
    for P in (A,B):await P.evaluate("()=>{const me=__g.me;me.lv=130;for(const id of ['chainm','hood','sandal','wprism','tiara','bshield','dagger'])__g.equip(me.inv.find(x=>x.id===id))}")
    await A.evaluate("()=>{__g.me.x=1500;__g.me.y=1600;__g.me.tx=1500;__g.me.ty=1600}");await B.evaluate("()=>{__g.me.x=1640;__g.me.y=1600;__g.me.tx=1640;__g.me.ty=1600}")
    await A.evaluate("()=>{window.__emiN=0;window.__emiT=0;const f=window.emiPass;window.emiPass=function(t){const a=performance.now();f(t);window.__emiT+=performance.now()-a;window.__emiN++}}")
    async def lum(box):
        await A.screenshot(path='/tmp/vx/e.png');im=Image.open('/tmp/vx/e.png').convert('L').crop(box);return ImageStat.Stat(im).mean[0]
    ME=(165,300,225,380);BO=(165+52,300,225+52,380)
    await A.wait_for_timeout(1500)
    day=await lum(ME)
    q=await A.evaluate("()=>window.__emiN");print('day emiPass calls (should stay 0 work)',q)
    await A.evaluate("()=>{window.__duskT=1;window.__EMI=0}");await A.wait_for_timeout(900);off=await lum(ME);boff=await lum(BO)
    await A.evaluate("()=>{window.__EMI=1;window.__emiT=0;window.__emiN=0}");await A.wait_for_timeout(1500);on=await lum(ME);bon=await lum(BO)
    c=await A.evaluate("()=>[window.__emiN,window.__emiT/Math.max(1,window.__emiN)]");print('dusk lum day/off/on',round(day),round(off),round(on),'| B off/on',round(boff),round(bon),'| emiPass ms/frame',round(c[1],3));assert on>off+6 and bon>boff+3
    # hidden Bob (assassin cloak) must not be revealed
    await A.evaluate("()=>{for(const sl of ['armor','garment','shoes','eye','head','shield','weapon'])unequip(sl)}")
    await A.evaluate("()=>{window.__EMI=0}");await A.wait_for_timeout(700);v0=await lum(BO);await A.evaluate("()=>{window.__EMI=1}");await A.wait_for_timeout(700);v1=await lum(BO);print('visible Bob (A plain) off/on',round(v0),round(v1));assert v1>v0+3
    await B.evaluate("()=>{__g.me.hid=performance.now()+60000}");await A.wait_for_timeout(1200)
    hid=await A.evaluate("()=>{const o=[...__g.others.values()][0];return o&&o.p.hid}")
    await A.evaluate("()=>{window.__EMI=0}");await A.wait_for_timeout(700);h0=await lum(BO)
    await A.evaluate("()=>{window.__EMI=1}");await A.wait_for_timeout(700);h1=await lum(BO)
    print('hidden Bob lum off/on',round(h0),round(h1),'hid flag',bool(hid));assert abs(h1-h0)<4
    await B.evaluate("()=>{__g.me.hid=0}")
    # dialog with paper doll open: no stray copies on the main canvas
    await A.evaluate("()=>invUI()");await A.wait_for_timeout(800);await A.evaluate("()=>__g.closeDlg()")
    await A.evaluate("()=>{const me=__g.me;for(const id of ['chainm','hood','sandal','wprism','tiara','bshield','dagger'])__g.equip(me.inv.find(x=>x.id===id))}")
    # dead: not lit
    await A.evaluate("()=>{__g.me.god=0;__g.me.hp=0;__g.me.dead=true}");await A.wait_for_timeout(800);d1=await lum(ME)
    await A.evaluate("()=>{window.__EMI=0}");await A.wait_for_timeout(700);d0=await lum(ME);print('dead lum off/on',round(d0),round(d1));assert abs(d1-d0)<6
    await A.evaluate("()=>{window.__EMI=1;const me=__g.me;me.dead=false;me.hp=100}")
    # GFX 0 -> off
    await A.evaluate("()=>{setGfx(0);window.__emiN=0;window.__emiT=0}");await A.wait_for_timeout(800);n0=await A.evaluate("()=>window.__emiT");print('gfx0 emi time',n0);assert n0<1
    await A.evaluate("()=>setGfx(2)")
    # dark map
    await A.evaluate("()=>{window.__duskT=0;__g.warp('dungeon',1200,2000)}");await A.wait_for_timeout(3000);await A.screenshot(path='/tmp/vx/t192_dark.png')
    print('errs',errs);assert not errs
    await b.close();print('PASS t192')
asyncio.run(main())
