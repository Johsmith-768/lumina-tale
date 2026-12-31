# round 9: robo11_draft.js on
# round 8: robo10_draft.js on
# round 7: three chests (robo9_draft.js) on
# round 6: eagle eyes, colours 4 (black red) and 6 (blue gold), the shape once more (robo8_draft.js)
import sys,base64,re;sys.path.insert(0,'/tmp')
import h
from h import *
D='/home/claude/src/proj/handoff/drafts/'
s=open('/tmp/srv/dbg.html').read()
def R(a,b):
    global s;assert s.count(a)>=1,a;s=s.replace(a,b)
R("const CSK='#ffdcbf'","let CSK='#ffdcbf'");R("col===CSK?'#f0b198'","col==='#ffdcbf'?'#f0b198'");R("const poLn=","let poLn=");R('if(fly){const fm','if(fly&&SK&&SK.fleg)SK.fleg(o,t);else if(fly){const fm');R('g.translate(0,sit-bob);','g.translate(0,sit-bob-(SK&&SK.lift||0));');R('g.scale(o.f,1);if(SK&&SK.under','g.scale(o.f,1);if(SK&&SK.sc)g.scale(SK.sc,SK.sc);if(SK&&SK.under')
J=open(D+'robo3_draft.js').read()+"\n"+open(D+'robo4_draft.js').read()
R("g.beginPath();g.arc(0,-42,11,0,7);cF(CSK,-11,-53,11,-31);","if(!(SK&&SK.noArm)){g.beginPath();g.arc(0,-42,11,0,7);cF(CSK,-11,-53,11,-31)}")
A=open(D+'robo5_draft.js').read()
def S(a,b):
    global A;assert a in A,a;A=A.replace(a,b,1)
