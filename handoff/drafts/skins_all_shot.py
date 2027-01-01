# every skin side by side -> private/mock/skins-now.png
import sys,base64;sys.path.insert(0,'/tmp')
from h import *
J="""()=>{const L=Object.keys(IT).filter(k=>IT[k].sl==='skin').map(k=>[IT[k].n.replace('สกิน',''),IT[k].skn,IT[k].jobs]);const c=document.createElement('canvas'),n=5,cw=300,ch=380;c.width=cw*n;c.height=ch*Math.ceil(L.length/n);const o=g;g=c.getContext('2d');g.fillStyle='#1a1d30';g.fillRect(0,0,c.width,c.height);const ns=NOSH;NOSH=1;
L.forEach(([nm,s,j],i)=>{const x=i%n*cw,y=(i/n|0)*ch;g.save();g.setTransform(1,0,0,1,0,0);const q=g.createLinearGradient(0,y,0,y+ch);q.addColorStop(0,'#566a92');q.addColorStop(1,'#8fae96');g.fillStyle=q;g.beginPath();g.roundRect(x+6,y+6,cw-12,ch-12,20);g.fill();g.translate(x+150,y+310);g.scale(3.5,3.5);g.lineCap=g.lineJoin='round';try{drawChar0(j==='jy'?'jy':j||'kn',{f:1,wk:0,mv:false,hs:2,hair:'#6a4a3a',skn:s,wt:'none',atkA:-1e9,x:0},2210)}catch(e){}g.restore();g.setTransform(1,0,0,1,0,0);g.fillStyle='#fff';g.font='600 24px Mitr';g.textAlign='center';g.fillText(nm,x+150,y+362)});NOSH=ns;g=o;return c.toDataURL()}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[];ctx=await b.new_context(viewport={'width':390,'height':780},locale='th-TH');await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");A=await page(ctx,e,'x',sv('คุณ','kn',60,'main',[],1000,50));await A.wait_for_timeout(1000);await A.evaluate("document.fonts.load('600 20px Mitr','ก1')")
    u=await A.evaluate("s=>__g['(('+s+')())']",J);open('/home/claude/src/proj/private/mock/skins-now.png','wb').write(base64.b64decode(u.split(',')[1]));print(e[:3]);await b.close()
asyncio.run(main())
