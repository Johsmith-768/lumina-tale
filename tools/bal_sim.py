import asyncio,json
from playwright.async_api import async_playwright
exec(open('/tmp/t16.py').read().split('async def main')[0])
T=open('/tmp/t80.py').read();exec(T[T.find('async def page2'):T.find('async def main():')])
JS=r"""([cls,ch])=>{const g=__g,me=g.me,IT=g.IT,MT=g.MT,out=[];me.c=cls;for(const[i,e]of ch){if(Array.isArray(e)){g.MT[i].exp=e[0];g.MT[i].hp=e[1]}else g.MT[i].exp=e};const band=new Set();for(const M of Object.values(g.MAPS))for(const b of M.bands||[])for(const[t]of b.t||[])band.add(t);
 const ws=Object.entries(IT).filter(([k,v])=>v.k==='eq'&&v.sl==='weapon'&&v.atk&&!k.startsWith('c_'));
 const arm=Object.entries(IT).filter(([k,v])=>v.k==='eq'&&v.sl==='armor'&&(v.def||0)>0);
 for(let L=30;L<=72;L+=2){me.lv=L;const P=g.ptsFor(L);let r=P;const st={str:1,agi:1,vit:1,int:1,dex:1,luk:1};const add=(k,f)=>{const v=Math.min(99,Math.floor(P*f));st[k]=v;};
  add('str',.42);add('agi',.25);add('dex',.2);add('vit',.13);
  // spent check via game's cost function
  let tries=0;while(g.spentSt(st)>P&&tries<300){for(const k of['str','agi','dex','vit'])if(st[k]>1)st[k]--;tries++}
  me.st=st;me.free=0;
  const okW=ws.filter(([k,v])=>(v.lv||0)<=L&&(!v.cls||v.cls.includes(cls))&&(v.s||v.b||0)<2e6).sort((a,b)=>b[1].atk-a[1].atk);
  const wid=okW.length?okW[0][0]:null;
  me.inv=[];me.eq={};if(wid){g.addItem(wid,1);const it=me.inv.find(x=>x.id===wid);me.eq.weapon=it.u;}
  const D=g.der(me);const rows=[];
  MT.forEach((T,i)=>{if(!band.has(i)||T.boss||T.mini||T.lv<L-8||T.lv>L+4)return;const hit=Math.min(98,Math.max(8,78+D.hit-T.lv*1.6))/100;
   const per=Math.max(1,D.atk*(1+(D.crit/100)*.4)-T.lv)*hit*(.95*2+1.2)/3;const aps=1000/(D.delay||600);const ttk=T.hp/(per*aps)+1.2; // +1.2 s walk/find
   rows.push([T.n,T.lv,ttk,T.exp*g.xpLvK(T)/ttk])});
  rows.sort((a,b)=>b[3]-a[3]);const b=rows[0],b2=rows[1];out.push({L,w:wid,atk:D.atk,delay:D.delay,hit:D.hit,best:b&&b[0],blv:b&&b[1],ttk:b&&+b[2].toFixed(1),second:b2&&(b2[0]+' '+(b2[3]/b[3]*100|0)+'%'),min:b?+(g.need(L)/b[3]/60).toFixed(1):null})}
 return out}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':760});await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page2(ctx,errs,'A',sv('Bal','kn',40,'roomBL',[],1000,jlv=40))
    await A.wait_for_timeout(2000)
    idx=await A.evaluate("()=>{const f=(lv,hp)=>__g.MT.findIndex(T=>T.lv===lv&&T.hp===hp&&!T.boss&&!T.mini);return {slug:f(39,5000),bear:f(41,6000),golem:f(50,10800),ck:f(51,9360),fk:f(55,9600),wolf:f(42,5040)}}")
    print(idx)
    import sys
    CH=json.loads(sys.argv[1]) if len(sys.argv)>1 else {}
    ch=[[idx[k],v] for k,v in CH.items()]
    for c in ['kn']:
      r=await A.evaluate(JS,[c,ch])
      print('==',c)
      for x in r: print(x['L'],x['w'],'atk',x['atk'],'dl',x['delay'],'|',x['best'],x['blv'],'ttk',x['ttk'],'| min/lv',x['min'],'| 2nd',x['second'])
    print(errs[:2])
    await b.close()
asyncio.run(main())
