import asyncio,sys,base64
sys.path.insert(0,'/tmp')
import h
from h import page,sv
from playwright.async_api import async_playwright
s=open('/tmp/srv/dbg.html').read();j=s.index("/* ---------- window ---------- */")
open('/tmp/srv/w6.html','w').write(s[:j]+open('/home/claude/mock/wings6_draft.js').read()+"\n"+s[j:])
h.U='http://localhost:8765/w6.html'
CM="""const N=['1 · เซราฟหกปีก','2 · เกราะสวรรค์','3 · แสงดารา','4 · วัลคีรีออบซิเดียน','5 · ไอพ่นเงา','6 · ห้วงลึกพลาสมา'],CH=[['ab','#e8c878',11],['lu','#c86b2a',6],['wl','#8a5ad0',11],['gx','#3a3a48',18],['mt','#6a4a2a',7],['rk','#b03040',6]],B={f:1,wk:0,mv:false,atkA:-1e9};
const bg=(x,X,Y,W,H,d)=>{const q=x.createLinearGradient(0,Y,0,Y+H);q.addColorStop(0,d?'#232c52':'#a9d6ee');q.addColorStop(.62,d?'#33456c':'#dff1e4');q.addColorStop(.63,d?'#35504a':'#8cc474');q.addColorStop(1,d?'#263c3c':'#74ae60');x.fillStyle=q;x.fillRect(X,Y,W,H)},tag=(x,s,X,Y,z)=>{x.font=`600 ${z}px Mitr`;const w=x.measureText(s).width+z*1.2;x.fillStyle='rgba(14,18,48,.9)';x.beginPath();x.roundRect(X,Y,w,z*1.7,z*.6);x.fill();x.fillStyle='#fff';x.textAlign='left';x.textBaseline='middle';x.fillText(s,X+z*.6,Y+z*.88)};"""
SH="()=>{"+CM+"""const c=document.createElement('canvas');c.width=1500;c.height=1640;const x=c.getContext('2d');for(let i=0;i<6;i++){const X=i%2*750,Y=(i/2|0)*546;x.save();x.beginPath();x.rect(X,Y,746,542);x.clip();bg(x,X,Y,750,546,i>2);const o={...B,hair:CH[i][1],hs:CH[i][2],ey:'6'+'abcdef'[i],name:'q'+i,wt:'none'};for(let k=0;k<40;k++)__w6(x,CH[i][0],o,-900,-900,1000+k*30,1);bg(x,X,Y,750,546,i>2);__w6(x,CH[i][0],{...o,name:' ',hp:null},X+262,Y+462,2200,3.35);__w6(x,CH[i][0],{...o,name:'  ',mv:true,f:-1},X+632,Y+470,2500,1.6);tag(x,N[i],X+14,Y+14,27);x.restore()}return c.toDataURL()}"""
GF="()=>{"+CM+"""const out=[];for(let n=0;n<32;n++){const c=document.createElement('canvas');c.width=1080;c.height=700;const x=c.getContext('2d');for(let i=0;i<6;i++){const X=i%3*360,Y=(i/3|0)*350;x.save();x.beginPath();x.rect(X,Y,357,347);x.clip();bg(x,X,Y,360,350,i>2);const o={...B,hair:CH[i][1],hs:CH[i][2],ey:'6'+'abcdef'[i],name:' '.repeat(i+3),wt:'none'};__w6(x,CH[i][0],o,X+180,Y+306,WP*2+n*WP/32,2.45);tag(x,N[i],X+8,Y+8,17);x.restore()}out.push(c.toDataURL())}return out}""".replace('WP','1885')
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':780},locale='th-TH',device_scale_factor=2.5);await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,errs,'A',sv('มะลิ','kn',90,'main',[],100));await A.wait_for_timeout(1500);await A.evaluate("document.fonts.load('600 20px Mitr','ก')");X="s=>__g['(('+s+'))']"
    open('/home/claude/mock/wings6_v1.png','wb').write(base64.b64decode((await A.evaluate(SH)).split(',')[1]))
    if len(sys.argv)>1:
      for i,f in enumerate(await A.evaluate(GF)):open(f'/tmp/w6f{i:02d}.png','wb').write(base64.b64decode(f.split(',')[1]))
      await A.add_style_tag(content='#toast,#mhint,#log,#side,#bar,#sqI,#wbI{display:none!important}');await A.evaluate(X,"(gUser=true,me.tut=9,setInterval(()=>{mobs.clear();BHI=null},8),window.__duskT=0,me.x=me.tx=TOWN.x+760,me.y=me.ty=TOWN.y+15,0)")
      for k in 'abcdef':
        await A.evaluate("k=>__w6on('6'+k)",k);await A.wait_for_timeout(900);await A.screenshot(path=f'/tmp/w6g{k}.png',clip={'x':95,'y':250,'width':200,'height':190})
    if len(sys.argv)>1:await A.evaluate(X,"(equip(addItem('wseraph',1)),0)");await A.wait_for_timeout(900);await A.screenshot(path='/tmp/w6old.png',clip={'x':95,'y':250,'width':200,'height':190})
    print(errs[:3]);await b.close()
asyncio.run(m())
if len(sys.argv)>1:
  from PIL import Image
  F=[Image.open(f'/tmp/w6f{i:02d}.png').convert('RGB') for i in range(32)];P=F[8].quantize(255);Q=[f.quantize(palette=P,dither=0) for f in F]
  Q[0].save('/home/claude/mock/wings6_v1.gif',save_all=True,append_images=Q[1:],duration=59,loop=0,optimize=False)
  W=Image.new('RGB',(1530,970),'white')
  for i,k in enumerate('abcdef'):W.paste(Image.open(f'/tmp/w6g{k}.png').convert('RGB'),(i%3*512,i//3*487))
  W.save('/home/claude/mock/wings6_v1_ingame.png')
