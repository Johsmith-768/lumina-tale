# v0.9.964 hold layer: same picture as drawing live (jobs, +10, wings, attack, flip, dark), reuse counts, emissive parts kept, glow-off works, bounded store, fewer live draws, picture (arg shot).
import asyncio,sys,base64
sys.path.insert(0,'/tmp')
from h import page,sv
from playwright.async_api import async_playwright
SET="""()=>{const G=__g;window.__base=ov=>Object.assign({},G.me,{mv:false,wk:0,f:1,atkA:-1e9,castP:null,sit:false,dead:false,ey:'',gy:'',ws:'',skn:'',hv:'',wr:0,ar:0,name:'Hold',n:'Hold',huT:0,chT:0,emo:0},ov);
 window.__pic=(ov,t,hold,lk)=>{const M=G.main,sv=G.g,w=360,h=440;window.__nohold=hold?0:1;window.__nostoreo=1;/* the hold layer itself; the picture store is t332/t333 */G.LK=lk||0;G.EMQ.length=0;G.WST.Hold=null;delete G.WST.Hold;M.save();try{G.g=M;M.setTransform(1,0,0,1,0,0);M.globalAlpha=1;M.fillStyle=lk?'#182028':'#7a9a78';M.fillRect(0,0,w,h);M.setTransform(2,0,0,2,0,0);G.SFCB=9;G.PCB=9;G.HLB=9;const o=__base(ov);G.drawPlayer(o,90,185,t,1);const q=G.EMQ.length;if(lk)G.emiPass(t);M.setTransform(1,0,0,1,0,0);return{d:M.getImageData(0,0,w,h),q}}finally{G.g=sv;M.restore();window.__nohold=0;G.LK=0;G.EMQ.length=0}};
 window.__dif=(a,b)=>{let n=0,s=0;for(let i=0;i<a.data.length;i+=4){const d=Math.abs(a.data[i]-b.data[i])+Math.abs(a.data[i+1]-b.data[i+1])+Math.abs(a.data[i+2]-b.data[i+2]);if(d>90)n++;s+=d}return[n,+(s/a.data.length*4).toFixed(2)]}}"""
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[];ok=0;n=0
    def chk(c,msg):
      nonlocal ok,n;n+=1;ok+=bool(c);print('OK ' if c else 'FAIL',msg)
    ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2);await ctx.add_init_script("localStorage.setItem('lumina-lang','th');localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,errs,'A',sv('Glow','rk',120,'main',[],1000));E=A.evaluate;await A.wait_for_timeout(1500);await E(SET)
    r=await E("""()=>{const out=[];const S={plain_atk:{c:'rk',wt:'sword',atkA:4900},p10:{c:'rk',wt:'sword',wr:10,ar:10},p10_left:{c:'gx',wt:'katar',wr:10,ar:9,f:-1},p8_staff:{c:'sc',wt:'staff',wr:8,hrf:8},shield:{c:'pr',wt:'mace',wr:7,sd:'s10'},walk:{c:'ab',wt:'staff',wr:9,mv:true,wk:1.3},wing:{c:'ac',wt:'bow',ey:'ws'},wing10:{c:'rk',wt:'sword',wr:10,ar:10,ey:'wd',f:-1},cast:{c:'sc',wt:'staff',castP:.5},sit:{c:'kn',wr:9,wt:'sword',sit:true},skin:{c:'kn',skn:'lumina',wr:10,wt:'sword'}};
      for(const k in S)for(const lk of[0,1]){__g.HLD.clear();const a=__pic(S[k],5000,0,lk),b=__pic(S[k],5000,1,lk);out.push([k,lk,...__dif(a.d,b.d),a.q,b.q,__g.HLD.size])}return out}""")
    for x in r:print(x)
    chk(all(x[6]==1 for x in r),'every state goes through the hold layer');chk(all(x[2]<600 and x[3]<2.2 for x in r),'the held picture looks like the live one');chk(all(x[4]==x[5] for x in r),'glow parts for the dark pass are all kept')
    r=await E("""()=>{const G=__g,M=G.main,sv=G.g;let n=0;const d0=G.drawChar0;G.drawChar0=function(...a){n++;return d0.apply(this,a)};window.__nostoreo=0;const out={};const run=(lab,ov,mine)=>{n=0;G.HLD.clear();G.g=M;for(let i=0;i<60;i++){const t=9000+i*16.7;const o=__base(ov);if(mine){o.name=o.n=G.me.n}if(ov.mv)o.wk=i*.18;M.save();G.drawChar(o.c,o,t);M.restore()}G.g=sv;out[lab]=n};try{run('me idle',{c:'rk',wr:10,wt:'sword'},1);run('other idle',{c:'rk',wr:10,wt:'sword'});run('me walk',{c:'rk',wr:10,wt:'sword',mv:true},1);run('me atk',{c:'rk',wr:10,wt:'sword',atkA:9300},1)}finally{G.drawChar0=d0}return out}""");print('body draws in 60 frames',r)
    chk(r['me idle']<=18 and r['other idle']<=9 and r['me walk']<=36 and r['me atk']<=40,'far fewer body draws')
    r=await E("""()=>{const P=CanvasRenderingContext2D.prototype,o={};let n=0;for(const k of['fill','stroke','fillRect','drawImage','fillText']){o[k]=P[k];P[k]=function(){if(this.shadowBlur>0)n++;return o[k].apply(this,arguments)}}const out=[];for(const ng of[0,1]){__g.NOGLW=ng;for(const ov of[{c:'rk',wt:'sword',wr:10},{c:'rk',ey:'ws'},{c:'rk',skn:'lumina'}]){__g.HLD.clear();__g.SFC.clear();n=0;__pic(ov,5000,1);out.push(n)}}__g.NOGLW=0;for(const k in o)P[k]=o[k];return out}""");print('blur passes on / off',r);chk(min(r[0],r[2])>5 and r[3]==r[4]==r[5]==0,'auto glow-off removes every blur')
    r=await E("""()=>{const G=__g,M=G.main,sv=G.g;G.HLD.clear();G.g=M;for(let i=0;i<80;i++){G.HLB=2;M.save();const o=__base({c:'rk',wr:9});o.name=o.n='P'+i;G.drawChar('rk',o,9000+i*16);M.restore()}G.g=sv;return G.HLD.size}""");chk(r<=24,'store has a ceiling (%d)'%r)
    chk(not errs,'no page errors %s'%errs[:3])
    if len(sys.argv)>1:
      u=await E("""()=>{const c=document.createElement('canvas');c.width=360*5;c.height=880;const x=c.getContext('2d');[{c:'rk',wt:'sword',wr:10,ar:10},{c:'ac',wt:'bow',ey:'ws'},{c:'rk',wt:'sword',wr:10,ey:'wd'},{c:'sc',wt:'staff',wr:9,ey:'wl'},{c:'ab',wr:10,wt:'staff',ey:'wr'}].forEach((ov,i)=>{for(const h of[0,1]){__g.HLD.clear();x.putImageData(__pic(ov,5000,h).d,i*360,h*440)}});return c.toDataURL()}""");open(sys.argv[1],'wb').write(base64.b64decode(u.split(',')[1]))
    await ctx.close();print(f'{ok}/{n}');await b.close()
asyncio.run(m())
