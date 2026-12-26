"""v0.9.9948: short stalls. Same monster pictures, kept scenery, paced picture making, no repeated texts. python3 tests/t390.py [OLDPAGE] compares all monster pictures with an older debug page."""
import asyncio,sys
sys.path.insert(0,'/tmp')
import h
from h import page,sv
from playwright.async_api import async_playwright
ok=n=0
def T(c,m):
  global ok,n;n+=1;ok+=bool(c);print('ok ' if c else 'BAD',m)
PIC="""(()=>{draw0=()=>{};const o={};Math.random=()=>.4;for(const mp of['field','starfall','abyss','volcano','icecastle']){setMap(mp);MSPR.clear();const ids=mp==='field'?Object.keys(MT):[...new Set((BANDS||[]).flatMap(b=>(b.t||[]).map(q=>q[0])))];for(const i of ids){const ti=+i;if(!MT[ti])continue;for(const q of[0,3]){SPB=9;const S=mobSprite(MT[ti],ti,q),c=S.c;if(!c.width)continue;const d=c.getContext('2d').getImageData(0,0,c.width,c.height).data;o[mp+ti+'_'+q]=[c.width,c.height,+S.x.toFixed(2),+S.y.toFixed(2),Array.from(d)]}MSPR.clear()}}window.PIC_=o;return Object.keys(o).length})()"""
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();P={}
    async def op(v,lv=120):
      h.U='http://localhost:8765/%s.html'%v;e=[];ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=2);await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
      A=await page(ctx,e,'A',sv('m','rk',lv,'main',[],900000,70));return A,(lambda q:A.evaluate("s=>__g['(('+s+'))']",q)),e,ctx
    if len(sys.argv)>1:
      R=[]
      for v in(sys.argv[1],sys.argv[2] if len(sys.argv)>2 else'dbg'):
        A,E,e,ctx=await op(v);k=await E(PIC);R.append({x:await A.evaluate("k=>PIC_[k]",x) for x in await A.evaluate("()=>Object.keys(PIC_)")});await ctx.close()
      a,c=R;NM=[];bad=0;mx=0;df=0
      for k in a:
        if a[k][:4]!=c[k][:4]:bad+=1;continue
        pm=lambda D:[D[i]*D[i|3]/255 if i%4<3 else D[i] for i in range(len(D))];d=[round(abs(x-y)) for x,y in zip(pm(a[k][4]),pm(c[k][4]))];mx=max(mx,max(d));z=sum(x>3 for x in d);df+=z>len(d)*.002;z and NM.append((k,z,max(d)))
      T(bad==0 and df==0,f'{len(a)} monster pictures: other size {bad}, other pixels {df}, biggest step {mx} {NM[:12]}')
    A,E,e,ctx=await op('dbg');await E("(me.tut=9,me.god=1,0)");await A.wait_for_timeout(2500)
    # kept scenery
    r=await E("""(()=>{const d0=draw0;draw0=()=>{};setMap('field');const D=DCACHE;propSprite('tree',0,0);const k=Object.keys(D).length,t=TSP.size,c=CAMPF;setMap('forest');const a=DCACHE!==D&&DCO.some(o=>o.id==='field');setMap('dungeon');setMap('volcano');setMap('abyss');const n=DCO.length;setMap('field');const same=DCACHE===D&&Object.keys(DCACHE).length>=k,town=TSP.size>=t&&CAMPF===c;setMap('forest');gfxTo(1);setMap('field');const fresh=DCACHE!==D;gfxTo(2);draw0=d0;return{a,n,same,town,fresh,k,t}})()""")
    T(r['a'] and r['same'],'the field\'s trees and stones are kept over four other maps %s'%r);T(r['n']<=2,'at most two other maps are kept');T(r['town'],'camp and statue pictures stay');T(r['fresh'],'another graphics level makes new pictures')
    r=await E("""(()=>{const D={};D.x={c:{width:3000,height:2000}};return dcMB(D)})()""");T(abs(r-24)<.1,'sizes are counted (%s MB)'%r)
    # pacing
    r=await E("(()=>{ENT.on=0;MSPN=0;sprRest(20);const a=MSPN-performance.now();MSPN=0;sprRest(900);const b=MSPN-performance.now();MSPN=0;ENT.on=1;sprRest(20);const c=MSPN;ENT.on=0;return[a,b,c]})()")
    T(90<r[0]<=101 and 350<r[1]<=401 and r[2]==0,'a pause after a picture, capped, none under the cover %s'%r)
    await E("(warp('starfall',1300,1300),0)");await A.wait_for_timeout(3000)
    r=await E("(()=>{const s=new Set([...mobs.values()].map(m=>m.t));let h=0;for(const t of s){for(let q=0;q<MFR;q++)if(MSPR.has(t*16+q)){h++;break}}return[s.size,h]})()");T(r[0]>0 and r[0]==r[1],'every kind of monster on the map has a picture soon after entering %s'%r)
    # texts
    r=await A.evaluate("""async()=>{const d=document.createElement('div');document.body.append(d);let n=0;const o=new MutationObserver(l=>n+=l.length);o.observe(d,{childList:true,subtree:true,attributes:true,characterData:true});const f=async g=>{n=0;g();await 0;await new Promise(r=>setTimeout(r));return n};const R=[];
      R.push(await f(()=>d.textContent='a1')>0,await f(()=>d.textContent='a1')===0,await f(()=>d.textContent='a2')>0,d.textContent==='a2');d.innerHTML='<b>a2</b>';R.push(await f(()=>d.textContent='a2')>0&&d.innerHTML==='a2');d.innerHTML='x<b></b>';d.textContent='x';R.push(d.innerHTML==='x');d.textContent=5;R.push(d.textContent==='5');d.textContent=null;R.push(d.childNodes.length===0);d.textContent='q';d.textContent='';R.push(d.childNodes.length===0);
      R.push(await f(()=>d.hidden=true)>0&&d.hidden,await f(()=>d.hidden=true)===0,await f(()=>d.hidden=false)>0&&!d.hidden,await f(()=>d.hidden=false)===0);d.hidden=1;R.push(d.hidden===true);d.hidden=0;R.push(d.hidden===false);d.remove();return R}""")
    T(all(r),'texts: same = no change, other = changed, empty / number / child nodes right %s'%r)
    r=await E("(()=>{const D=der(me);me.hp=Math.round(D.mhp/2);hudT=0;hud(now());const a=$('#bHp').style.transform;me.hp=D.mhp;hudT=0;hud(now());return[a,$('#bHp').style.transform,$('#tHp').textContent]})()");T('-50' in r[0] or '-49.9' in r[0] or '-50.0' in r[0],'HP bar at half %s'%r);T(r[1]=='translateX(0%)' or r[1]=='translateX(0.00%)','HP bar full')
    await A.wait_for_timeout(400);r=await A.evaluate("()=>{const i=document.getElementById('bHp').getBoundingClientRect(),t=document.getElementById('bHp').parentNode.getBoundingClientRect();return[i.left-t.left,t.right-i.right]}");T(max(abs(x) for x in r)<=1.5,'full bar fills its frame %s'%r)
    await A.evaluate("()=>{window.MN_=0;new MutationObserver(l=>MN_+=l.length).observe(document.getElementById('hud'),{subtree:true,childList:true,attributes:true,characterData:true})}");await A.wait_for_timeout(5000);r=await A.evaluate("()=>MN_");T(r<60,'standing still for 5 s the page is hardly touched (%s changes, was about 500)'%r)
    T(not e,'no page errors %s'%e[:2]);await b.close();print(f'{ok}/{n}')
asyncio.run(m())
