import asyncio,sys,base64
sys.path.insert(0,'/tmp')
import h
from h import page,sv
from playwright.async_api import async_playwright
s=open('/tmp/srv/dbg.html').read();k=s.rindex("sxFit();renderSlots();");D=open('/home/claude/mock/guild/guild_draft.js').read()
s=s[:k]+D+"\n"+s[k:]
a=s.index("const w=g.measureText(o.gd.n).width,ex=x+6-w/2-13;");b=s.index("g.stroke();g.fill()}",a)
s=s[:a]+"const w=g.measureText(o.gd.n).width,DM=(window.GDT||{})[o.name]||[window.GDDEMO[0],4];g.save();g.translate(x+6-w/2-11,yy+36.5);gdCrest(g,DM[0],.36);g.restore();g.save();g.translate(x+6+w/2+11,yy+37);gdRank(g,DM[1],.42);g.restore();"+s[b+len("g.stroke();g.fill()"):]
open('/tmp/srv/guild.html','w').write(s)
h.U='http://localhost:8765/guild.html'
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[];ctx=await b.new_context(viewport={'width':360,'height':760},device_scale_factor=2,locale='th-TH');await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,e,'A',sv('มะลิ','rk',128,'main',[],100));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q);await A.wait_for_timeout(6500)
    await E("(()=>{const n=NPC.find(n=>n.k==='guild');me.x=me.tx=n.x;me.y=me.ty=n.y+45;return 0})()");await A.wait_for_timeout(500)
    for n in('main','mem','one','right','work','bank','make'):
        r=await E("(()=>{try{G.%s();$('#dlg').scrollTop=0;return $('#dlg').scrollHeight-$('#dlg').clientHeight}catch(e){return e.stack}})()"%n);print(n,r);await A.wait_for_timeout(250);await A.screenshot(path='/tmp/o/gd_%s.png'%n)
    await E("(closeDlg(),me.gd={id:'g1',n:'แสงจันทรา',e:5},me.x=me.tx=TOWN.x,me.y=me.ty=TOWN.y+175,0)")
    # friends of the guild standing around: drawn with the game's own drawPlayer
    await E("""(()=>{const L=[['ข้าวหอม','ab',-92,-14,0,3],['ทะเล','wl',88,-20,0,2],['น้ำค้าง','bs',-60,88,0,1],['ปุยฝ้าย','ac',62,92,0,0],['คิตตี้พาย','ht',-128,62,3,4]];window.GDT={'มะลิ':[GDDEMO[0],4]};const C=drawPlayer;for(const l of L)window.GDT[l[0]]=[GDDEMO[l[4]],l[5]];
     window.__FR=L;drawPlayer=function(o,x,y,t,mine){if(mine&&!window.__in){window.__in=1;for(const l of L.filter(l=>l[3]<0))F(l,t);C(o,x,y,t,mine);for(const l of L.filter(l=>l[3]>=0))F(l,t);window.__in=0;return}C(o,x,y,t,mine)};
     function F(l,t){const D=1e3;C({c:l[1],f:l[2]>0?-1:1,wk:0,mv:false,sit:false,dead:false,hair:HAIR[(l[0].length*3)%HAIR.length],hs:l[0].length,wr:0,hrf:0,wt:DEFW[l[1]],hv:'',ey:'',gy:'',mo:'',we:'',ar:0,ws:'',ax:null,skn:'',name:l[0],gd:{id:'g',n:l[4]?'เพลิงตะวัน':'แสงจันทรา',e:1},hp:90,mhp:100,castP:null,atkA:-1e9,x:me.x+l[2]},me.x+l[2],me.y+l[3],t,false)}return 0})()""")
    await A.wait_for_timeout(2500);await A.evaluate("()=>{for(const s of['#toast','#log','#bossbar','#bbar'])for(const e of document.querySelectorAll(s))e.style.display='none'}");await A.screenshot(path='/tmp/o/gd_map.png')
    u=await A.evaluate("""()=>{const c=document.createElement('canvas');c.width=1200;c.height=1010;const x=c.getContext('2d');const G=x.createLinearGradient(0,0,0,1010);G.addColorStop(0,'#2a2f66');G.addColorStop(1,'#171a3c');x.fillStyle=G;x.fillRect(0,0,1200,1010);x.textAlign='center';const T=(s,X,Y,z,q,w)=>{x.font=(w||600)+' '+z+'px Mitr';x.fillStyle=q;x.fillText(s,X,Y)};T('ยศ 5 ขั้น: ข้างขึ้นของดวงจันทร์',600,62,44,'#ffe9b0');for(let r=0;r<5;r++){x.save();x.translate(130+r*235,200);gdRank(x,r,4.1);x.restore();T(RK[r].m,130+r*235,330,32,'#fff');T(RK[r].n,130+r*235,370,27,'#c8d0f4',400);if(r<4)T('›',247+r*235,212,54,'#8a94d8')}T('ตรากิลด์ที่ผสมเองได้: 6 ทรง · 6 ลาย · 12 สัญลักษณ์ · 10 สี',600,470,38,'#ffe9b0');GDDEMO.forEach((C,i)=>{x.save();x.translate(110+(i%6)*196,606+(i/6|0)*230);gdCrest(x,C,4.3);x.restore()});return c.toDataURL()}""")
    open('/tmp/o/gd_ranks.png','wb').write(base64.b64decode(u.split(',')[1]));print(e[:3]);await b.close()
asyncio.run(m())
