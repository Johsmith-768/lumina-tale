# the whole field round the village: where the monsters live (owner 1 Jan 2027 "แล้วมอนสเตอร์ล่ะ"). town4_draft.js on a wider ground
import sys,base64;sys.path.insert(0,'/tmp')
import h
from h import *
D='/home/claude/src/proj/handoff/drafts/';d=open(D+'town4_draft.js').read()
def r(a,b,n=1):
    global d;assert d.count(a)>=1,a[:50];d=d.replace(a,b)
r("g.fillRect(-900,-900,1800,1800)","g.fillRect(-1700,-1700,3400,3400)");r("for(let i=0;i<420;i++){g.fillStyle=i%2?'rgba(176,228,104,.2)':'rgba(50,130,60,.13)';el((r()-.5)*1700,(r()-.5)*1700","for(let i=0;i<1300;i++){g.fillStyle=i%2?'rgba(176,228,104,.2)':'rgba(50,130,60,.13)';el((r()-.5)*3300,(r()-.5)*3300")
r("for(let i=0;i<1700;i++)nL2((r()-.5)*1600,(r()-.5)*1600,r)","for(let i=0;i<4200;i++)nL2((r()-.5)*3200,(r()-.5)*3200,r)")
r("[[0,-800],","[[0,-1600],[4,-1100],[-3,-800],");r("[0,800],62]","[0,800],[5,1150],[0,1600],62]");r("[[-800,6],","[[-1600,0],[-1150,5],[-800,6],");r("[800,0],58]","[800,0],[1150,5],[1600,0],58]")
r("g.moveTo(560,-900);g.quadraticCurveTo(520,-640,600,-470)","g.moveTo(820,-1700);g.quadraticCurveTo(560,-1250,540,-900);g.quadraticCurveTo(520,-640,600,-470)");r("g.quadraticCurveTo(610,700,680,900)","g.quadraticCurveTo(600,760,700,1000);g.quadraticCurveTo(820,1300,760,1700)")
i=d.index(" const mob=(t,x,y,f)");j=d.index(" put(108,()=>{g.save();g.translate(0,108)")
d=d[:i]+''' const mob=(t,x,y,f,s)=>put(y,()=>{g.save();g.translate(x,y);g.scale(s,s);g.fillStyle='rgba(30,26,30,.22)';el(0,0,18,6);drawMob({t,rx:0,ry:0,x:0,y:0,f:f||1,hp:1e9,mhp:1e9,fl:-1e9,k:t*7+1,ph:1,id:5,sd:1,wk:1,sx:0,sy:0,at:-1e9,born:-1e9},700);g.restore()});
 const q=rnd(31),far=(R0,R1,f)=>{for(let k=0;k<600;k++){const x=(q()-.5)*3160,y=(q()-.5)*3160,D=Math.hypot(x,y);if(D<R0||D>R1||Math.abs(x)<95||Math.abs(y)<95||Math.abs(x-650)<110||Math.hypot(x-1160,y+1000)<330)continue;if(f(x,y))return}};
 for(let i=0;i<46;i++)far(1180,2100,(x,y)=>{pr(i%5?'tree':'bush',i%3,x,y,1.5);return 1});for(let i=0;i<26;i++)far(800,1180,(x,y)=>{if(i%3)pr('tree',i%3,x,y,1.25);else bed(x,y,60,26,i+50);return 1});for(let i=0;i<16;i++)far(820,1160,(x,y)=>{put(-1e3,()=>bed(x,y,54+i*2,24,i+90));return 1});
 for(const[t,x,y,f]of[[0,-560,-690,1],[0,-220,720,-1],[0,-780,-30,1],[0,770,300,-1],[1,760,-170,-1],[1,470,640,1],[1,-700,620,1],[1,300,-760,-1]])mob(t,x,y,f,2);
 for(const[t,x,y,f]of[[2,-900,-420,1],[2,930,-420,-1],[2,-330,-960,1],[2,960,500,-1],[2,-920,480,1],[2,330,980,-1]])mob(t,x,y,f,2.2);
 for(const[t,x,y,f]of[[3,-1250,-760,1],[3,-1290,820,1],[3,1290,820,-1],[3,620,-1330,-1],[3,-560,1380,1],[3,-620,-1380,1],[3,1330,-420,-1]])mob(t,x,y,f,2.3);
 for(const[x,y,s]of[[1030,-1010,2],[1290,-1010,1.8],[1000,-1180,1.6],[1330,-1200,1.7]])pr('ruin',0,x,y,s);mob(4,1160,-1060,-1,2);
'''+d[j:]
r("for(const[,f]of L){g.save();try{f()}catch(e){window.__te=(window.__te||'')+' '+e}g.restore();","const M0=g.getTransform();for(const[,f]of L){g.save();g.setTransform(M0);try{f()}catch(e){window.__te=(window.__te||'')+' '+String(e.stack).slice(0,300)}g.restore();g.setTransform(M0);")
# the small lights and lamps stay; the village itself is unchanged
s=open('/tmp/srv/dbg.html').read();k=s.rindex("sxFit();renderSlots();");open('/tmp/srv/field5.html','w').write(s[:k]+"{"+d+"}\n"+s[k:]);page.__globals__['U']='http://localhost:8765/field5.html'
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[];c=await b.new_context(viewport={'width':900,'height':900},device_scale_factor=2,locale='th-TH');A=await page(c,e,'x',sv('คุณ','kn',60,'main',[],1000,50))
    await A.evaluate("()=>__g['((me.tut=9,me.x=me.tx=1600,me.y=me.ty=1700,0))']");await A.wait_for_timeout(5000);u=await A.evaluate("()=>window.__town(.6,3200,3200)");open('/tmp/o/f5.png','wb').write(base64.b64decode(u.split(',')[1]));print(await A.evaluate("()=>window.__te"),e[:2])
    css=await A.evaluate("()=>[...document.querySelectorAll('style')].map(s=>s.textContent).filter(t=>t.includes('@font-face')).join('')");K=1080/3200
    C={'v':'#2f6bff','a':'#3f8a3a','b':'#d98a1a','c':'#c0392b','m':'#6a3fa0'}
    ring=lambda R,c:f"<div style='position:absolute;left:{540-R*K:.0f}px;top:{540-R*K:.0f}px;width:{2*R*K:.0f}px;height:{2*R*K:.0f}px;border:4px dashed {c};border-radius:50%;box-sizing:border-box;box-shadow:0 0 0 2px #ffffff90,inset 0 0 0 2px #ffffff90'></div>"
    tag=lambda n,x,y,c:f"<div style='position:absolute;left:{540+x*K:.0f}px;top:{540+y*K:.0f}px;transform:translate(-50%,0);background:{C[c]};color:#fff;font:600 23px/1.3 Mitr;padding:3px 13px;border-radius:13px;white-space:nowrap;box-shadow:0 0 0 2.5px #fff;text-align:center'>{n}</div>"
    im='data:image/png;base64,'+base64.b64encode(open('/tmp/o/f5.png','rb').read()).decode()
    T="<div style='width:1080px;background:#f6f1e4;color:#2f2a44;padding-bottom:26px'><div style='text-align:center;font:600 42px Mitr;padding:22px 0 16px'>มอนสเตอร์รอบหมู่บ้าน (ร่าง)</div>"+f"<div style='position:relative;width:1080px;height:1080px;overflow:hidden'><img src='{im}' style='width:1080px;display:block'>"+ring(800,C['b'])+ring(1180,C['c'])+f"<div style='position:absolute;left:{540-458*K:.0f}px;top:{540-474*K:.0f}px;width:{916*K:.0f}px;height:{946*K:.0f}px;border:5px dashed {C['v']};border-radius:10px;box-sizing:border-box;box-shadow:0 0 0 2px #ffffffb0'></div>"+tag('หมู่บ้าน · ปลอดภัย',0,-560,'v')+tag('ไร่นา Lv 1–4',0,560,'a')+tag('ทุ่งดอกไม้ Lv 4–8',0,960,'b')+tag('🐉 บอสโลก',0,790,'m')+tag('ชายป่า Lv 8–13',0,1290,'c')+tag('ราชาโกเลม Lv 25',1120,-1000,'m')+tag('ป่านิลวัน ↑',-250,-1560,'a')+tag('ทะเลทราย →',1350,90,'a')+tag('← ลานประลอง',-1330,90,'a')+tag('ยอดเขา ↓',-230,1470,'a')+"</div><div style='display:grid;gap:12px;padding:22px 34px 0;font:500 26px/1.4 Mitr'>"+''.join(f"<div><span style='display:inline-block;width:24px;height:24px;border-radius:8px;background:{C[c]};vertical-align:-4px;margin-right:12px'></span>{t}</div>" for c,t in(('a','ไร่นา: กลูป เห็ดพิษ ไม่ตีก่อน เหมาะกับมือใหม่'),('b','ทุ่งดอกไม้: เห็ดพิษ ผึ้งยักษ์ ผึ้งตีก่อน'),('c','ชายป่า: ผึ้งยักษ์ หมาป่าเพลิง ตีก่อนทั้งคู่'),('m','ซากหินมุมขวาบน: บอสราชาโกเลม')))+"</div></div>"
    P=await b.new_page(viewport={'width':1080,'height':1500},device_scale_factor=1.5);await P.goto('http://localhost:8765/field5.html');await P.evaluate("h=>{document.open();document.write(h);document.close()}",'<base href="http://localhost:8765/"><style>'+css+'body{margin:0}</style><div id=z style="width:1080px">'+T+'</div>');await P.wait_for_timeout(1500);await P.locator('#z').screenshot(path='/home/claude/src/proj/private/mock/town4-monsters.png');await b.close()
asyncio.run(main())
