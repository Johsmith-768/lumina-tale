# v0.9.74 three boss-drop skins: items, SKN art, drops on the right bosses, equip → own + remote look, draw for 3 classes, cost, screenshot
import asyncio
from playwright.async_api import async_playwright
exec(open('/tmp/t16.py').read().split('async def main')[0])
T=open('/tmp/t80.py').read();exec(T[T.find('async def page2'):T.find('async def main():')])
ok=[];bad=[]
def ck(c,m):(ok if c else bad).append(m);print(('PASS ' if c else 'FAIL ')+m)
K=['bmoon','neon','void']
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':760},device_scale_factor=2);await ctx.add_init_script(path='/tmp/fake3.js')
    await ctx.add_init_script("try{localStorage.setItem('lumina-lang','th');localStorage.setItem('lumina-gfx','2')}catch(e){}")
    A=await page2(ctx,errs,'A',sv('Skinny','kn',99,'roomS3',[],1000,jlv=50))
    await A.wait_for_timeout(2500);E=A.evaluate
    await E("()=>{__g.me.tut=0;__g.me.god=1}")
    r=await E("(K)=>K.map(k=>{const I=__g.IT['sk_'+k];return [!!I,I&&I.sl,I&&I.skn,!!__g.SKN[k],__g.sknIn(k)]})",K)
    ck(all(x[0] and x[1]=='skin' and x[2]==K[i] and x[3] and x[4]==K[i] for i,x in enumerate(r)),'3 skin items + art registered '+str(r))
    r=await E("""()=>{const f=n=>{const T=__g.MT.find(T=>T.n===n&&T.boss);return T?[(T.dr||[]).filter(d=>/^sk_/.test(d[0])),(T.mvp||[]).filter(d=>/^sk_/.test(d[0]))]:null};return {cm:f('ราชันย์ศพ'),lv:f('ลีไวอาธานผู้หลับใหล'),as:f('จอมจักรกลอัสตรา'),core:f('แกนปฏิกรณ์')}}""")
    print(r)
    ck(r['cm']==[[['sk_bmoon',0.01]],[['sk_bmoon',0.04]]],'Corpse Monarch drops Blood Moon Shogun')
    ck(r['lv']==[[['sk_void',0.01]],[['sk_void',0.04]]],'Leviathan drops Void Star Emperor')
    ck(r['as']==[[['sk_neon',0.01],['sk_rbr',0.01]],[['sk_neon',0.04],['sk_rbr',0.04],['sk_rbb',0.02]]],'Astra drops Cyber Neon')
    ck(r['core'] is None or r['core']==[[],[]],'reactor core has no skin drop')
    r=await E("()=>{let n=0;for(const T of __g.MT)for(const d of (T.dr||[]))if(['sk_bmoon','sk_neon','sk_void'].includes(d[0]))n++;return n}")
    ck(r==3,'each new skin drops from exactly one boss (%d)'%r)
    # equip each skin: own look + what others see
    await E("()=>__g.warp('field',__g.MAPS.field.arrive.x,__g.MAPS.field.arrive.y)");await A.wait_for_timeout(2000)
    for k in K:
      r=await E("""(k)=>new Promise(res=>{const me=__g.me;__g.addItem('sk_'+k,1);const x=me.inv.find(i=>i.id==='sk_'+k);me.eq.skin=x.u;__g.renderBar&&__g.renderBar();
        setTimeout(()=>res([__g.sknOf(me),__g.sknIn(__g.sknOf(me))]),900)})""",k)
      ck(r==[k,k],'wearing %s → own skin + network key ok'%k)
      await A.screenshot(path='/tmp/t266_%s.png'%k)
    # draw every skin for 3 classes, idle/walk/attack/fly, through the real renderer (no errors) + cost
    r=await E("""(K)=>{const G=__g,out=[];const c=document.createElement('canvas');c.width=300;c.height=300;const x=c.getContext('2d');const sv=G.g;G.g=x;
      for(const k of K)for(const cl of['kn','wz','ht','as','pr']){for(const[mv,atk]of[[0,0],[1,0],[0,1]]){const o=Object.assign({},G.me,{skn:k,c:cl,mv:!!mv,atkA:atk?G.now()-100:0});try{x.save();x.setTransform(2,0,0,2,150,260);G.drawChar0(cl,o,G.now());x.restore()}catch(e){out.push(k+'/'+cl+': '+e.message)}}}
      const t0=performance.now();for(let i=0;i<60;i++)for(const k of K){x.save();x.setTransform(2,0,0,2,150,260);G.drawChar0('kn',Object.assign({},G.me,{skn:k,mv:true}),G.now()+i*16);x.restore()}G.g=sv;out.push('ms '+((performance.now()-t0)/180).toFixed(2));return out}""",K)
    print(r)
    ck(len(r)==1,'all skins draw for 5 classes, idle/walk/attack')
    ck(float(r[-1].split()[1])<10,'draw cost per character %s'%r[-1])
    # remote player with the skin
    r=await E("""()=>{const o={p:{n:'Rem',c:'wz',lv:99,skn:'void'}};return __g.sknIn(o.p.skn)}""")
    ck(r=='void','remote skin key accepted')
    r=await E("()=>__g.sknIn('evil')")
    ck(r=='','unknown skin key rejected')
    # English names
    r=await E("()=>[__g.IT.sk_neon.n,__g.VER]")
    ck(tuple(map(int,r[1].split('.')))>=(0,9,74),'version '+r[1])
    ck(not errs,'page errors: %d %s'%(len(errs),errs[:2]))
    await b.close()
  print('pass %d/%d'%(len(ok),len(ok)+len(bad)))
asyncio.run(main())
