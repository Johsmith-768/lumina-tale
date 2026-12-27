# v0.9.967 hotbar: no label, SP line or picture is cut on narrow and wide phones, Thai and English (arg = picture)
import asyncio,sys
sys.path.insert(0,'/tmp')
from h import page,sv
from playwright.async_api import async_playwright
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[];ok=0;n=0
    for lang in('th','en'):
      ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=3,is_mobile=True,has_touch=True,locale='th-TH');await ctx.add_init_script("localStorage.setItem('lumina-lang','%s')"%lang);await ctx.add_init_script(path='/tmp/fake3.js')
      A=await page(ctx,errs,'A',sv('กระบี่ไร้เงา','kn',90,'main',[],100));E=A.evaluate
      ids=await E("()=>{const G=__g,m=G.me;const s=Object.keys(G.SKL).filter(k=>!G.SKL[k].pas);s.forEach(k=>{m.sk[k]=5});return{s,b:Object.keys(G.BAC).map(k=>'a:'+k)}}")
      al=ids['s']+['i:red','i:orange']+ids['b']
      for w,hh in((320,600),(360,648),(390,844),(412,780),(768,900)):
        await A.set_viewport_size({'width':w,'height':hh});await A.wait_for_timeout(250);bad=[];seen=0
        for i in range(0,len(al),8):
          r=await E("""h=>{const G=__g,m=G.me,o=G.hotOk;G.hotOk=()=>true;try{m.hpg=0;m.hot=m.hot.map((_,i)=>h[i]||'');G.renderBar()}finally{G.hotOk=o}const out=[];const B=[...document.querySelectorAll('#hotrow button')].map(q=>q.getBoundingClientRect());for(let i=0;i<B.length;i++){for(let j=0;j<i;j++){const a=B[i],b=B[j];if(Math.hypot((a.left+a.right-b.left-b.right)/2,(a.top+a.bottom-b.top-b.bottom)/2)<(a.width+b.width)/2-1)out.push(['overlap',i,j])}if(B[i].right>innerWidth||B[i].left<0||B[i].bottom>innerHeight)out.push(['off screen',i])}for(const q of document.querySelectorAll('#slotrow .sq.skl'))if(!q.querySelector('.ski'))out.push(['no sign',q.dataset.sk]);for(const q of document.querySelectorAll('#slotrow .sq:not(.emp)')){const R=q.getBoundingClientRect();for(const e of q.querySelectorAll('small,b.sn,img,.bai')){if(!e.getClientRects().length)continue;const g=document.createRange();g.selectNodeContents(e);const c=e.tagName==='IMG'||!e.textContent?e.getBoundingClientRect():g.getBoundingClientRect(),x=e.matches('b.sn')?e.getBoundingClientRect():c;if(x.bottom>innerHeight||x.top<R.top||(e.tagName==='SMALL'&&(x.left<R.left-1||x.right>R.right+1)))out.push([q.getAttribute('aria-label'),e.tagName,Math.round(x.bottom-R.bottom),Math.round(R.left-x.left)])}}return[out,document.querySelectorAll('#slotrow .sq:not(.emp)').length]}""",al[i:i+8]);bad+=r[0];seen+=r[1]
        n+=1;ok+=not bad;print('FAIL' if bad else 'OK ',lang,w,'buttons',seen,bad[:6])
        if w==360 and lang=='th' and len(sys.argv)>1:
          await E("()=>{const G=__g,m=G.me,h=['jyb','i:red','a:atk','a:pick','a:tgt','bash','prov','endu'],o=G.hotOk;m.hot=m.hot.map((_,i)=>h[i]||'');G.renderBar()}");await A.wait_for_timeout(400);await A.screenshot(path=sys.argv[1])
      await ctx.close()
    n+=1;ok+=not errs;print('errors',errs[:2]);print(f'{ok}/{n}');await b.close()
asyncio.run(m())
