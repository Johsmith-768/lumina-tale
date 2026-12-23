# whole-frame time in a real fight: 1 = me +10 sword/armor + wings attacking; 6 others idle/attacking
import asyncio,sys,json
sys.path.insert(0,'/tmp')
from h import page,sv
from playwright.async_api import async_playwright
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[];ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2);await ctx.add_init_script("localStorage.setItem('lumina-lang','th');localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,errs,'A',sv('Glow','rk',120,'main',[],1000));await A.wait_for_timeout(1500)
    r=await A.evaluate("""()=>{const G=__g,M=G.main,out={};const base=ov=>Object.assign({},G.me,{mv:false,wk:0,f:1,atkA:-1e9,castP:null,sit:false,dead:false,ey:'',ws:'',skn:'',hv:'',wr:0,ar:0},ov);
     const T=(lab,ov,fn)=>{const a=[];const sv=G.g;try{G.g=M;for(let i=0;i<90;i++){const t=50000+i*16.7;const o=base(ov);if(fn)fn(o,t,i);M.save();M.setTransform(2,0,0,2,0,0);const t0=performance.now();G.EBI=0;G.PCB=2;G.HLB=2;if(ov.crowd){for(let k=0;k<6;k++)G.drawPlayer(Object.assign({},o,{name:'P'+k,n:'P'+k}),60+k*50,300,t,0)}else G.drawPlayer(o,200,300,t,1);M.getImageData(0,0,1,1);a.push(performance.now()-t0);M.restore()}}finally{G.g=sv}const av=a.slice(5).reduce((x,y)=>x+y,0)/(a.length-5);a.sort((x,y)=>x-y);out[lab]=[+av.toFixed(1),+a[80].toFixed(1)]};
     const atk=(o,t,i)=>{o.atkA=50000+Math.floor(i*16.7/500)*500},walk=(o,t,i)=>{o.mv=true;o.wk=i*.2};
     for(const ng of[0,1]){G.NOGLW=ng;const s=ng?' ปิดแสง':'';T('idle +0'+s,{c:'rk',wt:'sword'});T('attack +0'+s,{c:'rk',wt:'sword'},atk);T('idle +10'+s,{c:'rk',wt:'sword',wr:10,ar:10});T('walk +10'+s,{c:'rk',wt:'sword',wr:10,ar:10},walk);T('attack +10'+s,{c:'rk',wt:'sword',wr:10,ar:10},atk);T('ฝูงคน 6 +10',{c:'rk',wt:'sword',wr:10,ar:10,crowd:1});T('wings +10 atk'+s,{c:'rk',wt:'sword',wr:10,ar:10,ey:'ws',gy:''},atk);T('wings idle'+s,{c:'rk',wt:'sword',ey:'ws',gy:''})}G.NOGLW=0;return out}""");print(json.dumps(r,ensure_ascii=False));print(errs[:2]);await b.close()
asyncio.run(m())
