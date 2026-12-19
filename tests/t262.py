# Rewrite of the core of lost tests t245 (skill miss), t250 (3-hit rhythm), t251 (touch joystick), t254 (skill mastery)
import asyncio
from playwright.async_api import async_playwright
exec(open('/tmp/t16.py').read().split('async def main')[0])
T=open('/tmp/t80.py').read();exec(T[T.find('async def page2'):T.find('async def main():')])
ok=[];bad=[]
def ck(c,m):(ok if c else bad).append(m);print(('PASS ' if c else 'FAIL ')+m)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':760},device_scale_factor=2,has_touch=True);await ctx.add_init_script(path='/tmp/fake3.js')
    await ctx.add_init_script("try{localStorage.setItem('lumina-lang','th');localStorage.setItem('lumina-joytip','1')}catch(e){}")
    A=await page2(ctx,errs,'A',sv('Tester','kn',60,'roomCB',[],1000,jlv=50))
    await A.wait_for_timeout(2500);E=A.evaluate
    await E("()=>{__g.me.tut=0;__g.me.god=1}")
    # --- t245: skill miss formulas + pd miss
    r=await E("()=>[__g.hitCh({hit:0},{lv:200}),__g.hitCh({hit:500},{lv:1}),__g.skCh({hit:0},{lv:200}),__g.skCh({hit:500},{lv:1}),__g.skCh({hit:50},{lv:50})]")
    ck(r==[8,98,60,100,68],'hit chance clamps: basic 8–98, skill 60–100 '+str(r))
    r=await E("""()=>{const me=__g.me,M=__g.mobs;let m=null;for(const x of M.values())if(!__g.MT[x.t].boss){m=x;break}
      let miss=0,n=400;const D=__g.der(me),T=__g.MT[m.t],lv0=T.lv;T.lv=Math.round((98+D.hit-75)/1.6);const ch=__g.skCh(D,T);
      const hp=m.hp;for(let i=0;i<n;i++){m.msT=0;const v=__g.pd(m,100);if(!(v>0))miss++;}m.hp=hp;T.lv=lv0;return [ch,miss/n]}""")
    ck(r[0]<80 and abs((100-r[0])/100-r[1])<.08,'pd miss rate matches skCh (chance %d, miss %.2f)'%(r[0],r[1]))
    # --- t250: 3-hit rhythm
    r=await E("""()=>{const me=__g.me,m={id:'x1'},m2={id:'x2'},D={delay:500};me.h3=null;const a=[];for(let i=0;i<4;i++)a.push(__g.h3Step(m,D));
      a.push(__g.h3Step(m2,D));me.h3.t-=1400;a.push(__g.h3Step(m2,D));return [a,__g.H3P.sword,__g.H3P.dagger,__g.H3P.katar]}""")
    ck(r[0]==[1,2,3,1,1,1],'3-hit cycle, reset on new target and after a pause '+str(r[0]))
    ck(r[1:]==[120,105,90],'hit-3 power sword/dagger/katar '+str(r[1:]))
    r=await E("()=>{const me=__g.me;me.h3={n:2,t:__g.now(),tg:'x'};try{__g.begin('bash',null)}catch(e){}return me.h3}")
    ck(r is None,'using a skill resets the chain')
    r=await E("""()=>{const o=Object.assign({},__g.me,{id:'rem',name:'rem'});const out=[];for(let w=1;w<=6;w++){try{__g.h3Play(100,100,160,100,500,w<<2,o);out.push(o.h3P.k)}catch(e){out.push('ERR '+e.message)}}return out}""")
    ck(r==['sword','bow','dagger','mace','katar','staff'],'remote hit-3 plays for all 6 weapons '+str(r))
    # --- t251: touch joystick
    r=await E("""()=>new Promise(res=>{const me=__g.me,c=__g.main.canvas||document.querySelector('canvas');me.at=0;const x0=me.x,y0=me.y,b=c.getBoundingClientRect(),cx=b.left+b.width/2,cy=b.top+b.height*.7;
      const ev=(t,x,y)=>c.dispatchEvent(new PointerEvent(t,{pointerId:7,pointerType:'touch',clientX:x,clientY:y,bubbles:true,isPrimary:true}));
      ev('pointerdown',cx,cy);let i=0;const iv=setInterval(()=>{i++;ev('pointermove',cx+Math.min(60,i*6),cy);if(i>12){clearInterval(iv);
        setTimeout(()=>{const on=!!(__g.JS&&__g.JS.on),ring=getComputedStyle(document.getElementById('joyR')).display,dx=me.x-x0;
          window.dispatchEvent(new PointerEvent('pointerup',{pointerId:7,pointerType:'touch',bubbles:true}));
          setTimeout(()=>res([on,ring,Math.round(dx),__g.JS,Math.round(Math.hypot(me.tx-me.x,me.ty-me.y))]),150)},700)}},16)})""")
    ck(r[0] and r[1]!='none','drag turns the joystick on and shows the ring '+str(r[:2]))
    ck(r[2]>30,'hero walks right while dragging (dx %d)'%r[2])
    ck(r[3] is None and r[4]<40,'release stops the hero '+str(r[3:]))
    r=await E("""()=>{const me=__g.me,c=document.querySelector('canvas'),x0=me.x;c.dispatchEvent(new PointerEvent('pointerdown',{pointerId:9,pointerType:'mouse',clientX:100,clientY:500,bubbles:true}));
      const j=__g.JS;window.dispatchEvent(new PointerEvent('pointerup',{pointerId:9,pointerType:'mouse',bubbles:true}));return j}""")
    ck(r is None,'mouse does not start the joystick')
    # --- t254: skill mastery
    r=await E("""()=>{const me=__g.me,S=__g.SKL;const id=Object.keys(S).find(k=>!S[k].pas&&!S[k].free&&k!=='basic'&&S[k].max>1);
      me.sk[id]=S[id].max;me.skm={};const k0=__g.skmK(id);me.skm[id]=5;const k5=__g.skmK(id);const notMax=Object.keys(S).find(k=>!S[k].pas&&!S[k].free&&k!=='basic'&&S[k].max>1&&k!==id);
      const ok1=__g.skmOk(S[id],id,me.sk),ok2=__g.skmOk(S[notMax],notMax,{[notMax]:1});return [id,k0,Math.round(k5*100)/100,ok1,ok2]}""")
    ck(r[1]==1 and r[2]==1.1 and r[3] and not r[4],'mastery: only maxed skills, +2%/rank damage '+str(r))
    r=await E("""()=>{const me=__g.me,s=__g.ser();s.skm={[%r]:9,fake:3};const t=JSON.parse(JSON.stringify(s));t.gm=0;const ns=window.__nosane;window.__nosane=0;try{__g.saneSave(t)}catch(e){return "ERR "+e.message}finally{window.__nosane=ns}return t.skm}"""%r[0])
    print('sanitised skm',r)
    ck(isinstance(r,dict) and 'fake' not in r and all(v<=5 for v in r.values()),'save check drops unknown skills and caps rank at 5 '+str(r))
    ck(not errs,'page errors: %d %s'%(len(errs),errs[:2]))
    await b.close()
  print('pass %d/%d'%(len(ok),len(ok)+len(bad)))
asyncio.run(main())
