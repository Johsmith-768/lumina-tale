# v0.99632 tower keepers: moves of their own in all three phases, always a place to stand; achievements; picture for shared links
import sys;sys.path.insert(0,'/tmp')
from h import *
ok=bad=0
def T(n,c,x=''):
    global ok,bad
    ok+=bool(c);bad+=not c;print('ok ' if c else 'BAD',n,'' if c else x)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[];ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=2,locale='th-TH')
    A=await page(ctx,e,'x',sv('t','rk',120,'main',[],9000,50,{'basic':9}));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q);W=A.wait_for_timeout
    await E("(me.tut=9,me.gm=1,me.god=1,GFX=2,warping=false,0)");r=await E("MT.filter(T=>TKA[T.bk]&&T.bk.startsWith('tw')).map(T=>[T.bk,T.lv])");T('three keepers, own moves',sorted(x[0] for x in r)==['twfurn','twgate','twstar'],r);T('the first keeper of old stays',await E("MT[TWB].bk==='knight'"))
    import os;os.makedirs('/tmp/o',exist_ok=True)
    for bk,mp in(('twgate','tower'),('twfurn','tower3'),('twstar','tower4')):
      await E(f"(closeDlg(),warping=false,setMap('{mp}'),TW={{r:'t',f:0,s:9,t:now()+1e9}},me.x=me.tx=700,me.y=me.ty=760,mobs.clear(),lev.length=0,0)");await W(500)
      await E(f"(()=>{{const i=MT.findIndex(T=>T.bk==='{bk}'),m=spawnMob(i,700,620,-2);window.__m=m.id;window.__ev=[];const B=bossEvent;if(!window.__h){{window.__h=1;bossEvent=function(...a){{window.__ev.push([a[0],bPh(mobs.get(window.__m)||{{hp:1,t:i}}),...a.slice(1,9),now()]);return B.apply(this,a)}}}}return 0}})()")
      shots={'twgate':'gwall','twfurn':'anchor','twstar':'beam'};saw={}
      for ph,hp in((1,.9),(2,.5),(3,.2)):
        await E(f"(()=>{{const m=mobs.get(window.__m);m.hp=MT[m.t].hp*{hp};m.bc=m.bc||{{a:0,b:0,c:0}};me.x=me.tx=700+{ph}*30;me.y=me.ty=760;window.__ev.length=0;return 0}})()")
        got=0
        for i in range(44):
          await W(400);await E("(()=>{const m=mobs.get(window.__m);if(m){m.x=cl(m.x,500,900);m.y=cl(m.y,520,700);m.hp=Math.max(m.hp,MT[m.t].hp*%s)}for(const[k,q]of mobs)if(k!==window.__m)mobs.delete(k);return 0})()"%(hp-.02))
          if not got and await E("lev.some(v=>v.k==='%s'&&!v.done&&now()>v.start+700)"%shots[bk]):got=1;await A.screenshot(path=f'/tmp/o/{bk}{ph}.png')
        saw[ph]=await E("[...new Set(window.__ev.map(v=>v[0]))]")
      print('  ',bk,saw);T(bk+': new moves in phase 1, more in 2, stagger in 3',shots[bk] in saw[1] and len(set(saw[2])-set(saw[1]))>0 and 'stag' in saw[3],saw)
    # a place to stand: for each batch of warnings that go off within 250 ms of each other some free spot close by
    r=await E("""(()=>{const t0=now(),o=[];for(const bk of Object.keys(TKA))for(const ph of[1,2,3]){const L=[],B=bossEvent,La=bLater;let dl=0;const m={id:'z',x:700,y:640,t:MT.findIndex(T=>T.bk===bk),bc:{a:0,b:1e15,c:1e15}};
     for(const w of['a','b','c']){m.bc={a:1e15,b:1e15,c:1e15};m.bc[w]=0;L.length=0;bossEvent=(k,x,y,r,d,bt,a,len)=>{if(BZK[k])L.push({k,x,y,r,a:a||0,L:len||0,at:dl+d})};bLater=(m,d,f)=>{const s=dl;dl+=d;f();dl=s};
      try{TKA[bk](m,1,1,ph,{x:760,y:700,p:'q'},()=>({x:760,y:700,p:'q'}))}finally{bossEvent=B;bLater=La}
      L.sort((a,b)=>a.at-b.at);for(let i=0;i<L.length;i++){const G=L.filter(v=>Math.abs(v.at-L[i].at)<250);let near=1e9;for(let u=0;u<360;u+=6)for(let q=0;q<420;q+=14){const x=760+Math.cos(u/57.3)*q,y=700+Math.sin(u/57.3)*q*.6;if(!G.some(v=>bIn(v,x,y)))near=Math.min(near,q)}if(near>260)o.push([bk,ph,w,near])}}}return o})()""");T('always a free spot within reach',not r,r[:4])
    await E("(setMap('field'),me.gm=0,0)")
    r=await E("""(()=>{const L=['map11','tale1','side8','nc5','nc15','pdex','fork1','lim2','tw4','mini50','guild','mkt5'],z=L.filter(k=>!ACHM[k]);const p=migrate(newChar('a',1,'main'));p.cn={};const a=L.filter(k=>{const[c,n]=ACHM[k][3](p);return c>=n});
     p.vis=['forest','desert','dungeon','mushwood','cathedral','icecastle','canyon','volcano','abyss','starfall','mfactory'];p.tal=1;p.sx=5;p.nc={h:Object.fromEntries(NCK.map(k=>[k,1])),q:{}};p.pdex=Object.fromEntries(Object.keys(PETS).map(k=>[k,1]));p.fk={hmf:1};p.lim=['a','b'];p.cn={twc:8,mini:50,mks:5};p.gd={id:'a',n:'b'};const b=L.filter(k=>{const[c,n]=ACHM[k][3](p);return c<n});return[z,a,b,NCK.length,new Set(ACH.map(a=>a[0])).size===ACH.length]})()""");T('12 achievements: none for a new character, all can be reached',r[0]==[] and r[1]==[] and r[2]==[] and r[3]>=15 and r[4],r)
    await E("(achUI(),0)");await W(300);T('page opens',await E("dlgKind==='ach'"));await E("(closeDlg(),0)")
    s=open('/home/claude/src/proj/online/index.html').read();import os.path;T('shared link: title, text, picture',all(k in s for k in('og:title','og:description','icons/share-1.jpg')) and os.path.getsize('/home/claude/src/proj/online/icons/share-1.jpg')<300000)
    T('no page errors',not e,e[:2]);print(f'{ok}/{ok+bad}');await b.close()
asyncio.run(main())
