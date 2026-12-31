# v0.99633 the four keepers of the land: they come by themselves at a fair place, art not cut off, moves in all phases with a place to stand, calm end with a sentence, cards
import sys;sys.path.insert(0,'/tmp')
from h import *
import base64
ok=bad=0
def T(n,c,x=''):
    global ok,bad
    ok+=bool(c);bad+=not c;print('ok ' if c else 'BAD',n,'' if c else x)
K=[('kstag','forest','root'),('ktort','desert','flood'),('ksnail','mushwood','spor'),('klion','canyon','bolt')]
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[];ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=2,locale='th-TH')
    A=await page(ctx,e,'x',sv('t','rk',120,'main',[],9000,50,{'basic':9}));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q);W=A.wait_for_timeout
    await E("(me.tut=9,me.gm=1,me.god=1,GFX=2,0)")
    r=await E("MT.map((T,i)=>[T.dv,i]).filter(a=>/^k(stag|tort|snail|lion)$/.test(a[0])&&!MT[a[1]].minion).map(([k,i])=>{MSPR.clear();SPB=9;let cut=0,mx=0;for(let q=0;q<MFR;q++){SPB=9;const S=mobSprite(MT[i],i,q,0);const T=MT[i],W=T.r*1.7+24+(T.bx||0);if(S.x<=-W+1||S.x+S.w>=W-1||S.y<=-((T.h||40)*1.3+58)+1)cut++;mx=Math.max(mx,-S.y)}return[k,cut,Math.round(mx),MT[i].h]})");print('  ',r);T('art not cut off at the edge, name above the head',all(x[1]==0 and x[3]>=x[2]-22 for x in r),r)
    for k,mp,mv in K:
      await E(f"(closeDlg(),warping=false,BTM={{}},setMap('{mp}'),me.x=me.tx=BOSS.x-60,me.y=me.ty=BOSS.y+130,0)");await W(700)
      d=await E("(()=>{const B=BOSS,o=[...MAP.portals.map(p=>dist(p.x,p.y,B.x,B.y)),dist(MAP.arrive.x,MAP.arrive.y,B.x,B.y)];if(MAP.garden)o.push(dist(MAP.garden.x,MAP.garden.y,B.x,B.y)-MAP.garden.r);if(MAP.oasis)o.push(dist(MAP.oasis.x,MAP.oasis.y,B.x,B.y)-MAP.oasis.r);return Math.round(Math.min(...o))})()");T(f'{k}: far from gates, camp and arrival',d>420,d)
      await E("(bossAt=now()+200,0)");got=0
      for _ in range(40):
        await W(150)
        if await E(f"[...mobs.values()].some(m=>MT[m.t].dv==='{k}')"):got=1;break
      T(f'{k}: comes by itself',got)
      await E(f"(()=>{{const m=[...mobs.values()].find(m=>MT[m.t].dv==='{k}');window.__m=m.id;window.__ev=[];if(!window.__h){{window.__h=1;const B=bossEvent;bossEvent=function(...a){{window.__ev.push([a[0],now(),...a.slice(1,9)]);return B.apply(this,a)}}}}return 0}})()")
      saw={};calm=''
      for ph,hp in((1,.9),(2,.5),(3,.2)):
        await E(f"(()=>{{const m=mobs.get(window.__m);m.hp=MT[m.t].hp*{hp};window.__ev.length=0;return 0}})()");shot=0
        for i in range(46):
          await W(330);await E("(()=>{const m=mobs.get(window.__m);if(!m)return 0;m.hp=MT[m.t].hp*%s;me.x=me.tx=BOSS.x+Math.cos(now()/2600)*110;me.y=me.ty=BOSS.y+80+Math.sin(now()/2600)*50;for(const[k,q]of mobs)if(q.b>=0&&dist(q.x,q.y,m.x,m.y)<500)mobs.delete(k);return 0})()"%hp)
          if not shot and await E("lev.some(v=>v.k==='%s'&&!v.done&&now()>v.start+650)"%mv):shot=1;await A.screenshot(path=f'/tmp/o/{k}_{ph}.png')
          if ph==2 and k=='ktort' and i==8:
            r=await E("(()=>{const m=mobs.get(window.__m),S=BST.get(m.id),a=S&&S.arm>now(),c=m.core;if(c)mobs.delete(c);return[a,!!c]})()");T('ktort: shell shut, a stone beside it',r==[True,True],r)
        saw[ph]=await E("[...new Set(window.__ev.map(v=>v[0]))]")
      print('  ',k,saw);T(f'{k}: own move, more in phase 2, a chance to hit',mv in saw[1] and len(set(saw[2])-set(saw[1]))>0 and ('stag' in saw[2]+saw[3]),saw)
      if k=='ksnail':T('soldiers, three at most',0<await E("[...mobs.values()].filter(m=>m.t===LKSO).length")<=3)
      await E("(()=>{const m=mobs.get(window.__m);m.dm={[my6()]:1e6};bPart(m,my6(),5);m.hp=0;killMob(m);return 0})()");await W(1500);r=await E("[document.querySelector('#bban,.bban,#bBan')?document.querySelector('#bban,.bban,#bBan').textContent:(bBanEl?bBanEl.textContent:''),logAll.slice(-6).join('|'),bossAt>now()]");await A.screenshot(path=f'/tmp/o/{k}_end.png')
      say=await E(f"MT.find(T=>T.dv==='{k}').say");T(f'{k}: calms down and speaks',say in r[0] and 'สงบลงแล้ว' in r[1] and r[2],r)
    r=await E("""(()=>{const o=[],Ks=['kstag','ktort','ksnail','klion'];for(const bk of Ks)for(const ph of[1,2,3])for(const w of['a','b','c']){const L=[],B=bossEvent,La=bLater,SM=lkSold,C=bStag;let dl=0;const m={id:'z',x:700,y:700,t:MT.findIndex(T=>T.dv===bk),bc:{a:1e15,b:1e15,c:1e15}};m.bc[w]=0;bossEvent=(k,x,y,r,d,bt,a,len)=>{if(BZK[k])L.push({k,x,y,r,a:a||0,L:len||0,at:dl+d})};bLater=(m,d,f)=>{const s=dl;dl+=d;f();dl=s};lkSold=()=>{};bStag=()=>{};
     try{TKA[bk](m,1,1,ph,{x:770,y:760,p:'q'},()=>({x:770,y:760,p:'q'}))}finally{bossEvent=B;bLater=La;lkSold=SM;bStag=C}
     for(const q0 of L){const G=L.filter(v=>Math.abs(v.at-q0.at)<250);let near=1e9;for(let u=0;u<360;u+=6)for(let q=0;q<420;q+=14){const x=770+Math.cos(u/57.3)*q,y=760+Math.sin(u/57.3)*q*.6;if(!G.some(v=>bIn(v,x,y)))near=Math.min(near,q)}if(near>240)o.push([bk,ph,w,near])}}return o})()""");T('always a free spot within reach',not r,r[:4])
    r=await E("""(()=>{const C=['c_kstag','c_ktort','c_ksnail','c_klion'];return[C.map(c=>MT[(iconCardMob(),cardMob[c])].dv),['forest','desert','mushwood','canyon'].map((m,i)=>albCards()[m].some(a=>a[0]===C[i])),MT.filter(T=>T.say).flatMap(T=>[...T.dr,...T.mvp].map(d=>d[0])).filter(id=>!IT[id]),C.map(c=>cardTier(c))]})()""");T('cards: right monster, in the album of their map, every drop exists',r[0]==['kstag','ktort','ksnail','klion'] and all(r[1]) and not r[2] and set(r[3])=={'b'},r)
    u=await E("(()=>{const c=document.createElement('canvas');c.width=1420;c.height=530;const x=c.getContext('2d');x.fillStyle='#3a3870';x.fillRect(0,0,1420,530);['c_kstag','c_ktort','c_ksnail','c_klion'].forEach((k,i)=>mcCard(x,k,10+i*353,8,.68));return c.toDataURL('image/png')})()");open('/tmp/o/k_cards.png','wb').write(base64.b64decode(u.split(',')[1]))
    T('no page errors',not e,e[:2]);print(f'{ok}/{ok+bad}');await b.close()
asyncio.run(main())
