# v0.99654 six people of the village: clock places (same for everybody), way to the night place, home, waiting when spoken to, shop keeper wins the tap, tags not laid out anew, talk
import sys;sys.path.insert(0,'/tmp')
from h import *
ok=bad=0
def T(n,c,x=''):
    global ok,bad
    ok+=bool(c);bad+=not c;print('ok ' if c else 'BAD',n,'' if c else x)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[];ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=2,locale='th-TH');await ctx.add_init_script("window.__inM=3;window.__duskT=0")
    A=await page(ctx,e,'x',sv('คุณ','kn',60,'main',[],1000,50));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q);W=A.wait_for_timeout
    await E("(me.tut=9,me.god=1,setInterval(()=>mobs.clear(),30),0)");await W(6000)
    T('six by day',await E("NPC.filter(n=>n.fk).length")==6);T('no one leaves the lanes by more than a shop front: no jump over 9 units a second apart',await E("(()=>{let m=0;for(const k in FOKP)for(let s=0;s<1199;s++){const a=fokPlan(k,s),b=fokPlan(k,s+1);if(a[2]&&b[2])m=Math.max(m,Math.hypot(a[0]-b[0],a[1]-b[1]))}return m})()")<110)
    r=await E("(()=>{const o=[];for(const k in FOKP)for(const s of[899.9,1199.9,0]){const a=fokPlan(k,s),b=fokPlan(k,(s+.2)%1200);o.push([k,s,Math.round(Math.hypot(a[0]-b[0],a[1]-b[1]))])}return o})()");T('seams: nobody vanishes at dawn; at dusk at most a walk back',all(x[2]<40 for x in r if x[1]!=899.9),r);print('   at dusk',[x for x in r if x[1]==899.9])
    # all walk smoothly
    await E("(me.x=me.tx=1480,me.y=me.ty=1960,0)")
    r=await A.evaluate("s=>__g[s]","(async()=>{const L={};let p={},m=0;for(let i=0;i<120;i++){await new Promise(r=>requestAnimationFrame(r));for(const n of NPC)if(n.fk){const q=p[n.fk];if(q)m=Math.max(m,Math.hypot(q[0]-n.x,q[1]-n.y));p[n.fk]=[n.x,n.y]}}return m})()");T('no step over 12 units in a frame',r<12,r)
    await A.evaluate("()=>{window.__inM=14.99}");await W(600);await A.evaluate("()=>{const a=performance.now();window.__tk=setInterval(()=>{window.__inM=15+(performance.now()-a)/60000},50)}");await W(1500)
    r=await A.evaluate("s=>__g[s]","(async()=>{let p={},m=0;for(let i=0;i<200;i++){await new Promise(r=>requestAnimationFrame(r));for(const n of NPC)if(n.fk){const q=p[n.fk];if(q)m=Math.max(m,Math.hypot(q[0]-n.x,q[1]-n.y));p[n.fk]=[n.x,n.y]}}return m})()");T('evening walk: smooth too',r<14,r);await A.screenshot(path='/tmp/o/t448a.png')
    await A.evaluate("()=>{clearInterval(window.__tk);window.__inM=17;window.__duskT=1}");await W(5000);T('night: the children are at home',await E("NPC.filter(n=>n.fk).map(n=>n.fk).sort().join('')")=='FGMS');T('granny sits',await E("FOKP.G.o.sit")==1)
    await E("(me.x=me.tx=1300,me.y=me.ty=1440,0)");await W(1500);await A.screenshot(path='/tmp/o/t448b.png');await E("(me.x=me.tx=1502,me.y=me.ty=1860,0)");await W(1200);await A.screenshot(path='/tmp/o/t448c.png')
    await A.evaluate("()=>{window.__inM=3;window.__duskT=0}");await W(4000);T('day: all six again',await E("NPC.filter(n=>n.fk).length")==6)
    # talk, waiting, tap order
    for k in 'FBLGMS':
        r=await E(f"(()=>{{const n=FOKP.{k}.o;me.x=me.tx=n.x;me.y=me.ty=n.y+40;openNpc(n);const a=$('#dlg').innerText.length>10&&!$('#dlg').hidden;return a}})()");T('talks: '+k,r)
        if k=='M':
            x=await E("[FOKP.M.o.x,FOKP.M.o.y].join()");await A.evaluate("()=>{window.__inM=3.3}");await W(900);T('he waits while we talk',await E("[FOKP.M.o.x,FOKP.M.o.y].join()")==x);t=await A.inner_text('#dlg');await A.screenshot(path='/tmp/o/t448d.png');await A.click('[data-fkq]');await W(250);T('another line',await A.inner_text('#dlg')!=t)
        await E("(closeDlg(),0)")
    r=await E("(()=>{const s=NPC.find(n=>n.k==='stor'),f=FOKP.M.o,x=f.x,y=f.y;f.x=s.x;f.y=s.y+4;const p={x:s.x,y:s.y-24};let w=null;for(const n of NPCS)if(!n.fk&&dist(p.x,p.y,n.x,n.y-26)<34){w=n.k;break}const h=fokHit(p);f.x=x;f.y=y;return[w,!!h]})()");T('a keeper under the finger wins',r==['stor',True],r)
    r=await E("(()=>{cvPlaces();const a=CVW.lk;FOKP.M.o.x+=50;cvPlaces();return a===CVW.lk})()");T('tags are not laid out anew when they walk',r)
    await E("(setMap('forest'),0)");await W(800);T('not in the forest',await E("NPCS.filter(n=>n.fk).length")==0);await E("(setMap('field'),me.x=me.tx=1600,me.y=me.ty=1720,0)");await W(1500)
    T('draw errors none',await E("ERRL.length")==0,await E("JSON.stringify(ERRL).slice(0,500)"));T('no page errors',not e,e[:2]);print(f'{ok}/{ok+bad}');await b.close()
asyncio.run(main())
