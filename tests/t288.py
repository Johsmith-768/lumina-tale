# v0.9.925 NPCs remember the player (npcMem lines via npcSay) and talk to each other (ntTick two-line exchange).
import asyncio,sys,json
sys.path.insert(0,'/tmp')
from h import page,sv
from playwright.async_api import async_playwright
ok=0;bad=0
def chk(n,c):
    global ok,bad
    if c:ok+=1
    else:bad+=1
    print(('PASS ' if c else 'FAIL ')+n)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':780},locale='th-TH',device_scale_factor=2);await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,errs,'A',sv('ขอบ','kn',80,'main',[],100))
    E=lambda e:A.evaluate("e=>__g['('+e+')']",e)
    await A.wait_for_timeout(2600)
    chk('VER 0.9.925+',await E("VER>='0.9.925'"))
    await E("(me.jbs=['ราชินีหิมะ'],me.jdy={n:12,l:'x',g:{}},me.pet={d:'drake',n:'ทองคำ',cl:300,hu:80,rc:'g'},0)")
    r=json.loads(await E("JSON.stringify(npcMem({k:'heal'}))"));print(r)
    chk('memory lines from the player\'s deeds',any('ราชินีหิมะ' in x for x in r) and any('12 วัน' in x for x in r) and any('ทองคำ' in x for x in r) and any('สีทอง' in x for x in r))
    w=await E("(()=>{const w=wep(me);if(!w)return 'none';w.r=8;return npcMem({k:'refine'}).join('|')})()");print(w)
    chk('refine NPC notices +8',w=='none' or '+8' in w)
    await E("(me.dtT=now(),0)");chk('healer notices a recent fall',any('เพิ่งล้ม' in x for x in json.loads(await E("JSON.stringify(npcMem({k:'heal'}))"))))
    got=await E("(()=>{const n=NPCS.find(n=>n.k==='heal')||NPCS[0];const M=npcMem(n);for(let i=0;i<40;i++){NPCB=0;n._b='';npcSay(n,now()+1e5+i*5000);if(M.includes(n._b))return true}return false})()")
    chk('npcSay sometimes uses a memory line',got)
    pr=await E("(()=>{for(let i=0;i<NPCS.length;i++)for(let j=i+1;j<NPCS.length;j++){const a=NPCS[i],c=NPCS[j];if(a.x!=null&&c.x!=null&&dist(a.x,a.y,c.x,c.y)<230)return JSON.stringify([i,j,(a.x+c.x)/2,(a.y+c.y)/2])}return ''})()")
    print('pair',pr);chk('town has NPC pairs close together',bool(pr))
    i,j,x,y=json.loads(pr)
    await A.evaluate("([x,y])=>{const m=__g.me;m.x=x;m.y=y+90;m.tx=m.x;m.ty=m.y}",[x,y]);await A.wait_for_timeout(800)
    await E("(NTK.nx=0,NTK.b=null,0)");await A.wait_for_timeout(4600)
    a=await E(f"NPCS[{i}]._b||''");c=await E(f"NPCS[{j}]._b||''");print('A',a,'B',c)
    seen=await A.evaluate("""async()=>{const T=__g['(ntTopics())'];const S=[];__g['((NTK.nx=0,NTK.b=null,0))'];for(let k=0;k<60;k++){const N=__g['(NPCS)'];N.forEach((n,i)=>{if(n._b&&!S.some(s=>s[0]===i&&s[1]===n._b))S.push([i,n._b])});for(let[x,y]of T){x=x.replace(/ ?§[sq]/g,'');y=y.replace(/ ?§[sq]/g,'');const a=S.find(s=>s[1].startsWith(x)),b=S.find(s=>s[1].startsWith(y));if(a&&b&&a[0]!==b[0])return [x,y]}await new Promise(r=>setTimeout(r,300))}return null}""")
    print('conversation',seen)
    chk('two NPCs hold a two-line conversation',bool(seen))
    await A.screenshot(path='/tmp/t288a.png')
    chk('no page errors '+str(errs[:2]),not errs)
    await b.close()
  print(f'{ok}/{ok+bad}')
asyncio.run(main())
