import sys
P=sys.argv[1] if len(sys.argv)>1 else 'index.html'
s=open(P).read()
def rep(a,b,n=1):
    global s;c=s.count(a);assert c==n,(a[:70],c);s=s.replace(a,b)
rep("const sqLast=SQC.length-1;",open('tools/v0934.js').read()+"const sqLast=SQC.length-1;")
rep("if(me){sqTick();tpStTick();","if(me){sqTick();tpStTick();for(const f of lfPos())if(vis(f.x,f.y-40))Ls.push([f.y,()=>drawLFlag(f.x,f.y,t)]);")
# Ancient Dragon: three new attacks
rep("""  if(ph>=2&&t>m.bc.b){m.bc.b=t+12000*k;for(let i=0;i<6;i++){const w=pick();bossEvent('meteor',w.x+(R()-.5)*300,w.y+(R()-.5)*130,90,1300+i*180,m.t,0,0,m.id)}}}""",
"""  if(ph>=2&&t>m.bc.b){m.bc.b=t+12000*k;for(let i=0;i<6;i++){const w=pick();bossEvent('meteor',w.x+(R()-.5)*300,w.y+(R()-.5)*130,90,1300+i*180,m.t,0,0,m.id)}}
  if(ph>=2&&t>(m.bc.d||(m.bc.d=t+5000))){m.bc.d=t+14000*k;const a0=bAng(m,v),sd=R()<.5?1:-1;bTxtAt(m.id,'🔥 ลมหายใจกวาด! หลบไปด้านหลัง','#ffb070');[-.75,0,.75].forEach((o,i)=>bossEvent('fcone',m.x,m.y,30,1300+i*450,m.t,a0+o*sd,440,m.id))}
  if(ph>=3&&t>(m.bc.e||(m.bc.e=t+3000))){m.bc.e=t+17000*k;const w=pick();bTxtAt(m.id,'🐉 บินถล่ม!','#ff8a5a');bossEvent('fly',m.x,m.y,0,2900,m.t,0,0,m.id);bossEvent('slam',w.x,w.y,240,2600,m.t,0,0,m.id);m.chg={at:t+1e9,x:m.x,y:m.y,sp:0};
   bLater(m,2600,()=>{m.x=w.x;m.y=w.y;m.chg=null;for(let i=0;i<6;i++){const a=i/6*6.283+R()*.3;bossEvent('lava',cl(w.x+Math.cos(a)*190,60,WS-60),cl(w.y+Math.sin(a)*190*.45,60,WS-60),75,900+i*120,m.t,0,0,m.id)}})}
  if(ph>=3&&t>(m.bc.f||(m.bc.f=t+9000))){m.bc.f=t+20000*k;bTxtAt(m.id,'☄️ วงแหวนอุกกาบาต! เข้าใกล้มังกร','#ffd070');for(let i=0;i<10;i++){const a=i/10*6.283;bossEvent('meteor',cl(m.x+Math.cos(a)*260,60,WS-60),cl(m.y+Math.sin(a)*260*.45,60,WS-60),110,1800+(i%2)*250,m.t,0,0,m.id)}}}""")
rep("if(T.bk==='adragon'||T.bk==='levi'){if(p===3)m.bc.a=t+1200;return}","if(T.bk==='adragon'||T.bk==='levi'){if(p===3){m.bc.a=t+1200;if(T.bk==='adragon')bTxtAt(m.id,'🔥 มังกรโบราณคลั่ง!','#ff7a4a')}return}")
rep("const VER='0.9.33',NEWSD='11 ธ.ค.',NEWSN=20;","const VER='0.9.34',NEWSD='11 ธ.ค.',NEWSN=21;")
rep("กดลูกศรใต้รายชื่อเพื่อเปลี่ยนหน้า'];","กดลูกศรใต้รายชื่อเพื่อเปลี่ยนหน้า','🐉 มังกรโบราณท่าใหม่: ลมหายใจกวาด 3 ทิศ (เลือดต่ำกว่า 60%) · ตอนคลั่งมีบินถล่มพร้อมวงลาวา และวงแหวนอุกกาบาต (เข้าใกล้มังกรถึงจะรอด) · 🌙 ธงลูมินาปักที่ด่านพักและข้างลูมิทุกจุดพัก'];")
open(P,'w').write(s);print('ok')
