import asyncio,base64,sys,os
sys.path.insert(0,'/tmp')
import h
from h import page,sv
from playwright.async_api import async_playwright
h.U='http://localhost:8765/k4.html';D=os.path.dirname(os.path.abspath(__file__))
s=open('/tmp/srv/dbg.html').read();a='HZK(t);if(o.hrf>=7)glowOff();';assert s.count(a)==1;s=s.replace(a,a+'if(SK&&SK.arm)SK.arm(t);');j=s.index("/* ---------- window ---------- */");open('/tmp/srv/k4.html','w').write(s[:j]+open(D+'/knight4_draft.js').read()+"\n"+s[j:].replace('~~','~~'))
T="""const bg=(x,X,Y,w,h,a,b)=>{const q=x.createLinearGradient(0,Y,0,Y+h);q.addColorStop(0,a);q.addColorStop(1,b);x.fillStyle=q;x.beginPath();x.roundRect(X,Y,w,h,34);x.fill()},tx=(x,s,X,Y,z,c,w)=>{x.font=`${w||600} ${z}px Mitr`;x.textAlign='center';x.fillStyle=c;x.fillText(s,X,Y)};"""
BIG="()=>{"+T+"""const c=document.createElement('canvas');c.width=1500;c.height=2740;const x=c.getContext('2d');x.fillStyle='#171a34';x.fillRect(0,0,1500,2740);tx(x,'ชุดอัศวินใหม่ 3 แบบ',750,76,54,'#ffe9b0');
[['A','ก  สุริยราชสีห์','#9cc4f0','#f6ead0',{hair:HAIRX[2],hs:0}],['B','ข  กุหลาบเหล็ก','#8d8aa8','#e6cfd6',{hair:HAIRX[0],hs:2}],['C','ค  เกล็ดมรกต','#7cb8a4','#ecdcc0',{hair:HAIRX[1],hs:3}]].forEach(([k,n,a,b,o],i)=>{const Y=110+i*872;bg(x,30,Y,1440,846,a,b);tx(x,n,750,Y+66,48,'#1d1f3c');
 for(const[q,cl,X,l]of[['k','kn',400,'อัศวิน'],['r','rk',1080,'จอมอัศวิน']]){x.fillStyle='rgba(30,30,70,.2)';x.beginPath();x.ellipse(X,Y+724,180,36,0,0,7);x.fill();__k4(c,q+k,cl,X,Y+722,8.7,1400,o);x.textAlign='left';x.font='600 42px Mitr';x.fillStyle='#1d1f3c';x.fillText(l,X-(q==='k'?330:360),Y+760)}});return c.toDataURL()}"""
CMP="()=>{"+T+"""const c=document.createElement('canvas');c.width=1500;c.height=1440;const x=c.getContext('2d');x.fillStyle='#171a34';x.fillRect(0,0,1500,1440);tx(x,'เทียบกับชุดตอนนี้ (ไม่ถืออาวุธ)',750,76,50,'#ffe9b0');
['ตอนนี้','ก','ข','ค'].forEach((n,i)=>{const X=30+i*363;bg(x,X,110,351,1300,['#8f95a8','#9cc4f0','#8d8aa8','#7cb8a4'][i],['#d8d8de','#f6ead0','#e6cfd6','#ecdcc0'][i]);tx(x,n,X+175,172,44,'#1d1f3c');[['k','kn'],['r','rk']].forEach(([q,cl],j)=>{const Y=710+j*600;x.fillStyle='rgba(30,30,70,.18)';x.beginPath();x.ellipse(X+175,Y,110,22,0,0,7);x.fill();__k4(c,i?q+'ABC'[i-1]:'',cl,X+178,Y,5.6,1400,{wt:'none',hair:HAIRX[2],hs:1});tx(x,j?'จอมอัศวิน':'อัศวิน',X+175,Y+62,30,'#1d1f3c')})});return c.toDataURL()}"""
HAT="()=>{"+T+"""const c=document.createElement('canvas');c.width=1500;c.height=1560;const x=c.getContext('2d');x.fillStyle='#171a34';x.fillRect(0,0,1500,1560);tx(x,'ชุดใหม่ + หมวกในเกม (จอมอัศวิน)',750,72,48,'#ffe9b0');
const H=[['','ไม่ใส่หมวก'],['cap','หมวกแก๊ป'],['xsanta','หมวกซานต้า'],['cat','หูแมว'],[HZ1,'หมวก Lv 100']];['A','B','C'].forEach((k,j)=>{__k4own(k);const Y=104+j*484;bg(x,24,Y,1452,468,['#9cc4f0','#8d8aa8','#7cb8a4'][j],['#f6ead0','#e6cfd6','#ecdcc0'][j]);H.forEach(([h,n],i)=>{const X=170+i*290;__k4(c,'','rk',X,Y+396,4.9,1400,Object.assign({wt:'none',hair:HAIRX[2],hs:1},h?{hv:h}:{}));tx(x,n,X,Y+446,28,'#1d1f3c')})});return c.toDataURL()}"""
WG="()=>{"+T+"""const c=document.createElement('canvas');c.width=1500;c.height=1960;const x=c.getContext('2d');x.fillStyle='#171a34';x.fillRect(0,0,1500,1960);tx(x,'จอมอัศวิน: ก่อนใส่ปีก / ใส่ปีกจริง',750,72,48,'#ffe9b0');
const H=[['','ไม่ใส่ปีก'],['ws','ใส่ปีก'],['6c','ใส่ปีก']];['A','B','C'].forEach((k,j)=>{__k4own(k);const Y=104+j*614;bg(x,24,Y,1452,598,['#9cc4f0','#8d8aa8','#7cb8a4'][j],['#f6ead0','#e6cfd6','#ecdcc0'][j]);H.forEach(([h,n],i)=>{const X=[190,670,1190][i];x.save();x.beginPath();x.rect(24,Y,1452,598);x.clip();__k4pl(c,'rk',X,Y+490,3.9,1400,h?{ey:h}:{});x.restore();tx(x,n,X,Y+570,32,'#1d1f3c')})});return c.toDataURL()}"""
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[];ctx=await b.new_context(viewport={'width':390,'height':780},locale='th-TH');await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,e,'A',sv('มะลิ','kn',90,'main',[],100));await A.wait_for_timeout(1000);await A.evaluate("Promise.all(['600 20px Mitr','400 20px Mitr'].map(f=>document.fonts.load(f,'ก')))")
    open('/tmp/o/k4_big.png','wb').write(base64.b64decode((await A.evaluate(BIG)).split(',')[1]))
    open('/tmp/o/k4_cmp.png','wb').write(base64.b64decode((await A.evaluate(CMP)).split(',')[1]))
    hz=await A.evaluate("()=>__g['(Object.keys(HMZ))']");print(hz)
    open('/tmp/o/k4_hat.png','wb').write(base64.b64decode((await A.evaluate(HAT.replace('HZ1',"'%s'"%hz[0]))).split(',')[1]))
    open('/tmp/o/k4_wing.png','wb').write(base64.b64decode((await A.evaluate(WG)).split(',')[1]))
    print(e[:2]);await b.close()
asyncio.run(m())
