# v0.9.9925 level-up blessings of light: draw at every moment, both, other players, before/after the story, all graphics levels, cost; goddess form without wings; nobody knows Lumi's secret
import asyncio,sys
sys.path.insert(0,'/tmp')
from h import page,sv
from playwright.async_api import async_playwright
ok=bad=0
def T(n,c,x=''):
    global ok,bad
    ok+=bool(c);bad+=not c;print('ok ' if c else 'FAIL',n,x)
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    for gfx in('2','1','0'):
      e=[];ctx=await b.new_context(viewport={'width':360,'height':700},device_scale_factor=3,locale='th-TH');await ctx.add_init_script("localStorage.setItem('lumina-lang','th');localStorage.setItem('lumina-gfx','%s')"%gfx);await ctx.add_init_script(path='/tmp/fake3.js')
      A=await page(ctx,e,'A',sv('มะลิ','kn',45,'main',[],3000));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q);await A.wait_for_timeout(900)
      await E("(gUser=true,me.tut=9,window.__duskT=0,me.x=me.tx=TOWN.x-560,me.y=me.ty=TOWN.y-330,setInterval(()=>mobs.clear(),30),0)");await A.wait_for_timeout(700)
      r=await E("""(()=>{const c=document.createElement('canvas');c.width=1080;c.height=2100;const x=c.getContext('2d',{willReadFrequently:true}),og=g,o={bad:[],px:{}};g=x;try{for(const kd of['B','J','2'])for(const mine of[true,false])for(let m=0;m<=2700;m+=90){x.setTransform(1,0,0,1,0,0);x.clearRect(0,0,1080,2100);x.setTransform(3,0,0,3,540,1300);const e={k:kd==='J'?'jlvl':'lvl',x:0,y:0,t0:0,d:2700,mine};if(kd!=='J')e.B={l0:44,l:45};if(kd!=='B')e.Jb={l0:39,l:40};const a0=x.globalAlpha;try{lvBack(e,m);lvFx(e,m)}catch(q){o.bad.push(kd+m+' '+q);continue}if(x.globalAlpha!==a0||x.globalCompositeOperation!=='source-over')o.bad.push('state '+kd+m);if(m===1530){const d=x.getImageData(0,400,1080,600).data;let n=0;for(let i=3;i<d.length;i+=16)n+=d[i]>100;o.px[kd+(mine?1:0)]=n}}}finally{g=og}return o})()""")
      T('draws at every moment (gfx %s)'%gfx,not r['bad'],r['bad'][:2]);T('figures are there',all(v>2500 for v in r['px'].values()),r['px'])
      # limits set from measured frames on a machine with no GPU (old effect 21 ms a frame, this one 26; 8 others 30 -> 36). First frame cost after warm pictures, and a crowd of 8 other players at once
      c=await E("(()=>{const f=(mine,n)=>{const e=[...Array(n)].map((_,i)=>({k:'lvl',x:me.x+i*30,y:me.y,t0:0,d:2700,mine,B:{l0:44,l:45}}));const S=g.getTransform(),o=[...fxs];fxs.push(...e);const t=performance.now();for(let k=0;k<30;k++)for(const q of e){lvBack(q,1200+k);lvFx(q,1200+k)}const v=(performance.now()-t)/30;g.setTransform(S);fxs.length=0;fxs.push(...o);return v};f(true,1);return[f(true,1),f(false,8)]})()");print('   ms of script per frame: mine %.2f, eight others %.2f'%tuple(c));T('light on the machine',c[0]<10 and c[1]<26,c)
      # real start of both, then frames
      await E("(playFx([0,'lvl',me.x,me.y,0,0,45,0]),0)");await A.wait_for_timeout(500);n=await E("fxs.filter(f=>f.k==='lvl').length");T('real level-up starts it',n==1,n)
      f=await A.evaluate("()=>new Promise(r=>{let n=0,t=performance.now(),w=0,l=t;const q=()=>{const k=performance.now();w=Math.max(w,k-l);l=k;if(++n>40)r([(k-t)/40,w]);else requestAnimationFrame(q)};requestAnimationFrame(q)})");print('   frame %.0f ms, worst %.0f'%tuple(f));await A.screenshot(path='/tmp/o/au/lv%s.png'%gfx)
      if gfx=='2':
        w=await A.wait_for_timeout(9000);k=await E("Object.keys(BLS.BK).length");T('pictures are made ahead',k>=18,k)
        s=await E("(()=>{const q=me.sq;const a=npcMem({k:'heal'}).join('|');me.sq={c:9,s:0,g:0};const b=npcMem({k:'heal'}).join('|'),c=npcMem({k:'stor'}).join('|');me.sq=q;return[a,b,c]})()");T('town: no secret, only that Lumi is cheerful','ลูมิดูอารมณ์ดี' not in s[0] and 'ลูมิดูอารมณ์ดี' in s[1] and 'ลูมิดูอารมณ์ดี' not in s[2] and 'ความลับ' not in s[1],s[1][-80:])
        w=await E("(()=>{const c=document.createElement('canvas');c.width=600;c.height=600;const og=g;g=c.getContext('2d');g.setTransform(5,0,0,5,300,520);let e='';try{SKN.lumina_g.back(500)}catch(x){e=String(x)}g=og;return[e,SKN.lumina.wing,SKN.lumina_g.wing]})()");T('goddess form: moon ring; the skin keeps its wings',w==['','shard','moon'],w)
        await E("(SQF=now(),me.x=me.tx=NPC.find(n=>n.k==='stor').x-40,me.y=me.ty=NPC.find(n=>n.k==='stor').y+30,0)");await A.wait_for_timeout(1700);await A.screenshot(path='/tmp/o/au/god.png')
      T('no errors',not e,e[:2]);await ctx.close()
    await b.close()
  print('PASS' if not bad else 'FAILED',ok,'/',ok+bad)
asyncio.run(m())
