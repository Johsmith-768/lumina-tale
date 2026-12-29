# v0.99623 pair powers against no pair, with a clock of its own: normal hits, first hits, skill rotation, SP
import sys,asyncio;sys.path.insert(0,'/tmp')
from h import *
JS="""()=>{const G=__g,m=G.me,out=[],W=G.MT.findIndex(T=>T.d==='wolf');let T=performance.now();performance.now=()=>T;Date.now=()=>1.8e12+T;G.pushFx=()=>{};G.num=()=>{};G.updMe=()=>{};G.hostTick=()=>{};
 const set=(c,wid,st,lim)=>{m.c=c;m.lv=120;m.jlv=50;m._jbk='';m.st=Object.assign({str:1,agi:1,vit:1,int:1,dex:1,luk:1},st);m.inv=[{u:'a',id:wid,q:1}];for(const k in m.eq)m.eq[k]=null;m.eq.weapon='a';m.sk={basic:9,crk:10,sxp:10,cxi:10,rct:10};m.lim=lim;m._eb=null;m.x=1600;m.y=2500;G.LMS.map=null};
 const mob=hp=>{G.mobs.clear();const q=G.spawnMob(W,1650,2500,-2);q.rx=1650;q.ry=2500;q.hp=hp;q.ex=0;return q};
 const basic=(sec,miss)=>{const q=mob(1e12),D=G.der(m);let t=0,s0=0,next=0;m.sp=0;const h0=q.hp;const n=Math.floor(sec*1000/D.delay);for(let i=0;i<n;i++){T+=D.delay;t+=D.delay;while(miss&&next<t){next+=1000/miss;G.limDodge()}m.sp=0;G.basic(q);s0+=m.sp}return[(h0-q.hp)/sec,s0/sec]};
 const cmp=(n,c,w,st,lim,f)=>{const o=['luk','vit','int','dex','str','agi'];set(c,w,st,lim);const P=G.der(m).x9,a=f();const kk=G.LIMP.map(q=>q.k);G.LIMP.forEach(q=>q.k='-');const b=f();G.LIMP.forEach((q,i)=>q.k=kk[i]);out.push(n+' pair='+P.pair+' x'+(a[0]/b[0]).toFixed(3)+' | '+Math.round(b[0])+' -> '+Math.round(a[0])+(a[1]!=null?' SP/s '+a[1].toFixed(1):''))};
 cmp('dodge 1 mob','gx','stkatar',{agi:99,luk:99,str:80},['agi','luk'],()=>basic(400,.9));cmp('dodge 5 mobs','gx','stkatar',{agi:99,luk:99,str:80},['agi','luk'],()=>basic(400,4.5));
 cmp('quick','gx','stkatar',{str:99,agi:99,luk:80},['str','agi'],()=>basic(400,0));cmp('quick RK','rk','tsword105',{str:99,agi:99,vit:80},['str','agi'],()=>basic(400,0));
 const eye=k=>()=>{let h=0;const N=400;for(let i=0;i<N;i++){const D=G.der(m),q=mob(Math.round(D.atk*6*k));q.id+='e'+Math.random();G.mobs.set(q.id,q);let g2=0;while(q.hp>0&&g2<99){g2++;const d=G.pd(q,600);G.limHit(q);q.hp-=d}h+=g2}return[N/h]};
 for(const k of[.9,1.1,2.1,3.3,8])cmp('eye, mob of '+k+' hits','rg','stbow',{dex:99,luk:99},['dex','luk'],eye(k));
 const rot=ids=>()=>{const q=mob(1e12);let dmg=0,t=0;G.LMS.sk='';for(let i=0;i<300;i++){const id=ids[i%ids.length];m.cast=null;m.sp=1e5;const o=T;G.exec=(a,b,l)=>{};G.begin(id,q);const c=m.cast?m.cast.end-o:0,d=Math.max(m.acd-o,c+16);T+=d;t+=d;dmg+=1}m.cast=null;return[dmg/t*1e5]};
 cmp('flow, two skills','wl','ststaff',{int:99,dex:99},['int','dex'],rot(['crk','sxp']));cmp('flow, one skill','wl','ststaff',{int:99,dex:99},['int','dex'],rot(['sxp']));
 return out}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();errs=[];ctx=await b.new_context(locale='th-TH');P=await page(ctx,errs,'x',sv('t','wl',120,'main',[],1000000,50,{'basic':9}))
        print('\n'.join(await P.evaluate(JS)),errs[:2]);await b.close()
asyncio.run(main())
