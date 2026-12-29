# v0.9.949 redrawn monster cards: every card draws, text fits, lazy filling (no wait on tap), album, flip once per new card, queue, English, drawing cost.
import asyncio,sys,json,base64
sys.path.insert(0,'/tmp')
from h import page,sv
from playwright.async_api import async_playwright
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[];ok=0;n=0
    def chk(c,msg):
      nonlocal ok,n;n+=1;ok+=bool(c);print('OK ' if c else 'FAIL',msg)
    ctx=await b.new_context(viewport={'width':390,'height':780},locale='th-TH',device_scale_factor=2);await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,errs,'A',sv('มะลิ','kn',60,'mc',[],100));EA=lambda s:A.evaluate("s=>__g['(('+s+'))']",s);W=A.wait_for_timeout;await W(1500)
    await EA("(gUser=true,me.tut=9,window.__duskT=0,setInterval(()=>mobs.clear(),30),0)")
    # flip
    await EA("(addItem('c_golem',1),0)");await W(250);r=await A.evaluate("()=>{const e=document.getElementById('mcRv');return[!!e,e&&e.classList.contains('flip'),getComputedStyle(e).pointerEvents]}");chk(r==[True,False,'none'],f'card back first, taps go through {r}');await W(1500);await A.screenshot(path='/tmp/t310_flip.png');chk(await A.evaluate("()=>document.getElementById('mcRv').classList.contains('flip')&&document.querySelector('#mcRv b').textContent.includes('ราชาโกเลม')"),'then it flips and names the card')
    await W(2600);chk(await A.evaluate("()=>!document.getElementById('mcRv')"),'gone by itself');await EA("(addItem('c_golem',1),0)");await W(200);chk(await A.evaluate("()=>!document.getElementById('mcRv')"),'no flip for a second copy')
    await EA("(['c_gloop','c_bee','c_wolf','c_bear','c_ent','c_moth'].forEach(i=>addItem(i,1)),0)");chk(await EA("MCR.length+MCRon")<=4,'many at once: only a few flips');await EA("(MCR.length=0,0)");await W(4000)
    # all cards
    r=await EA("(()=>{const K=Object.keys(IT).filter(k=>IT[k].k==='card'),bad=[],ts=[];for(const id of K){const c=document.createElement('canvas');c.width=500;c.height=760;const x=c.getContext('2d'),ft=x.fillText,out=[];x.fillText=function(s,a,b){const w=this.measureText(s).width;if(w>434)out.push(s+' '+(w|0));if(/undefined|NaN/.test(s))out.push(s);ft.apply(this,arguments)};const t=performance.now();mcCard(x,id,0,0,1);const d=x.getImageData(60,150,380,280).data;ts.push(performance.now()-t);const S=new Set();for(let i=0;i<d.length;i+=40)S.add((d[i]>>4)+','+(d[i+1]>>4)+','+(d[i+2]>>4));if(out.length||S.size<25||cardMob[id]===undefined)bad.push([id,out,S.size,cardMob[id]])}ts.sort((a,b)=>a-b);return{n:K.length,bad,med:ts[ts.length>>1]|0,max:ts[ts.length-1]|0}})()");chk(r['n']>100 and not r['bad'],f"all {r['n']} cards draw, text fits {r['bad'][:4]}");chk(r['med']<260,f"one card, once: median {r['med']} ms, max {r['max']} ms")
    chk(await EA("(()=>{const og=g;mcCard(document.createElement('canvas').getContext('2d'),'c_bee',0,0,1);const p=CanvasRenderingContext2D.prototype;return g===og&&!Object.prototype.hasOwnProperty.call(main,'stroke')&&!Object.prototype.hasOwnProperty.call(main,'fill')&&XMA!==undefined})()"),'the game canvas is left as it was')
    # item window
    await EA("(openDlg('x','y'),addItem('c_skking',1),invTab='card',invSel=me.inv.find(x=>x.id==='c_skking').u,0)");t=await EA("(()=>{delete CART.c_skking;const t=performance.now();invUI();return[performance.now()-t,document.querySelector('#dB .cdart').src.length]})()");t,s0=t;await W(900);s1=await A.evaluate("()=>{const e=document.querySelector('#dB .cdart');return[e.src.length,e.dataset.mcd,e.naturalWidth,e.getBoundingClientRect().height,innerHeight]}");chk(t<120 and s1[1]=='c_skking' and s1[0]!=s0 and s1[2]==500 and 150<s1[3]<.45*s1[4],f'bag: opens at once ({t:.0f} ms), then the picture comes {s1}');await A.screenshot(path='/tmp/t310_bag.png')
    chk(await A.evaluate("()=>!document.getElementById('mcRv')"),'a new card waits while a window is open');await EA("(closeDlg(),0)");await W(900);chk(await A.evaluate("()=>!!document.getElementById('mcRv')"),'and flips when it closes');await W(4200)
    # album
    await EA("(albTab='field',albSel='c_golem',albumUI(),0)");await W(2500);r=await A.evaluate("()=>{const L=[...document.querySelectorAll('#dB img[data-mc]')];return[L.length,L.every(e=>e.dataset.mcd===e.dataset.mc),document.querySelectorAll('#dB .alCd').length]}");chk(r[0]>=5 and r[1],f'album filled {r}');await A.screenshot(path='/tmp/t310_alb.png')
    await EA("(closeDlg(),0)")
    # low graphics: no spinning, still shown
    await EA("(GFX=0,addItem('c_bat',1),0)");await W(1300);chk(await A.evaluate("()=>{const e=document.getElementById('mcRv');return e&&e.classList.contains('still')&&e.classList.contains('flip')}"),'low graphics: shown without the turn');await EA("(GFX=2,0)")
    chk(not errs,'no page errors %s'%errs[:3]);await ctx.close();print(f'{ok}/{n}');await b.close()
asyncio.run(m())
