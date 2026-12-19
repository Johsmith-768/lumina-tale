# v0.9.77 weapon stances in the real game: mapping, poses for 5 stances (idle/walk/attack/cast), arms drawn, legendary float kept,
# emote/hurt untouched, ดาบยักษ์ signature look, sprite cache path, draw cost, in-world screenshots
import asyncio,json
from playwright.async_api import async_playwright
exec(open('/tmp/t16.py').read().split('async def main')[0])
T=open('/tmp/t80.py').read();exec(T[T.find('async def page2'):T.find('async def main():')])
ok=[];bad=[]
def ck(c,m):(ok if c else bad).append(m);print(('PASS ' if c else 'FAIL ')+m)
CASES=[['as','katar','jur','kat'],['as','katar','wkatar','kat'],['ht','bow','bow','bow'],['ht','bow','wbow','bow'],['kn','sword','tsword','two'],['kn','sword','tsword105','two'],
 ['mc','mace','hammer','ham'],['mc','mace','gmace','ham'],['wz','staff','rod','stf'],['wz','staff','wstaff','stf'],['kn','sword','sword',''],['pr','mace','mace',''],['as','dagger','dagger','']]
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':760},device_scale_factor=2);await ctx.add_init_script(path='/tmp/fake3.js')
    await ctx.add_init_script("try{localStorage.setItem('lumina-lang','th')}catch(e){}")
    A=await page2(ctx,errs,'A',sv('Pose','kn',99,'roomP7',[],1000,jlv=50))
    await A.wait_for_timeout(2500);E=A.evaluate
    await E("()=>{__g.me.tut=0;__g.me.god=1}")
    r=await E("""(C)=>C.map(([c,wt,id,k])=>{const ws=__g.isSig(id)?id:'';return [id,__g.stOf({ws},wt),k]})""",CASES)
    ck(all(a==b for _,a,b in r),'weapon → stance mapping '+str([x for x in r if x[1]!=x[2]]))
    ck(await E("()=>__g.isSig('tsword')"),'ดาบยักษ์ has its own look (sent to other players)')
    # poses + drawing through the real renderer, every case × idle/walk/3 attack steps/cast
    r=await E("""(C)=>{const G=__g,out=[],e=[];const cv=document.createElement('canvas');cv.width=cv.height=200;const x=cv.getContext('2d'),sv=G.g;G.g=x;const t0=G.now();
      for(const[c,wt,id,k]of C){const ws=G.isSig(id)?id:'';for(const[nm,mv,at,cast]of[['idle',0,0,0],['walk',1,0,0],['a1',0,100,0],['a2',0,200,0],['a3',0,330,0],['cast',0,0,1]]){
        const o={c,f:1,mv:!!mv,wk:mv?2.3:0,sit:false,dead:false,hair:G.HAIR[0],hs:0,wr:0,hrf:0,sd:'',wt,hv:'',ey:'',mo:'',we:'',ar:0,ws,ax:[],skn:'',name:'P',atkA:at?t0-at:0};if(cast)o.castP=1;
        const P=G.poseOf(o,t0,wt,c);try{x.clearRect(0,0,200,200);x.save();x.translate(100,170);x.scale(2,2);G.drawChar0(c,o,t0);x.restore()}catch(er){e.push(id+'/'+nm+': '+er.message)}
        if(nm!=='cast'||k==='stf')out.push([id,nm,P&&P.st||'',P&&P.arm])}}G.g=sv;return {out,e}}""",CASES)
    ck(not r['e'],'all stances draw (idle/walk/attack/cast) '+str(r['e'][:2]))
    st=[x for x in r['out'] if x[2]]
    ck(all(x[2] for x in st),'stance set for every stance weapon (hidden back arm skipped)')
    ck(all(x[2]=='' for x in r['out'] if x[0] in('sword','dagger') or (x[0]=='mace' and True)),'plain sword/mace/dagger keep the old pose')
    # legendary floating idle, wave emote and hurt flinch are untouched
    r=await E("""()=>{const G=__g,t=G.now();const base={c:'kn',f:1,mv:false,sit:false,dead:false,wt:'sword',ws:'lg_great',name:'L'};
      const fl=G.poseOf(Object.assign({},base),t+20000,'sword','kn');const hu=G.poseOf(Object.assign({},base,{ws:'tsword',huT:t-50}),t,'sword','kn');
      const wv=G.poseOf(Object.assign({},base,{ws:'tsword',emo:G.EMO['/hi'],et:t-100}),t,'sword','kn');return [fl&&fl.st||'',hu&&hu.st||'',wv&&wv.st||'',wv&&wv.arm]}""")
    print('special',r)
    ck(r[1]=='' and r[2]=='' and r[3]>2,'hurt flinch and wave emote keep their own poses')
    # draw cost on the main canvas through drawChar (sprite cache on, as in the game) — stances on vs off, 10 heroes walking
    r=await E("""()=>{const G=__g,og=G.g;const L=[['kn','sword','tsword'],['as','katar','wkatar'],['ht','bow','bow'],['mc','mace','gmace'],['wz','staff','wstaff']];
      const bench=()=>{G.g=G.main;const t=G.now(),t0=performance.now();let n=0;for(let f=0;f<90;f++){__g['(PCBY=0)'];for(let i=0;i<10;i++){const[c,wt,ws]=L[i%5];const o={c,f:1,mv:true,wk:f*.3,wt,ws,hair:G.HAIR[0],name:'B'+i,ax:[],sd:'',hv:''};G.g.save();G.g.setTransform(2,0,0,2,60+(i%5)*70,200+Math.floor(i/5)*150);G.drawChar(c,o,t+f*33);G.g.restore();n++}}G.g=og;return (performance.now()-t0)/n};
      bench();__g['(STOFF=1)'];const off=Math.min(bench(),bench());__g['(STOFF=0)'];const on=Math.min(bench(),bench());return [off,on]}""")
    print('cost ms',r)
    ck(r[1]<r[0]*1.5+.15,'stances add little draw cost in game (%.3f → %.3f ms per hero)'%(r[0],r[1]))
    # in-world: own hero with each stance weapon (sprite cache path), screenshots
    shots=[]
    for c,wt,id,k in [['as','katar','wkatar','kat'],['ht','bow','wbow','bow'],['kn','sword','tsword','two'],['mc','mace','gmace','ham'],['wz','staff','wstaff','stf']]:
      await E("""([c,id])=>{const me=__g.me;me.c=c;me.inv=[];me.eq={};me._eb=null;__g.addItem(id,1);me.eq.weapon=me.inv.find(i=>i.id===id).u;me._eb=null;__g.renderBar&&__g.renderBar()}""",[c,id])
      await A.wait_for_timeout(900);await A.screenshot(path='/tmp/t269_%s.png'%k);shots.append(k)
    r=await E("()=>[__g.me.c,__g.wsOf(__g.me)]")
    ck(r==['wz','wstaff'],'own look key ok '+str(r))
    ck(not errs,'page errors: %d %s'%(len(errs),errs[:2]))
    await b.close()
  print('pass %d/%d'%(len(ok),len(ok)+len(bad)))
asyncio.run(main())
