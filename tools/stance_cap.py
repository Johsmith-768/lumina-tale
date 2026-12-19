# renders tools/stance_draft.js stances (before/after) with the real renderer → mockups/stances.gif
import asyncio,json,base64,io,sys
from playwright.async_api import async_playwright
exec(open('/tmp/t16.py').read().split('async def main')[0])
T=open('/tmp/t80.py').read();exec(T[T.find('async def page2'):T.find('async def main():')])
CODE=open('/home/claude/src/proj/tools/stance_draft.js').read()
# rows: [label, class, wt, ws(item for sig) , extra flags]
ROWS=[['กาตาร์','as','katar','wkatar',{}],['ธนู','ht','bow','wbow',{}],['ดาบสองมือ','kn','sword','tsword105',{}],['ค้อนใหญ่','mc','mace','gmace',{}],['ไม้เท้า','wz','staff','wstaff',{}]]
FR=r"""([rows,N,dt])=>{const G=__g,out=[];const base=1e6;
 for(const[lab,c,wt,ws,fx]of rows){const R=[];for(const mode of[1,0]){window.__stoff=mode;const F=[];
  for(let i=0;i<N;i++){const t=base+i*dt,ti=i*dt;const C=document.createElement('canvas');C.width=C.height=190;const x=C.getContext('2d');x.fillStyle='#5a9a48';x.fillRect(0,0,190,190);x.fillStyle='rgba(0,0,0,.12)';for(let k=0;k<26;k++)x.fillRect((k*53)%190,(k*97)%190,3,2);
   const walk=ti>=1100&&ti<2000,atk=[2100,2500,2900].filter(a=>ti>=a).pop();const cast=wt==='staff'&&ti>=2900;
   const o=Object.assign({c,f:1,mv:walk,wk:walk?(ti-1100)/90:0,sit:false,dead:false,hair:G.HAIR[1],hs:0,wr:0,hrf:0,sd:'',wt,hv:'',ey:'',mo:'',we:'',ar:0,ws,ax:[],skn:'',name:'P'+c},fx);
   if(atk&&!cast){o.atkA=base+atk;o.stN=[2100,2500,2900].indexOf(atk)}if(cast)o.castP=1;
   const sv=G.g;G.g=x;x.save();x.translate(95,178);x.scale(1.95,1.95);try{G.drawChar0(c,o,t)}catch(e){out.push('ERR '+lab+' '+e.message)}x.restore();G.g=sv;F.push(C.toDataURL('image/jpeg',.85))}
  R.push(F)}out.push(R)}window.__stoff=0;return out}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':760});await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page2(ctx,errs,'A',sv('Pose','kn',99,'roomPS',[],1000,jlv=50))
    await A.wait_for_timeout(2500)
    await A.evaluate("(c)=>__g['(()=>{'+c+'\\n;return 1})()']",CODE)
    r=await A.evaluate(FR,[ROWS,70,50])
    errs2=[x for x in r if isinstance(x,str)]
    print('errs',errs2[:3],errs[:2])
    json.dump([x for x in r if not isinstance(x,str)],open('/tmp/stance_frames.json','w'))
    await b.close()
asyncio.run(main())
