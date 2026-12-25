# v0.9.9913 clothes of the novice and the six first jobs: every pose, faces, fox, cart, no unlock row, drawing time, save, other player, icons, drawing time
import asyncio,sys,json,base64
sys.path.insert(0,'/tmp')
from h import page,sv
from playwright.async_api import async_playwright
SHEET=r"""()=>{const c=document.createElement('canvas');c.width=2000;c.height=2400;const x=c.getContext('2d');x.fillStyle='#86b873';x.fillRect(0,0,2000,2400);const bad=[];
const D=(cls,o,t,X,Y,S)=>{x.save();x.setTransform(S,0,0,S,X,Y);try{window.__d(x,cls,Object.assign({f:1,wk:0,mv:false,atkA:-1e9,hair:'#5a3a28',hs:1,wt:{nv:'sword',sw:'sword',mg:'staff',ar:'bow',th:'dagger'}[cls]||'mace',x:0},o),t)}catch(e){bad.push(cls+' '+JSON.stringify(o)+' '+e)}x.restore()};
[['nv',''],['sw',''],['mg',''],['ar',''],['ac',''],['th',''],['mc','']].forEach(([cl,k],j)=>{const Y=300+j*330;
 [{},{mv:true,wk:1.2},{atkA:900},{sit:true},{hv:'cap'},{hv:'hz_sol'},{ey:'ws'},{sd:'g7'},{dead:true},{f:-1,hs:3}].forEach((o,i)=>D(cl,{...o,skn:k},i===2?1000:1400,100+i*196,Y,3.3))});
return{u:c.toDataURL(),bad}}"""
ok=n=0
def chk(c,m):
    global ok,n
    n+=1;ok+=bool(c);print('OK ' if c else 'FAIL',m)
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[];ctx=await b.new_context(viewport={'width':390,'height':780},locale='th-TH');await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,errs,'A',sv('มะลิ','kn',90,'main',[],9999));E=lambda s:A.evaluate("s=>__g['(('+s+'))']",s);W=A.wait_for_timeout;await W(1500);await E("(me.tut=9,window.__duskT=0,window.__d=(x,k,o,t)=>{const s=g;g=x;try{drawChar(k,o,t)}finally{g=s}},0)")
    r=await A.evaluate(SHEET);open('/tmp/t356_sheet.png','wb').write(base64.b64decode(r['u'].split(',')[1]));chk(not r['bad'],'every look, pose, hat, wing and shield draws %s'%r['bad'][:2])
    F="""(()=>{const r=[],f=cFace,x=petFox;let n=0,p=0;cFace=(...a)=>{n++;return f(...a)};petFox=()=>{p++};const c=document.createElement('canvas'),s=g;g=c.getContext('2d');try{for(const j of['nv','sw','mg','ar','ac','th','mc']){n=p=0;drawChar0(j,{f:1,wk:0,hair:'#333',hs:0,atkA:-1e9},900);r.push(j+n+p)}}finally{g=s;cFace=f;petFox=x}return r.join()})()"""
    q=await E(F);chk(q=='nv10,sw10,mg10,ar11,ac10,th10,mc10','every first job shows its face, only the archer has the fox: '+q)
    M="""(k=>{const w=[];const c=document.createElement('canvas');c.width=c.height=300;const s=g;g=c.getContext('2d');g.setTransform(3,0,0,3,190,250);try{drawChar0('mc',{f:1,wk:0,hair:'#333',hs:0,atkA:-1e9,skn:k},900)}finally{g=s}const d=c.getContext('2d').getImageData(0,0,300,300).data;let a=0;for(let y=140;y<240;y+=2)for(let x=70;x<130;x+=2)if(d[(y*300+x)*4+3]>200)a++;return a})"""
    chk(await E(M+"('')")>500,'the merchant keeps a cart')
    chk(await E("['nv','sw','mg','ar','ac','th','mc'].every(c=>CLK[c]&&skOf({},c)===CLK[c]&&skOf({skn:'job0'},c)===null&&JIR[c])"),'all seven have a look and eye colour')
    chk(await E("['nv','sw','mg','ar','ac','th','mc'].every(c=>jkLine(c)==='')"),'no special outfit line for first jobs')
    chk(await E("NPC.filter(n=>['nv','sw','mg','ar','ac','th','mc'].includes(n.c)&&!SKN[n.skn]).length")==0,'no NPC changed clothes')
    await E("(me.c='mc',0)");await W(600);await A.screenshot(path='/tmp/t356_town.png')
    # another player sees it
    B=await page(ctx,errs,'B',sv('เรด','th',70,'main',[],10));await B.wait_for_timeout(2500);chk(await A.evaluate("()=>[...__g.others.values()].some(o=>o.p.c==='th')"),'another player in a first job is drawn')
    r=await E("(()=>{const f=(c,k)=>{const o={f:1,wk:0,mv:true,atkA:-1e9,hair:'#5a3a28',hs:1,wt:c==='jm'?'sword':c==='gx'?'katar':c==='sc'?'dagger':'mace',ar:0,x:0,skn:k},cv=document.createElement('canvas');cv.width=300;cv.height=400;const s=g;g=cv.getContext('2d');g.translate(150,300);g.scale(2.6,2.6);const t=performance.now();try{for(let i=0;i<60;i++){o.wk=i*.3;drawChar(c,o,1000+i*33)}g.getImageData(0,0,1,1)}finally{g=s}return+((performance.now()-t)/60).toFixed(2)};f('nv','');return{"+','.join("%s:f('%s','')"%(c,c) for c in('nv','sw','mg','ar','ac','th','mc','jm','rk'))+"}})()");print('ms per drawing',r);chk(max(r[k] for k in('nv','sw','mg','ar','ac','th','mc'))<max(r['jm'],r['rk'])*1.1,'first jobs are not slower to draw than third jobs')
    chk(not errs,'no page errors %s'%errs[:2]);print('%d/%d'%(ok,n));await b.close()
asyncio.run(m())
