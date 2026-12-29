# measures only: what is left of ATK if the weapon's own ATK were counted once (der() counts it twice), by job and level
import sys;sys.path.insert(0,'/tmp')
from h import *
JS="""()=>{const G=__g,m=G.me,out=[],LV=[30,60,90,120];const main=c=>{let x=c;for(const q of['bow']){}return x};
 const fin=Object.keys(G.CLS).filter(c=>!Object.values(G.CLS).some(k=>k.base===c)&&c!=='nv');
 out.push(['jobs',Object.entries(G.CLS).map(([k,v])=>k+':'+v.n+':'+(v.base||''))]);out.push(['matk items',Object.entries(G.IT).filter(([k,I])=>I.matk).length]);
 const line=c=>{const L=[];let q=c;for(let i=0;i<6&&q&&q!=='nv';i++){L.push(q);q=G.CLS[q].base}return L};
 for(const c of fin)for(const lv of LV){const c2=lv>=90?c:(line(c)[lv>=60?1:1]||c);m.c=c2;m.lv=lv;m.sk={basic:9};m.lim=[];m.pet=null;m.cdx=[];
  const W=Object.entries(G.IT).filter(([k,I])=>I.k==='eq'&&I.sl==='weapon'&&I.atk&&G.canJob(I,c2)&&(I.lv||I.rl||1)<=lv).sort((a,b)=>b[1].atk-a[1].atk)[0];if(!W)continue;
  const I=W[1],k=Math.min(1,lv/110),bow=I.wt==='bow',st={str:1,agi:Math.round(70*k),vit:Math.round(50*k),int:1,dex:Math.round(50*k),luk:1};st[bow?'dex':'str']=Math.round(99*k);m.st=st;
  m.inv=[{u:'a',id:W[0],q:1,r:lv>=90?7:4}];for(const s in m.eq)m.eq[s]=null;m.eq.weapon='a';m._eb=null;const a=G.der(m).atk,o=I.atk;m._eb=Object.assign({},G.eqBonus(m));m._eb.atk-=o;const b=G.der(m).atk;m._eb=null;out.push([c2+' '+G.CLS[c2].n,lv,I.n,o,a,b,Math.round((1-b/a)*100)+'%'])}
 return out}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();errs=[];ctx=await b.new_context(locale='th-TH');P=await page(ctx,errs,'x',sv('t','rk',120,'main',[],1000,50,{'basic':9}))
        for r in await P.evaluate(JS):print(*r)
        print(errs[:2]);await b.close()
asyncio.run(main())