S("const BK='#262a35',CR='#d8242f',PW='#eef1f6',AC='#8ff6ff',AR='90,225,255',","let BK='#262a35',CR='#d8242f',PW='#eef1f6',AC='#8ff6ff',AR='90,225,255',EYE=0;const ");S("ln('rgba(70,210,255,.55)',w*2.2","ln(`rgba(${AR},.55)`,w*2.2")
i=A.index("fl('#0a0a14',-6,-49,[6,-43.4]");j=A.index("nF(CR,-9,-51.6,[6,-45]")
A=A[:i]+"EYES[EYE](t,p,s);if(EYE!==4)"+A[j:]
S("neo(.6,4.4,-35.2,[6,-33.8],[7.6,-35.2]);","if(EYE===0)neo(.6,4.4,-35.2,[6,-33.8],[7.6,-35.2]);else if(EYE!==4){for(const y of[-37,-35,-33])ln('#5b6478',.8,4.2+(y+37)*.2,y,[7.8-(y+37)*.2,y])}")
S("nF(PW,4.2,-59.8,","if(EYE===4)nF(CR,-9,-51.6,[-2,-49.4],[6,-48.2],[14,-49.4],[16.4,-51.4],[11.6,-56.4],[4,-59.6],[-4.6,-57.4]);if(EYE===1||EYE===3){nF(CR,3.4,-48,[8.6,-48],[7.2,-41.6],[6,-38.6],[4.8,-41.6]);lit5(4,-47.6,[6,-47.6],[5.8,-40.6],[5,-42])}nF(PW,4.2,-59.8,")
S("nF(PW,4.2,-59.8,[7,-66.4],[9,-58.6],[7.4,-47.6],[5.2,-47.6]);","nF(PW,3.4,-58.6,[1.6,-71],[8.8,-59.4],[7.6,-47.6],[4.8,-47.6]);fl(`rgba(20,20,60,.28)`,6.4,-62,[8.8,-59.4],[7.6,-47.6],[6.2,-47.6]);");S("nF(PW,-10,-44,[-2.6,-41.6],[2.4,-33.4],[1,-29],[-3,-29.4],[-9.4,-35.4]);","nF(PW,-10.6,-45,[-2.6,-41.4],[2.2,-33.6],[1.4,-28.4],[-3.4,-29.6],[-10,-36.6]);")
EY=r"""
const soc=()=>fl('#0a0a14',-6.4,-49,[6,-43.4],[16.4,-49.2],[14.6,-41],[6,-37.6],[-4.8,-41]),two7=(P,c)=>{fl(c,...P[0],...P.slice(1));fl(c,12-P[0][0],P[0][1],...P.slice(1).map(q=>[12-q[0],q[1]]))},EYES=[
(t,p,s)=>{fl('#0a0a14',-6,-49,[6,-43.4],[16.2,-49.2],[14.4,-42],[6,-38.4],[-4.6,-42]);fl(AC,-3.8,-46.4,[6,-41.8],[14.6,-46.6],[13.4,-43],[6,-39.8],[-2.8,-43]);fl('#fff',-2.4+s*10,-44.6-(s<.8?-s*2.4:0),[2+s*9,-43.4],[1.4+s*9,-41.6],[-2+s*10,-42.4]);GL(6,-43,13,AR,.75*p)},
/* 1 eagle: two narrow blades, bright edge, lower lid */(t,p)=>{soc();two7([[-4,-46.6],[4.2,-42.4],[3,-40],[-2.4,-41.8]],AC);two7([[-3,-45.4],[2.8,-42.4],[1.8,-41.2],[-1.8,-42.6]],'#ffffff');for(const k of[0,1])ln(CR,1,k?14:-2,-40,[k?9.8:2.2,-38.4]);GL(0,-43.4,9,AR,.75*p);GL(11,-43.2,6,AR,.75*p)},
/* 2 data band: cells that light up one after another */(t,p)=>{soc();for(let i=0;i<7;i++){const x=-3.9+i*2.86,m=Math.abs(i-3),y=-40.9-m*1.2,u=Math.max(.28,1-Math.abs(((t/170)%9)-i-.5)*.32);on(()=>{g.save();g.globalAlpha*=u;nP(x,y-1.5-(i<3?.7:0),[x+2.2,y-1.5-(i>3?.7:0)],[x+2,y+1.1-(i>3?.7:0)],[x+.2,y+1.1-(i<3?.7:0)]);g.fillStyle=AC;g.fill();g.restore()})}GL(6,-43,13,AR,.55*p)},
/* 3 comet: eyes with a tail of light that runs up past the temples */(t,p)=>{soc();two7([[-4.6,-46.8],[3.8,-42.6],[2.8,-40.4],[-.6,-40.8],[-3,-43]],AC);two7([[-1.2,-44.2],[2.8,-42.2],[2,-41],[.2,-41.4]],'#ffffff');GL(0,-43,9,AR,.8*p);GL(11,-43,6,AR,.8*p)},
/* 4 glass: one dark pane from brow to chin, two short lines of light */(t,p,s)=>{nF('#0c0e18',-6.6,-49.8,[6,-48.2],[16,-49.8],[14.6,-38],[9.6,-31.4],[6,-30.2],[2,-31.4],[-4.6,-38]);fl('rgba(150,190,255,.2)',-5,-48.2,[3,-47.2],[-2.6,-36.8],[-3.8,-39]);fl('rgba(150,190,255,.12)',5,-47,[7,-47.2],[.6,-33.6],[-.6,-34.6]);two7([[-3.2,-43.8],[3.6,-42.4],[3.4,-40.9],[-2.6,-42]],AC);two7([[-1.8,-43],[2.8,-42.1],[2.7,-41.5],[-1.5,-42.3]],'#ffffff');GL(.4,-42.4,8,AR,.8*p);GL(10.6,-42.4,6,AR,.8*p);neo(.5,3.6,-34,[8.4,-34])}];
const tail7=()=>{if(EYE!==3)return;on(()=>{for(const[a,b,c,d]of[[-4.4,-46.4,-13.6,-53.6],[16.4,-46.4,20.6,-52]]){const q=g.createLinearGradient(a,b,c,d);q.addColorStop(0,AC);q.addColorStop(1,`rgba(${AR},0)`);nP(a,b-.9,[c,d],[a+(a<0?.6:-.6),b+1.3]);g.fillStyle=q;g.fill()}})};
"""
B=open(D+'robo6_draft.js').read();a="dk6=c=>c===CR?'#8c1420':c===PW?'#a9b0c4':c===BK?'#14161e':'#3c4354'";assert a in B;B=B.replace(a,"dk6=c=>shd(c,-.42)").replace("face5.A(t)","face5.A(t);tail7()")
P="""window.__pal=(q)=>{const L={a:['#d8242f','#eef1f6','#262a35','#8ff6ff','90,225,255'],b:['#d8242f','#3d4354','#1c1f28','#ffd27a','255,170,60'],c:['#c81e2c','#f2c14e','#2a2430','#fff0b8','255,214,120'],d:['#343a49','#e02c38','#181a22','#ff9a90','255,80,70'],e:['#f1f3f8','#e02c38','#2c3140','#8ff6ff','90,225,255'],f:['#2c56c8','#f2c14e','#1e2434','#a8fff0','110,255,225']}[q];[CR,PW,BK,AC,AR]=L;SKN.blA.csk=BK;SKN.rx.csk=BK;SKN.ry.csk=SKN.rz.csk=SKN.rw.csk=BK};window.__ch=k=>{CH=k};window.__eye=e=>{EYE=e};"""
k=s.rindex("sxFit();renderSlots();");open('/tmp/srv/robo.html','w').write(s[:k]+"{"+J+"\n"+A+"\n"+EY+B+"\n"+open(D+"robo8_draft.js").read().replace("body8=t=>{","body8=(t,no)=>{").replace("/* chest: wide","if(no)return;/* chest: wide")+"\n"+open(D+"robo9_draft.js").read()+"\n"+open(D+"robo10_draft.js").read()+"\n"+open(D+"robo11_draft.js").read()+P+"}\n"+s[k:]);page.__globals__['U']='http://localhost:8765/robo.html'
T="""const bg=(x,X,Y,w,h,a,b,r)=>{const q=x.createLinearGradient(0,Y,0,Y+h);q.addColorStop(0,a);q.addColorStop(1,b);x.fillStyle=q;x.beginPath();x.roundRect(X,Y,w,h,r||34);x.fill()},tx=(x,s,X,Y,z,c,w)=>{x.font=`${w||600} ${z}px Mitr`;x.textAlign='center';x.fillStyle=c;x.fillText(s,X,Y)},cv=(w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return c};"""
BIG="()=>{"+T+"""const c=cv(1400,1700),x=c.getContext('2d');x.fillStyle='#10121f';x.fillRect(0,0,1400,1700);tx(x,'กระบังเอวใหญ่ คลุมหัวเข่า',700,84,58,'#ffffff');__eye(1);
const st=(X,Y,w,h)=>{x.save();x.beginPath();x.roundRect(X,Y,w,h,34);x.clip();for(let i=0;i<7;i++){x.fillStyle=`rgba(255,255,255,${.035+.02*(i%3)})`;x.beginPath();const p=X+w*(i/6)-120;x.moveTo(p+h*.35,Y);x.lineTo(p+h*.35+16+i%4*14,Y);x.lineTo(p+16+i%4*14,Y+h);x.lineTo(p,Y+h);x.fill()}x.restore()};
[['d','ดำแดง','#4a5066','#8a5a62','mj','#6a7086','#b89498'],['f','น้ำเงินทอง','#22345c','#46687e','6e','#8fb4d8','#e2dccc']].forEach(([q,n,a,b,w,a2,b2],i)=>{const X=28+i*680;__pal(q);window.__hand=[22.4,-9.4];bg(x,X,122,664,870,a,b);st(X,122,664,870);x.fillStyle='rgba(255,255,255,.13)';x.beginPath();x.ellipse(X+332,840,200,30,0,0,7);x.fill();__ro(c,'rw','kn',X+322,844,9.2,2210,{ey:''});tx(x,n,X+332,950,52,'#ffffff');
bg(x,X,1016,664,656,a2,b2);x.save();x.beginPath();x.roundRect(X,1016,664,656,34);x.clip();__ro(c,'rw','kn',X+332,1570,4.2,2210,{ey:w});x.restore();tx(x,i?'กับปีกไอพ่นเงา':'กับปีกไอพ่นสีชาด',X+332,1642,38,'#1d1f3c')});window.__hand=0;return c.toDataURL()}"""
USE="()=>{"+T+"""const c=cv(1400,1080),x=c.getContext('2d');x.fillStyle='#10121f';x.fillRect(0,0,1400,1080);tx(x,'ในท่าต่างๆ',700,72,50,'#ffffff');__eye(1);[['d','#a8b0c4','#e4d8d4','mj'],['f','#9cc4e8','#e8e4dc','6e']].forEach(([q,a,b,w],j)=>{const Y=104+j*482;__pal(q);bg(x,24,Y,1352,466,a,b);[[{ey:'',wt:'sword'},'ยืน'],[{ey:'',wt:'sword',mv:true,wk:1.1},'เดิน'],[{ey:'',wt:'sword',atkA:2100},'ฟัน'],[{wt:'sword',ey:w},'บินด้วยปีก']].forEach(([o,l],i)=>{const X=[170,440,720,1090][i];x.save();x.beginPath();x.rect(24,Y,1352,466);x.clip();__ro(c,'rw','kn',X,Y+386,3.5,2210,o);x.restore();tx(x,l,X,Y+444,30,'#1d1f3c',500)})});return c.toDataURL()}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[];ctx=await b.new_context(viewport={'width':390,'height':780},locale='th-TH');await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");A=await page(ctx,e,'x',sv('คุณ','kn',60,'main',[],1000,50));await A.wait_for_timeout(1000);await A.evaluate("Promise.all(['600 20px Mitr','500 20px Mitr'].map(f=>document.fonts.load(f,'ก1')))")
    for n,j in(('robo-final',BIG),('robo-final-poses',USE)):open(f'/home/claude/src/proj/private/mock/{n}.png','wb').write(base64.b64decode((await A.evaluate(j)).split(',')[1]))
    print(e[:3]);await b.close()
asyncio.run(main())
