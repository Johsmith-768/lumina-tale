# v0.9.972 finished pictures also for casting, sitting, walking with refine glow, the hunter and other players: same look as live drawing, reused, loops close, memory limits hold
import asyncio,sys,base64
sys.path.insert(0,'/tmp')
from h import page,sv
from playwright.async_api import async_playwright
OUT=sys.argv[1] if len(sys.argv)>1 else None
SET="""(()=>{window.__T=1e7;window.__mk=(c,l,n,T)=>{const o=Object.assign({c,f:1,wk:0,mv:false,hair:'#5a3a2a',hs:3,wt:DEFW[c],hv:'',ey:'',gy:'',mo:'',we:'',ar:0,wr:0,hrf:0,sd:'',ax:null,skn:'',hp:1,mhp:1,name:n,atkA:-1e9},l);if(l.at!=null)o.atkA=T-l.at;if(l.fl!=null){o.__w=1;o.__flyT=T;o.__flyM=l.fl}return o};
 window.__one=(c,l,n,T,live)=>{const M=main,og=g,wf=WFLY;window.__nostore=live;if(live)HLD.clear();HLB=9;EMQ.length=0;M.save();M.setTransform(1,0,0,1,0,0);M.fillStyle='#6a6258';M.fillRect(0,0,320,360);M.setTransform(2,0,0,2,150,270);g=M;WFLY=l.fl!=null?1:0;try{drawChar(c,__mk(c,l,n,T),T)}finally{WFLY=wf;g=og;window.__nostore=0}const d=M.getImageData(0,0,300,340);M.restore();return d};
 window.__df=(a,b)=>{let n=0;for(let z=0;z<a.data.length;z+=4)if(Math.max(Math.abs(a.data[z]-b.data[z]),Math.abs(a.data[z+1]-b.data[z+1]),Math.abs(a.data[z+2]-b.data[z+2]))>60)n++;return n};return 0})()"""
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[];ctx=await b.new_context(viewport={'width':360,'height':800},device_scale_factor=3,locale='th-TH');await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,errs,'A',sv('มะลิ','kn',90,'main',[],100));await A.set_viewport_size({'width':360,'height':648});EA=lambda q:A.evaluate("s=>__g['(('+s+'))']",q);ok=n=0
    def chk(c,l):
      nonlocal ok,n
      n+=1;ok+=bool(c);print('OK ' if c else 'FAIL',l,flush=True)
    await EA("(gUser=true,me.tut=9,me.gm=1,me.god=1,0)");await A.wait_for_timeout(1500);await EA(SET)
    R=await EA("""(()=>{const L=[['cast mage','mg',{castP:.5},1,'c'],['cast +9 priest','pr',{castP:.5,wr:9},1,'c'],['cast sword','kn',{castP:.5,wr:8},0,'c'],['sit','kn',{sit:true,ar:9,wr:9},1,'i'],['walk +9','rk',{mv:true,wr:9,ar:8},1,'w'],['walk +8 other','ab',{mv:true,wr:8},0,'w'],['hunter +7','ht',{wr:7},1,'h'],['hunter walk','ht',{mv:true,wr:7},1,'w'],['hunter shot','ht',{at:165},1,'a'],['other shot','ht',{at:175},0,'a'],['other wings','rk',{fl:0,wr:9,ey:'wd'},0,'i'],['other wings moving','as',{fl:1,ey:'ws'},0,'i'],['other katar','gx',{at:125,wr:7},0,'a'],['other +8','wl',{wr:8,ar:8},0,'i']];
      const c=document.createElement('canvas');c.width=L.length*150;c.height=340;const q=c.getContext('2d'),t=document.createElement('canvas');t.width=300;t.height=340;const res=[];
      L.forEach(([nm,k,l,mine,kind],j)=>{const id=mine?me.n:'P'+j,P=kind==='h'?900*6.283185307:kind==='c'?2010.6:kind==='w'?483*8:640*6.283185307;let best=1e9,pic=null;for(let u=0;u<3;u++){const T=Math.round(4e6/P)*P+P*(.2+.25*u)+15;if(l.mv)l.wk=(T%P)/483*6.283185307;const a=__one(k,l,id,T,1),n0=HFN,s=__one(k,l,id,T,0),made=HFN-n0,s2=__one(k,l,id,T,0),d=Math.min(__df(a,s),...[30,60,90].map(e=>{const w=l.wk;if(l.mv)l.wk=((T+e)%P)/483*6.283185307;const v=__df(__one(k,l,id,T+e,1),s);l.wk=w;return v}));if(d<best){best=d;pic=[a,s,made,HFN-n0-made,__df(s,s2)]}}
       t.getContext('2d').putImageData(pic[0],0,0);q.drawImage(t,j*150,0,150,170);t.getContext('2d').putImageData(pic[1],0,0);q.drawImage(t,j*150,170,150,170);res.push([nm,best,pic[2],pic[3],pic[4]])});return{res,u:c.toDataURL()}})()""")
    for r in R['res']:print('  ',r)
    if OUT:open(OUT+'/hold2.png','wb').write(base64.b64decode(R['u'].split(',')[1]))
    chk(all(r[2]<=1 and r[3]==0 and r[4]==0 for r in R['res']),'every pose is made once and then reused');chk(sum(r[2] for r in R['res'])>=12,'the store is really used');chk(max(r[1] for r in R['res'])<3200,'looks like live drawing (within one step of 90 ms) (worst %d of 102000 pixels)'%max(r[1] for r in R['res']))
    # loops close: the step across the end is like any other step
    S=await EA("""(()=>{const out=[];for(const[nm,c,l,P,n]of[['cast','mg',{castP:.5},1005.3,20],['cast +9','pr',{castP:.5,wr:9},2010.6,40],['falcon','ht',{wr:7},640*6.283185307,67],['walk +9','rk',{mv:true,wr:9},483*8,64],['walk +10','rk',{mv:true,wr:10},483*8,64]]){const L=[];const b0=Math.round(4e6/P)*P;for(let i=0;i<n;i++){const T=b0+(i+.5)/n*P;if(l.mv)l.wk=(i+.5)/8*6.283185307;L.push(__one(c,l,me.n,T,0))}const D=L.map((a,i)=>__df(a,L[(i+1)%n]));const e=D.pop();out.push([nm,e,Math.max(...D)])}return out})()""")
    print('  ',S);chk(all(e<=m*1.35+200 for _,e,m in S),'loops close without a jump')
    # swings that alternate sides live must also do so from the store
    P=await EA("""(()=>{const bad=[];for(const c of Object.keys(CLS))for(const wt of['dagger','sword','mace','staff','bow','katar']){const T=97*41000+165,f=v=>[0,1].map(k=>__one(c,{wt,at:165},me.n,T+97*k,v)),a=f(1),b=f(0),x=__df(a[0],a[1])>900,y=__df(b[0],b[1])>900;if(x!==y)bad.push(c+':'+wt)}return bad})()""");chk(not P,'alternate swings kept for every job and weapon %s'%P[:4])
    # a crowd: cost and memory
    C=await EA("""(()=>{const run=(n,l,live)=>{window.__nostoreo=live;HLD.clear();const og=g,M=main;let T=window.__T+=1e6;const f=N=>{const t0=performance.now();for(let i=0;i<N;i++){T+=33;HLB=2;EMQ.length=0;M.save();M.setTransform(1.44,0,0,1.44,200,300);g=M;for(let j=0;j<n;j++){const c=['kn','ac','as','pr','mg','sw'][j%6],o=__mk(c,l,'Q'+j+n,T);o.hair='#5a3a'+(10+j);if(l.at!=null)o.atkA=T-((T+j*77)%700);if(l.mv)o.wk=T*.013;drawChar(c,o,T)}M.getImageData(0,0,1,1);M.restore();g=og}return(performance.now()-t0)/N};f(200);const r=f(150);window.__nostoreo=0;return+r.toFixed(2)};
      return[['6 swing',run(6,{at:1},1),run(6,{at:1},0)],['6 at +9',run(6,{ar:9,wr:9},1),run(6,{ar:9,wr:9},0)],['6 walk +9',run(6,{ar:9,wr:9,mv:true},1),run(6,{ar:9,wr:9,mv:true},0)],['14 swing',run(14,{at:1},1),run(14,{at:1},0)],['24 swing',run(24,{at:1},1),run(24,{at:1},0)]]})()""")
    for l,a,b2 in C:print('  ',l,'before',a,'now',b2);chk(b2<a*(1.25 if l[:2] in('14','24') else .8),'%s: %.1f -> %.1f ms'%(l,a,b2))
    q=await EA("(()=>{const r=[];for(const[c,l]of[['rk',{ar:10,wr:10}],['pr',{ar:8,wr:8,castP:.5}],['kn',{ar:9,wr:9,sit:true}]]){const a=[];for(const lv of[1,0]){const lk=LK;__one(c,l,'Dark',4.1e6,lv);LK=.8;__one(c,l,'Dark',4.1e6,lv);a.push(EMQ.map(e=>e.k).sort().join());LK=lk}r.push(a)}return r})()");print('  ',q);chk(all(a==b2 for a,b2 in q),'glow parts for the dark pass are the same')
    mb=await EA("[HFB/1048576,HOB/1048576,HOMEM,HPL.length,[...HFO.values()].reduce((a,f)=>a+f.b,0)/1048576]");chk(mb[0]<=(await EA("HFMAX/1048576"))+.5 and mb[1]<=mb[2]+.5 and mb[3]<=6 and abs(mb[1]-mb[4])<.01,'memory limits hold %s'%[round(x,1) for x in mb])
    chk(not errs,'no page errors %s'%errs[:2]);print('%d/%d'%(ok,n));await b.close()
asyncio.run(m())
