# v0.99631 fight sounds, plain style (combo: t469): file, exact start, every weapon and skill, material of the monster, falling, classic, missing file, loudness next to the music; writes a listening sample
import asyncio,sys,json,wave
sys.path.insert(0,'/tmp')
import numpy as np
from h import page,sv
from playwright.async_api import async_playwright
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);e=[];ok=n=0
    def T(t,c,x=''):
      nonlocal ok,n;n+=1;ok+=bool(c);print('OK  ' if c else 'FAIL',t,'' if c else x)
    ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=1,locale='th-TH')
    await ctx.add_init_script("if(!localStorage.getItem('lumina-audio'))localStorage.setItem('lumina-audio',JSON.stringify({bgm:.5,sfx:.8,amb:.5,fo:2}))");A=await page(ctx,e,'A',sv('l','gx',110,'main',[{'u':'w','id':'skatar','q':1}],900,42));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q)
    await E("(me.tut=9,me.god=1,hostTick=()=>{},me.eq.weapon='w',me._eb=null,0)")
    for _ in range(60):
      if await E("!!FS.buf"):break
      await A.wait_for_timeout(250)
    T('loaded by itself',await E("fsOn()"),await E("[FS.bad,FS.busy]"));T('mark found where it should be',abs(await E("FS.z")-.1)<.006 or await E("FS.z")<.17,await E("FS.z"));print('   mark at',await E("FS.z"))
    r=await E("""(()=>{const x=FS.buf.getChannelData(0),R=FS.buf.sampleRate,o=[];for(const n in FS.ix)if(n[0]!=='2')for(const[a,d]of FS.ix[n]){const i=((FS.z+a)*R)|0,k=(d*R)|0;let q=0,p=0;for(let j=0;j<k;j++)q=Math.max(q,Math.abs(x[i+j]));for(let j=-(.05*R|0);j<-(.012*R);j++)p=Math.max(p,Math.abs(x[i+(j|0)]));if(q<.04||p>q*.12)o.push([n,q,p])}return o})()""");T('every clip is there, with silence before it',not r,r)
    kinds=await E("[...new Set(FC.F0.toString().match(/case'[a-z0-9]+'/g).map(s=>s.slice(5,-1)))]");bad=[]
    for k in kinds:
      q=await E(f"(()=>{{FS.v=[];FS.t={{}};const n=FS.n;fxSound('{k}',me.x,me.y,me.x+40,me.y,10,3,null);return FS.n-n}})()")
      if q<1 and k!='prov':bad.append(k)  # prov = the old buff sound
      await A.wait_for_timeout(20)
    T(f'all {len(kinds)} kinds of blows and skills sound',not bad,bad)
    w=await E("""(()=>{const o={};const F=fsPlay,L=[];fsPlay=(n)=>{L.push(n);return true};const W=fsWt;for(const w of['sword','two','dagger','katar','mace','staff','none','bow']){fsWt=()=>w;L.length=0;fsFx(w==='bow'?'ar':'sw',0,0,0,0,5,0,null);o[w]=L.join()}fsPlay=F;fsWt=W;return o})()""");T('each weapon has its own blow',len(set(w.values()))==8,w)
    g=await E("""(()=>{const o={};for(const T of MT)if(T.d)o[T.d]=fsMat(T);return o})()""");print('  ',{k:[d for d in g if g[d]==k] for k in set(g.values())});T('six kinds of bodies in use',len(set(g.values()))==6)
    r=await E("""(()=>{const L=[],F=fsPlay;fsPlay=(n)=>{L.push(n);return true};const M=[...mobs.values()][0];const t=M.t;const o=[];for(const d of['slime','golem']){M.t=MT.findIndex(T=>T.d===d);L.length=0;fxSound('sw',me.x,me.y,M.rx,M.ry-MT[M.t].r,5,0,null);fsDie(MT[M.t],me.x,me.y);o.push(L.join())}M.t=t;L.length=0;sfx('hurt');sfx('block',.6);sfxAt('hit',me.x,me.y,1);sfx('ui');o.push(L.join());fsPlay=F;return o})()""");T('slime and golem: hit and fall differently',"soft" in r[0] and "d_soft" in r[0] and "stone" in r[1] and "d_hard" in r[1],r);T('hurt, block, boss blow; buttons as before',r[2]=='hurt,block,earth',r[2])
    r=await E("(()=>{FS.v=[];FS.t={};const n=FS.n;for(let i=0;i<60;i++){FS.t={};fxSound('sw',me.x,me.y,me.x+40,me.y,10,3,null)}return FS.n-n})()");T('never more than 16 at once',r<=16,r)
    r=await E("(()=>{const o={rx:0,ry:0,p:{c:'rk',wt:'sword',n:'z'}};FS.v=[];FS.t={};const n=FS.n;fxSound('sw',me.x+2000,me.y,me.x+2000,me.y,5,0,o);const a=FS.n-n;fxSound('sw',me.x+100,me.y,me.x+130,me.y,5,0,o);return[a,FS.n-n]})()");T('others: far away silent, near heard',r[0]==0 and r[1]>0,r)
    # listening sample: record what comes out of the effects and of the music
    await E("""(()=>{const c=AU.ctx,mk=(src,k)=>{const s=c.createScriptProcessor(4096,2,2);window[k]=[[],[]];s.onaudioprocess=e=>{if(window.__rec)for(const h of[0,1])window[k][h].push(new Float32Array(e.inputBuffer.getChannelData(h)))};src.connect(s);s.connect(c.destination)};mk(AU.fx,'__fx');mk(NGM.gn||AU.bg,'__mu');return 0})()""")
    mob=lambda d:E(f"(()=>{{const M=[...mobs.values()][0];M.t=MT.findIndex(T=>T.d==='{d}');M.rx=M.x=me.x+40;M.ry=M.y=me.y+10;return 0}})()")
    fx=lambda k,c=0:E(f"(()=>{{const M=[...mobs.values()][0];fxSound('{k}',me.x,me.y-28,M.rx,M.ry-MT[M.t].r,10,{c},null);return 0}})()")
    await A.wait_for_timeout(1500);await A.evaluate("()=>{window.__rec=1}");await E("(window.__W=fsWt,0)")
    for w,d in(('katar','slime'),('sword','skel'),('two','golem'),('mace','fknight'),('bow','wolf'),('dagger','wisp')):
      await mob(d);await E(f"(fsWt=()=>'{w}',0)")
      for i,k in enumerate(['sw','sw','h3']):await fx('ar' if w=='bow' and k=='sw' else k,1 if i==2 else 0);await A.wait_for_timeout(430)
      await E(f"(fsDie(MT[[...mobs.values()][0].t],me.x+40,me.y),0)");await A.wait_for_timeout(650)
    for k,c in(('fball',0),('cb',4),('lb',4),('nb',0),('adr',0),('cxi',0),('ms',0)):await fx(k,c);await A.wait_for_timeout(1250)
    await E("(sfx('hurt'),0)");await A.wait_for_timeout(400);await E("(sfx('block',.6),0)");await A.wait_for_timeout(400);await E("(fsDie({d:'golem',boss:1},me.x,me.y),0)");await A.wait_for_timeout(2300);await A.evaluate("()=>{window.__rec=0}")
    sr=await E("AU.ctx.sampleRate");R={}
    for k in('__fx','__mu'):
      v=await A.evaluate("k=>{const o=[];for(const h of[0,1]){const L=window[k][h],n=L.reduce((a,x)=>a+x.length,0),y=new Int16Array(n);let i=0;for(const x of L){for(let j=0;j<x.length;j++)y[i+j]=Math.max(-1,Math.min(1,x[j]))*32767;i+=x.length}let s='';const u=new Uint8Array(y.buffer);for(let i=0;i<u.length;i+=32768)s+=String.fromCharCode.apply(null,u.subarray(i,i+32768));o.push(btoa(s))}return o}",k)
      import base64;R[k]=np.stack([np.frombuffer(base64.b64decode(x),'<i2') for x in v])/32768
    x=R['__fx'];mu=R['__mu'];rms=lambda y:20*np.log10(np.sqrt((y*y).mean())+1e-9);seg=int(sr*.05);E50=[rms(x[:,i:i+seg]) for i in range(0,x.shape[1]-seg,seg)]
    print('   effects: peak %.2f, loudest 50 ms %.1f dB, typical blow %.1f dB; music %.1f dB, peak %.2f'%(np.abs(x).max(),max(E50),np.percentile(E50,85),rms(mu),np.abs(mu).max()));T('no clipping',np.abs(x).max()<.98,np.abs(x).max())
    for f,y in(('fx',x),('all',np.clip(x+mu[:,:x.shape[1]],-1,1) if mu.shape[1]>=x.shape[1] else x)):
      w=wave.open(f'/tmp/o/fight_{f}.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(int(sr));w.writeframes((y.T*32767).astype('<i2').tobytes());w.close()
    # classic, remembered; missing file
    await E("(fsWt=window.__W,soundUI(),0)");await A.evaluate("()=>document.querySelector('[data-fsn=c]').click()");r=await E("(()=>{const n=FS.n;fxSound('sw',me.x,me.y,me.x+40,me.y,10,0,null);return[FS.n-n,AU.fo,JSON.parse(localStorage.getItem('lumina-audio')).fo]})()");T('classic: the old sounds, remembered',r==[0,1,1],r);await A.evaluate("()=>document.querySelector('[data-fsn=n]').click()");T('and back',await E("fsOn()"))
    await E("(wS='snd',soundUI(),0)");await A.wait_for_timeout(300);await A.screenshot(path='/tmp/o/t428.png')
    c2=await b.new_context(viewport={'width':360,'height':748},locale='th-TH');await c2.route('**/fight-1.mp3',lambda r:r.abort());B=await page(c2,e,'B',sv('l','kn',60,'main',[],900,42));await B.wait_for_timeout(6500);r=await B.evaluate("()=>{const g=__g;g['((fxSound(\"sw\",me.x,me.y,me.x+40,me.y,10,0,null),sfx(\"block\",.6),0))'];return[g['fsOn()'],g['FS.bad']]}");T('no file: the old sounds go on, a few tries only',r[0] is False and 1<=r[1]<=3,r)
    T('no page errors',not e,e[:2]);print(f'{ok}/{n}');await b.close()
asyncio.run(m())
