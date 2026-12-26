"""v0.9.9949: peak pictures come from a background thread and look the same; without the thread small steps with rests; camp and road handed to the graphics chip; log names causes. python3 tests/t391.py [OLDPAGE]"""
import asyncio,sys
sys.path.insert(0,'/tmp')
import h
from h import page,sv
from playwright.async_api import async_playwright
ok=n=0
def T(c,m):
  global ok,n;n+=1;ok+=bool(c);print('ok ' if c else 'BAD',m)
PX="""(()=>{const o={};const q=(k,c)=>{const z=document.createElement('canvas');z.width=c.width;z.height=c.height;const x=z.getContext('2d',{willReadFrequently:true});x.drawImage(c,0,0);o[k]=x.getImageData(0,0,c.width,c.height)};q('PV',PKM.PV);q('O',PKM.O);for(const[k,c]of PKM.T)q(k,c);if(CAMPF)q('camp',CAMPF);if(ROADC)q('road',ROADC);window.PX_=o;return Object.keys(o)})()"""
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    async def op(v):
      h.U='http://localhost:8765/%s.html'%v;e=[];ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=3);await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
      A=await page(ctx,e,'A',sv('m','rk',120,'main',[],900000,70));await A.wait_for_timeout(1500);E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q);await E("(me.tut=9,me.god=1,campDraw&&(campDraw(),roadDraw()),0)");return A,E,e,ctx
    ALL="(async()=>{const d=draw0;draw0=()=>{};const A=MAPS.peak.arrive;const t0=performance.now();let mx=0,i=0;while(performance.now()-t0<60000){const t=performance.now(),r=PKM.work(0,A.x,A.y);mx=Math.max(mx,performance.now()-t);i++;if(r)break;await new Promise(r=>setTimeout(r,4))}draw0=d;return[Math.round(performance.now()-t0),Math.round(mx),i,PKM.T.size,!!PKM.PV&&!!PKM.O]})()"
    import base64
    R={}
    for v,nm in([(sys.argv[1],'old')] if len(sys.argv)>1 else[])+[('dbg','thread'),('dbg','steps')]:
      A,E,e,ctx=await op(v)
      if nm=='steps':await E("(PKM.wk(false),0)")
      r=await E(ALL);print('   ',nm,r)
      if nm=='thread':T(await E("!!PKM.wk()"),'the thread runs');T(r[4] and r[3]>3 and r[1]<25,'all pictures made, the game never waits %s'%r)
      if nm=='steps':T(r[4] and r[3]>3,'without the thread: all made too %s'%r)
      K=await E(PX);R[nm]={k:await A.evaluate("k=>{const d=PX_[k];let s='';const u=d.data;for(let i=0;i<u.length;i+=32768)s+=String.fromCharCode.apply(null,u.subarray(i,i+32768));return[d.width,d.height,btoa(s)]}",k) for k in K};T(not e,'no errors %s'%e[:2]);await ctx.close()
    import numpy as np
    base=R.get('old') or R['steps']
    for nm in R:
      if R[nm] is base:continue
      w=0;f=0
      for k in base:
        a,c=base[k],R[nm].get(k)
        if not c or a[:2]!=c[:2]:w=999;continue
        x,y=[np.frombuffer(base64.b64decode(q[2]),np.uint8).astype(int) for q in(a,c)];x,y=[q.reshape(-1,4)[:,:3]*q.reshape(-1,4)[:,3:]//255 for q in(x,y)];d=np.abs(x-y);q=(d>24).any(1).mean();w=max(w,d.max());f=max(f,q);q>.002 and (print('     ',k,a[:2],round(q*100,3)),__import__('PIL.Image',fromlist=['x']).fromarray(np.hstack([np.pad(z.reshape(a[1],a[0],3),((0,0),(0,6),(0,0))) for z in(x,y)]).astype('uint8')).save('/tmp/px_%s.png'%k.replace(',','_')))
      T(w<999 and f<.01,f'{nm}: same look, {len(base)} pictures, biggest colour step {w}, clearly different {f*100:.3f}%')
    A,E,e,ctx=await op('dbg')
    r=await E("[CAMPF,ROADC].map(c=>!c.getContext('2d').getContextAttributes().willReadFrequently)");T(all(r),'camp and road are ordinary pictures %s'%r)
    r=await E("(()=>{PKM.wk(false);PKM.PV=PKM.O=null;PKM.T.clear();PKM.stop();ENT.on=0;PKM.work(0,900,1290);const a=PKM.work(0,900,1290);const t=performance.now();let n=0;const y=PKM.PV;while(performance.now()-t<3);return a===false})()");T(r,'steps: a rest after each')
    r=await E("(()=>{me.x=me.tx=300;me.y=me.ty=700;PKM.wk(1);PKM.stop();const x=PKM.work(0,900,1290);PKM.stop();return x===false})()");await A.wait_for_timeout(1500);T(await E("PKM.PV===null"),'a stopped order is thrown away when it comes');
    await E("(warp('peak',900,1290),0)");await A.wait_for_timeout(4500);T(await E("MAP.id==='peak'&&!!PKM.PV&&!!PKM.O&&PKM.T.size>3"),'warp to the peak: ground there')
    # icons in two steps
    r=await E("(()=>{const id='red';delete iconC[id];delete iconU[id];const a=icon(id);return[!!iconC[id],!iconU[id],icMake(id).startsWith('data:image/png')]})()");T(all(r),'icon: draw, then pack %s'%r)
    # log
    r=await E("(()=>{smoStart();const D=SMOD;D.b['field|ft']=undefined;delete D.b['field|ft'];SMOF.k='field|ft';SMOF.ms=5;smoT('dom');smoAdd(70);SMOF.k='field|ft';for(let i=0;i<40;i++)smoAdd(16);return[D.g,smoText(D).split('\\n').find(l=>l.startsWith('tag'))]})()");T(r[0]['h']==1 and r[0]['b'].get('dom')==1 and r[0]['n']>=2 and 'dom 100/' in r[1],'the log says what came before a stall %s'%r)
    r=await E("(()=>{ENT.on=1;const a=smoKey(performance.now());ENT.on=0;const b=smoKey(performance.now());smoStop();return[a,b]})()");T(r[0].endswith('|cv') and not r[1].endswith('|cv'),'behind the curtain is its own line %s'%r)
    r=await E("(async()=>{const m=me,M=MAP,T=TOWN,gg=g;ROADC=CAMPF=null;TSP.clear();draw0=()=>{};me=null;$('#start').hidden=false;sxScr='sel';CPRE=0;await new Promise(r=>setTimeout(r,2600));const o=[!!CAMPF,!!ROADC,[...TSP.keys()].filter(k=>k.startsWith('lst')).length,MAP===M,TOWN===T,g===gg||g===main];me=m;$('#start').hidden=true;return o})()");T(all(r),'road, camp and statue made at the character list, nothing else touched %s'%r)
    T(not e,'no errors %s'%e[:2]);await b.close();print(f'{ok}/{n}')
asyncio.run(m())
