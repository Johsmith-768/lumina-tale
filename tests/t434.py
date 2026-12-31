# v0.99639 nobody on the Great Hole; scene pictures in steps = painted at once, to the last pixel; the next map's pictures are ready at the gate
import sys;sys.path.insert(0,'/tmp')
from h import *
ok=bad=0
def T(n,c,x=''):
    global ok,bad
    ok+=bool(c);bad+=not c;print('ok ' if c else 'BAD',n,'' if c else x)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[];ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=3,locale='th-TH');await ctx.add_init_script("Object.defineProperty(navigator,'deviceMemory',{get:()=>8})")
    A=await page(ctx,e,'x',sv('t','kn',60,'main',[],1000,30));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q);W=A.wait_for_timeout
    r=await A.evaluate("""()=>{window.__q=null;__g['((()=>{let n=0,bad=[];const S=pxScale();for(const k in SCART)if(Array.isArray(SCART[k]))SCART[k].forEach((_,v)=>{for(const X of[0,1]){n++;const B=/^(gl.|puff|twk|pool)$/.test(k)?62:22,c=rcv(Math.ceil(124*S),Math.ceil((124+B)*S)),og=g;g=c.getContext("2d");g.setTransform(S,0,0,S,62*S,124*S);try{SCART[k][v](X)}finally{g=og}const J=pahProp(k,v,X),L=J.ops;if(!L.length)bad.push("no list "+k);for(const z of L)if(z[2])J.q[z[0]]=z[1];else J.q[z[0]](...z[1]);const a=new Uint32Array(c.getContext("2d").getImageData(0,0,c.width,c.height).data.buffer),z=new Uint32Array(J.c.getContext("2d").getImageData(0,0,c.width,c.height).data.buffer);let d=0;for(let i=0;i<a.length;i++)if(a[i]!==z[i])d++;if(d)bad.push(k+v+X+":"+d)}});window.__q=[n,bad]})())'];return window.__q}""");T('all %s scene pictures are the same'%(r and r[0]),r and r[0]>200 and not r[1],r)
    await E("(me.tut=9,me.god=1,me.gm=1,me.x=me.tx=1600,me.y=me.ty=420,0)");n=0
    for i in range(40):
      await W(1000);q=await E("[PAHN&&PAHN.to==='forest'?PAHN.L.length:99,[5,6,7].reduce((n,t)=>{for(let q=0;q<10;q++)n+=MSPR.has(t*16+q)?1:0;return n},0)].join()")
      if q=='0,30':break
    T('at the gate: pictures and monsters of the forest are ready',q=='0,30',q);await E("(window.__c=0,0)")
    await A.evaluate("()=>{window.__c=0;__g['(()=>{const f=pahProp0=0,o=mobMake;mobMake=function*(...a){window.__c++;return yield*o(...a)}})()']}")
    await A.evaluate("()=>__g.warp('forest',1200,2240)");await W(1500);T('inside at once: nothing left to paint',await E("PWQ.length")==0 and await E("!!DCACHE['@hole']&&Object.keys(DCACHE).length>15"),await E("[PWQ.length,Object.keys(DCACHE).length].join()"))
    await E("(me.x=me.tx=2085,me.y=me.ty=265,me.tx=2380,me.ty=20,0)");await W(1500);T('walking into the hole stops at the rim',not await E("hcIn(me.x,me.y,12)"))
    await E("(me.x=2090,me.y=100,me.tx=2370,me.ty=430,0)");R=[]
    for i in range(24):await W(250);R.append(await E("[me.x|0,me.y|0,hcIn(me.x,me.y,12)?1:0]"))
    T('walks round it to the other side',not any(q[2] for q in R) and abs(R[-1][0]-2370)<12 and abs(R[-1][1]-430)<12,R[-1])
    await E("(me.x=me.tx=2380,me.y=me.ty=30,0)");await W(300);T('dropped onto it: put beside it',not await E("hcIn(me.x,me.y,12)"))
    await E("(spawnMob(5,2300,100,0),gi.push({k:9e6,id:'jelly',q:1,x:2300,y:90,t:now(),life:60000}),0)");await W(800);T('no monster, no drop on it',await E("[...mobs.values()].filter(m=>hcIn(m.x,m.y,10)).length+gi.filter(i=>hcIn(i.x,i.y,10)).length")==0)
    T('nothing is born there',await E("(()=>{let n=0;for(let i=0;i<3000;i++){const p=pickSpawn(0);if(hcIn(p.x,p.y,40))n++}return n})()")==0);T('the five knots and the story places are beside it',await E("RPK.every(q=>!hcIn(q[0],q[1],40))&&!hcIn(RMN.x,RMN.y,4)&&!hcIn(1820,620,40)"))
    T('no page errors',not e,e[:2]);print(f'{ok}/{ok+bad}');await b.close()
asyncio.run(main())
