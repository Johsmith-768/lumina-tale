import sys,base64;sys.path.insert(0,'/tmp')
import h
from h import *
D='/home/claude/src/proj/handoff/drafts/'
s=open('/tmp/srv/dbg.html').read();assert "const CSK='#ffdcbf'" in s;s=__import__('re').sub(r'const poLn=','let poLn=',s);s=s.replace("const CSK='#ffdcbf'","let CSK='#ffdcbf'").replace("col===CSK?'#f0b198'","col==='#ffdcbf'?'#f0b198'")
assert 'if(fly){const fm' in s;s=s.replace('if(fly){const fm','if(fly&&SK&&SK.fleg)SK.fleg(o,t);else if(fly){const fm');k=s.rindex("sxFit();renderSlots();");open('/tmp/srv/robo.html','w').write(s[:k]+"{"+open(D+"robo3_draft.js").read()+"\n"+open(D+"robo4_draft.js").read()+"}\n"+s[k:]);page.__globals__['U']='http://localhost:8765/robo.html'
T="""const bg=(x,X,Y,w,h,a,b,r)=>{const q=x.createLinearGradient(0,Y,0,Y+h);q.addColorStop(0,a);q.addColorStop(1,b);x.fillStyle=q;x.beginPath();x.roundRect(X,Y,w,h,r||34);x.fill()},tx=(x,s,X,Y,z,c,w)=>{x.font=`${w||600} ${z}px Mitr`;x.textAlign='center';x.fillStyle=c;x.fillText(s,X,Y)},cv=(w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return c},L=[['faA','ก  ตะวันผงาด','#8fb4e8','#f2e4d2'],['faB','ข  แรดเหล็ก','#7cc0c8','#e8eee2'],['faC','ค  แผงคอราชัน','#8a80ac','#ecd4bc']];"""
BIG="()=>{"+T+"""const c=cv(1400,1900),x=c.getContext('2d');x.fillStyle='#171a34';x.fillRect(0,0,1400,1900);tx(x,'เกราะหนักฟูลอาร์เมอร์',700,82,60,'#ffe9b0');window.__hand=[22,-10];
bg(x,28,118,1344,900,'#8fb4e8','#f2e4d2');x.save();x.beginPath();x.roundRect(28,118,1344,900,34);x.clip();x.fillStyle='rgba(30,30,70,.2)';x.beginPath();x.ellipse(700,960,230,34,0,0,7);x.fill();__ro(c,'faA','kn',700,968,8.6,5200,{});x.restore();
tx(x,'เลือกหมวกได้สามทรง',700,1090,46,'#ffe9b0');L.forEach(([k,n,a,b],i)=>{const X=28+i*453;bg(x,X,1120,438,752,a,b);x.save();x.beginPath();x.roundRect(X,1120,438,752,34);x.clip();x.fillStyle='rgba(30,30,70,.2)';x.beginPath();x.ellipse(X+219,1760,130,20,0,0,7);x.fill();__ro(c,k,'kn',X+196,1760,6.1,1400,{ey:''});x.restore();tx(x,n,X+219,1842,42,'#1d1f3c')});window.__hand=0;return c.toDataURL()}"""
USE="()=>{"+T+"""const c=cv(1400,1500),x=c.getContext('2d');x.fillStyle='#171a34';x.fillRect(0,0,1400,1500);tx(x,'ในท่าต่างๆ',700,72,50,'#ffe9b0');L.forEach(([k,n,a,b],j)=>{const Y=104+j*462;bg(x,24,Y,1352,446,a,b);[[{ey:'',wt:'sword'},'ยืน'],[{ey:'',wt:'sword',mv:true,wk:1.1},'เดิน'],[{ey:'',wt:'sword',atkA:1400},'ฟัน'],[{wt:'sword'},'บินด้วยปีก']].forEach(([o,l],i)=>{const X=[170,440,720,1090][i];x.save();x.beginPath();x.rect(24,Y,1352,446);x.clip();__ro(c,k,'kn',X,Y+366,3.6,1500,o);x.restore();tx(x,l,X,Y+424,30,'#1d1f3c',500)})});return c.toDataURL()}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[];ctx=await b.new_context(viewport={'width':390,'height':780},locale='th-TH');await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");A=await page(ctx,e,'x',sv('คุณ','kn',60,'main',[],1000,50));await A.wait_for_timeout(1000);await A.evaluate("Promise.all(['600 20px Mitr','500 20px Mitr'].map(f=>document.fonts.load(f,'ก')))")
    for n,J in(('robo-heavy',BIG),('robo-heavy-poses',USE)):open(f'/home/claude/src/proj/private/mock/{n}.png','wb').write(base64.b64decode((await A.evaluate(J)).split(',')[1]))
    print(e[:3]);await b.close()
asyncio.run(main())
