# v0.99628 the target: tapping, slipping, walking with the joystick · the owner's button asks again · nothing made on the mountain top · character list
import sys;sys.path.insert(0,'/tmp')
from h import *
ok=bad=0
def T(n,c,x=''):
    global ok,bad
    ok+=bool(c);bad+=not c;print('ok ' if c else 'BAD',n,'' if c else x)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[];ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=2,has_touch=True,is_mobile=True,locale='th-TH')
    A=await page(ctx,e,'x',sv('t','wz',120,'main',[],9000,50,{'basic':9}));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q);W=A.wait_for_timeout;c=await ctx.new_cdp_session(A)
    tch=lambda t,*P:c.send('Input.dispatchTouchEvent',{'type':t,'touchPoints':[{'x':x,'y':y,'id':i} for i,(x,y) in enumerate(P)]})
    async def put(dx=95,dy=0,extra='0'):return await E("(()=>{const L=[...mobs.values()].filter(m=>!MT[m.t].boss),m=L[0],m2=L[1];me.at=0;me.lk=0;me.pick=0;me.sit=false;me.cast=null;me.pend='';closeDlg();gi.length=0;others.clear();me.x=me.tx=700;me.y=me.ty=700;cam.x=700;cam.y=674;m.x=m.rx=700+%s;m.y=m.ry=700+%s;m.hp=1e9;m2.x=m2.rx=640;m2.y=m2.ry=640;m2.hp=1e9;%s;const s=m=>[(m.rx-cam.x)*Z+W/2,(m.ry-MT[m.t].r-cam.y)*Z+H/2];return[m.id,...s(m),m2.id,...s(m2)]})()"%(dx,dy,extra))
    S=lambda:E("[me.at,me.lk,me.pick,me.sit?1:0,dlgKind,Math.round(me.x),Math.round(me.y)]")
    await E("(me.tut=9,me.god=1,JOYON=true,hostTick=()=>{},localStorage.setItem('lumina-joytip','1'),0)");await W(1200)
    async def tap(x,y):await tch('touchStart',(x,y));await tch('touchEnd');await W(60)
    m=await put();await tap(m[1],m[2]);s=await S();T('tap: target',s[0]==m[0] and s[1]==0,s)
    m=await put(extra="gi.push({k:'zz',id:'jel',q:1,x:m.rx+8,y:m.ry+4,t:now()})");await tap(m[1],m[2]);s=await S();T('loot beside it: still the monster',s[0]==m[0] and not s[2],s)
    m=await put(extra="gi.push({k:'zz',id:'jel',q:1,x:m.rx-40,y:m.ry+10,t:now()})");p0=await E("(()=>{const i=gi[0];return[(i.x-cam.x)*Z+W/2,(i.y-10-cam.y)*Z+H/2]})()");await tap(*p0);s=await S();T('a tap on the loot is still for the loot',s[2]=='zz' or s[5]>725,s)# or it is already in the bag
    m=await put(extra="others.set('zz1',{p:{n:'f',c:'rk',lv:9,hr:1,hs:1,hp:9,mhp:9,x:m.rx+70,y:m.ry+6},by:null,lu:now()+1e9,rx:m.rx+70,ry:m.ry+6,s:{},f:1,wk:0,bub:'',bt:0,atkA:0,et:0})");p0=await E("(()=>{const o=others.get('zz1');return[(o.rx-cam.x)*Z+W/2,(o.ry-26-cam.y)*Z+H/2]})()");await tap(*p0);s=await S();T('a tap on a friend still opens his menu',s[4]=='pmenu',s)
    m=await put();p0=await E("[(me.x-cam.x)*Z+W/2,(me.y-26-cam.y)*Z+H/2]");await tap(*p0);T('a tap on me still sits',(await S())[3]==1)
    # joystick
    m=await put();await tap(m[1],m[2]);await tch('touchStart',(180,560))
    for k in range(1,8):await tch('touchMove',(180-k*8,560))
    await W(500);s=await S();T('walking with the joystick: target stays, no attack',s[0]==m[0] and s[1]==1 and s[5]<680,s);await tch('touchEnd');x0=(await S())[5];await W(500);s=await S();T('let go: still my target, he does not run back',s[0]==m[0] and abs(s[5]-x0)<6,[x0,s]);await A.screenshot(path='/tmp/o/t425.png')
    m=await put();await tch('touchStart',(180,560));[await tch('touchMove',(180-k*8,560)) for k in range(1,8)];await W(100);T('no target before: none after',(await S())[0]==0);q=await E("(()=>{const m=mobs.get('%s')||mobs.get(%s);return[(m.rx-cam.x)*Z+W/2,(m.ry-MT[m.t].r-cam.y)*Z+H/2]})()"%(m[3],json.dumps(m[3])))
    await tch('touchStart',(124,560),tuple(q));await W(60);s=await S();T('second finger on a monster while walking',s[0]!=0 and s[1]==1,s);await tch('touchEnd');await W(60);s=await S();T('let go: now he attacks it',s[0]!=0 and s[1]==0,s)
    # skill while steering
    m=await put(400,0);await E("(me.at=%s,me.lk=1,0)"%json.dumps(m[0]));await tch('touchStart',(180,560));[await tch('touchMove',(180-k*8,560)) for k in range(1,8)];await E("(()=>{const s=Object.keys(SKL).find(k=>SKL[k].tg==='mob'&&!SKL[k].pas&&SKL[k].j==='mg');me.sk[s]=5;me.sp=999;useSk(s);return s})()");x0=(await S())[5];await W(400);s=await S();T('the stick decides where he goes, not the skill',s[5]<x0,[x0,s]);await tch('touchEnd')
    # owner
    r=await E("(async()=>{const o=[],w=ms=>new Promise(r=>setTimeout(r,ms));cloud.gm=false;cloud.gmN=0;let n=0;const u={isOwner:async()=>{n++;if(n===1)throw 1;if(n===2)return new Promise(()=>{});return true}};await gmAsk(u,60);o.push(!!cloud.gm);await w(2300);o.push(n,!!cloud.gm);return o})()");T('owner: a broken answer is asked again',r[0]==False and r[1]==2,r)
    await W(500);r=await E("(async()=>{cloud.gmN=0;cloud.gm=false;let n=0;await gmAsk({isOwner:async()=>{if(!n++)throw 1;return true}},500);await new Promise(r=>setTimeout(r,2400));return[n,cloud.gm]})()");T('and then the buttons are there',r==[2,True],r)
    await E("(cloud.gm=false,0)");r=await E("(async()=>{cloud.gmN=0;let n=0;await gmAsk({isOwner:async()=>{n++;return false}},500);await new Promise(r=>setTimeout(r,2500));return[n,cloud.gm]})()");T('not the owner: asked once, no buttons',r==[1,False],r)
    # mountain top
    await E("(closeDlg(),warping=false,warp('peak',900,1290),0)");await W(3500);await E("(HWK='',HWI=0,0)");await W(6000);T('mountain top: nothing is made there',await E("HWI")==0,await E("[HWI,mobs.size,MAP.id]"))
    T('no page errors',not e,e[:2]);print(f'{ok}/{ok+bad}');await b.close()
asyncio.run(main())
