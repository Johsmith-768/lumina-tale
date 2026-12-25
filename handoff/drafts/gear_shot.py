import asyncio,sys,base64
sys.path.insert(0,'/tmp')
import h
from h import page,sv
from playwright.async_api import async_playwright
D='/home/claude/mock/smith/';s=open('/tmp/srv/dbg.html').read();k=s.rindex("sxFit();renderSlots();")
sm=open(D+'smith_draft.js').read();a="""<img class="itm" src="${iconURL(x.id)}" alt="">${ph==='hit'""";assert sm.count(a)==1
sm=sm.replace(a,"""<canvas id="rfWp" width="664" height="356" style="position:absolute;inset:0;width:100%;height:100%;pointer-events:none"></canvas>${ph==='hit'""")
sm=sm.replace(" if(ph==='hit'){RF.t0"," {const w=$('#rfWp');if(w){const c=w.getContext('2d');c.setTransform(2,0,0,2,332,192);rfArt(c,x.id,x.r|0,5200,window.__old)}}\n if(ph==='hit'){RF.t0")
open('/tmp/srv/smithw.html','w').write(s[:k]+"{"+open(D+'weapon_draft.js').read()+open(D+'gear_draft.js').read()+sm+"}\n"+s[k:])
h.U='http://localhost:8765/smithw.html'
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[];ctx=await b.new_context(viewport={'width':360,'height':648},device_scale_factor=2,locale='th-TH');await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,e,'A',sv('มะลิ','kn',90,'main',[],100));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q);await A.wait_for_timeout(6500)
    await E("(()=>{const nn=NPC.find(n=>n.k==='refine');me.x=me.tx=nn.x;me.y=me.ty=nn.y+45;me.z=184500;addItem('smithc',2);RF.prot=1;window.__nn=nn})()")
    async def st(nm,r,sl=None):
        await E("(()=>{me.inv=me.inv.filter(x=>x.id==='smithc');me.eq={};const k=Object.keys(IT).find(k=>IT[k].n==='%s');addItem(k,1);const w=me.inv.find(x=>x.id===k);w.r=%d;refSel=w.u;RF.ph='prep';RF.res=null;refineUI(__nn)})()"%(nm,r));await A.wait_for_timeout(120)
        return 'data:image/png;base64,'+base64.b64encode(await A.locator('#dB .rfst').screenshot(animations='disabled')).decode()
    G=[]
    for n,r in(('หมวกเหล็ก',6),('มงกุฎราชามังกร',9),('หมวกโชกุนอสูร',8),('หมวกซานต้า',7)):G.append([await st(n,r),n])
    S=[]
    for n,r in(('โล่เกล็ดมังกร',7),('โล่จันทราพิทักษ์',9)):S.append([await st(n,r),n])
    async def ab(L):
        o=[]
        for n in L:
            await A.evaluate("()=>{window.__old=1}");o.append([await st(n,3),'เดิม: '+n]);await A.evaluate("()=>{window.__old=0}");o.append([await st(n,3),'ใหม่: '+n])
        return o
    B1=await ab(['เกราะดารา','ผ้าคลุมดารา','รองเท้าดารา']);B2=await ab(['เกราะเกล็ดมังกร','ผ้าคลุมเปลวไฟ','รองเท้าหนังมังกร'])
    u=await A.evaluate("""async([rows])=>{const W=664,H=356,P=26,c=document.createElement('canvas');let h0=20;for(const[t,l]of rows)h0+=84+Math.ceil(l.length/2)*(H+72);c.width=2*W+3*P;c.height=h0;const x=c.getContext('2d');x.fillStyle='#171a34';x.fillRect(0,0,c.width,h0);const T=(s,X,Y,z,q)=>{x.font=`600 ${z}px Mitr`;x.textAlign='center';x.fillStyle=q;x.fillText(s,X,Y)};let y=20;for(const[t,l]of rows){T(t,c.width/2,y+56,44,'#ffe9b0');y+=84;for(let i=0;i<l.length;i++){const im=new Image();im.src=l[i][0];await im.decode();const X=P+(i%2)*(W+P),Y=y+(i>>1)*(H+72);x.save();x.beginPath();x.roundRect(X,Y,W,H,32);x.clip();x.drawImage(im,X,Y,W,H);x.restore();T(l[i][1],X+W/2,Y+H+46,34,'#fff')}y+=Math.ceil(l.length/2)*(H+72)}return c.toDataURL()}""",[[['หมวก: แบบเดียวกับที่ใส่ วางบนแท่นไม้',G],['โล่: ภาพเดิม ขยายใหญ่',S],['เกราะ ผ้าคลุม รองเท้า: เซ็ตดารา',B1],['เซ็ตมังกร',B2]]])
    open('/tmp/o/gear.png','wb').write(base64.b64decode(u.split(',')[1]));print(e[:3]);await b.close()
asyncio.run(m())
