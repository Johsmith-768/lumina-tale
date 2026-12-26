# v0.9.971 own character: finished pictures are reused (standing with wings/glow, swings), look the same as live drawing, cost less, stay inside the memory limit
import asyncio,sys,base64,json
sys.path.insert(0,'/tmp')
from h import page,sv
from playwright.async_api import async_playwright
OUT=sys.argv[1] if len(sys.argv)>1 else None
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[];ctx=await b.new_context(viewport={'width':360,'height':800},device_scale_factor=3,locale='th-TH');await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,errs,'A',sv('มะลิ','kn',90,'main',[],100));await A.set_viewport_size({'width':360,'height':648});EA=lambda q:A.evaluate("s=>__g['(('+s+'))']",q);ok=n=0
    def chk(c,l):
      nonlocal ok,n
      n+=1;ok+=bool(c);print('OK ' if c else 'FAIL',l,flush=True)
    await EA("(gUser=true,me.tut=9,me.gm=1,me.god=1,setMap('dungeon'),me.x=me.tx=1350,me.y=me.ty=300,0)");await A.wait_for_timeout(1500)
    # same moment drawn from the store and live
    R=await EA("""(()=>{const c=document.createElement('canvas');const LK=[['kn',{}],['kn',{ar:10,wr:10}],['rk',{ar:9,wr:9,ey:'wd'}],['wl',{ar:10,wr:10,ey:'wa'}],['rg',{wr:8,ar:7}],['gx',{wr:10}],['ab',{ar:8,ey:'ws'}],['mt',{wr:9,ar:9}],['jy',{wr:10,ar:10,wt:'sword'}],['jm',{wr:7,wt:'sword'}]];
     const PH=[['idle',0],['swing 60',60],['swing 180',180],['swing 330',330]];c.width=LK.length*150;c.height=PH.length*2*170;const q=c.getContext('2d');q.fillStyle='#6a6258';q.fillRect(0,0,c.width,c.height);const og=g,res=[];const M=main,sz=[cv.width,cv.height];
     const one=(k,l,at,live,T)=>{window.__nostore=live?1:0;HLD.clear();M.save();M.setTransform(1,0,0,1,0,0);M.fillStyle='#6a6258';M.fillRect(0,0,320,360);M.setTransform(2,0,0,2,150,270);g=M;const o=Object.assign({c:k,f:1,wk:0,mv:false,hair:'#5a3a2a',hs:3,wt:DEFW[k],hv:'',ey:'',gy:'',mo:'',we:'',ar:0,wr:0,hrf:0,sd:'',ax:null,skn:'',hp:1,mhp:1,name:me.n,atkA:at?T-at:-1e9},l);const wf=WFLY;if(l.ey){o.__w=1;WFLY=1;o.__flyT=T;o.__flyM=0}drawChar(k,o,T);WFLY=wf;g=og;const d=M.getImageData(0,0,300,340);M.restore();return d};
     for(let i=0;i<LK.length;i++)for(let j=0;j<PH.length;j++){const[k,l]=LK[i];if(!CLS[k])continue;const P=640*6.283185307,n=Math.round(P/60);let T=now(),at=PH[j][1];if(at){const u=97*2*Math.round(3240*400/194);T=Math.round(T/(97*2))*97*2;/* same swing side and hue bin start */while(!(T%3240>440&&T%3240<640))T+=194;T+=Math.floor(at/30)*30+15;at=Math.floor(at/30)*30+15}
      const a=one(k,l,at,1,T),b2=one(k,l,at,0,T);let s=0,m=0;for(let z=0;z<a.data.length;z+=4){const d=Math.max(Math.abs(a.data[z]-b2.data[z]),Math.abs(a.data[z+1]-b2.data[z+1]),Math.abs(a.data[z+2]-b2.data[z+2]));if(d>60)s++;m+=d}res.push([k+JSON.stringify(l),PH[j][0],s,+(m/a.data.length*4).toFixed(2)]);
      const t=document.createElement('canvas');t.width=300;t.height=340;t.getContext('2d').putImageData(a,0,0);q.drawImage(t,i*150,j*340,150,170);t.getContext('2d').putImageData(b2,0,0);q.drawImage(t,i*150,j*340+170,150,170)}
     window.__nostore=0;return{res,u:c.toDataURL(),n:HFN,mb:HFB/1048576}})()""")
    for r in R['res']:print('  ',r)
    if OUT:open(OUT+'/hold.png','wb').write(base64.b64decode(R['u'].split(',')[1]))
    mx=max(r[2] for r in R['res'] if ':10' not in r[0]);chk(mx<4500,'store looks like live drawing (most differing pixels %d of 102000; +10 rainbow hues left out)'%mx)
    # cost while playing
    await EA("(()=>{window.__L=null;window.__A=0;const d=drawPlayer;drawPlayer=function(o,x,y,t,mine){if(mine&&!o.__w){if(window.__L)Object.assign(o,window.__L);if(window.__A)o.atkA=t-(t%500)}return d(o,x,y,t,mine)};return 0})()")
    M="(async()=>{mobs.clear();const k=HFN,f=[],T=performance.now();while(performance.now()-T<3500){await new Promise(r=>setTimeout(r,28));mobs.clear();const a=performance.now();draw0();f.push(performance.now()-a)}return[+(f.reduce((x,y)=>x+y)/f.length).toFixed(2),HFN-k,f.length,HFS.size]})()"
    for l,L,at in (('+10 idle','{ar:10,wr:10}',0),('wing +10 idle',"{ar:10,wr:10,ey:'wd'}",0),('wing +10 swing',"{ar:10,wr:10,ey:'wd'}",1)):
      await EA("(window.__L=%s,window.__A=%d,window.__nostore=1,0)"%(L,at));await A.wait_for_timeout(600);o=await EA(M)
      await EA("(DRS=1,DRSP=1,window.__nostore=0,0)");await A.wait_for_timeout(6000);w=await EA(M)
      if w[1]>30 or (not at and w[1]>3):await A.wait_for_timeout(5000);w=await EA(M)  # the resolution step changed meanwhile: pictures are made once more
      print('  ',l,'live',o,'store',w)
      chk(w[1]<=(30 if at else 3),'%s: pictures are reused (%d new in %d frames)'%(l,w[1],w[2]));chk(w[0]<o[0],'%s: cheaper %.2f -> %.2f ms'%(l,o[0],w[0]))
    await EA("(window.__L=null,window.__A=0,0)")
    # walking, casting, hurt, sitting, emote, death all still draw
    chk(await EA("(()=>{me.sit=true;draw0();me.sit=false;me.huT=now();draw0();me.tx=me.x+200;for(let i=0;i<20;i++)draw0();me.tx=me.x;me.dead=true;draw0();me.dead=false;draw0();return true})()"),'other poses draw')
    # many looks: memory stays inside the limit
    mb=await EA("(()=>{for(let i=0;i<260;i++){const o={c:'kn',f:1,wk:0,mv:false,hair:'#'+(100000+i*77),hs:1,wt:'sword',ar:0,wr:7,name:me.n,atkA:-1e9,hp:1,mhp:1};g=main;g.save();g.setTransform(1.44,0,0,1.44,200,300);HFS;drawChar('kn',o,now());g.restore()}return HFB/1048576})()");chk(mb<=(await EA("HFMAX/1048576"))+.5,'memory limit holds: %.1f MB'%mb)
    chk(not errs,'no page errors %s'%errs[:2]);print('%d/%d'%(ok,n));await b.close()
asyncio.run(m())
