# v0.99663 the hunt board: every notice inside the board, same edges, nothing cut, buttons on one line, whole beasts, all states work
import sys;sys.path.insert(0,'/tmp')
from h import *
ok=bad=0
def T(n,c,x=''):
    global ok,bad
    ok+=bool(c);bad+=not c;print('ok ' if c else 'BAD',n,'' if c else x)
GEO="""()=>{const w=document.querySelector('.hbw').getBoundingClientRect(),C=[...document.querySelectorAll('.hbc')],o=[];const X=C.map(c=>c.getBoundingClientRect());X.forEach((r,i)=>{if(r.left<w.left+5||r.right>w.right-5)o.push('out '+i);if(Math.abs(r.left-X[0].left)>1||Math.abs(r.width-X[0].width)>1)o.push('edge '+i)});
 C.forEach((c,i)=>{const R=c.getBoundingClientRect();for(const e of c.querySelectorAll('.hbt b,.hbt span,.hbn,.hbm,.hbr span,button,.hbp')){const r=e.getBoundingClientRect();if(r.left<R.left||r.right>R.right-4||r.bottom>R.bottom||e.scrollWidth>e.clientWidth+1&&e.tagName!=='SPAN')o.push(i+e.className+e.tagName)}for(const b of c.querySelectorAll('button')){const q=document.createRange();q.selectNodeContents(b);const H=q.getBoundingClientRect().height;if(H>40)o.push('button wraps '+H);const z=b.getBoundingClientRect();for(const s of c.querySelectorAll('.hbr span')){const q=document.createRange();q.selectNodeContents(s);if(q.getBoundingClientRect().right>z.left-2)o.push('reward under button')}}const S=c.querySelector('.hbs');if(S&&S.getBoundingClientRect().right>c.querySelector('.hbx').getBoundingClientRect().left+4)o.push('stamp on the name');const m=c.querySelector('img');if(!m.naturalWidth)o.push('no picture')});
 const s=document.querySelector('.hbch').getBoundingClientRect();if(s.right>innerWidth||s.left<0)o.push('chest');return o}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[]
    for lang,loc in(('th','th-TH'),('en','en-US')):
      for wd in(320,360,430,900):
        ctx=await b.new_context(viewport={'width':wd,'height':780},device_scale_factor=2,locale=loc);A=await page(ctx,e,'x',sv('Joh','kn',120,'main',[],90000,50));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q)
        await E("(me.tut=9,me.god=1,setInterval(()=>mobs.clear(),30),0)");L=[]
        # the longest names there are
        await E("""((()=>{hbToday();const f=(L,n)=>L.slice().sort((a,b)=>(b.T.n.length+MAPS[b.map].n.length)-(a.T.n.length+MAPS[a.map].n.length))[n];const S=hbSpawn(),M=hbMinis();[[f(S,0),'n'],[f(S,1),'h'],[f(M,0),'b']].forEach(([o,ty],i)=>me.hb.b[i]={ty,t:o.i,n:o.T.n,map:o.map,need:HB_TY[ty].need,have:0,cl:0});const n=NPC.find(n=>n.k==='quest');me.x=me.tx=n.x;me.y=me.ty=n.y+40;openNpc(n);qTab='h';hbUI(n)})(),0)""");await A.wait_for_timeout(500);await A.wait_for_function("()=>!document.querySelector('#dB [data-wmp]')&&[...document.querySelectorAll('.hbp img')].every(i=>i.complete)",timeout=6000);r=await A.evaluate(GEO);T(f'{lang} {wd} longest names',not r,r)
        if wd==360:await A.evaluate("()=>document.querySelectorAll('#toast,.toast').forEach(t=>t.style.visibility='hidden')");await A.screenshot(path=f'/tmp/o/hb_{lang}_long.png')
        await E("(me.hb=null,hbToday(),hbUI(NPC.find(n=>n.k==='quest')),0)");await A.wait_for_timeout(300);await A.wait_for_function("()=>!document.querySelector('#dB [data-wmp]')&&[...document.querySelectorAll('.hbp img')].every(i=>i.complete)",timeout=6000);r=await A.evaluate(GEO);T(f'{lang} {wd} today',not r,r)
        if wd in(360,900):await A.screenshot(path=f'/tmp/o/hb_{lang}_{wd}.png')
        if wd==360:
            await E("(me.hb.b[0].have=23,me.hb.b[1].have=30,me.hb.b[2].have=2,hbUI(NPC.find(n=>n.k==='quest')),0)");z=await E("me.z");await A.click('[data-hbdo="1"]');await A.wait_for_timeout(300);T(lang+' hand in',await E("me.hb.b[1].cl")==1 and await E("me.z")>z);await A.evaluate("()=>document.querySelectorAll('#toast,.toast').forEach(t=>t.style.visibility='hidden')");await A.screenshot(path=f'/tmp/o/hb_{lang}_mid.png')
            await A.wait_for_function("()=>!document.querySelector('#dB [data-wmp]')&&[...document.querySelectorAll('.hbp img')].every(i=>i.complete)",timeout=6000);r=await A.evaluate(GEO);T(lang+' half done keeps its shape',not r,r)
            await A.wait_for_timeout(50);o=await E("me.hb.b[0].t");await A.click('[data-hbrr="0"]');await A.wait_for_timeout(300);T(lang+' swap',await E("me.hb.b[0].t")!=o and await E("me.hb.rr")==1)
            await E("(me.hb.b.forEach(x=>{x.have=x.need}),hbUI(NPC.find(n=>n.k==='quest')),0)")
            for i in(0,2):await A.click(f'[data-hbdo="{i}"]');await A.wait_for_timeout(200)
            await A.click('[data-hbchest]');await A.wait_for_timeout(300);T(lang+' chest opens',await E("me.hb.ch")==1 and await E("me.hbw")==1 and await E("invCount('acoin')")==60);await A.evaluate("()=>document.querySelectorAll('#toast,.toast').forEach(t=>t.style.visibility='hidden')");await A.screenshot(path=f'/tmp/o/hb_{lang}_done.png')
            if lang=='en':t=await A.evaluate("()=>document.querySelector('.hbw').parentElement.innerText");T('English has no Thai left',not any('\u0e00'<=c<='\u0e7f' for c in t),t)
            else:
              r=await E("""(()=>{const bad=[];for(const o of hbSpawn().concat(hbMinis())){if(!hbPic(o.i))bad.push(o.T.n)}return bad})()""");T('every beast that can be hunted has a picture',not r,r)
              r=await A.evaluate("""async()=>{const P=__g['(HBPIC)'],bad=[];for(const k in P){const m=new Image();m.src=P[k];await m.decode();const c=document.createElement('canvas');c.width=m.width;c.height=m.height;const x=c.getContext('2d');x.drawImage(m,0,0);const d=x.getImageData(0,0,m.width,m.height).data;let n=0;for(let i=0;i<m.width;i++)for(const y of[0,m.height-1])if(d[(y*m.width+i)*4+3]>200)n++;for(let y=0;y<m.height;y++)for(const i of[0,m.width-1])if(d[(y*m.width+i)*4+3]>200)n++;if(n>6)bad.push([k,n,m.width,m.height])}return bad}""");T('no beast is cut at the edge of its picture',not r,r)
              h=[];
        await ctx.close()
    T('no page errors',not e,e[:2]);print(f'{ok}/{ok+bad}');await b.close()
asyncio.run(main())
