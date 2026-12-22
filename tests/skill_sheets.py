# picture sheets of every active skill (7 rows a sheet): 5 frames on the caster's screen, 3 on a friend's screen. Usage: skill_sheets.py [job,job…]. Output /tmp/sk/NN.png + a list of rows.
import asyncio,sys,json,base64,os
sys.path.insert(0,'/tmp')
from h import page,sv
from playwright.async_api import async_playwright
REC="""()=>{const src=[...document.querySelectorAll('canvas')].sort((a,b)=>b.width*b.height-a.width*a.height)[0];window.__go=(offs,wait)=>new Promise(res=>{const R=__g,t0=performance.now();let ex=0,i=0;const out=[];const a0=wait?__g['((me.atkA))']:0;const f=()=>{const t=performance.now();if(!ex){if(!wait||__g['((me.atkA))']!==a0)ex=t;else if(t-t0>5000){res(out);return}}
 if(ex&&t-ex>=offs[i]){const k=src.width/innerWidth,c=document.createElement('canvas');c.width=225;c.height=210;const W=300,H=280;c.getContext('2d').drawImage(src,(innerWidth/2-W/2)*k,(innerHeight/2-H/2-(window.__dy||30))*k,W*k,H*k,0,0,225,210);out.push(c.toDataURL('image/jpeg',.9));i++;if(i>=offs.length){res(out);return}}requestAnimationFrame(f)};requestAnimationFrame(f)})}"""
async def m():
  async with async_playwright() as p:
    os.makedirs('/tmp/sk',exist_ok=True)
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':780},locale='th-TH',device_scale_factor=1.5);await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,errs,'A',sv('มะลิ','jm',110,'hx',[],999999,50,{'basic':9,'aid':1}));EA=lambda s:A.evaluate("s=>__g['(('+s+'))']",s);W=A.wait_for_timeout;await W(1500)
    B=await page(ctx,errs,'B',sv('บี','kn',90,'hx',[],100));EB=lambda s:B.evaluate("s=>__g['(('+s+'))']",s);await W(1200)
    await EB("(gUser=true,me.tut=9,window.__duskT=0,window.__dy=70,setInterval(()=>{for(const[k,m]of[...mobs])if(MT[m.t].boss||dist(m.x,m.y,me.x,me.y)<500&&MT[m.t].lv>40)mobs.delete(k);me.hp=9999},40),0)");await EA("(gUser=true,me.tut=9,window.__duskT=0,me.st={str:99,agi:80,vit:60,int:99,dex:99,luk:30},0)")
    X,Y=await EA("[TOWN.x+640,TOWN.y+15]")
    await EA("(setInterval(()=>{for(const k of[...mobs.keys()])if(k!==window.__m)mobs.delete(k);const m=mobs.get(window.__m);if(m&&!window.__free){m.x=m.rx=%f;m.y=m.ry=%f;m.hp=m.mhp=9e6}me.hp=99999;me.sp=9999;me.sts={}},30),0)"%(X+75,Y))
    await A.evaluate(REC);await B.evaluate(REC)
    cs=sys.argv[1].split(',') if len(sys.argv)>1 else await EA("Object.keys(CLS).filter(c=>Object.values(SKL).some(s=>s.j===c&&!s.pas))");rows=[]
    for c in cs:
      await EA("(()=>{me.c=%s;me._jbk='';me._eb=null;me.eq={};me.inv=[];me.sk={basic:9};for(const k in SKL)me.sk[k]=SKL[k].max;const ks=['as','gx'].includes(me.c)?'katar':DEFW[me.c]||'dagger';const w=Object.entries(IT).filter(([k,I])=>I.k==='eq'&&I.sl==='weapon'&&I.wt===ks&&canJob(I,me.c)).sort((a,b)=>(a[1].two?1:0)-(b[1].two?1:0)||(a[1].lv||0)-(b[1].lv||0))[0];if(w)equip(addItem(w[0],1));if(me.c==='tp'||me.c==='lu'){const s=Object.entries(IT).find(([k,I])=>I.k==='eq'&&I.sl==='shield'&&canJob(I,me.c));if(s)equip(addItem(s[0],1))}return 1})()"%json.dumps(c))
      for k in await EA("Object.keys(SKL).filter(k=>SKL[k].j===%s&&!SKL[k].pas)"%json.dumps(c)):
        if len(sys.argv)>2 and k not in sys.argv[2].split(','):continue
        hid=k in('raid',);dead=k=='resu'
        await EA("(()=>{for(const q of[...mobs.keys()])mobs.delete(q);me.x=me.tx=%f;me.y=me.ty=%f;me.buffs={};me.hid=0;const m=spawnMob(MT.findIndex(T=>!T.boss&&T.lv>=20&&T.lv<40&&!T.mg),%f,%f,-1);window.__m=m.id;m.hp=m.mhp=9e6;me.at=0;me.cast=null;me.pend='';me.jyC=me.jmC=me.jmU=0;me.acd=0;return 1})()"%(X,Y,X+75,Y))
        await EB("(()=>{me.x=me.tx=%f;me.y=me.ty=%f;return 1})()"%(X+20,Y+90))
        if dead:await EB("(die(),0)")
        await W(900)
        if hid:await EA("(me.hid=now()+9000,0)")
        await EA("(me.jyS=%d,me.jyT=now(),me.at=window.__m,me.melee=0,me.na=now()+9e5,me.acd=0,0)"%(15 if c=='jm' else 10));await W(120)
        ta=asyncio.ensure_future(A.evaluate("()=>__go([50,220,430,750,1300],1)"));await W(30)
        await EA("(me.acd=0,useSk('%s'),0)"%k)
        a=await EA("me.atkA")
        for _ in range(80):
          if ta.done() or await EA("!me.cast&&!me.pend"):break
          await W(40)
        fb=await B.evaluate("()=>__go([150,480,950],0)");fa=await ta;await EA("(me.at=0,0)")
        if dead:await EB("(me.dead?respawn():0,0)") if await EB("typeof respawn==='function'") else None
        rows.append((c,k,await EA("SKL.%s.n"%k),fa,fb));await W(300)
        if len(fa)<5:print('!! few frames',c,k,len(fa))
    from PIL import Image,ImageDraw;import io
    for i in range(0,len(rows),7):
      o=Image.new('RGB',(1800,1470));d=ImageDraw.Draw(o)
      for r,(c,k,n,fa,fb) in enumerate(rows[i:i+7]):
        for j,u in list(enumerate(fa))+[(5+q,u) for q,u in enumerate(fb)]:o.paste(Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))),(j*225,r*210))
        d.rectangle((0,r*210,70,r*210+14),fill='black');d.text((3,r*210+2),f'{c} {k}',fill='yellow')
      d.line((1125,0,1125,1470),fill='red',width=3);o.save('/tmp/sk/%s%02d.png'%(os.environ.get('SK','') ,i//7))
      print(i//7,[(r[0],r[1],r[2]) for r in rows[i:i+7]])
    print('errs',errs[:4]);await b.close()
asyncio.run(m())
