# v0.9.86 Sun Oasis: rest zone + Lumi/flag + warp, deco cleared, mural wall quest step + back painting + copper key -> Lumi,
# caravan merchant Zahir (schedule override, 5 items, buy once per visit).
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
inO=lambda x,y:((x-1200)**2+((y-1290)/.78)**2)<200**2
GAIN="""async(a)=>{const[x,y]=a;const m=__g.me;m.x=x;m.y=y;m.tx=x;m.ty=y;m.sit=false;for(const k of [...__g.mobs.keys()])__g.mobs.delete(k);
 await new Promise(r=>setTimeout(r,300));m.hp=1;m.sp=1;m.huT=0;const h0=m.hp;await new Promise(r=>setTimeout(r,2000));return m.hp-h0}"""
PAINT="""()=>[...document.querySelectorAll('#dB canvas[data-mur]')].map(cv=>{const c=cv.getContext('2d'),d=c.getImageData(0,0,cv.width,cv.height).data;let s=new Set();for(let i=0;i<d.length;i+=4*997)s.add(d[i]>>4<<8|d[i+1]>>4<<4|d[i+2]>>4);return [cv.dataset.mur,s.size]})"""
async def go(A,x,y,w=700):
    await A.evaluate("a=>{const m=__g.me;m.x=a[0];m.y=a[1];m.tx=m.x;m.ty=m.y}",[x,y]);await A.wait_for_timeout(w)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':780},locale='th-TH');await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,errs,'A',sv('โอเอซิส','kn',60,'main',[],100))
    chk('VER 0.9.86+',await A.evaluate("__g['(VER)']>='0.9.86'"))
    await A.evaluate("()=>{window.__cvOn=false;const m=__g.me;m.vis=(m.vis||[]).concat(['desert']);m.z=5000000;const n=__g.NPC.find(n=>n.k==='stor');m.x=n.x;m.y=n.y+30;m.tx=m.x;m.ty=m.y;__g.openNpc(n)}");await A.wait_for_timeout(400)
    await A.evaluate("()=>{const b=document.createElement('button');b.dataset.kw='desert';b.id='tkw';document.querySelector('#dB').appendChild(b)}");await A.click('#tkw');await A.wait_for_timeout(2500)
    q=await A.evaluate("[__g.MAP.id,Math.round(__g.me.x),Math.round(__g.me.y)]");print(q)
    chk('Lumi warp lands in the oasis',q[0]=='desert' and inO(q[1],q[2]))
    r=json.loads(await A.evaluate("__g['(JSON.stringify([deco.filter(d=>Math.hypot(d.x-1200,(d.y-1290)/.78)<240).length,deco.filter(d=>d.x>1260&&d.x<1555&&d.y>990&&d.y<1212).length,deco.length]))']"));print(r)
    chk('no deco inside the oasis / in front of the wall',r[0]==0 and r[1]==0 and r[2]>100)
    k=json.loads(await A.evaluate("__g['(JSON.stringify(kOut(MAP)[0]))']"));print(k)
    chk('Lumi inside the oasis, away from the sun basin',inO(k['x'],k['y']) and ((k['x']-1310)**2+(k['y']-1334)**2)**.5>60)
    gi=await A.evaluate(GAIN,[1200,1380]);go_=await A.evaluate(GAIN,[1200,1900]);print(gi,go_)
    chk('HP regen ~3x in the oasis',go_>0 and 2.5<gi/go_<3.5)
    await go(A,1200,1380,900)
    chk('oasis badge text',await A.evaluate("(()=>{const e=document.getElementById('bfgB');return !!e&&+getComputedStyle(e).opacity>.5&&e.textContent.includes('โอเอซิส')})()"))
    await A.evaluate("()=>{__g.spawnMob(10,1200,1290,0);__g.spawnMob(10,1150,1330,0)}");await A.wait_for_timeout(1500)
    d=await A.evaluate("[...__g.mobs.values()].map(m=>Math.round(Math.hypot(m.x-1200,(m.y-1290)/.78)))");print(d)
    chk('monsters pushed out of the oasis',len(d)>=2 and min(d)>=220)
    await A.evaluate("()=>{for(const k of [...__g.mobs.keys()])__g.mobs.delete(k)}")
    # quest: chapter-3 mural step now at the wall
    ci=await A.evaluate("__g['(SQC.findIndex(c=>c&&c.steps&&c.steps.some(s=>s.pics&&s.pics.length===4)))']")
    si=await A.evaluate("c=>__g['(SQC)'][c].steps.findIndex(s=>s.pics&&s.pics.length===4)",ci)
    S=json.loads(await A.evaluate("a=>JSON.stringify(__g['(SQC)'][a[0]].steps[a[1]].P)",[ci,si]));print(ci,si,S)
    chk('mural step P is at the oasis wall',S==[[1407,1160]])
    await A.evaluate("a=>{__g.me.sq={c:a[0],s:a[1],n:0,g:0}}",[ci,si]);await go(A,1407,1240,600);await go(A,1407,1162,1200)
    s2=await A.evaluate("__g.me.sq.s");pr=await A.evaluate(PAINT);print(s2,pr)
    chk('walking to the wall completes the mural step + shows 4 paintings',s2==si+1 and [x[0] for x in pr]==['m1','m2','m3','m4'])
    await A.evaluate("__g.closeDlg()")
    chk('wall button shows near the wall',await A.evaluate("(()=>{const b=document.getElementById('oasB');return !!b&&getComputedStyle(b).display!=='none'&&b.textContent.includes('กำแพง')})()"))
    await A.evaluate("a=>{__g.me.sq={c:a+1,s:0,n:0,g:0};__g.me.cn=__g.me.cn||{};delete __g.me.cn.o35;delete __g.me.cn.ckey}",ci)
    await A.click('#oasB');await A.wait_for_timeout(900)
    chk('after chapter 3: back-of-wall button',await A.evaluate("!!document.getElementById('oasBack')"))
    await A.click('#oasBack');await A.wait_for_timeout(1500);pr=await A.evaluate(PAINT);print(pr)
    chk('painting 3½ painted',len(pr)==1 and pr[0][0]=='m35' and pr[0][1]>25)
    await A.screenshot(path='/tmp/t278b.png');await A.evaluate("__g.closeDlg()")
    await go(A,1110,1300,800)
    chk('reed button after seeing 3½',await A.evaluate("(()=>{const b=document.getElementById('oasB');return getComputedStyle(b).display!=='none'&&b.textContent.includes('กอกก')})()"))
    await A.click('#oasB');await A.wait_for_timeout(500)
    q=await A.evaluate("[__g.me.inv.filter(x=>x.id==='ckey').length,__g.me.cn.ckey]");chk('copper key found once',q==[1,1])
    await A.evaluate("__g.closeDlg()");cap0=await A.evaluate("__g['(STOR.cap||STMAX)']")
    await A.evaluate("()=>{const n=__g['(kOut(MAP)[0])'];__g.openNpc(n)}");await A.wait_for_timeout(400)
    chk('Lumi notices the key',await A.evaluate("!!document.getElementById('oasK')"))
    await A.click('#oasK');await A.wait_for_timeout(400)
    q=await A.evaluate("[__g.me.inv.filter(x=>x.id==='ckey').length,__g.me.cn.ckey,__g['(STOR.cap)']]");print(q,cap0)
    chk('key returned: removed, storage +20',q[0]==0 and q[1]==2 and q[2]==cap0+20)
    await A.evaluate("__g.closeDlg()")
    # caravan
    await A.evaluate("()=>{window.__cvOn=true}");await A.wait_for_timeout(500)
    chk('Zahir appears when the caravan is in',await A.evaluate("__g['(NPCS.some(n=>n.k===\\'cvan\\'))']"))
    await go(A,1080,1380,900);await A.screenshot(path='/tmp/t278a.png')
    await A.evaluate("()=>{const n=__g['(NPCS.find(n=>n.k===\\'cvan\\'))'];__g.openNpc(n)}");await A.wait_for_timeout(500)
    rows=await A.evaluate("document.querySelectorAll('#dB [data-cvb]').length");chk('5 rare items for sale',rows==5)
    z0=await A.evaluate("__g.me.z");inv0=await A.evaluate("__g.me.inv.length")
    await A.evaluate("()=>document.querySelector('#dB [data-cvb=\"0\"]').click()");await A.wait_for_timeout(400)
    z1=await A.evaluate("__g.me.z");dis=await A.evaluate("document.querySelector('#dB [data-cvb=\"0\"]').disabled");print(z0,z1,dis)
    chk('buy works and is limited to one',z1<z0 and dis)
    await A.evaluate("()=>{const n=__g['(NPCS.find(n=>n.k===\\'cvan\\'))'];__g['(cvBuy)'](n,0)}");z2=await A.evaluate("__g.me.z");chk('second buy blocked',z2==z1)
    await A.screenshot(path='/tmp/t278c.png');await A.evaluate("__g.closeDlg()")
    await A.evaluate("()=>{window.__cvOn=false}");await A.wait_for_timeout(500)
    chk('Zahir leaves when the caravan is out',await A.evaluate("!__g['(NPCS.some(n=>n.k===\\'cvan\\'))']"))
    chk('no page errors '+str(errs[:2]),not errs)
    await b.close()
  print(f'{ok}/{ok+bad}')
asyncio.run(main())
