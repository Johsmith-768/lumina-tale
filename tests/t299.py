# v0.9.938 จอมยุทธ: job change, stacks, speed cap, skills, parry, skins, save, second player, sheet of looks/moves.
import asyncio,sys,json,base64
sys.path.insert(0,'/tmp')
from h import page,sv
from playwright.async_api import async_playwright
SHEET=r"""()=>{const c=document.createElement('canvas');c.width=1800;c.height=1400;const x=c.getContext('2d');x.fillStyle='#86b873';x.fillRect(0,0,1800,1400);const bad=[];const D=(o,t,X,Y,S)=>{x.save();x.setTransform(S,0,0,S,X,Y);try{window.__d(x,'jy',o,t)}catch(e){bad.push(e.message)}x.restore()};const B={f:1,wk:0,mv:false,atkA:-1e9,x:0,y:0,hair:'#262433',hs:7,wt:'sword',name:'q'};
 ['','jB2','jC2'].forEach((k,i)=>{D({...B,skn:k},700,150+i*600,330,4.4);D({...B,skn:k,mv:true,wk:1.2,hs:i},700,360+i*600,330,4.4);D({...B,skn:k,hs:3,hair:'#c86b2a',wr:10},700,560+i*600,330,3)});
 ['s0','s1','s2'].forEach((m,i)=>{for(let j=0;j<3;j++){const at=m==='s1'?97*21:97*20,o={...B,atkA:at,skn:['','jB2','jC2'][i]};if(m==='s2')o.h3P={k:'sword',t:at};D(o,at+[30,110,220][j],90+i*600+j*190,660,4)}});
 [['jyb',300],['jyd',120],['jyg',220],['jyp',300],['jyp',560]].forEach(([k,d],i)=>D({...B,jyA:{k,t:5000}},5000+d,150+i*340,1000,4.4));
 [{hv:'straw'},{ws:'lu_sword'},{ws:'tsword',two:1},{we:'f'},{ey:'aw'},{sit:true},{dead:true}].forEach((e,i)=>D({...B,...e},900,130+i*250,1350,4));return{u:c.toDataURL(),bad}}"""
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[];ok=0;n=0
    ctx=await b.new_context(viewport={'width':390,'height':780},locale='th-TH',device_scale_factor=2);await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
    def chk(c,msg):
      nonlocal ok,n;n+=1;ok+=bool(c);print('OK ' if c else 'FAIL',msg)
    A=await page(ctx,errs,'A',sv('มะลิ','sw',70,'hx',[],9999));EA=lambda s:A.evaluate("s=>__g['(('+s+'))']",s);W=A.wait_for_timeout
    await W(1500);await EA("(window.__d=(x,k,o,t)=>{const s=g;g=x;try{drawChar0(k,o,t)}finally{g=s}},gUser=true,me.tut=9,window.__duskT=0,0)")
    r=await A.evaluate(SHEET);open('/tmp/t299_sheet.png','wb').write(base64.b64decode(r['u'].split(',')[1]));chk(not r['bad'],'all looks, poses and gear draw %s'%r['bad'][:2])
    # ---- job change through the job master
    await EA("(me.jlv=41,me.skp=0,me.st={str:60,agi:40,vit:30,int:1,dex:30,luk:1},me.eq.weapon=null,addItem('guard',1)&&equip(me.inv.find(x=>x.id==='guard')),jobUI(NPC.find(n=>n.k==='job')),0)");t=await A.inner_text('#dB');chk('จอมยุทธ' in t and 'อัศวิน' in t and 'เทมพลาร์' in t,'job master offers knight and swordmaster');await W(200);await A.screenshot(path='/tmp/t299_job.png')
    await EA("(jobConfirm('jy'),0)");await W(400);t=await A.inner_text('#dB');chk('ก้าวเงาวายุ' in t,'preview lists the skills');await A.screenshot(path='/tmp/t299_conf.png')
    chk(await EA("(()=>{changeJob('jy');return me.c==='jy'&&!me.eq.shield&&jyOk(me)&&me.jlv===1})()"),'became a swordmaster: shield off, sword in hand');await EA("(closeDlg(),0)")
    await EA("(jobUI(NPC.find(n=>n.k==='job')),0)");t=await A.inner_text('#dB');chk('0/100' in t and 'ปรมาจารย์กระบี่' in t,'job master shows the outfit progress');await A.screenshot(path='/tmp/t299_job2.png');await EA("(closeDlg(),0)")
    # ---- numbers
    d0=await EA("(me.jyS=0,der(me).delay)");await EA("(me.sk.jym=10,0)");a=await EA("[der(me).delay,der(me).atk,der(me).flee]");await EA("(me.jyS=10,me.jyT=now()+9e5,0)");b2=await EA("[der(me).delay,der(me).atk]");chk(d0>300 and abs(b2[0]/a[0]-.7)<.01 and b2[1]==a[1],f'below the cap stacks are speed {a} {b2}')
    await EA("(me.st.agi=95,me.jyS=0,0)");a=await EA("[der(me).delay,der(me).atk]");await EA("(me.jyS=10,me.jyT=now()+9e5,0)");b2=await EA("[der(me).delay,der(me).atk]");chk(a[0]==250 and b2[0]==250 and abs(b2[1]/a[1]-1.2)<.01,f'at the cap stacks are damage {a} {b2}')
    await EA("(me.st.agi=66,me.jyS=0,0)");await EA("(me.jyT=now()+9e5,0)");L=[await EA(f"(me.jyS={k},der(me).atk/der(me).delay)") for k in range(11)];chk(all(y>=x*.999 for x,y in zip(L,L[1:])),'every stack helps or is neutral')
    chk(await EA("(()=>{const u=addItem('guard',1);me.eq.shield=u.u;me.jyS=5;const a=der(me).atk;jyTick(now());const z=me.jyS;me.eq.shield=null;return z===0&&der(me).atk>a})()"),'a shield switches it off');chk(await EA("(()=>{const o=Object.assign({},me,{c:'kn',jyS:10,_eb:null});return jyDer(o,900)===null})()"),'other jobs are not touched')
    # ---- a target to hit
    await EA("(me.st.agi=40,warp('forest',900,1500),0)");await W(1800);SP="(()=>{for(const k of[...mobs.keys()])mobs.delete(k);const m=spawnMob(MT.findIndex(T=>!T.boss&&T.lv>=20&&T.lv<40&&!T.mg),me.x+130,me.y,-1);const q=m||[...mobs.values()].pop();q.hp=q.mhp=9e6;q.fz=now()+9e6;q.st=2;me.at=0;me.jyS=0;me.jyC=0;me.sp=9999;window.__m=q.id;return q.id})()"
    chk(await EA(SP)>0,'target placed');await EA("(me.sk.jyb=10,me.sk.jyd=10,me.sk.jyp=10,me.sk.jyg=10,me.lv=99,0)")
    chk(await EA("(()=>{for(let i=0;i<40&&me.jyS<3;i++){me.jyS=me.jyS|0;basic(mobs.get(window.__m))}return me.jyS})()")==3,'normal hits build stacks');chk(await EA("(()=>{buffMe('jyb',10,20000);const s=me.jyS=2;for(let i=0;i<40&&me.jyS===s;i++)basic(mobs.get(window.__m));return me.jyS})()")==4,'two per hit with the buff')
    await EA("(delete me.buffs.jyb,me.at=0,[...mobs.keys()].forEach(k=>mobs.delete(k)),window.__sp=setInterval(()=>{for(const k of[...mobs.keys()])mobs.delete(k);me.at=0},20),me.jyS=6,me.jyT=now(),0)");await W(2600);s1=await EA("me.jyS");await W(1300);s2=await EA("me.jyS");await W(2500);s3=await EA("me.jyS");await EA("(clearInterval(window.__sp),0)");chk(s1==6 and 0<s2<6 and s3==0,f'stacks fade after 3 s {s1,s2,s3}')
    chk(await EA("(()=>{me.jyS=8;me.sts={stun:now()+500};jyTick(now());const z=me.jyS;me.sts={};return z})()")==0,'a stun clears them')
    # dash
    await EA(SP);p0=await EA("[me.x,mobs.get(window.__m).rx,mobs.get(window.__m).hp,me.sp]");await EA("(me.sk.jyd=10,me.at=window.__m,useSk('jyd'),0)");await W(60);await A.screenshot(path='/tmp/t299_dash0.png');await W(110);await A.screenshot(path='/tmp/t299_dash.png');await W(150);p1=await EA("[me.x,me.jyS,mobs.get(window.__m).hp,(me.jyDg||0)>now(),me.sp]");chk(p1[0]>p0[1]+20 and p1[1]>=5 and p1[2]<p0[2],f'dash goes through, +5, damage {p0} {p1}')
    chk(await EA("(()=>{me.jyDg=now()+300;const h=me.hp;hurtMe(500,MT[3],null);const ok=me.hp===h;me.jyDg=0;me.jyS=0;hurtMe(5,MT[3],null);return ok&&me.hp<h})()"),'dodges during the dash only');s=await EA("me.jyC>now()");await W(500);x=await EA("me.x");await EA("(me.acd=0,useSk('jyd'),0)");await W(400);chk(s and abs(await EA("me.x")-x)<60,'4 s before the next dash')
    # ultimate
    chk(await EA("(()=>{me.jyS=3;return jyReq('jyp')})()") is False,'ultimate needs 4 stacks');await EA(SP);await EA("(me.jyS=10,me.jyT=now(),me.at=window.__m,me.acd=0,useSk('jyp'),0)")
    for i,w in enumerate([420,230,260,200]):
      await W(w);await A.screenshot(path=f'/tmp/t299_ult{i}.png')
    r=await EA("[9e6-mobs.get(window.__m).hp,me.jyu,pd(mobs.get(window.__m),1500)]");chk(.6<r[0]/r[2]<1.9 and r[1]==1,f'ultimate about 1500% {r}')
    # parry
    r=await EA("(()=>{me.sts={};me.hp=9999;me.lfInv=0;let k=0;const m=mobs.get(window.__m);me.x=m.rx-60;for(let i=0;i<4000;i++){me.jyS=10;me.jyGt=now()+9e5;if(jyGuard(MT[m.t],m))k++}let z=0;for(let i=0;i<500;i++){me.jyS=9;if(jyGuard(MT[m.t],m))z++}me.jyGt=0;return[k/4000,z]})()");chk(.12<r[0]<.18 and r[1]==0,f'parry 15% only at full stacks {r}')
    await EA("(()=>{me.jyS=10;me.jyT=now();const m=mobs.get(window.__m);for(let i=0;i<200;i++)if(jyGuard(MT[m.t],m))break})()");await W(150);await A.screenshot(path='/tmp/t299_parry.png')
    await EA("(me.sts={},me.at=window.__m,me.jyS=10,me.acd=0,useSk('jyb'),0)");await W(260);await A.screenshot(path='/tmp/t299_buff.png');await W(1500);await A.screenshot(path='/tmp/t299_fight.png');chk(await EA("me.jyS")>=4 and await EA("act(me,'jyb')")==10,'fighting keeps the rhythm')
    # skins
    await EA("(me.at=0,jyAsani(),0)");chk(await EA("invCount('sk_jyb')")==1,'crimson outfit for beating the storm hunter');await EA("(jyAsani(),0)");chk(await EA("invCount('sk_jyb')")==1,'only once');await EA("(me.jyu=99,jyFull(),0)");chk(await EA("invCount('sk_jyc')")==1,'jade outfit at 100')
    chk(await EA("(()=>{equip(me.inv.find(x=>x.id==='sk_jyb'));const a=sknOf(me)==='jB2'&&jyCol()===1;return a&&!canJob(IT.sk_jyb,'kn')&&canJob(IT.sk_jyb,'jy')})()"),'skin worn, for this job only');chk(await EA("(()=>{save(true);const o=ser();return o.jyu===100&&o.c==='jy'&&o.jyS===undefined})()"),'saved')
    # second player
    B=await page(ctx,errs,'B',sv('บี','kn',70,'hx',[],100));EB=lambda s:B.evaluate("s=>__g['(('+s+'))']",s);await EB("(gUser=true,me.tut=9,window.__duskT=0,warp('forest',900,1500),0)");await B.wait_for_timeout(2500)
    await EA("(me.x=me.tx=1000,me.y=me.ty=1500,setInterval(()=>{me.jyS=8;me.jyT=now()},50),0)");await EB("(me.x=me.tx=1000,me.y=me.ty=1580,0)");await B.wait_for_timeout(1200);chk(await EB("[...others.values()].some(o=>o.p.jy>=4&&o.p.c==='jy'&&o.p.skn==='jB2')"),'others see 4 light swords and the outfit');await B.screenshot(path='/tmp/t299_b.png')
    await EA("(pushFx('jyp',me.x,me.y,me.x+130,me.y-20,5000,1|10<<3),0)");await B.wait_for_timeout(650);chk(await EB("[...others.values()].some(o=>o.jyA&&o.jyA.k==='jyp')"),'others see the ultimate');await B.screenshot(path='/tmp/t299_b2.png')
    chk(not errs,'no page errors %s'%errs[:2]);print(f'{ok}/{n}');await b.close()
asyncio.run(m())
