# v0.99646 robot suits (25v): items, drops, look for others, hands and colours back to normal, pictures fit the store's boxes, cost
import sys;sys.path.insert(0,'/tmp')
import h
from h import *
ok=bad=0
def T(n,c,x=''):
    global ok,bad
    ok+=bool(c);bad+=not c;print('ok ' if c else 'BAD',n,'' if c else x)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[];ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=2,has_touch=True,is_mobile=True);A=await page(ctx,e,'x',sv('t','kn',130,'main',[],1000,50));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q)
    await E("(me.tut=9,0)")
    r=await E("['sk_rbr','sk_rbb','fangsh'].map(k=>[!!IT[k],IT[k].sl,IT[k].skn||'',IT[k].uq|0])");T('three items',r==[[True,'skin','rbR',1],[True,'skin','rbB',1],[True,'shield','',0]],r)
    r=await E("MT.filter(T=>[...(T.dr||[]),...(T.mvp||[])].some(d=>/^sk_rb|^fangsh/.test(d[0]))).map(T=>[T.n,T.dr.filter(d=>/^sk_rb|^fangsh/.test(d[0])),T.mvp.filter(d=>/^sk_rb|^fangsh/.test(d[0]))])");T('only Astra drops them, blue for the MVP only',len(r)==1 and r[0][1]==[['sk_rbr',.01],['fangsh',.02]] and r[0][2]==[['sk_rbr',.04],['sk_rbb',.02],['fangsh',.08]],r)
    r=await E("(()=>{for(const k of['fangsh','sk_rbr','sk_rbb'])addItem(k,1);const f=k=>me.inv.find(x=>x.id===k),d0=der(me).def,h0=der(me).mhp;me.eq.shield=f('fangsh').u;me._eb=null;const o=[der(me).def-d0>0,der(me).mhp>h0,shOf(me),SDRE.test(shOf(me))];me.eq.skin=f('sk_rbr').u;o.push(sknOf(me),sknIn('rbR'));me.eq.skin=f('sk_rbb').u;o.push(sknOf(me));return o})()");T('worn: stats, look, letter of the shield for others',r==[True,True,'O0',True,'rbR','rbR','rbB'],r)
    r=await E(r"""(()=>{const c=document.createElement('canvas'),S=2;c.width=600;c.height=500;const x=c.getContext('2d',{willReadFrequently:true}),og=g,B=[999,999,-999,-999],err=[],W=[['none','kn'],['sword','kn'],['sword','rk',{ws:'tsword',two:1}],['sword','kn',{ws:'lg_great'}],['mace','mt',{ws:'hammer',ham:1}],['mace','ab',{ws:'lg_scep'}],['dagger','rg'],['katar','gx'],['staff','wl'],['staff','wz',{ws:'lg_staff'}],['bow','rg'],['bow','ht',{ws:'lg_bow'}],['sword','jm'],['sword','lu']],out={};let t=4e6;
      g=x;try{for(const skn of['rbR','rbB'])for(const[wt,cl,m]of W)for(const s of[{},{mv:true,wk:1.1},{mv:true,wk:4},{at:60},{at:150},{at:240},{at:350},{castP:.5},{sit:true},{hu:70}]){const o=Object.assign({f:1,wk:0,mv:false,hair:'#345',hs:1,name:'zz',wt,skn,sd:/bow/.test(wt)?'':'O5',atkA:s.at?t-s.at:-1e9,huT:s.hu?t-s.hu:0},m||{},s);x.setTransform(1,0,0,1,0,0);x.clearRect(0,0,600,500);x.setTransform(S,0,0,S,300,360);NOSH=1;try{drawChar0(cl,o,t)}catch(q){err.push(cl+wt+q.message)}NOSH=0;
        const d=x.getImageData(0,0,600,500).data;for(let j=0;j<500;j++)for(let i=0;i<600;i++)if(d[(j*600+i)*4+3]>120){const X=(i-300)/S,Y=(j-360)/S;B[0]=Math.min(B[0],X);B[1]=Math.min(B[1],Y);B[2]=Math.max(B[2],X);B[3]=Math.max(B[3],Y)}}}finally{g=og}
      return{B,err:err.slice(0,3),rbk:RBK,csk:CSK,hb1:HB1,hb2:HB2}})()""");print('  ',r)
    T('every weapon and pose is drawn',not r['err'],r['err']);T('hands and state are back to normal',r['rbk']=='' and r['csk']=='#ffdcbf')
    for k in('hb1','hb2'):
      q=r[k];T('the drawing fits the box of the kept pictures '+k,r['B'][0]>=q[0] and r['B'][1]>=q[1] and r['B'][2]<=q[0]+q[2] and r['B'][3]<=q[1]+q[3],[r['B'],q])
    # a normal person drawn after a suit looks as before
    r=await E(r"""(()=>{const pic=()=>{const c=document.createElement('canvas');c.width=c.height=300;const x=c.getContext('2d'),og=g;g=x;x.setTransform(2,0,0,2,150,240);try{drawChar0('mc',{f:1,wk:0,mv:false,hair:'#345',hs:1,name:'z',wt:'dagger',atkA:-1e9},4e6)}finally{g=og}return c.toDataURL()};const a=pic(),c=document.createElement('canvas');c.width=c.height=300;const og=g;g=c.getContext('2d');try{drawChar0('kn',{f:1,wk:0,mv:false,hair:'#345',hs:1,name:'y',wt:'katar',skn:'rbB',sd:'O5',atkA:-1e9},4e6)}finally{g=og}return a===pic()})()""");T('a normal person after a suit is the same picture',r)
    r=await E(r"""(()=>{const c=document.createElement('canvas');c.width=420;c.height=420;const x=c.getContext('2d',{willReadFrequently:true}),og=g,R={};g=x;try{for(const k of['neon','void','rbR','rbB','neon','void','rbR','rbB']){const t0=performance.now();for(let i=0;i<40;i++){x.setTransform(3,0,0,3,210,330);drawChar0('kn',{f:1,wk:i*.3,mv:true,hair:'#345',hs:1,name:'y',wt:'sword',skn:k,sd:k[0]==='r'?'O5':'k5',atkA:-1e9},4e6+i*16)}R[k]=+((performance.now()-t0)/40).toFixed(2)}}finally{g=og}return R})()""");print('   ms a picture',r);T('a picture costs less than 1.7 times the older skins',max(r['rbR'],r['rbB'])<1.7*max(r['neon'],r['void']),r)
    await E("(warp('field',1560,1720),0)");await A.wait_for_timeout(3500);await A.screenshot(path='/tmp/o/rbgame.png')
    await A.evaluate("()=>{const G=__g;G.me.mv=1;G.me.tx=1700;G.me.ty=1780}");await A.wait_for_timeout(1500)
    for i in range(25):# v0.99648 the shelf is filled in steps; first until nothing is left
      await A.wait_for_timeout(2000)
      if await E('HWJ.length>0&&HWI>=HWJ.length&&!PJ.J'):break
    n0=await E("HFN");await A.wait_for_timeout(9000);n1=await E("HFN");await A.wait_for_timeout(5000);n2=await E("HFN");print('   pictures made',n0,n1,n2);T('standing still, the kept pictures are used again',n2-n1<8,[n0,n1,n2])
    T('no page errors',not e,e[:2]);print(f'{ok}/{ok+bad}');await b.close()
asyncio.run(main())
