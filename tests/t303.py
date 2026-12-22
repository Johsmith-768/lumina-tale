# v0.9.942: what every skill SHOWS. Overhead name = the skill's own name (also on a friend's screen), the % in the description = the % really used, a damage number appears for every attack, stalkers copy the right skill, card procs keep their "Auto" name.
import asyncio,sys,json,re
sys.path.insert(0,'/tmp')
from h import page,sv
from playwright.async_api import async_playwright
NONAME={'stl','hide','resu'}   # resu needs a fallen friend; the others have no name on purpose (stealth); stl shows what was stolen
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[];ok=0;n=0
    ctx=await b.new_context(viewport={'width':390,'height':780},locale='th-TH');await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
    def chk(c,msg):
      nonlocal ok,n;n+=1;ok+=bool(c);print('OK ' if c else 'FAIL',msg)
    A=await page(ctx,errs,'A',sv('มะลิ','jm',110,'hx',[],999999,50,{'basic':9,'aid':1}));EA=lambda s:A.evaluate("s=>__g['(('+s+'))']",s);W=A.wait_for_timeout;await W(1500)
    # pd/md return the percent itself (as damage x1), num() is recorded
    await EA("(gUser=true,me.tut=9,window.__duskT=0,me.st={str:99,agi:80,vit:60,int:99,dex:99,luk:30},window.__pd=pd,window.__md=md,window.__num=num,num=(...a)=>{(window.__N=window.__N||[]).push([String(a[2]),a[5]||0,a[0],a[1]]);return window.__num(...a)},me.x=me.tx=TOWN.x+640,me.y=me.ty=TOWN.y+15,0)")
    ids=await EA("Object.keys(SKL).filter(k=>!SKL[k].pas)");badN=[];badD=[];noNum=[];chkd=0
    await EA("(me.sk=Object.fromEntries(Object.keys(SKL).map(k=>[k,SKL[k].max])),0)")
    for lvl in(1,99):
     for k in ids:
      r=await A.evaluate("""([k,lvl])=>__g[`((()=>{const id='${k}',s=SKL[id],l=Math.min(s.max,${lvl});me.c=s.j;me._jbk='';me._eb=null;me.sk=Object.fromEntries(Object.keys(SKL).map(q=>[q,q===id?l:SKL[q].pas?SKL[q].max:1]));me.sk.lum=id==='lum'?1:0;me.skm={};me.eq={};me.inv=[];const ks=['as','gx'].includes(me.c)?'katar':DEFW[me.c]||'dagger',w=Object.entries(IT).find(([q,I])=>I.k==='eq'&&I.sl==='weapon'&&I.wt===ks&&canJob(I,me.c)&&!I.two)||Object.entries(IT).find(([q,I])=>I.k==='eq'&&I.sl==='weapon'&&I.wt===ks);if(w)equip(addItem(w[0],1));if(me.c==='tp'||me.c==='lu'){const h=Object.entries(IT).find(([q,I])=>I.k==='eq'&&I.sl==='shield'&&canJob(I,me.c));equip(addItem(h[0],1))}
       for(const q of[...mobs.keys()])mobs.delete(q);const m=spawnMob(MT.findIndex(T=>!T.boss&&T.lv>=20&&T.lv<40&&!T.mg&&T.sz==='m'),me.x+70,me.y,-1);m.hp=m.mhp=9e6;pd=(q,p)=>p;md=(q,p)=>p;me.shout=null;me.hid=id==='raid'?now()+9e3:0;me._wh=id==='raid';me.jyS=id==='jmu'?15:10;me.jyT=now();me.jyC=me.jmC=me.jmU=0;me.z=1e6;me.buffs={};window.__N=[];const h=m.hp,out={};const G=GZ.length;
       if(GAOE[id])execG(id,m.rx,m.ry,l);else exec(id,m,l);const wv=GZ.slice(G).flatMap(z=>z.w);const o=R;for(const w of wv){w.done=1;w.fn()}
       out.d=h-(mobs.get(m.id)||{hp:h}).hp;out.s=me.shout&&me.shout.s;out.n=s.n;out.desc=typeof s.d==='function'?s.d(l):s.d||'';out.num=window.__N.filter(q=>Math.abs(q[2]-me.x)<400&&Math.abs(q[3]-me.y)<300).length;out.nums=window.__N.slice(0,8);out.tg=s.tg;out.waves=wv.length;GZ.length=G;pd=window.__pd;md=window.__md;mobs.delete(m.id);me.x=me.tx=TOWN.x+640;return out})())`]""",[k,lvl])
      if k not in NONAME and (r['s'] or '').rstrip('!')!=r['n']:badN.append((k,r['s'],r['n']))
      if r['d']>0 and r['num']==0:noNum.append(k)
      ds=r['desc'].replace(',','')
      pc=[float(x) for x in re.findall(r'([\d.]+)%',ds)]
      if r['d']>0 and pc and k not in('heal','hh','clay','blitz'):
        chkd+=1;tm=[1]+[float(x) for x in re.findall(r'(\d+) (?:ครั้ง|ลูก|ดอก|ระลอก)',ds)]+[2,3]
        if not any(abs(q*t-r['d'])<=max(4,r['d']*.012) for q in pc for t in tm):badD.append((k,lvl,r['d'],r['desc'][:70]))
    chk(not badN,f'overhead name is the skill name for {len(ids)} skills {badN[:9]}');chk(not noNum,f'every attack shows a number near the target {sorted(set(noNum))}');chk(not badD,f'description % = real % ({chkd} checks) {badD[:8]}')
    # stalker copies
    r=await EA("(()=>{const o={rx:me.x+50,ry:me.y,c:'ac',p:{}};me.c='sc';me.sk={plag:10,rpd:10};const q=[];for(const k of['hl','hh','kbl','ctm','lov','ts','adr','heal','mam']){me.cp='';tryCopy(k,o);q.push([k,me.cp])}me.cp='';return q})()");chk(dict(map(tuple,r))=={'hl':'','hh':'','kbl':'','ctm':'','lov':'lov','ts':'ts','adr':'adr','heal':'heal','mam':'mam'},f'copies the skill really used {r}')
    r=await EA("(()=>{const k=[];const _p=playFx;playFx=(e,o)=>{k.push(e[1]);return _p(e,o)};me.c='wz';const G=GZ.length;const m=spawnMob(10,me.x+70,me.y,-1);m.hp=9e6;execG('lov',m.rx,m.ry,10);for(const z of GZ.slice(G))for(const w of z.w){w.done=1;w.fn()}GZ.length=G;playFx=_p;return k})()");chk('ts' not in r and r.count('n')==4,f'lightning storm plays only its own effect {r}')
    # numbers on time, each wave apart
    r=await EA("(()=>{const G=GZ.length,q={};for(const id of['lov','magnus']){me.c=SKL[id].j;for(const x of[...mobs.keys()])mobs.delete(x);const m=spawnMob(10,me.x+70,me.y,-1);m.hp=9e6;const t0=now();window.__N=[];execG(id,m.rx,m.ry,10);const z=GZ[GZ.length-1];q[id]=z.w.map(w=>{window.__N=[];w.done=1;w.fn();return Math.round(w.at-t0+window.__N[0][1])})}GZ.length=G;return q})()") 
    chk(all(b-a>=200 for v in r.values() for a,b in zip(v,v[1:])),f'wave numbers come one by one {r}')
    # proc names
    r=await EA("(()=>{const _d=der;const m=spawnMob(10,me.x+70,me.y,-1);m.hp=9e6;const q=[];for(const e of[{acF:101},{acC:101},{acL:101},{acM:101}]){der=x=>Object.assign({},_d(x),{eb:Object.assign({},_d(x).eb,e)});me.shout=null;try{cardProc(m,100)}catch(x){q.push(x.message)}q.push(me.shout&&me.shout.s)}der=x=>Object.assign({},_d(x),{eb:{acN:101}});cardHurt();q.push(me.shout.s);der=_d;return q})()");chk(all((x or '').startswith('Auto') for x in r),f'card procs keep their name {r}')
    chk(await EA("(()=>{me.shout=null;pushFx('hbt',me.x,me.y,0,0,50);pushFx('heu',me.x,me.y,me.x+50,me.y,50,1);return me.shout===null})()"),'being healed by a bot or the nurse does not shout')
    # friend
    B=await page(ctx,errs,'B',sv('บี','kn',90,'hx',[],100),slot=1) if False else await page(ctx,errs,'B',sv('บี','kn',90,'hx',[],100));EB=lambda s:B.evaluate("s=>__g['(('+s+'))']",s);await EB("(gUser=true,me.tut=9,me.x=me.tx=%s,me.y=me.ty=%s,0)"%(await EA("me.x"),await EA("me.y+80")));await W(1800)
    got=[]
    for k in('hl','hh','kbl','ctm'):
      await EA("(pushFx('%s',me.x,me.y,me.x+60,me.y-20,%d,1),0)"%(k,777));await W(700);got.append(await EB("[...others.values()].map(o=>o.shout&&o.shout.s)[0]"))
    chk(got==['แสงศักดิ์สิทธิ์!!','ฮีลสวรรค์!!','พรอัศวิน!!','รถเข็นถล่ม!!'],f'a friend sees the right names {got}')
    chk(not errs,'no page errors %s'%errs[:3]);print(f'{ok}/{n}');await b.close()
asyncio.run(m())
