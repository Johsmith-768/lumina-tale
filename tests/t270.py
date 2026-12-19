# v0.9.78: canyon EXP +15%, plain staffs/katars/bows look like their icons (signature ids, remote key), bow colour, icons still draw
import asyncio
from playwright.async_api import async_playwright
exec(open('/tmp/t16.py').read().split('async def main')[0])
T=open('/tmp/t80.py').read();exec(T[T.find('async def page2'):T.find('async def main():')])
ok=[];bad=[]
def ck(c,m):(ok if c else bad).append(m);print(('PASS ' if c else 'FAIL ')+m)
P=['rod','wand','gstaff','w4stf','jur','w4kat','bow','cbow','gbow','w4bow']
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':760});await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page2(ctx,errs,'A',sv('Pl','ht',70,'roomPL',[],1000,jlv=50))
    await A.wait_for_timeout(2500);E=A.evaluate
    r=await E("()=>{const CY=__g.CY;return [0,1,2,3].map(k=>[__g.MT[CY+k].lv,__g.MT[CY+k].exp,__g.MT[CY+k].jx])}")
    ck(r==[[56,8000,6400],[60,8800,7000],[64,10800,8600],[68,12000,9600]],'canyon EXP +15% '+str(r))
    r=await E("(P)=>P.map(id=>[id,__g.isSig(id)])",P)
    ck(all(x[1] for x in r),'plain staffs/katars/bows are look ids (sent to other players)')
    r=await E("""(P)=>{const G=__g,me=G.me,out=[];for(const id of P){me.inv=[];me.eq={};me._eb=null;G.addItem(id,1);me.eq.weapon=me.inv.find(i=>i.id===id).u;me._eb=null;out.push(G.wsOf(me)===id)}return out}""",P)
    ck(all(r),'equipped look key = item id')
    r=await E("""(P)=>{const G=__g,e=[];for(const id of P){try{delete G.iconU[id];G.iconURL(id)}catch(er){e.push('icon '+id+':'+er.message)}}const cv=document.createElement('canvas');cv.width=cv.height=200;const x=cv.getContext('2d'),sv=G.g;G.g=x;
      for(const id of P){const I=G.IT[id];for(const at of[0,120]){try{x.save();x.translate(100,170);x.scale(2,2);G.drawChar0('ht',{c:'ht',f:1,mv:false,wt:I.wt,ws:id,hair:G.HAIR[0],name:'P',ax:[],atkA:at?G.now()-at:0},G.now());x.restore()}catch(er){e.push(id+':'+er.message)}}}G.g=sv;return e}""",P)
    ck(not r,'icons and hand looks draw '+str(r[:2]))
    # bow takes the item colour: pixel of the limb differs between bow and gbow
    r=await E("""()=>{const G=__g,col=id=>{const cv=document.createElement('canvas');cv.width=cv.height=120;const x=cv.getContext('2d'),sv=G.g;G.g=x;x.translate(40,60);G.cWeapon0('bow',{ws:id,wr:0,atkA:0},G.now(),'ht');G.g=sv;const d=x.getImageData(0,0,120,120).data;let r=0,gg=0,n=0;for(let i=0;i<d.length;i+=4)if(d[i+3]>200&&!(d[i]>200&&d[i+1]>200)){r+=d[i];gg+=d[i+1];n++}return [r/n|0,gg/n|0]};return [col('bow'),col('gbow')]}""")
    print('bow colours',r)
    ck(r[1][1]>r[1][0] and r[0][0]>r[0][1],'plain bow brown, hunter bow green')
    ck(not errs,'page errors: %d %s'%(len(errs),errs[:2]))
    await b.close()
  print('pass %d/%d'%(len(ok),len(ok)+len(bad)))
asyncio.run(main())
