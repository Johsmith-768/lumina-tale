exec(open('/tmp/t80.py').read().split('\nasync def main')[0])
# v0.8.12: field monster redraw (sprite path), archer outfit in game, crowd mode toggles
HOOK="window.__bcn=[];{const B=BroadcastChannel;window.BroadcastChannel=function(n){window.__bcn.push(n);return new B(n)};window.BroadcastChannel.prototype=B.prototype}"
CROWD=open('/home/claude/work/perf/perf.py').read().split('CROWD=r"""')[1].split('"""')[0]
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=3);await ctx.add_init_script(HOOK);await ctx.add_init_script("try{localStorage.setItem('lumina-gfx','2')}catch(e){}");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page2(ctx,errs,'A',sv('Alice','ht',60,'roomM',[],1000,jlv=40))
    await A.wait_for_timeout(1500)
    # move away from town and spawn one of each field mob in a row (+ an elite wolf)
    await A.evaluate("""()=>{const m=__g.me;m.x=1600;m.y=2250;m.tx=m.x;m.ty=m.y;for(const k of[...__g.mobs.keys()])__g.mobs.delete(k);
      [0,1,2,3,4].forEach((t,i)=>{const o=__g.spawnMob(t,1460+i*62+(t==4?30:0),2180+(t==4?-10:0),-2);o.ag=0;o.wt=1e12});const e=__g.spawnMob(3,1560,2310,-2);e.ex=1;e.wt=1e12}""")
    await A.wait_for_timeout(3500)
    await A.screenshot(path='/tmp/vx/g_mobs.png')
    print('mobs',await A.evaluate("()=>[...__g.mobs.values()].map(m=>m.t)"))
    # fight a bit so hit flash / attack frames run
    await A.evaluate("()=>{for(const m of __g.mobs.values()){if(m.t===0){__g.basic(m);break}}}");await A.wait_for_timeout(800)
    # crowd mode: add 6 fake players near me
    st=await A.evaluate("()=>[__g.me.x,__g.me.y]")
    await A.evaluate(CROWD,[[{'c':c,'wt':'','lv':80,'wr':8,'ar':8} for c in ['ar','ht','rg','kn','wz','pr']],True])
    await A.wait_for_timeout(3000)
    on=await A.evaluate("()=>[__g.others.size,document.getElementById('cv').width/innerWidth]")
    await A.screenshot(path='/tmp/vx/g_crowd.png')
    await A.evaluate("()=>clearInterval(window.__crowdT)")
    for k in range(6):
      await A.evaluate("n=>{const S=new BroadcastChannel(n);for(let i=0;i<6;i++)S.postMessage({t:'leave',peer:'fakepeer'+i})}",[x for x in await A.evaluate("()=>[...new Set(window.__bcn)]") if x.count('.')][0])
      await A.wait_for_timeout(400)
    await A.wait_for_timeout(4500)
    off=await A.evaluate("()=>[__g.others.size,document.getElementById('cv').width/innerWidth]")
    print('crowd on',on,'off',off)
    assert on[1]==1.5 and off[1]==2, (on,off)
    print('ERR',errs);await b.close()
asyncio.run(main())
