import asyncio,sys,io
sys.path.insert(0,'/tmp')
import h
from h import page,sv
from PIL import Image,ImageDraw,ImageFont
from playwright.async_api import async_playwright
s=open('/tmp/srv/dbg.html').read();a="/* ---------- window ---------- */";j=s.index(a);s=s[:j]+"try{eval('0')}catch(e){}"+s[j:] if 0 else s
k=s.rindex("sxFit();renderSlots();");open('/tmp/srv/smith.html','w').write(s[:k]+"{const NEW=/[?&]new/.test(location.search)||window.__rfnew;if(NEW){"+open('/home/claude/mock/smith/smith_draft.js').read()+"}}\n"+s[k:])
BTN="()=>[...document.querySelectorAll('#dB .xr button,#dB .rfbar button')].map(b=>{const r=b.getBoundingClientRect();return[Math.round(r.x),Math.round(r.y),Math.round(r.width),Math.round(r.height)]})"
async def run(b,new):
    h.U='http://localhost:8765/smith.html';e=[];ctx=await b.new_context(viewport={'width':360,'height':648},device_scale_factor=2,locale='th-TH');await ctx.add_init_script("localStorage.setItem('lumina-gfx','2');window.__rfnew=%d"%new);await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,e,'A',sv('มะลิ','kn',90,'main',[],100));E=lambda s:A.evaluate("s=>__g['(('+s+'))']",s);await A.wait_for_timeout(6500);out={}
    async def shot(n):
        await A.wait_for_timeout(120);out[n]=(Image.open(io.BytesIO(await A.screenshot(animations='disabled' if n!='x' else 'allow'))).convert('RGB'),await A.evaluate(BTN))
    await E("(()=>{const nn=NPC.find(n=>n.k==='refine');me.x=me.tx=nn.x;me.y=me.ty=nn.y+45;me.z=184500;for(const nm of['ดาบยักษ์'])addItem(Object.keys(IT).find(k=>IT[k].n===nm),1);for(const sl of['armor','head','shoes','garment'])addItem(Object.keys(IT).find(k=>IT[k].sl===sl&&canJob(IT[k],'kn')&&(IT[k].lv||0)>40),1);const w=me.inv.find(x=>IT[x.id].n==='ดาบยักษ์');me.eq.weapon=w.u;w.r=6;addItem('smithc',1);refSel=w.u;RF.prot=1;refineUI(nn)})()")
    async def force(ok,fast,rate):
        await E("(()=>{const k=RATE.slice();for(let i=0;i<10;i++)RATE[i]=%d;RF.hits=%s;rfResolve(%s);for(let i=0;i<10;i++)RATE[i]=k[i];RF.res.rate=%d;refineUI(dlgNpc)})()"%(100 if ok else -99,'[]' if fast else '[3,2,3]','true' if fast else 'false',rate))
    await shot('prep');await E("(rfStart(false),RF.np=.44,0)");await shot('hit1')
    await E("(RF.np=.5,rfTap(),RF.np=.45,rfTap(),0)");await A.wait_for_timeout(300);await shot('hit3')
    await E("(RF.hits=[3,2,3],0)");await force(0,0,53);await shot('rev');await E("(rfShow(),0)");await shot('saved')
    await force(1,0,58);await E("(rfShow(),0)");await shot('ok')
    if new:
        await E("(RF.cf=refSel,refineUI(dlgNpc),0)");await shot('sure');await E("(addItem('smithc',1),RF.ph='prep',RF.tab='slot',refineUI(dlgNpc),0)");await shot('slot');await E("(RF.tab='up',RF.cf=null,0)")
        await force(0,1,30);await E("(rfShow(),0)");await shot('x2')
    else:await force(0,1,30);await E("(rfShow(),0)");await shot('x2')
    print('new' if new else 'old',{n:v[1] for n,v in out.items()},e[:2]);await ctx.close();return out
def F(z,w='Bold'):
    import glob
    c=glob.glob('/usr/share/fonts/**/*hai*%s*.ttf'%w,recursive=True)+glob.glob('/usr/share/fonts/**/*hai*.ttf',recursive=True);return ImageFont.truetype(c[0],z)
