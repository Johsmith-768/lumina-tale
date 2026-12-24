# v0.9.940 ปรมาจารย์กระบี่: job change, 15 stacks, flying swords, line dash, giant sword, cooldowns, grown skins, silver hair, second player, looks sheet.
import asyncio,sys,json,base64
sys.path.insert(0,'/tmp')
from h import page,sv
from playwright.async_api import async_playwright
SHEET=r"""()=>{const c=document.createElement('canvas');c.width=1800;c.height=1420;const x=c.getContext('2d');x.fillStyle='#86b873';x.fillRect(0,0,1800,1420);const bad=[];const D=(o,t,X,Y,S)=>{x.save();x.setTransform(S,0,0,S,X,Y);try{window.__d(x,'jm',o,t)}catch(e){bad.push(e.message)}x.restore()};const B={f:1,wk:0,mv:false,atkA:-1e9,x:0,y:0,hair:'#262433',hs:7,wt:'sword',name:'q',jh:0};
 ['','jB3','jC3'].forEach((k,i)=>{D({...B,skn:k},700,150+i*600,360,4.4);D({...B,skn:k,mv:true,wk:1.2,hs:i,jh:1},700,370+i*600,360,4.4);D({...B,skn:k,hs:3,hair:'#c86b2a',jh:1,wr:10},700,560+i*600,360,2.8)});
 ['s0','s1','s2'].forEach((m,i)=>{for(let j=0;j<3;j++){const at=m==='s1'?97*21:97*20,o={...B,atkA:at,skn:['','jB3','jC3'][i]};if(m==='s2')o.h3P={k:'sword',t:at};D(o,at+[30,110,220][j],90+i*600+j*190,690,4)}});
 [['jmf',340],['jmd',100],['jmd',560],['jmu',500],['jmu',820]].forEach(([k,d],i)=>D({...B,jyA:{k,t:5000}},5000+d,150+i*340,1040,4.2));
 const w=Object.keys(__g['WEV'])[0],hv=__g['HVS'][2];[{hv},{ws:'lu_sword'},{we:'f'},{ey:w},{skn:'jC3',ey:w},{sit:true},{dead:true}].forEach((e,i)=>D({...B,...e},900,130+i*250,1370,4));return{u:c.toDataURL(),bad}}"""
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[];ok=0;n=0
    ctx=await b.new_context(viewport={'width':390,'height':780},locale='th-TH',device_scale_factor=2);await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
    def chk(c,msg):
      nonlocal ok,n;n+=1;ok+=bool(c);print('OK ' if c else 'FAIL',msg)
    A=await page(ctx,errs,'A',sv('มะลิ','jy',99,'hx',[],9999,50,{'basic':9,'aid':1,'jym':10,'jyb':10,'jyd':10,'jyg':10,'jyp':10}));EA=lambda s:A.evaluate("s=>__g['(('+s+'))']",s);W=A.wait_for_timeout
    await W(1500);chk(await EA("me.c==='jy'&&me.lv===99"),'swordmaster save loads');await EA("(window.__d=(x,k,o,t)=>{const s=g;g=x;try{drawChar(k,o,t)}finally{g=s}},gUser=true,me.tut=9,window.__duskT=0,equip(addItem('sword',1)),0)")
    r=await A.evaluate(SHEET);open('/tmp/t301_sheet.png','wb').write(base64.b64decode(r['u'].split(',')[1]));chk(not r['bad'],'all looks, poses and gear draw %s'%r['bad'][:2])
    await EA("(me.x=me.tx=NPC.find(n=>n.k==='job').x,me.y=me.ty=NPC.find(n=>n.k==='job').y+30,jobUI(NPC.find(n=>n.k==='job')),0)");t=await A.inner_text('#dB');chk('ปรมาจารย์กระบี่' in t and '/100' in t,'job master offers the 3rd job');await EA("(jobConfirm('jm'),0)");await W(500);await A.screenshot(path='/tmp/t301_conf.png')
    chk(await EA("(()=>{me.skp=0;changeJob('jm');closeDlg();return me.c==='jm'&&isThird('jm')&&maxLv(me)===120&&jyOk(me)&&L(me,'jyp')===10})()"),'became the 3rd job, old skills kept');await EA("(me.x=me.tx=NPC.find(n=>n.k==='job').x,me.y=me.ty=NPC.find(n=>n.k==='job').y+30,jobUI(NPC.find(n=>n.k==='job')),0)");await W(200);await A.screenshot(path='/tmp/t301_job.png')
    chk('สีเงิน' in await A.inner_text('#dB'),'hair choice');await A.click('[data-jmh]');chk(await EA("me.jmh")==1 and 'สีของตัวเอง' in await A.inner_text('#dB'),'own colour');await A.click('[data-jmh]');chk(await EA("me.jmh")==0,'silver again');await EA("(closeDlg(),0)")
    chk(await EA("(()=>{const o={hair:'#111'},p={hair:'#111',jh:1},q={hair:'#111',skn:'jB3'};const s=g;g=document.createElement('canvas').getContext('2d');for(const x of[o,p,q])drawChar('jm',Object.assign(x,{f:1,wk:0,x:0,y:0,atkA:-1e9,wt:'sword',hs:1}),900);g=s;return o.hair===JMHAIR&&p.hair==='#111'&&q.hair==='#111'})()"),'silver only on the moon look')
    # stacks
    await EA("(me.st={str:99,agi:80,vit:40,int:1,dex:40,luk:1},me._eb=null,me.jyT=now()+9e5,0)");chk(await EA("jyMax(me)")==10,'10 stacks without the mastery');await EA("(me.sk.jmm=10,me.jyS=0,0)");a=await EA("der(me).atk");await EA("(me.jyS=10,0)");b1=await EA("der(me).atk");await EA("(jyAdd(9),me.jyT=now()+9e5,0)");c1=await EA("[der(me).atk,me.jyS]");chk(c1[1]==15 and abs(c1[0]/a-1.30)<.025 and b1/a<1.21,f'15 stacks: +20% then +2% each {a,b1,c1}')
    # field with three mobs in a row
    await EA("(warp('field',1600,1200),0)") if False else None
    await EA("(me.x=me.tx=TOWN.x+640,me.y=me.ty=TOWN.y+15,me.sk.jmf=10,me.sk.jmd=10,me.sk.jmu=10,window.__iv=setInterval(()=>{for(const[k,m]of[...mobs])if(!(window.__M||[]).includes(k))mobs.delete(k);me.hp=9999;me.sp=9999;for(const[i,k]of(window.__M||[]).entries()){const m=mobs.get(k);if(m){m.x=m.rx=TOWN.x+750+i*60;m.y=m.ry=TOWN.y+15;m.st=2}}},20),0)")
    SP="(()=>{for(const k of[...mobs.keys()])mobs.delete(k);window.__M=[];const t=MT.findIndex(T=>!T.boss&&T.lv>=20&&T.lv<40&&!T.mg);for(let i=0;i<3;i++){const m=spawnMob(t,TOWN.x+750+i*60,TOWN.y+15,-1)||[...mobs.values()].pop();m.hp=m.mhp=9e6;window.__M.push(m.id)}me.at=0;me.sts={};return window.__M.length})()";HP="window.__M.map(k=>9e6-(mobs.get(k)||{hp:0}).hp)"
    chk(await EA(SP)==3,'three targets');await W(300)
    await EA("(me.jyS=4,me.jyT=now()+9e5,me.acd=0,me.at=window.__M[0],useSk('jmd'),0)");await W(120);await A.screenshot(path='/tmp/t301_dash0.png');await W(150);await A.screenshot(path='/tmp/t301_dash1.png');h=await EA(HP);s=await EA("[me.x-TOWN.x,me.jyS]");await EA("(me.at=0,0)");await W(260);await A.screenshot(path='/tmp/t301_dash2.png')
    chk(min(h)>=0 and all(v>0 for v in h) and s[0]>800 and s[1]>=9,f'dash hits the line and gives +5 {h,s}');chk(await EA("jyReq('jmd')") is False and await EA("jyCdW('jmd',now())!==''"),'8 s cooldown shown')
    await EA("(me.x=me.tx=TOWN.x+660,0)");await EA(SP);await W(200);await EA("(me.jyS=15,me.jyT=now()+9e5,me.acd=0,me.at=window.__M[1],useSk('jmu'),window.__s0=99,setInterval(()=>{window.__s0=Math.min(window.__s0,me.jyS|0)},8),0)");await W(20)
    for i,w in enumerate([330,240,230,140,200]):
      await W(w);await A.screenshot(path=f'/tmp/t301_big{i}.png')
    r=await EA(HP);k=await EA("pd(mobs.get(window.__M[1]),3000)");chk(all(v>k*.5 for v in r) and await EA("me.jyu")==1,f'giant sword hits all three, about 3000% {r,k}');chk(await EA("window.__s0")<=1,'and spends the stacks')
    await W(900);await EA("(me.at=0,0)");await EA(SP);await EA("(me.acd=0,useSk('jmf'),0)");await W(500);await A.screenshot(path='/tmp/t301_fly0.png');h0=sum(await EA(HP));await EA("(me.at=window.__M[0],me.melee=0,me.na=now()+9e5,me.jyS=14,0)");await W(1700);await A.screenshot(path='/tmp/t301_fly1.png');await W(140);await A.screenshot(path='/tmp/t301_fly2.png');await W(1200);h1=sum(await EA(HP));k=await EA("pd(mobs.get(window.__M[0]),60)");chk(3<(h1-h0)/k<11,f'swords fly by themselves, about 2 a second {(h1-h0)/k:.1f}');await EA("(me.buffs.jmf.until=0,0)");await W(200);h0=sum(await EA(HP));await W(1200);chk(sum(await EA(HP))==h0,'and stop with the buff')
    # skins grow
    chk(await EA("(()=>{const x=addItem('sk_jyb',1);equip(x);const a=sknOf(me);me.c='jy';const b=sknOf(me);me.c='jm';return a==='jB3'&&b==='jB2'&&jyCol()===3})()"),'crimson skin becomes the storm emperor')
    chk(await EA("(()=>{save(true);const o=ser(),m=migrate(JSON.parse(JSON.stringify(o)));return m.c==='jm'&&m.jyu===1&&m.jmh===0})()"),'saved')
    B=await page(ctx,errs,'B',sv('บี','kn',70,'hx',[],100));EB=lambda s:B.evaluate("s=>__g['(('+s+'))']",s);await EB("(gUser=true,me.tut=9,window.__duskT=0,0)");await EA("(clearInterval(window.__iv),me.jmh=1,setInterval(()=>{me.jyS=15;me.jyT=now()},50),0)");await EB("(me.x=me.tx=%s,me.y=me.ty=%s,0)"%(await EA("me.x"),await EA("me.y+80")));await B.wait_for_timeout(2500)
    chk(await EB("[...others.values()].some(o=>(o.p.jy&7)===7&&(o.p.jy&8)===8&&o.p.c==='jm'&&o.p.skn==='jB3')"),'others see 7 swords, outfit and hair choice');await B.screenshot(path='/tmp/t301_b.png');chk(not errs,'no page errors %s'%errs[:2]);print(f'{ok}/{n}');await b.close()
asyncio.run(m())
