# pictures the graphics chip has to put together over the game (CDP layer tree), idle and in a fight: python3 tools/bench_layers2.py PAGE …
import asyncio,sys
sys.path.insert(0,'/tmp')
import h
from h import page,sv
from playwright.async_api import async_playwright
async def m():
  async with async_playwright() as p:
    for PG in sys.argv[1:]:
      b=await p.chromium.launch();h.U='http://localhost:8765/%s.html'%PG;e=[]
      ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=3,has_touch=True,is_mobile=True,locale='th-TH');await ctx.add_init_script("localStorage.setItem('lumina-lang','th')");await ctx.add_init_script(path='/tmp/fake3.js')
      A=await page(ctx,e,'A',sv('m','rk',120,'main',[],900000,70,None,{'str':99,'agi':80,'vit':90,'int':90,'dex':80,'luk':20}));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q)
      await E("(()=>{me.tut=9;me.god=1;for(const k of['hsp','ib','thq','end','prov','bb'])me.sk[k]=10;['hsp','ib','thq','end','prov','a:tgt','bb','a:lf'].forEach((k,i)=>me.hot[i]=k);renderBar();warp('desert',1500,1950);return 0})()");await A.wait_for_timeout(5000)
      c=await ctx.new_cdp_session(A);L=[];c.on('LayerTree.layerTreeDidChange',lambda d:(L.clear(),L.extend(d.get('layers',[])))if d.get('layers') else None);await c.send('DOM.enable');await c.send('LayerTree.enable');await A.wait_for_timeout(1500)
      for ph in('idle','rdy'):
        if ph=='rdy':await E("(lfS().own[LFK[0]]=1,lfS().c=3,lfS().cd=0,lfMapAt='',me.god=0,me.hp=der(me).mhp*.3,lfHud(1),0)");await A.wait_for_timeout(1500)
        S=[]
        for l in L:
          if not l.get('drawsContent'):continue
          n=''
          if l.get('backendNodeId'):
            try:q=(await c.send('DOM.describeNode',{'backendNodeId':l['backendNodeId']}))['node'];a=q.get('attributes',[]);n=q['nodeName']+' '+' '.join(a[i+1] for i in range(0,len(a)-1,2) if a[i] in('id','class'))
            except Exception:pass
          S.append((round(l['width']),round(l['height']),n[:40],l.get('paintCount')))
        S.sort(key=lambda s:-s[0]*s[1]);print(PG,ph,'layers',len(S),'screens of pixels',round(sum(s[0]*s[1] for s in S)/360/748,2));[print('   ',s) for s in S[:14]]
      await b.close()
asyncio.run(m())
