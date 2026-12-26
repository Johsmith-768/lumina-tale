# v0.9.9932 crowds: pictures of other players fit their smaller box, a crowd of 16 is served from the store, levels go up at once and down later, few effects are drawn without the layer
import asyncio,sys
sys.path.insert(0,'/tmp')
from h import page,sv
from playwright.async_api import async_playwright
ok=bad=0
def T(n,c,x=''):
    global ok,bad
    ok+=bool(c);bad+=not c;print('ok ' if c else 'FAIL',n,x)
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    e=[];ctx=await b.new_context(viewport={'width':360,'height':648},device_scale_factor=2);await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,e,'A',sv('m','kn',99,'main',[],3000));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q)
    await E("(me.tut=9,0)")
    r=await E("""(()=>{const T=4e6,cut=[];let n=0;const run=(tag,c,l,t)=>{HFO.clear();HOB=0;HLD.clear();HLB=5;const o=Object.assign({c,f:1,wk:0,mv:false,hair:'#5a3a2a',hs:5,wt:DEFW[c],ey:'',gy:'',mo:'',we:'',ar:0,wr:0,hrf:0,sd:'',ax:[],skn:'',hp:1,mhp:1,name:'zz'},l);g=main;g.save();g.setTransform(1.08,0,0,1.08,200,300);drawChar(c,o,t);g.restore();const F=[...HFO.values()].pop();if(!F)return;n++;const w=F.cv.width,h=F.cv.height,d=F.cv.getContext('2d').getImageData(0,0,w,h).data;let q=0;for(let x=0;x<w;x++){if(d[x*4+3]>40)q++;if(d[((h-1)*w+x)*4+3]>40)q++}for(let y=0;y<h;y++){if(d[y*w*4+3]>40)q++;if(d[(y*w+w-1)*4+3]>40)q++}if(q>0)cut.push(tag+' '+c+' '+q)};
     for(const L of[0,1,2]){HCL=L;HCT=now()+1e9;for(const c of Object.keys(CLS)){if(jyJob(c))continue;for(const at of[45,140,230,330])run('swing'+L,c,{wr:10,atkA:T-at},T);for(const k of[0,1.6,3.1,4.7])run('walk'+L,c,{wr:10,mv:true,wk:k},T);run('idle'+L,c,{wr:10,ar:9},T);run('cast'+L,c,{wr:7,castP:.5},T);run('sit'+L,c,{sit:true},T);for(const q of[20,120,300])run('hit'+L,c,{huT:T-q},T)}for(const s of Object.keys(SKN))run('skin'+L,'kn',{skn:s},T)}HCL=0;HCT=0;return[n,cut.slice(0,12),cut.length]})()""")
    T('no picture of another player is cut at the edge',r and r[0]>300 and r[2]==0,r)
    # nothing to show yet and no free frame: blank, not a stall
    r=await E("(()=>{HFO.clear();HOB=0;HLD.clear();HCL=1;HCT=now()+1e9;HLB=0;const n=HFN;g=main;const o={c:'kn',f:1,wk:0,mv:false,hair:'#5a3a2a',hs:5,wt:'sword',wr:10,ax:[],hp:1,mhp:1,name:'q1'};g.save();g.setTransform(1.08,0,0,1.08,200,300);drawChar('kn',o,now());const a=HFN-n;HLB=1;drawChar('kn',o,now());g.restore();const b=HFN-n;HCL=0;HCT=0;return[a,b]})()");T('waits for a free frame, then is drawn',r==[0,1],r)
    await E("""(()=>{HFO.clear();HOB=0;HLD.clear();const C=['rk','kn','pr','wz','hu','as','bs','wl','ab','gx','mt','cr'].filter(c=>CLS[c]),wk=Object.keys(WEV);window.NP=16;for(let i=0;i<16;i++){const c=C[i%C.length],id='zz'+i+'abcdef',pr={n:'P'+i,c,lv:60+i,hr:i%6,hs:i%8,wr:i%4===0?10:0,ar:i%3===0?8:0,wt:DEFW[c]||'sword',ey:i%2?wk[i%wk.length]:'',hp:80,mhp:100,x:TOWN.x+(i%5-2)*62,y:TOWN.y+60+Math.floor(i/5)*62};others.set(id,{p:pr,by:null,lu:now(),rx:pr.x,ry:pr.y,s:{},f:i%2?1:-1,wk:i,bub:'',bt:0,atkA:0,shout:null,emo:'',et:0})}
      window.IV=setInterval(()=>{let i=0;for(const[k,o]of others){if(i>=NP){others.delete(k);continue}o.lu=now();const q=i++%4,t=now();if(q===0){if(t-o.atkA>700)o.atkA=t}else if(q===1){o.mv=true;o.wk+=.15}else if(q===2){if(!o.huT||t-o.huT>900)o.huT=t}}},16);me.x=me.tx=TOWN.x;me.y=me.ty=TOWN.y+150;return 1})()""")
    await A.wait_for_timeout(1200);T('level 2 at once',await E("HCL")==2)
    await A.wait_for_timeout(14000)
    r=await E("""(async()=>{const n=HFN,h0=hStore;let a=0,no=0;hStore=function(){const r=h0.apply(null,arguments);if(!arguments[7]){a++;if(!r)no++}return r};const L=LK>0;await new Promise(r=>setTimeout(r,6000));hStore=h0;return[a,no,HFN-n,L===(LK>0),HOB/1048576<=HOMEM+.5,CROWD]})()""");T('the crowd is served from the store',r[0]>300 and r[1]<r[0]*.03,r);T('hardly anything is made again',not r[3] or r[2]<r[0]*.05,r);T('memory under the limit',r[4]);await A.screenshot(path='/tmp/t374.png')
    await E("(window.NP=2,0)");await A.wait_for_timeout(1500);a=await E("HCL");await A.wait_for_timeout(7000);T('level comes down after some seconds',a>0 and await E("HCL")==0,a)
    r=await E("""(()=>{clearInterval(IV);const D=VLX.clearRect;let n=0;VLX.clearRect=function(...a){n++;return D.apply(this,a)};const p0=vPerf;vPerf=60;const go=k=>{fxs.length=0;for(let i=0;i<k;i++)VFX('glow',me.x,me.y,0,0,4000,{r:30,a:.5,rgb:'255,200,120'});n=0;vPerf=60;draw0();return n};const a=go(6),b=go(20);vPerf=p0;VLX.clearRect=D;fxs.length=0;return[a,b]})()""");T('6 effects go straight to the screen, 20 use the layer',r==[0,1],r)
    r=await E("(()=>{fxs.length=0;vQual=2;for(let i=0;i<60;i++)VFX('boom',me.x,me.y,0,0,900,{r:30,pal:Object.keys(VPAL)[0]});const q=fxs.filter(f=>f.k==='vfx').map(f=>f.q);fxs.length=0;return[q[0],q[30],q[59]]})()");T('many effects at once are simpler',r==[2,1,0],r)
    T('no errors',not e,e[:2]);await b.close()
  print('PASS' if not bad else 'FAILED',ok,'/',ok+bad)
asyncio.run(m())
