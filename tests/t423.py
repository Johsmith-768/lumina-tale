# v0.99626 players on each other (21c) and the poses of a fight made ahead (hWarm)
import sys,re;sys.path.insert(0,'/tmp')
from h import *
ok=bad=0
def T(n,c,x=''):
    global ok,bad
    ok+=bool(c);bad+=not c;print('ok ' if c else 'BAD',n,'' if c else x)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[];ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=2,locale='th-TH')
    A=await page(ctx,e,'x',sv('ฉันคือเรด','rg',120,'main',[{'u':'a','id':'stbow','q':1,'r':9}],1000000,50,{'basic':9}));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q);W=A.wait_for_timeout
    await E("(()=>{me.tut=9;me.god=1;const k=Object.keys(IT).find(k=>IT[k].k==='eq'&&IT[k].ev==='wr');me.inv.push({u:'w',id:k,q:1});me.eq.wing='w';me.eq.weapon='a';me._eb=null;me.ach_=0;me.x=me.tx=1600;me.y=me.ty=2300;setInterval(()=>mobs.clear(),30);window.mk=(id,dx,dy,o)=>{others.set(id,{p:Object.assign({n:'สลัดโจ้'+id[0],c:'rk',lv:120,hr:3,hs:2,wr:9,ar:9,wt:'sword',ey:'wr',hp:90,mhp:100,x:1600+dx,y:2300+dy},o||{}),by:null,lu:now()+1e9,rx:1600+dx,ry:2300+dy,s:{},f:-1,wk:0,bub:'',bt:0,atkA:0,shout:null,emo:'',et:0})};window.mv=(id,dx,dy)=>{const o=others.get(id);o.p.x=o.rx=1600+dx;o.p.y=o.ry=2300+dy};return 0})()")
    await E("(()=>{window.tg=[];const f=ndTag;ndTag=function(o,x,y,t,mine,np){tg.push([o.name,x,y,!!mine,+g.globalAlpha.toFixed(2)]);return f.apply(this,arguments)};return 0})()")
    async def names():
        await E("(tg.length=0,0)");await W(700);r=await E("tg.slice(-14)");d={}
        for q in r:d[q[0]]=q
        return d
    S=lambda i:E("(o=>[o.__ns,o.__nd,o.__ba,o.__wa])(others.get('%s'))"%i)
    await E("(mk('1abcde',300,0),0)");await W(900);T('far away: nothing changes',await S('1abcde')==[0,0,1,1],await S('1abcde'))
    await E("(mv('1abcde',-40,-8),0)");await W(1300);s=await S('1abcde');T('side by side: his name goes under mine',20<s[0]<=96 and s[2]==1,s)
    r=await names();T('my name stays',r['ฉันคือเรด'][2]==2300,r)
    await E("(mv('1abcde',-10,14),0)");await W(1300);s=await S('1abcde');T('in front of me: see-through',s[2]<.4 and s[3]<.4,s);r=await names();T('but his name stays solid',next(v for k,v in r.items() if 'สลัด' in k)[4]==1,r)
    await E("(mv('1abcde',-10,-14),0)");await W(1300);s=await S('1abcde');T('behind me: solid',s[2]==1 and s[3]==1,s)
    await E("(mv('1abcde',-60,20),0)");await W(1300);s=await S('1abcde');T('only the wings reach me: only they fade',s[2]==1 and s[3]<.3,s)
    await E("(mv('1abcde',-10,14),MAP.arena=1,0)");await W(1300);s=await S('1abcde');T('arena: opponents stay solid',s[2]==1,s);await E("(delete MAP.arena,0)")
    await E("(mk('2abcde',20,-4,{tl:'',gd:null}),mk('3abcde',-20,-20),mv('1abcde',5,-10),0)");await W(1600)
    n=await E("(()=>{const L=[...others.values()].map(o=>{const b=ndBox(o,o.rx,o.ry,npRing(9));return[b[0],b[1]+o.__ns,b[2],b[3]+o.__ns]});L.push(ndBox(me,me.x,me.y,npRing(me.__ar|0)));let c=0;for(let i=0;i<L.length;i++)for(let j=0;j<i;j++){const a=L[i],b=L[j];if(a[0]<b[2]-.5&&a[2]>b[0]+.5&&a[1]<b[3]-.5&&a[3]>b[1]+.5)c++}return[c,L]})()");T('four people: no name on another',n[0]==0,n)
    a=await E("[...others.values()].map(o=>o.__ns)");await W(600);T('standing still: names stand still',a==await E("[...others.values()].map(o=>o.__ns)"),a);await A.screenshot(path='/tmp/o/v423.png')
    await E("(others.get('1abcde').p.hid=1,0)");await W(400);T('hidden player: as before',(await S('1abcde'))[2]==1);T('cheap',await E("(()=>{for(let i=0;i<20;i++)mk('z'+i+'abcd',i*9-90,i*3-30);const t=performance.now();for(let i=0;i<200;i++)ndPlan(now(),()=>true);const r=(performance.now()-t)/200;others.clear();return r})()")<1)
    # ready poses
    await E("(me.hot=['ars'],me.sk.ars=10,0)");
    T('hot skill with a cast → casting is on the list',await E("!SKL.ars.cast||hWcast()"))
    J=await E("(()=>{const o=meO(now());WFLY=1;const a=hWlist(me.c,o).map(q=>q[0]);WFLY=0;const b=hWlist(me.c,o).map(q=>q[0]);WFLY=0;return[a,b]})()");T('winged: flying, not walking','f' in J[0] and 'w' not in J[0]);T('no wings: walking','w' in J[1] and 'f' not in J[1])
    await E("(mobs.clear=()=>{},0)");await W(300);k=0
    for i in range(80):
        await W(500)
        if await E("HWJ.length>0&&HWI>=HWJ.length"):k=1;break
    T('near monsters: the whole list gets done',k,await E("[HWI,HWJ.length]"));T('shelf not over its limit',await E("HFB<=HFMAX"))
    r=await E("(()=>{const n=HFN,o0=me.atkA,t=now();for(let i=0;i<15;i++){me.atkA=t-15-i*30;g.save();HMT=0;const o=meO(t);o.h3P=null;drawPlayer(o,me.x,me.y,t,true);g.restore()}me.atkA=0;return HFN-n})()");T('first blow: nothing left to draw',r<=2,r)
    T('no signature mark left behind',await E("SIGT.size<=2"));T('no page errors',not e,e[:2]);print(f'{ok}/{ok+bad}');await b.close()
asyncio.run(main())