async def m():
  import base64
  B=lambda im:(lambda f:(im.save(f,'PNG'),'data:image/png;base64,'+base64.b64encode(f.getvalue()).decode())[1])(io.BytesIO())
  async with async_playwright() as p:
    b=await p.chromium.launch();new=await run(b,1);old=await run(b,0)
    h.U='http://localhost:8765/smith.html';ctx=await b.new_context(viewport={'width':360,'height':648},locale='th-TH');await ctx.add_init_script(path='/tmp/fake3.js');A=await page(ctx,[],'A',sv('มะลิ','kn',90,'main',[],100));await A.evaluate("Promise.all(['600 20px Mitr'].map(f=>document.fonts.load(f,'ก')))")
    S="""async([title,items,cols,box])=>{const W=720,H=1296,P=30,C=74,T=110,rows=Math.ceil(items.length/cols),c=document.createElement('canvas');c.width=cols*(W+P)+P;c.height=T+rows*(H+C+P);const x=c.getContext('2d');x.fillStyle='#171a34';x.fillRect(0,0,c.width,c.height);const t=(s,X,Y,z,q)=>{x.font=`600 ${z}px Mitr`;x.textAlign='center';x.fillStyle=q;x.fillText(s,X,Y)};t(title,c.width/2,74,50,'#ffe9b0');for(let i=0;i<items.length;i++){const[u,n,bs,col]=items[i],im=new Image();im.src=u;await im.decode();const X=P+(i%cols)*(W+P),Y=T+Math.floor(i/cols)*(H+C+P);t(n,X+W/2,Y+50,38,col||'#fff');x.save();x.beginPath();x.roundRect(X,Y+C,W,H,28);x.clip();x.drawImage(im,X,Y+C);x.restore();if(box)for(const[a,b2,w,h2]of bs){x.strokeStyle='#ff2a6a';x.lineWidth=7;x.strokeRect(X+a*2,Y+C+b2*2,w*2,h2*2)}}return c.toDataURL('image/png')}"""
    async def sheet(f,title,L,cols,box=0):
        u=await A.evaluate(S,[title,[[B(o[k][0]),n,o[k][1],q] for o,k,n,q in L],cols,box]);open('/tmp/o/'+f,'wb').write(base64.b64decode(u.split(',')[1]))
    w='#ffffff'
    await sheet('sm_1.png','หน้าตีบวกใหม่: ปุ่มอยู่ที่เดิมทุกจังหวะ',[(new,'prep','1 ก่อนตี',w),(new,'hit3','2 แตะตามจังหวะ',w),(new,'rev','3 ลุ้นผล',w),(new,'saved','4 พลาด ผลึกกันไว้',w),(new,'ok','5 สำเร็จ',w),(new,'slot','6 เจาะช่อง แยกแท็บ',w)],3)
    await sheet('sm_2.png','ของเดิม / ของใหม่ (กรอบแดง = ปุ่ม)',[(old,'prep','เดิม: ก่อนตี','#ff9a9a'),(old,'hit3','เดิม: กำลังตี','#ff9a9a'),(old,'x2','เดิม: ผล','#ff9a9a'),(new,'prep','ใหม่: ก่อนตี','#a8f0b0'),(new,'hit3','ใหม่: กำลังตี','#a8f0b0'),(new,'x2','ใหม่: ผล','#a8f0b0')],3,1)
    await sheet('sm_3.png','เสี่ยงแตก: ต้องแตะ 2 ครั้ง',[(new,'ok','แตะครั้งแรก',w),(new,'sure','แตะซ้ำเพื่อยืนยัน',w)],2)
    fr=[]
    for k in('prep','hit1','hit3','rev','saved','ok','x2'):
        u=await A.evaluate(S,['',[[B(old[k][0]),'เดิม',old[k][1],'#ff9a9a'],[B(new[k][0]),'ใหม่',new[k][1],'#a8f0b0']],2,0]);im=Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGB');im=im.crop((0,90,im.width,im.height));fr.append(im.resize((im.width//2,im.height//2)))
    pal=fr[0].quantize(200);fr=[f.quantize(200) for f in fr];fr[0].save('/tmp/o/sm_move.gif',save_all=True,append_images=fr[1:],duration=1100,loop=0)
    await b.close()
asyncio.run(m())
