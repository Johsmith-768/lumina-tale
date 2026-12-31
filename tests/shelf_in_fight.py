# like poses_in_fight.py, in the canyon, with the size of the shelf at the end
import sys,collections,re;sys.path.insert(0,'/tmp')
from h import *
C=sys.argv[1];W=sys.argv[2];wing=int(sys.argv[3]);WAIT=int(sys.argv[4]) if len(sys.argv)>4 else 10
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[];ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=2,locale='th-TH')
    inv=[{'u':'a','id':W,'q':1,'r':9},{'u':'c','id':'darmor','q':1,'r':8}]+([{'u':'w','id':'wprism','q':1}] if wing else [])
    d=json.loads(sv('m',C,120,'main',inv,900000,50,{'basic':9},{'str':80,'agi':90,'vit':60,'int':80,'dex':99,'luk':1}));d['slots'][0]['map']='canyon';d['slots'][0]['eq']={'weapon':'a','armor':'c'}
    await ctx.add_init_script("if(!sessionStorage.getItem('__ld')){sessionStorage.setItem('__ld','1');localStorage.setItem('lumina-gfx','2');localStorage.setItem('lumina-online-v2',%s)}"%json.dumps(json.dumps(d)))
    A=await ctx.new_page();A.on('pageerror',lambda x:e.append(str(x)));await A.goto('http://localhost:8765/dbg.html');await A.wait_for_timeout(500);await A.click('#sxTitle');E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q);await A.wait_for_timeout(9000)
    await A.click('#bEnter');await A.wait_for_timeout(300);await A.click('[data-sx=lcode]');await A.fill('#lbCode','main');await A.click('[data-sx=lcodego]');await A.wait_for_function("()=>__g.me&&__g.MAP")
    r=await E("""(()=>{me.tut=9;me.god=1;NOGLW=0;const k=Object.keys(IT).find(k=>IT[k].k==='eq'&&IT[k].ev==='wr');const w=me.inv.find(x=>x.u==='w');if(w){w.id=k;me.eq.wing='w'}const line=[];let q=me.c;while(q){line.push(q);q=CLS[q].base}me.hot=[];for(const s in SKL)if(line.includes(SKL[s].j)&&!SKL[s].pas&&skCat(s)==='atk'&&me.hot.length<5){me.sk[s]=SKL[s].max;me.hot.push(s)}me._eb=null;return[MAP.id,me.hot,lookEv(me)]})()""")
    await A.wait_for_timeout(WAIT*1000)
    snap="(()=>[[...HFS.keys()],MSPR.size,SFC.size,Math.round(performance.now()),mobs.size,HWI])()"
    s0=await E(snap);print(C,W,'wing' if wing else '-',r,'mobs',s0[4],'kept',len(s0[0]),'warm step',s0[5])
    await E("""(()=>{GP.p0=[me.x,me.y];GP.ft=1;window.__mk=[];const h=hStore;let L=new Set(HFS.keys());window.__iv=setInterval(()=>{gpFight();for(const k of HFS.keys())if(!L.has(k)){L.add(k);window.__mk.push(k)}},120);return 0})()""")
    for k in range(4):
      await A.wait_for_timeout(7000);m=await A.evaluate("()=>window.__mk.splice(0)");s1=await E(snap)
      print('  sec',k*7,'-',k*7+7,'new poses',len(m),dict(collections.Counter(re.sub(r'[\d./].*','',x.split('|')[-1]) if not re.match(r'f[01h]',x.split('|')[-1]) else x.split('|')[-1][:3] for x in m)),'mob pics',s1[1]-s0[1],'small',s1[2]-s0[2]);s0=s1
    print('shelf',await E("[HFS.size,HFB/1048576|0,HFMAX/1048576|0]"));print(e[:2]);await b.close()
asyncio.run(main())
