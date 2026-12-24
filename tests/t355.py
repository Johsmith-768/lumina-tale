# v0.9.9912 assassin/rogue/smith outfits: every pose, unlock at 50 bosses per line, faces, save, other player, icons, drawing time
import asyncio,sys,json,base64
sys.path.insert(0,'/tmp')
from h import page,sv
from playwright.async_api import async_playwright
SHEET=r"""()=>{const c=document.createElement('canvas');c.width=2000;c.height=4000;const x=c.getContext('2d');x.fillStyle='#86b873';x.fillRect(0,0,2000,4000);const bad=[];
const D=(cls,o,t,X,Y,S)=>{x.save();x.setTransform(S,0,0,S,X,Y);try{window.__d(x,cls,Object.assign({f:1,wk:0,mv:false,atkA:-1e9,hair:'#5a3a28',hs:1,wt:{as:'katar',gx:'katar',ro:'dagger',sc:'dagger'}[cls]||'mace',x:0},o),t)}catch(e){bad.push(cls+' '+JSON.stringify(o)+' '+e)}x.restore()};
[['as',''],['gx',''],['as','asB'],['gx','gxB'],['ro',''],['sc',''],['ro','roB'],['sc','scB'],['bs',''],['mt',''],['bs','bsB'],['mt','mtB']].forEach(([cl,k],j)=>{const Y=300+j*330;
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
    r=await A.evaluate(SHEET);open('/tmp/t355_sheet.png','wb').write(base64.b64decode(r['u'].split(',')[1]));chk(not r['bad'],'every look, pose, hat, wing and shield draws %s'%r['bad'][:2])
    # unlock through the real kill message, one counter per line
    KL="(k=>{const t=MT.findIndex(k);onKill('z'+Math.random(),t,me.x,me.y,[my6()],'',false);return t})";BO="(T=>T.boss&&T.bk!=='adragon'&&!T.wb)"
    for c1,c3,l,it,a,b2 in(('as','gx','as','sk_asb','asB','gxB'),('ro','sc','ro','sk_rob','roB','scB'),('bs','mt','bs','sk_bsb','bsB','mtB')):
        await E("(me.c='%s',me.jkb=Object.assign(jkN(me.jkb),{%s:48}),0)"%(c1,l));await E(KL+BO);await E(KL+"(T=>!T.boss&&T.lv>3)");chk(await E("me.jkb.%s===49&&!jyHas('%s')"%(l,it)),c1+': a boss counts, a normal monster does not')
        await E("(jobUI(NPC.find(n=>n.k==='job')),0)");s=await A.inner_text('#dB');chk('49/50' in s and 'กุหลาบ' not in s,c1+': job master shows the progress');await E("(closeDlg(),me.c='%s',0)"%c3)
        await E("(jobUI(NPC.find(n=>n.k==='job')),0)");chk('49/50' in await A.inner_text('#dB'),c3+': the same progress');await E("(closeDlg(),0)")
        await E(KL+BO);await E(KL+BO);chk(await E("me.inv.filter(x=>x.id==='%s').length"%it)==1,c3+': the 50th boss gives the outfit once')
        chk(await E("(()=>{me.c='%s';equip(me.inv.find(x=>x.id==='%s'));const a=sknOf(me);me.c='%s';return a+sknOf(me)})()"%(c1,it,c3))==a+b2,'the outfit grows with the job')
    chk(await E("['th','as','gx','ro','sc','mc','bs','mt','kn'].map(c=>+canJob(IT.sk_asb,c)+''+ +canJob(IT.sk_rob,c)+ +canJob(IT.sk_bsb,c)).join()")=='000,100,100,010,010,000,001,001,000','each line only')
    await E("(me.c='kn',me.knb=0,0)");q=await E("JSON.stringify(me.jkb)");await E(KL+BO);chk(await E("JSON.stringify(me.jkb)")==q and await E("me.knb")==1,'a knight counts for knights only')
    F="(()=>{const r=[],f=cFace;let n=0;cFace=(...a)=>{n++;return f(...a)};const c=document.createElement('canvas'),s=g;g=c.getContext('2d');try{for(const[j,k]of[['as',''],['gx',''],['as','lumina'],['gx','gxB'],['as','job0'],['gx','dragon']]){n=0;drawChar0(j,{f:1,wk:0,hair:'#333',hs:0,wt:'katar',atkA:-1e9,skn:k},900);r.push(n)}}finally{g=s;cFace=f}return r.join()})()"
    chk(await E(F)=='1,1,1,1,0,0','the face shows in every open outfit, not under a full helm: '+await E(F))
    print('NPCs in a changed look:',await E("NPCS.concat(NPC).filter(n=>['as','gx','ro','sc','bs','mt'].includes(n.c)&&!SKN[n.skn]&&n.skn!=='job0').map(n=>n.n).join()"))
    await E("(me.c='gx',equip(me.inv.find(x=>x.id==='sk_asb')),0)");await W(600);await A.screenshot(path='/tmp/t355_town.png')
    # save and load
    await E("(save(true),0)");chk(await E("JSON.parse(localStorage.getItem('lumina-online-v2')).slots.find(Boolean).jkb.as")>=51,'progress saved');chk(await E("migrate(Object.assign(JSON.parse(JSON.stringify(ser())),{jkb:{wz:'x',ht:-4,zz:9}})).jkb&&JSON.stringify(migrate(Object.assign(JSON.parse(JSON.stringify(ser())),{jkb:{wz:'x',ht:-4,zz:9}})).jkb)")=='{"wz":0,"ht":0,"pr":0,"as":0,"ro":0,"bs":0}','a broken number is cleaned')
    # another player sees it
    B=await page(ctx,errs,'B',sv('เรด','sw',70,'main',[],10));await B.wait_for_timeout(2500);chk(await B.evaluate("()=>[...__g.others.values()].some(o=>o.p.skn==='gxB')"),'another player sees the outfit')
    # icons and the item page
    chk(await E("[...new Set(['sk_asb','sk_rob','sk_bsb'].map(i=>iconURL(i)))].length")==3,'three icons');await E("(me.eq.skin=null,0)")
    r=await E("(()=>{const f=(c,k)=>{const o={f:1,wk:0,mv:true,atkA:-1e9,hair:'#5a3a28',hs:1,wt:c==='jm'?'sword':c==='gx'?'katar':c==='sc'?'dagger':'mace',ar:0,x:0,skn:k},cv=document.createElement('canvas');cv.width=300;cv.height=400;const s=g;g=cv.getContext('2d');g.translate(150,300);g.scale(2.6,2.6);const t=performance.now();try{for(let i=0;i<60;i++){o.wk=i*.3;drawChar(c,o,1000+i*33)}g.getImageData(0,0,1,1)}finally{g=s}return+((performance.now()-t)/60).toFixed(2)};f('gx','');return{gx:f('gx',''),gxB:f('gx','gxB'),sc:f('sc',''),scB:f('sc','scB'),mt:f('mt',''),mtB:f('mt','mtB'),as:f('as',''),bs:f('bs',''),jm:f('jm',''),jmB:f('jm','jB3'),rkB:f('rk','rkB')}})()");print('ms per drawing',r);chk(max(r[k] for k in('gx','gxB','sc','scB','mt','mtB'))<max(r['jm'],r['jmB'],r['rkB'])*1.6,'drawing time near the other third jobs')
    chk(not errs,'no page errors %s'%errs[:2]);print('%d/%d'%(ok,n));await b.close()
asyncio.run(m())
