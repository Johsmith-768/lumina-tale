# v0.99648 poses painted over several frames (38zzn): same pixels, no long step, shelves filled, nothing breaks when a job is dropped
import sys;sys.path.insert(0,'/tmp')
import h
from h import *
ok=bad=0
def T(n,c,x=''):
    global ok,bad
    ok+=bool(c);bad+=not c;print('ok ' if c else 'BAD',n,'' if c else x)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[];ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=3,has_touch=True,is_mobile=True);A=await page(ctx,e,'x',sv('t','gx',130,'main',[],1000,50));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q)
    await E("(me.tut=9,0)")
    r=await E(r"""(()=>{try{const t=4e6,S=2.7,out=[],P=c=>c.getContext('2d').getImageData(0,0,c.width,c.height).data,L=[['kn',{wt:'sword',sd:'O5',skn:'rbR'}],['kn',{wt:'sword',sd:'k10',skn:'rbB',wr:10}],['gx',{wt:'katar',mv:true,wk:1.3}],['wl',{wt:'staff',castP:.5}],['ab',{wt:'mace',sit:true,wr:9,hrf:10,hv:'crown'}],['mc',{wt:'dagger'}],['ht',{wt:'bow',atkA:t-120}],['rk',{wt:'sword',ws:'tsword',two:1,atkA:t-200}],['jm',{wt:'sword'}],['lu',{wt:'sword',sd:'S7',ey:'glass'}],['kn',{wt:'sword',skn:'neon'}],['pr',{wt:'mace',hv:'cat',mo:'sb'}]];
      PJ.J=null;for(const lk of[0,.6])for(const[c,x]of L){const o=Object.assign({f:1,wk:0,mv:false,hair:'#a86a3a',hs:1,name:'q',atkA:-1e9,x:0},x),B=HB2,W=Math.ceil(B[2]*S),H=Math.ceil(B[3]*S),l0=LK;LK=lk;const a=document.createElement('canvas');const g0=HGPU;HGPU=0;const ea=hRend(a,S,Object.assign({},o),()=>drawChar0(c,o,t),B);HGPU=g0;let q=null,eb;pjMake('k',c,o,t,S,W,H,-B[0]*S,-B[1]*S,(put,em)=>{const cv=document.createElement('canvas');cv.width=W;cv.height=H;put(cv.getContext('2d'));q=cv;eb=em});let n=0;while(PJ.J&&n<9999){pjRun(0);n++}LK=l0;
        const p=P(a),u=P(q);let d=0,m=0;for(let i=0;i<p.length;i++){const v=Math.abs(p[i]-u[i]);if(v>m)m=v;if(v>8)d++}out.push([c+(x.skn||''),d,m,n,ea.length===eb.length&&ea.every((k,i)=>Math.abs(k.M.e-eb[i].M.e)<.01)])}return out}catch(q){return q.stack}})()""")
    print('  ',r)
    if isinstance(r,str):return
    T('the same pixels and the same lights',all(x[1]<40 and x[4] for x in r),r);T('in several steps',all(x[3]>3 for x in r))
    r=await E("(()=>{const o={f:1,wk:0,mv:false,hair:'#345',hs:1,name:'q',atkA:-1e9,x:0,wt:'sword'},B=HB2,S=2.7,W=Math.ceil(B[2]*S),H=Math.ceil(B[3]*S),go=n=>{let c=null;pjMake('k','kn',o,4e6,S,W,H,-B[0]*S,-B[1]*S,put=>{c=document.createElement('canvas');c.width=W;c.height=H;put(c.getContext('2d'))});for(let i=0;i<n&&PJ.J;i++)pjRun(0);return c&&c.toDataURL()};const a=go(999);go(4);PJ.J=null;return a===go(999)})()");T('a job dropped half way leaves nothing behind',r)
    # in the town with a new outfit
    await E("(['sk_rbb','fangsh'].forEach(k=>addItem(k,1)),warp('field',1560,1720),0)");await A.wait_for_timeout(5000)
    await E("(PJ.n=0,PJ.mx=0,me.eq.skin=me.inv.find(x=>x.id==='sk_rbb').u,me._eb=null,window.__n0=HFN,0)");await A.wait_for_timeout(400);await A.screenshot(path='/tmp/o/pj.png')
    await E("(me.tx=me.x+200,me.ty=me.y+40,me.mv=1,0)")
    for i in range(18):
      await A.wait_for_timeout(5000)
      if i>5 and await E('HWJ.length>0&&HWI>=HWJ.length&&!PJ.J'):break
    r=await E("[PJ.n,+PJ.mx.toFixed(1),HFN-window.__n0,HWI,HWJ.length,NPCS.filter(n=>NPCC[n.k]&&NPCC[n.k].fr.filter(Boolean).length>6).length,NPCS.length,HFB>>20,HFMAX>>20]");print('   jobs, longest step, new pictures, ahead done/of, townspeople',r)
    T('the outfit gets all its pictures in steps',r[0]>90 and (r[3]>=r[4] or r[7]>r[8]*.9),r)
    await E("(me.atkA=now(),0)");await A.wait_for_timeout(1500);T('no page errors',not e,e[:2]);print(f'{ok}/{ok+bad}');await b.close()
asyncio.run(main())
