# v0.9.76 looks match icons: new crown/helm looks, plain maces + Lv65 weapons as signature looks, hat icons from the hat art, network keys
import asyncio
from playwright.async_api import async_playwright
exec(open('/tmp/t16.py').read().split('async def main')[0])
T=open('/tmp/t80.py').read();exec(T[T.find('async def page2'):T.find('async def main():')])
ok=[];bad=[]
def ck(c,m):(ok if c else bad).append(m);print(('PASS ' if c else 'FAIL ')+m)
SIG=['mace','chain','hammer','w4mac','smace','cg_sword','cg_mace','cg_staff','cg_dag','cg_bow','cg_kat']
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':760});await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page2(ctx,errs,'A',sv('Look','pr',99,'roomL6',[],1000,jlv=50))
    await A.wait_for_timeout(2500);E=A.evaluate
    r=await E("()=>['tiara','stcrown','lcrown','dhelm','ccrown'].map(k=>[k,__g.IT[k].hv,__g.HVS.includes(__g.IT[k].hv),!!__g.HY[__g.IT[k].hv]||__g.IT[k].hv==='skull'])")
    ck(r==[['tiara','crown_stone',True,True],['stcrown','crown_star',True,True],['lcrown','crown_levi',True,True],['dhelm','dhorn',True,True],['ccrown','skull',True,True]],'5 heads: own looks, valid for the network '+str(r))
    r=await E("(S)=>S.map(id=>[id,__g.isSig(id)])",SIG)
    ck(all(x[1] for x in r),'plain maces + Lv65 weapons are signature looks (sent to other players)')
    # wearing them: own look key + remote parse
    r=await E("""(S)=>{const G=__g,me=G.me,out=[];for(const id of S){me.inv=[];me.eq={};me._eb=null;G.addItem(id,1);me.eq.weapon=me.inv.find(i=>i.id===id).u;me._eb=null;out.push([id,G.wsOf(me)])}return out}""",SIG)
    ck(all(a==b for a,b in r),'equipped weapon look key = item id '+str([x for x in r if x[0]!=x[1]]))
    # icons + hand art draw without errors for every head and weapon
    r=await E("""()=>{const G=__g,e=[];for(const[id,I]of Object.entries(G.IT)){if(I.k!=='eq'||!['head','weapon'].includes(I.sl))continue;try{G.iconU&&delete G.iconU[id];G.iconURL(id)}catch(er){e.push(id+':'+er.message)}}
      const c=document.createElement('canvas');c.width=c.height=200;const x=c.getContext('2d'),sv=G.g;G.g=x;for(const id of Object.keys(G.WSX)){try{x.save();x.translate(100,150);G.WSX[id](G.now());x.restore()}catch(er){e.push('hand '+id+':'+er.message)}}
      for(const h of G.HVS){try{x.save();x.translate(100,150);G.drawHeadNew(h,G.now());x.restore()}catch(er){e.push('hat '+h+':'+er.message)}}G.g=sv;return e}""")
    ck(not r,'every head/weapon icon, hand look and hat art draws '+str(r[:3]))
    # hat icon is drawn from the worn art: icon pixels of tiara ≠ old generic tiara (has the face disc now)
    r=await E("""()=>{const G=__g;const c=document.createElement('canvas');c.width=c.height=96;const im=new Image();return new Promise(res=>{im.onload=()=>{const x=c.getContext('2d');x.drawImage(im,0,0);const d=x.getImageData(48,60,1,1).data;res([d[0],d[1],d[2],d[3]])};im.src=G.iconURL('tiara')})}""")
    ck(r[3]>200 and r[0]>230 and r[1]>200,'tiara icon shows the head with the stone crown '+str(r))
    r=await E("()=>[__g.SDRE.test('N3'),__g.VER]")
    ck(r[0] and tuple(map(int,r[1].split('.')))>=(0,9,76),'version '+r[1])
    ck(not errs,'page errors: %d %s'%(len(errs),errs[:2]))
    await b.close()
  print('pass %d/%d'%(len(ok),len(ok)+len(bad)))
asyncio.run(main())
