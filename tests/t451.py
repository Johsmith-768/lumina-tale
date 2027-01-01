# v0.99657 the bread shop: one prop, four windows, two people who talk; the Christmas tree and Santa at the square of the statue
import sys;sys.path.insert(0,'/tmp')
from h import *
ok=bad=0
def T(n,c,x=''):
    global ok,bad
    ok+=bool(c);bad+=not c;print('ok ' if c else 'BAD',n,'' if c else x)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[];ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=3,locale='th-TH');await ctx.add_init_script("window.__inM=2;window.__duskT=0")
    A=await page(ctx,e,'x',sv('คุณ','kn',60,'main',[],1000,50));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q);W=A.wait_for_timeout
    await E("(me.tut=9,me.god=1,xmCalc=()=>1,xmApply(),setInterval(()=>mobs.clear(),30),me.x=me.tx=1900,me.y=me.ty=1835,0)");await W(6500)
    T('both stand there',await E("[BKD,BKG].every(n=>NPC.includes(n))"));T('one shop',await E("TP.filter(p=>p.k==='v_bake').length")==1)
    T('tree and shop are far apart',await E("dist(XTP.x,XTP.y,1947,1768)")>200);T('nobody stands on another',await E("(()=>{let m=1e9;for(const a of NPC)for(const b of NPC)if(a!==b&&!a.fk&&!b.fk)m=Math.min(m,dist(a.x,a.y,b.x,b.y));return m})()")>=42)
    r=await E("(()=>{const o={};for(let t=0;t<30000;t+=100)o[bkPose(t)]=(o[bkPose(t)]||0)+1;return o})()");T('four things he does',len(r)==4,r)
    await A.screenshot(path='/tmp/o/t451a.png')
    # the morning word with the girl of the storage
    await E("(BKSN=0,BKSM=0,BKD._b='',BKG._b='',NPC.find(n=>n.k==='stor')._b='',bkTalk(),0)");T('he asks',await E("BKD._b")=='กินอะไรมาหรือยัง หนู');await W(2900);T('she answers',await E("NPC.find(n=>n.k==='stor')._b")=='ยังเลยค่ะ!');await A.screenshot(path='/tmp/o/t451b.png')
    await A.evaluate("()=>{window.__inM=8}");await W(7500);await E("(BKSI=0,BKSN=0,BKD._b='',BKG._b='',bkTalk(),0)");T('father and daughter',await E("BKD._b")=='ลูก ถาดนี้หายไปสองชิ้นนะ');await W(2900);T('quality check',await E("BKG._b")=='หนูตรวจสอบคุณภาพค่ะพ่อ')
    # a tap on him in the window, a tap on her
    for k,dy in(('BKD',-26),):
        await E("(closeDlg(),me.npc=null,me.x=me.tx=1925,me.y=me.ty=1835,0)");await W(900)
        q=await A.evaluate("k=>{const a=__g['((()=>{const n='+k+',M=[(n.x-cam.x)*Z+W/2,(n.y-26-cam.y)*Z+H/2];return M})())'];const c=document.querySelector('canvas');return[a[0]*innerWidth/__g['W'],a[1]*innerHeight/__g['H']]}",k)
        await A.mouse.click(*q);await W(1800);T('tap opens the talk: '+k,await E(f"!$('#dlg').hidden&&dlgNpc==={k}"),q);t=await A.inner_text('#dB');T('button of the menu','ดูเมนูขนม' in t,t);await W(900);await A.screenshot(path=f'/tmp/o/t451{k}.png');await A.click('[data-bkq]');await W(200);T('another line',await A.inner_text('#dB')!=t)
    await A.click('[data-brd]');await W(600);T('the menu opens from his talk',await E('BMU.on')==1);await E('(brdClose(),0)')
    await E("(closeDlg(),0)")
    # night
    await A.evaluate("()=>{window.__inM=17;window.__duskT=1}");await W(1500);await A.screenshot(path='/tmp/o/t451n.png')
    # the house gets thin with me behind it
    await A.evaluate("()=>{window.__inM=8;window.__duskT=0}");await E("(me.x=me.tx=1940,me.y=me.ty=1735,0)");await W(1500);T('fades with me behind',await E("TP.find(p=>p.k==='v_bake')._a")<.5)
    await E("(me.x=me.tx=1640,me.y=me.ty=1850,0)");await W(1500);await A.screenshot(path='/tmp/o/t451x.png')
    await E("(xmCalc=()=>0,xmApply(),0)");await W(800);await A.screenshot(path='/tmp/o/t451y.png')
    T('draw errors none',await E("ERRL.length")==0,await E("JSON.stringify(ERRL).slice(0,500)"));T('no page errors',not e,e[:2]);print(f'{ok}/{ok+bad}');await b.close()
asyncio.run(main())
