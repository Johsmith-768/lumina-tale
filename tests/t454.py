# v0.99662 six old skins anew (25w): every pose and weapon draws, fits the kept pictures' box, hats and wings, state back to normal, cost against the page before (/tmp/srv/v61.html if it is there)
import sys,os;sys.path.insert(0,'/tmp')
import h
from h import *
ok=bad=0
def T(n,c,x=''):
    global ok,bad
    ok+=bool(c);bad+=not c;print('ok ' if c else 'BAD',n,'' if c else x)
COST=r"""(()=>{const R={},og=g;for(const[S,cpu]of[[1.6,1],[3,1],[6,0]]){const c=document.createElement('canvas');c.width=900;c.height=900;const x=c.getContext('2d',{willReadFrequently:!!cpu});g=x;try{for(let r=0;r<3;r++)for(const k of['rkC','rbR','sol','bmoon','neon','void','dragon','seraph']){const t0=performance.now();for(let i=0;i<30;i++){x.setTransform(S,0,0,S,450,700);drawChar0('kn',{f:1,wk:i*.3,mv:true,hair:'#345',hs:1,name:'y',wt:'sword',skn:k,atkA:-1e9},4e6+i*16)}if(!cpu)x.getImageData(0,0,1,1);const v=(performance.now()-t0)/30;R[k+'@'+S]=+Math.min(R[k+'@'+S]||1e9,v).toFixed(2)}}finally{g=og}}return R})()"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[];ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=2,has_touch=True,is_mobile=True,locale='th-TH');A=await page(ctx,e,'x',sv('t','kn',130,'main',[],1000,50));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q)
    await E("(me.tut=9,0)")
    r=await E(r"""(()=>{const c=document.createElement('canvas'),S=2;c.width=600;c.height=500;const x=c.getContext('2d',{willReadFrequently:true}),og=g,BB={},err=[],W=[['none','kn'],['sword','kn'],['sword','rk',{ws:'tsword',two:1}],['sword','kn',{ws:'lg_great'}],['mace','mt',{ws:'hammer',ham:1}],['dagger','rg'],['katar','gx'],['staff','wl'],['bow','rg'],['sword','jm'],['sword','lu']];let t=4e6;
      g=x;try{for(const skn of['sol','bmoon','neon','void','dragon','seraph']){const B=BB[skn]=[999,999,-999,-999];for(const[wt,cl,m]of W)for(const s of[{},{mv:true,wk:1.1},{mv:true,wk:4},{at:60},{at:150},{at:240},{at:350},{castP:.5},{sit:true},{hu:70},{hv:'crown'},{ey:'mj'},{hs:3}]){const o=Object.assign({f:1,wk:0,mv:false,hair:'#345',hs:1,name:'zz',wt,skn,atkA:s.at?t-s.at:-1e9,huT:s.hu?t-s.hu:0},m||{},s);if(s.ey&&!WEV[o.ey])err.push('no wing');x.setTransform(1,0,0,1,0,0);x.clearRect(0,0,600,500);x.setTransform(S,0,0,S,300,360);NOSH=1;try{drawChar0(cl,o,t)}catch(q){err.push(skn+cl+wt+q.message)}NOSH=0;
        const d=x.getImageData(0,0,600,500).data;for(let j=0;j<500;j++)for(let i=0;i<600;i++)if(d[(j*600+i)*4+3]>150){const X=(i-300)/S,Y=(j-360)/S;B[0]=Math.min(B[0],X);B[1]=Math.min(B[1],Y);B[2]=Math.max(B[2],X);B[3]=Math.max(B[3],Y)}}}}finally{g=og}
      return{BB,err:err.slice(0,3),hb1:HB1,hb2:HB2,pq:CSK}})()""");print('  ',r)
    T('every weapon and pose is drawn',not r['err'],r['err'])
    for k,B in r['BB'].items():
      for hb in('hb1','hb2'):q=r[hb];T(f'{k} fits the box of the kept pictures {hb}',B[0]>=q[0] and B[1]>=q[1] and B[2]<=q[0]+q[2] and B[3]<=q[1]+q[3],[B,q])
    T('no stored art of the old ones',await E("['sol','bmoon','neon','void','dragon','seraph'].every(k=>!SKN[k].h&&!SKN[k].full&&!SKN[k].wg&&SKN[k].n)"))
    r=await E(r"""(()=>{const pic=()=>{const c=document.createElement('canvas');c.width=c.height=300;const x=c.getContext('2d'),og=g;g=x;x.setTransform(2,0,0,2,150,240);try{drawChar0('mc',{f:1,wk:0,mv:false,hair:'#345',hs:1,name:'z',wt:'dagger',atkA:-1e9},4e6)}finally{g=og}return c.toDataURL()};const a=pic();for(const k of['sol','void','dragon']){const c=document.createElement('canvas');c.width=c.height=300;const og=g;g=c.getContext('2d');try{drawChar0('kn',{f:1,wk:0,mv:false,hair:'#345',hs:1,name:'y',wt:'katar',skn:k,atkA:-1e9},4e6)}finally{g=og}}return a===pic()})()""");T('a normal person after them is the same picture',r)
    r=await E(r"""(()=>{const pic=(k,hv)=>{const c=document.createElement('canvas');c.width=c.height=300;const og=g;g=c.getContext('2d');g.setTransform(2,0,0,2,150,240);try{drawChar0('kn',{f:1,wk:0,mv:false,hair:'#345',hs:1,name:'z',wt:'none',skn:k,hv,atkA:-1e9},4e6)}finally{g=og}return c.toDataURL()};return['sol','bmoon','neon','void','dragon','seraph'].map(k=>pic(k,'')===pic(k,'qhat')&&pic(k,'')===pic(k,'valk'))})()""");T('the crown stays when a hat with stats is worn',all(r),r)
    N=await E(COST);print('   now ',N);O=None
    if os.path.exists('/tmp/srv/v61.html'):
      u=page.__globals__['U'];page.__globals__['U']='http://localhost:8765/v61.html';c2=await b.new_context(viewport={'width':360,'height':748},locale='th-TH');D=await page(c2,[],'y',sv('t','kn',130,'main',[],1000,50));O=await D.evaluate("s=>__g['(('+s+'))']",COST);print('   old ',O);page.__globals__['U']=u;await c2.close()
    for S in('1.6','3','6'):
      m=max(N[k+'@'+S] for k in('sol','bmoon','neon','void','dragon','seraph'));T(f'at scale {S} not heavier than 1.6 times a master knight',m<1.6*max(N['rkC@'+S],N['rbR@'+S]),[m,N['rkC@'+S]])
    T('no page errors',not e,e[:2]);print(f'{ok}/{ok+bad}');await b.close()
asyncio.run(main())
