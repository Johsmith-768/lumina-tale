# old and new side by side -> private/mock/skins6.png (big), skins6-poses.png (moves, other hair, real size)
import sys,base64,re;sys.path.insert(0,'/tmp')
import h
from h import *
P='/home/claude/src/proj/'
k25=open(P+'src/js/25p_knight_look.js',encoding='utf8').read();a=k25.index("{const hi=")+1;b=k25.index("Object.assign(SKN,{")
s=open('/tmp/srv/dbg.html').read();k=s.rindex("sxFit();renderSlots();")
open('/tmp/srv/skins6.html','w').write(s[:k]+"{"+k25[a:b]+open(P+'handoff/drafts/skins6_draft.js').read()+"}\n"+s[k:]);page.__globals__['U']='http://localhost:8765/skins6.html'
H="""const L=[['sol','ราชันสุริยะ','#3a4a78','#c88a6a'],['bmoon','โชกุนจันทร์เลือด','#1e2238','#6a4458'],['neon','ไซเบอร์นีออน','#141a38','#4a3a7a'],['void','จักรพรรดิดาราอเวจี','#181436','#54408a'],['dragon','มังกรทองคำ','#3c4468','#b47a5a'],['seraph','เทวทูตทองคำ','#5a86c0','#cfe0e4']];const og=g,bg=(x,y,w,h,a,b)=>{const q=g.createLinearGradient(0,y,0,y+h);q.addColorStop(0,a);q.addColorStop(1,b);g.fillStyle=q;g.beginPath();g.roundRect(x,y,w,h,26);g.fill()},tx=(s,x,y,z,c)=>{g.fillStyle=c||'#fff';g.font='600 '+z+'px Mitr';g.textAlign='center';g.fillText(s,x,y)},ch=(k,x,y,s,o,t)=>{g.save();g.translate(x,y);g.scale(s,s);g.lineCap=g.lineJoin='round';const n=NOSH;NOSH=0;try{drawChar0(o.c||'kn',Object.assign({f:1,wk:0,mv:false,hs:2,hair:'#6a4a3a',skn:k,wt:'none',atkA:-1e9,x:0},o),t||2210)}finally{NOSH=n;g.restore()}};"""
BIG="()=>{"+H+"""const c=document.createElement('canvas');c.width=1400;c.height=2460;g=c.getContext('2d');g.fillStyle='#10121f';g.fillRect(0,0,1400,2460);L.forEach(([k,n,a,b],i)=>{const X=16+i%2*690,Y=16+(i/2|0)*812;bg(X,Y,678,796,a,b);ch(k+'6',X+400,Y+668,6.3,{});ch(k,X+92,Y+668,2.3,{});tx('เดิม',X+92,Y+712,26,'rgba(255,255,255,.8)');tx(n,X+400,Y+758,44)});const u=c.toDataURL();g=og;return u}"""
POS="()=>{"+H+"""const c=document.createElement('canvas');c.width=1400;c.height=2040;g=c.getContext('2d');g.fillStyle='#10121f';g.fillRect(0,0,1400,2040);L.forEach(([k,n,a,b],i)=>{const Y=12+i*338;bg(12,Y,1376,326,a,b);g.save();g.beginPath();g.rect(12,Y,1376,326);g.clip();[[{mv:true,wk:1.1,wt:'sword',hs:0,hair:'#e8c060'},'เดิน',0],[{wt:'staff',hs:1,hair:'#c8d0e8',c:'wz'},'ผมยาว',0],[{wt:'sword',atkA:2100,hs:3,hair:'#a83a3a'},'ฟัน',0],[{sit:1,hs:4,hair:'#3a3a5a'},'นั่ง',0]].forEach(([o,l],j)=>{const x=150+j*262;ch(k+'6',x,Y+254,3,o);tx(l,x,Y+306,24,'rgba(255,255,255,.85)')});ch(k+'6',1180,Y+210,1.1,{});ch(k+'6',1290,Y+210,1.1,{f:-1,hs:0,hair:'#d8a050',mv:true,wk:2});tx('ขนาดจริงในเกม',1235,Y+306,22,'rgba(255,255,255,.85)');g.restore()});const u=c.toDataURL();g=og;return u}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[];ctx=await b.new_context(viewport={'width':390,'height':780},locale='th-TH');await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");A=await page(ctx,e,'x',sv('คุณ','kn',60,'main',[],1000,50));await A.wait_for_timeout(1000);await A.evaluate("document.fonts.load('600 20px Mitr','ก1')")
    for n,j in(('skins6',BIG),('skins6-poses',POS)):open(P+f'private/mock/{n}.png','wb').write(base64.b64decode((await A.evaluate("s=>__g['(('+s+')())']",j)).split(',')[1]))
    print(e[:3]);await b.close()
asyncio.run(main())
