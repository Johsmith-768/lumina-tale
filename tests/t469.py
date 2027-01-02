# v0.99679 fight sounds, combo style: second file, harder clips for my blows only, notes climb in the key of the map and thin out, reward for a fall, fanfare seldom, settings, missing file, loudness
import asyncio,sys,json,wave,base64
sys.path.insert(0,'/tmp')
import numpy as np
from h import page,sv
from playwright.async_api import async_playwright
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);e=[];ok=n=0
    def T(t,c,x=''):
      nonlocal ok,n;n+=1;ok+=bool(c);print('ok ' if c else 'BAD',t,'' if c else str(x)[:500])
    ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=1,locale='th-TH')
    A=await page(ctx,e,'A',sv('l','gx',110,'main',[{'u':'w','id':'skatar','q':1}],900,42));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q);W=A.wait_for_timeout
    await E("(me.tut=9,me.god=1,hostTick=()=>{},me.eq.weapon='w',me._eb=null,0)")
    for _ in range(80):
      if await E("fcOn()"):break
      await W(250)
    T('both files loaded by themselves',await E("fcOn()"),await E("[FC.bad,FS.bad]"))
    r=await E("(()=>{const x=FC.b.getChannelData(0),R=FC.b.sampleRate,o=[];for(const n in FS.ix)if(n[0]==='2')for(const[a,d]of FS.ix[n]){const i=((FC.z+a)*R)|0,k=(d*R)|0;let q=0,p=0;for(let j=0;j<k;j++)q=Math.max(q,Math.abs(x[i+j]));for(let j=-(.05*R|0);j<-(.012*R);j++)p=Math.max(p,Math.abs(x[i+(j|0)]));if(q<.04||p>q*.12)o.push([n,q,p])}return[o,Object.keys(FS.ix).filter(n=>n[0]==='2').length]})()");T('every new clip is there, with silence before it',not r[0] and r[1]>=12,r)
    # a log of what is really started
    await E("""(()=>{window.LG=[];const c=AU.ctx,S=c.createBufferSource.bind(c);c.createBufferSource=()=>{const s=S(),st=s.start.bind(s);s.start=(t,a,d)=>{const two=s.buffer===FC.b;let n='?';if(two||s.buffer===FS.buf)for(const k in FS.ix)if((k[0]==='2')===two)for(const[x,l]of FS.ix[k])if(a!=null&&a-(two?FC.z:FS.z)>=x-.002&&a-(two?FC.z:FS.z)<x+l)n=k;if(two||s.buffer===FS.buf)LG.push([n,s.playbackRate.value,t-c.currentTime]);return st(t,a,d)};return s};return 0})()""")
    blow="(now0=>0)(0)"
    hit=lambda k='sw',d=5,c=0,o='null',x='me.x+40':E(f"(()=>{{LG.length=0;FS.v=[];fxSound('{k}',me.x,me.y,{x},me.y,{d},{c},{o});return LG.slice()}})()")
    r=await hit();N=[x[0] for x in r];T('my blow: harder clips, the body still under it',N.count('2punch')>=1 and '2slash' in N and any(x in('soft','body','hard','stone','metal','air') for x in N) and not any(x in('cut','sw_kat') for x in N),N)
    r=await hit(o="{rx:0,ry:0,p:{c:'rk',wt:'sword',n:'z'}}",x='me.x+60');N=[x[0] for x in r];T('others: the plain clips',N and not any(x[0]=='2' for x in N),N)
    r=await hit(d=-1);T('a miss has no note and no reward','2note' not in [x[0] for x in r] and 'miss' in [x[0] for x in r],r)
    await E("(FC.n=0,FC.t=FC.nt=-1e9,0)");S=[]
    for i in range(60):
      await W(262);S.append([x[1] for x in await hit() if x[0]=='2note'])
    semi=[round(12*np.log2(x[0])) if x else None for x in S];up=[x for x in semi[:12] if x is not None];T('notes climb',len(up)>=9 and up==sorted(up) and up[0]<up[-1],semi);ex=[abs(12*np.log2(x[0])-round(12*np.log2(x[0]))) for x in S if x];T('exact pitch',max(ex)<.01,ex);a,bb=sum(x is not None for x in semi[12:40]),sum(x is not None for x in semi[42:]);T('thinner later: every second, then every fourth',10<=a<=15 and 2<=bb<=6,[a,bb]);T('only five notes of the scale',{x%12 for x in semi if x is not None}<={0,2,4,7,9},semi)
    r=await E("(()=>{const o={};const c=NGM.cur;for(const k of['day_town','tune_icecastle','tune_starfall','tune_volcano']){NGM.cur={n:k};o[k]=fcKey()}NGM.cur=c;return o})()");T('the key follows the tune',r=={'day_town':0,'tune_icecastle':-5,'tune_starfall':4,'tune_volcano':-7},r)
    await W(2600);r=await hit();T('a pause starts it over',await E("FC.n")==1 and '2note' not in [x[0] for x in r],r)
    die=lambda d='slime',bo='':E(f"(()=>{{LG.length=0;FS.v=[];fsDie({{d:'{d}'{bo}}},me.x+40,me.y);return LG.map(x=>x[0])}})()")
    await hit();r=await die();T('my kill: reward over the fall','2ko' in r and 'd_soft' in r,r)
    await W(300);await hit();await die();await W(300);await hit();r=await die();T('three quickly: fanfare','2multi' in r,r);R=[]
    for _ in range(4):await W(260);await hit();R+=await die()
    T('no second fanfare right away','2multi' not in R and R.count('2ko')==4,R)
    await W(1500);r=await die();T('a kill that is not mine: plain','2ko' not in r and 'd_soft' in r,r)
    await hit();r=await die('golem',',boss:1');T('a boss: its own fall and the fanfare','d_boss' in r and '2multi' in r,r)
    await W(1300);r=await hit('crk',50);N=[x[0] for x in r];T('a big skill booms','2boom' in N,N);T('healing has no note','2note' not in [x[0] for x in await hit('heal',5)])
    r=await E("(()=>{LG.length=0;FS.v=[];FS.t={};for(let i=0;i<60;i++){FS.t={};fxSound('sw',me.x,me.y,me.x+40,me.y,10,3,null)}return LG.length})()");T('never more than 23 at once',r<=23,r);await W(1500)
    r=await E("(()=>{const q=NGM.cur&&NGM.cur.g;if(!q)return[1,1];fcDuck(.35,0,.3);return new Promise(R=>setTimeout(()=>{const a=q.gain.value;setTimeout(()=>R([a,q.gain.value]),1700)},250))})()");print('   music',r);T('the music steps back and returns',(r[0]<.6 or r[0]==1) and r[1]>.95,r)
    # loudness: the same little fight in both styles
    await E("""(()=>{const c=AU.ctx,s=c.createScriptProcessor(4096,1,1);window.__Q=[];s.onaudioprocess=e=>{if(window.REC)__Q.push(new Float32Array(e.inputBuffer.getChannelData(0)))};AU.fx.connect(s);s.connect(c.destination);return 0})()""");L={}
    for fo in(2,0):
      await E(f"(AU.fo={fo},FC.K=[],FC.mt=-1e9,0)");await A.evaluate("()=>{__Q.length=0;REC=1}")
      for i in range(26):
        await E(f"(fxSound('{'h3' if i%6==5 else 'sw'}',me.x,me.y,me.x+40,me.y,10,{1 if i%4==3 else 0},null),{'fsDie({d:%r},me.x+40,me.y)'%('slime') if i%7==6 else 0},0)");await W(300)
      await E("(fxSound('crk',me.x,me.y,me.x+40,me.y,10,1,null),0)");await W(2200);await A.evaluate("()=>{REC=0}")
      q=await A.evaluate("()=>{const n=__Q.reduce((a,x)=>a+x.length,0),y=new Int16Array(n);let i=0;for(const x of __Q){for(let j=0;j<x.length;j++)y[i+j]=Math.max(-1,Math.min(1,x[j]))*32767;i+=x.length}let s='';const u=new Uint8Array(y.buffer);for(let i=0;i<u.length;i+=32768)s+=String.fromCharCode.apply(null,u.subarray(i,i+32768));return btoa(s)}")
      x=np.frombuffer(base64.b64decode(q),'<i2')/32768;sr=int(await E("AU.ctx.sampleRate"));g=int(sr*.05);E5=[20*np.log10(np.sqrt((x[i:i+g]**2).mean())+1e-9) for i in range(0,x.size-g,g)];L[fo]=[round(float(np.abs(x).max()),2),round(float(np.percentile(E5,85)),1),round(float(max(E5)),1)]
      w=wave.open(f'/tmp/o/fight2_{fo}.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.clip(x,-1,1)*32767).astype('<i2').tobytes());w.close()
    print('   [peak, typical blow dB, loudest dB] plain',L[2],'combo',L[0]);T('no clipping',L[0][0]<.98,L);T('not much louder than before',-3<L[0][1]-L[2][1]<5,L)
    # settings
    await E("(wS='snd',soundUI(),0)");await W(300);r=await A.evaluate("()=>[...document.querySelectorAll('[data-fsn]')].map(b=>b.textContent.trim())");T('three styles to choose from',r==['คอมโบ','เรียบ','คลาสสิก'],r);await A.screenshot(path='/tmp/o/t469.png')
    for k,v in(('m',2),('c',1),('n',0)):
      await A.evaluate("k=>document.querySelector('[data-fsn='+k+']').click()",k);await W(100);r=await E("[AU.fo,JSON.parse(localStorage.getItem('lumina-audio')).fo,fcOn(),fsOn()]");T('style '+k,r==[v,v,v==0,v!=1],r)
    r=await E("(AU.fo=2,0)");N=[x[0] for x in await hit()];T('plain: as before',N and not any(x[0]=='2' for x in N),N)
    c2=await b.new_context(viewport={'width':360,'height':748},locale='th-TH');await c2.route('**/fight2-1.mp3',lambda r:r.abort());B=await page(c2,e,'B',sv('l','kn',60,'main',[],900,42));await B.wait_for_timeout(9000);r=await B.evaluate("()=>{const g=__g;g['((fxSound(\"sw\",me.x,me.y,me.x+40,me.y,10,0,null),0))'];return[g['fsOn()'],g['fcOn()'],g['FC.bad'],g['FS.n']]}");T('second file missing: plain sounds, a few tries only',r[0] and not r[1] and 1<=r[2]<=3 and r[3]>0,r)
    T('no page errors',not e,e[:2]);print(f'{ok}/{n}');await b.close()
asyncio.run(m())
