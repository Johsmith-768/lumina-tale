exec(open('/tmp/t80.py').read().split('\nasync def main')[0])
# v0.9.3: character-bound items can be stored; tagged with the owner character; other characters can't take them out
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':844});await ctx.add_init_script("try{localStorage.setItem('lumina-lang','th')}catch(e){}");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page2(ctx,errs,'A',sv('Johstar','kn',90,'roomST',[],1000,jlv=50))
    await A.wait_for_timeout(1500)
    r=await A.evaluate("""()=>{const g=__g,me=g.me;me.gm=0;const cid=Object.keys(g.IT).find(k=>g.IT[k].k==='card'&&g.IT[k].nt);const eid=Object.keys(g.IT).find(k=>g.IT[k].k==='eq'&&g.IT[k].nt);
      g.addItem(cid,2);g.addItem(eid,1);g.addItem('orange',5);const out={cid,eid,fid:g.frId()};
      const c=me.inv.find(x=>x.id===cid),e=me.inv.find(x=>x.id===eid&&!x.eq),o=me.inv.find(x=>x.id==='orange');
      out.m1=g.storPut(c.u,true);out.m2=g.storPut(e.u,true);out.m3=g.storPut(o.u,true);
      const S=g.STOR2;out.st=S.inv.filter(x=>[cid,eid,'orange'].includes(x.id)).map(x=>[x.id,x.q,x.o||'',x.on||'']);out.bag=g.invCount(cid);
      const rt=g.storClean(JSON.parse(JSON.stringify(S)));out.rt=rt.inv.filter(x=>x.id===cid||x.id===eid).map(x=>[x.o,x.on]);
      g.setK('stor',S.inv.find(x=>x.id===cid).u);out.sheetOwn=g.kDet();
      // another character of the same account
      for(const x of S.inv)if(x.id===cid||x.id===eid){x.o='OTHER1';x.on='Bob'}
      g.setK('stor',S.inv.find(x=>x.id===cid).u);out.sheetOther=g.kDet();
      out.g1=g.storGet(S.inv.find(x=>x.id===cid).u,true);out.bag2=g.invCount(cid);
      for(const x of S.inv)if(x.id===cid||x.id===eid){x.o=out.fid;x.on='Johstar'}
      out.g2=g.storGet(S.inv.find(x=>x.id===cid).u,true);out.g3=g.storGet(S.inv.find(x=>x.id===eid).u,true);out.bag3=[g.invCount(cid),g.invCount(eid)];
      out.left=S.inv.filter(x=>x.id===cid||x.id===eid).length;return out}""")
    for k,v in r.items():print(k,str(v)[:160])
    assert r['st']==[[r['cid'],2,r['fid'],'Johstar'],[r['eid'],1,r['fid'],'Johstar'],['orange',5,'','']] or sorted(map(tuple,r['st']))==sorted([(r['cid'],2,r['fid'],'Johstar'),(r['eid'],1,r['fid'],'Johstar'),('orange',5,'','')])
    assert r['bag']==0 and r['rt']==[[r['fid'],'Johstar']]*2
    assert 'data-kmove' in r['sheetOwn'] and 'data-kmove' not in r['sheetOther'] and 'Bob' in r['sheetOther']
    assert r['bag2']==0 and 'Bob' in r['g1'] and r['bag3']==[2,1] and r['left']==0
    print('errs',errs);assert not errs;print('PASS t202')
    await b.close()
asyncio.run(main())
