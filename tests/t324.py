# v0.9.963 Lunar Frames redrawn: every robot, view and skill draws without error, sprites cached and dropped, pilot = own look, timing, menu pictures, end animations, picture (arg shot).
import asyncio,sys,base64
sys.path.insert(0,'/tmp')
from h import page,sv
from playwright.async_api import async_playwright
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[];ok=0;n=0
    def chk(c,msg):
      nonlocal ok,n;n+=1;ok+=bool(c);print('OK ' if c else 'FAIL',msg)
    ctx=await b.new_context(viewport={'width':390,'height':780},locale='th-TH',device_scale_factor=2);await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,errs,'A',sv('มะลิ','kn',90,'kn',[],99999));EA=lambda s:A.evaluate("s=>__g['(('+s+'))']",s);W=A.wait_for_timeout;await W(1200)
    await EA("(gUser=true,me.tut=9,window.__duskT=0,setMap('field'),me.x=me.tx=1300,me.y=me.ty=2090,me.gm=1,me.god=1,0)");await W(900)
    r=await EA("(()=>{const bad=[],T=[];for(const k of LFK){MFC.clear();const go=(v,A,w)=>{const c0=document.createElement('canvas');c0.width=c0.height=640;const og=g,om=main;g=c0.getContext('2d');g.translate(320,520);g.scale(2,2);const t0=performance.now();try{if(v==='f'||v==='b'){LFW.mv=w?1:0;LFW.ph=w||0;(v==='f'?RBF:RBB)[k](1300);LFW.mv=0}else LFA[k](1300,A)}catch(e){bad.push(k+v+e)}T.push(performance.now()-t0);g=og;const d=c0.getContext('2d').getImageData(0,0,640,640).data;let n=0,ed=0;for(let i=3;i<d.length;i+=4)if(d[i]>60){n++;const q=(i-3)/4,x=q%640,y=q/640|0;if(x<2||x>637||y<2)ed++}if(n<9000||ed)bad.push([k,v,n,ed])};go('f');go('f',0,1.2);go('b');go('b',0,2);go('s',{});go('s',{mv:1,wk:2});go('s',{hit:.9});for(const i of[0,1,2])for(let q=0;q<12;q++)go('s',{atk:{i,p:(q+.5)/12}})}T.sort((a,b)=>a-b);return[bad,T[T.length>>1],T[T.length-1]]})()")
    chk(r[0]==[],'every robot, view and skill pose draws whole: %s'%r[0][:4]);print('straight draw ms median %.1f max %.1f'%(r[1],r[2]))
    r=await EA("(()=>{const o=[];for(const k of LFK){MFC.clear();const t0=performance.now();for(let i=0;i<12;i++)mfDraw(k,'s',1300,{mv:1,wk:i/12*6.2832+.01});const a=performance.now()-t0,t1=performance.now();for(let j=0;j<20;j++)for(let i=0;i<12;i++)mfDraw(k,'s',1300,{mv:1,wk:i/12*6.2832+.01});o.push([k,+(a/12).toFixed(1),+((performance.now()-t1)/240).toFixed(3),MFC.size,Math.round([...MFC.values()].reduce((a,S)=>a+S.c.width*S.c.height*4,0)/1e5)/10])}return o})()");print(r)
    chk(all(a[3]==12 and a[2]<.6 for a in r),'poses are cached, repeat draw is quick')
    r=await EA("(()=>{for(const k of LFK)for(const i of[0,1,2])for(let q=0;q<12;q++)mfDraw(k,'s',1300,{atk:{i,p:(q+.5)/12}});const n=MFC.size,mb=[...MFC.values()].reduce((a,S)=>a+S.c.width*S.c.height*4,0)/1e6;return[n,mb]})()");chk(r[0]<=100 and r[1]<60,'cache has a ceiling: %d sprites %.0f MB'%tuple(r))
    r=await EA("(()=>{const o=meOpts();mfPilot(o.c,o);const a=MFP,k1=MFPK,d=a.getContext('2d').getImageData(0,0,150,160).data;let n=0;for(let i=3;i<d.length;i+=4)if(d[i]>100)n++;mfPilot(o.c,Object.assign({},o,{hair:'#ff00ff'}));const other=MFP!==a&&MFPK!==k1;mfPilot(o.c,o);return[n,other,MFP===a]})()");chk(r[0]>4000 and r[1] and r[2],'the pilot is the player, another look gives another pilot %s'%r)
    # live: call each robot, use its skills on a monster
    SP="(()=>{for(const k of[...mobs.keys()])mobs.delete(k);const t=MT.findIndex(T=>T.n==='หมีป่า'),m=spawnMob(t,me.x+120,me.y,-1);m.hp=m.mhp=9e8;m.zz=1;me.at=m.id;return 1})()"
    from PIL import Image
    S=Image.new('RGB',(1560,2600))
    for j,k in enumerate(['knight','strider','rig','valk']):
      await EA("(me.x=me.tx=1300,me.y=me.ty=2090,(()=>{const S=lfS();S.own[LFK[%d]]=1;S.c=3;S.cd=0;lfMapAt='';me.hp=10;lfCall('%s')})(),0)"%(j,k));await W(300);on=await EA("lfOn()");await EA(SP);await W(1500);
      for i in range(3):
        await EA("(me.lfk.cd=[0,0,0],me.lfk.hp=me.lfk.mhp,(m=>{m.x=m.rx=me.x+120;m.y=m.ry=me.y;m.hp=9e8;me.at=m.id})([...mobs.values()].find(m=>m.zz)||spawnMob(MT.findIndex(T=>T.n==='หมีป่า'),me.x+120,me.y,-1)),lfSk(%d),0)"%i);await W([300,360,330][i]);
        if len(sys.argv)>1:
          await A.screenshot(path='/tmp/fr.png');im=Image.open('/tmp/fr.png').convert('RGB');w,h=im.size;S.paste(im.crop((0,int(h*.27),w,int(h*.27)+int(w*650/780*1.0))).resize((520,433)),(i*520,j*650//1*0+j*440))
        await W(700)
      if j==0:
        await W(3200);w0=await EA("MFC.size");r=await EA("(()=>{const o=[];const f=mfSpr;let n=0;for(let i=0;i<3;i++)for(let q=0;q<12;q++){const c=MFC.size;LFA.knight(1300,{atk:{i,p:(q+.5)/12}});n+=MFC.size-c}return n})()");chk(w0>=58 and r==0,'poses are ready before the first use (%s sprites, %s missing)'%(w0,r))
      st=await EA("[lfOn(),MFC.size]");await EA("(lfEnd('%s'),0)"%['time','boom','out','time'][j]);await W(1800);chk(on and st[0] and st[1]>3,'%s: called, three skills, left'%k)
    if len(sys.argv)>1:S.crop((0,0,1560,1760)).save('/home/claude/mock/mech_skills.png')
    await EA("(me.hp=99999,lfUI(),0)");await W(400);r=await EA("[...document.querySelectorAll('[data-lft]')].map(c=>{const d=c.getContext('2d').getImageData(0,0,140,150).data;let n=0;for(let i=3;i<d.length;i+=4)if(d[i]>60)n++;return n})");chk(len(r)==4 and min(r)>3000,'menu pictures %s'%r)
    if len(sys.argv)>1:await A.screenshot(path='/home/claude/mock/mech_menu.png')
    await EA("(closeDlg(),0)");chk(await EA("(MFU=now()-20000,1)")==1,'cache timer');await W(5600);chk(await EA("MFC.size")==0,'sprites are dropped after the robot has left')
    chk(not errs,'no page errors %s'%errs[:3]);await ctx.close();print(f'{ok}/{n}');await b.close()
asyncio.run(m())
