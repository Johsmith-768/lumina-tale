import sys
P=sys.argv[1] if len(sys.argv)>1 else 'index.html'
s=open(P).read()
def rep(a,b,n=1):
    global s;c=s.count(a);assert c==n,(a[:70],c);s=s.replace(a,b)
# ---- monsters (before the global hp/atk scaling) ----
MOBS="""
/* v0.9.41 ซากโรงงานจักรกลโบราณ (Ancient Clockwork Factory) · Lv 115–135 */
const RB0=MT.length;MT.push(
 {n:'ดรอนนักล่า',lv:115,hp:30000,atk:560,exp:52000,jx:40000,sp:120,ag:1,d:'rdrone',r:16,h:72,el:'a',sz:'s',rc0:'formless',mg:{r:280,c:'#ff4030',n:'Laser',m:0},dr:[['mpart',.45],['orange',.25],['blue',.04]]},
 {n:'เพชฌฆาตไขลาน',lv:120,hp:62000,atk:720,exp:80000,jx:62000,sp:80,ag:1,d:'rsold',r:20,h:92,el:'n',sz:'m',rc0:'formless',dr:[['mpart',.55],['orange',.3],['blue',.05]]},
 {n:'แมงมุมปิดล้อม',lv:125,hp:72000,atk:780,exp:92000,jx:72000,sp:90,ag:1,d:'rspider',r:30,h:52,el:'n',sz:'l',rc0:'formless',mg:{r:250,c:'#ffa040',n:'Cannon',m:0},dr:[['mpart',.6],['orange',.3],['blue',.05]]},
 {n:'ยักษ์เหล็กหลอมลาวา',lv:130,hp:140000,atk:920,exp:132000,jx:102000,sp:45,ag:1,d:'rgolem',r:34,h:92,el:'f',sz:'l',rc0:'formless',dr:[['mpart',.8],['mpart',.4],['orange',.35],['blue',.06],['lcore',.004]]},
 {n:'จอมจักรกลอัสตรา',lv:135,hp:3200000,atk:1050,exp:720000,jx:560000,sp:65,ag:1,d:'rboss',r:50,h:170,boss:1,raid:1,el:'n',sz:'l',rc0:'formless',mn:0,dr:[['mpart',1],['mpart',1],['mpart',1],['lcore',1],['blue',1],['orange',1],['astcore',.25]],mvp:[['lcore',1],['mpart',1],['mpart',1],['blue',1]]},
 {n:'แกนปฏิกรณ์',lv:135,hp:90000,atk:1,exp:0,jx:0,sp:0,ag:0,d:'gcore',hue:30,r:22,h:52,minion:1,core:1,bmin:1,el:'n',sz:'s',rc0:'formless',dr:[]},
 {n:'ดรอนคุ้มกัน',lv:115,hp:30000,atk:520,exp:8000,jx:6000,sp:120,ag:1,d:'rdrone',r:16,h:72,el:'a',sz:'s',rc0:'formless',mg:{r:280,c:'#ff4030',n:'Laser',m:0},minion:1,bmin:1,dr:[]});
"""
rep("MT[SB+4].mn=SB+5;","MT[SB+4].mn=SB+5;"+MOBS)
# ---- items ----
rep(" starcore:{n:'แกนดารา',"," mpart:{n:'ชิ้นส่วนจักรกล',k:'etc',ic:'gem',c:'#c8a040',w:1,s:800,d:'เฟืองและแผงวงจรจากหุ่นยนต์โบราณ · ใช้ปลดล็อกจักรกลจันทรา (ปุ่ม 🌙)'},\n lcore:{n:'แกนจันทรา',k:'use',ic:'gem',c:'#bfe8ff',w:1,s:0,d:'เติมพลังเรียกจักรกลจันทรา 1 ครั้ง (ถือได้สูงสุด 3)'},\n starcore:{n:'แกนดารา',")
rep("if(id==='uegg'){uEgg(x);return}","if(id==='uegg'){uEgg(x);return}if(id==='lcore'){const S=lfS();if(S.c>=LF_MAXC){toast('แกนจันทราเต็มแล้ว (สูงสุด 3)');return}S.c=Math.min(LF_MAXC,S.c+1);delItem(x,1);sfx('equip');toast('🌙 แกนจันทรา +1');save();return}")
# ---- map ----
MAP="""MAPS.mfactory={id:'mfactory',n:'ซากโรงงานจักรกลโบราณ',ws:2600,theme:'stone',tint:'#b08850',seed:211,decoN:0,bg:'#18120c',mm:'#6a5236',arrive:{x:200,y:1300},
 bands:[{a:200,b:1850,q:13,t:[[RB0,.45],[RB0+1,1]]},{a:200,b:1850,q:9,t:[[RB0+2,.55],[RB0+3,1]]}],
 boss:{t:RB0+4,x:1300,y:420,first:240000,re:900000},
 portals:[{x:80,y:1300,to:'starfall',ax:2380,ay:1300,n:'วิหารดาราร้าง'}]};
MAPS.starfall.portals.push({x:2520,y:1300,to:'mfactory',ax:200,ay:1300,n:'⚙️ ซากโรงงานจักรกลโบราณ · Lv 115–135'});
"""
rep("MAPS.field.portals.push({x:90,y:1600,to:'arena'",MAP+"MAPS.field.portals.push({x:90,y:1600,to:'arena'")
rep("['forest','desert','dungeon','cathedral','icecastle','volcano','abyss','starfall']","['forest','desert','dungeon','cathedral','icecastle','volcano','abyss','starfall','mfactory']",3)
rep("starfall:104}","starfall:104,mfactory:115}",2)
rep("['starfall',6000]]","['starfall',6000],['mfactory',7000]]")
rep("const VSMAPS=['field','forest','desert','dungeon','cathedral','icecastle','volcano','abyss','starfall'];","const VSMAPS=['field','forest','desert','dungeon','cathedral','icecastle','volcano','abyss','starfall','mfactory'];")
rep("id==='starfall'?'🌌'","id==='mfactory'?'⚙️':id==='starfall'?'🌌'")
# ambient: drifting embers + steam vents
rep("if(MAP.id==='starfall'){const vw","if(MAP.id==='mfactory'){const vw=W/Z/2+60,vh=H/Z/2+60;g.save();for(let i=0;i<160;i++){const bx=(i*1237+311)%WS,by0=(i*7919+97)%WS,L=((t/(2600+i%5*500))+i*.13)%1,x=bx+Math.sin(L*6+i)*12,y=by0-L*140;if(Math.abs(x-cam.x)>vw||Math.abs(y-cam.y)>vh)continue;g.globalAlpha=Math.sin(L*Math.PI)*.85;g.fillStyle=i%4?'#ffa040':'#ffe08a';g.fillRect(x-1,y-1,2,2)}g.restore()}\n if(MAP.id==='starfall'){const vw")
rep("for(const p of MAP.portals)if(vis(p.x,p.y)){","if(MAP.id==='mfactory')mfProps(t);for(const p of MAP.portals)if(vis(p.x,p.y)){")
rep("\nfunction atmo(t){","\nfunction mfProps(t){const vw=W/Z/2+60,vh=H/Z/2+60;g.save();for(let i=0;i<14;i++){const x=(i*733+410)%(WS-300)+150,y=(i*1531+260)%(WS-300)+150;if(Math.abs(x-cam.x)>vw||Math.abs(y-cam.y)>vh)continue;g.globalAlpha=1;g.fillStyle='#2a2420';g.beginPath();g.ellipse(x,y,14,6,0,0,7);g.fill();g.fillStyle='#4a3a2a';g.beginPath();g.ellipse(x,y-2,10,4,0,0,7);g.fill();for(let k=0;k<4;k++){const q=((t/1400)+k/4+i*.17)%1;g.globalAlpha=.4*(1-q);g.fillStyle='#c8c4bc';g.beginPath();g.arc(x+Math.sin(q*5+i)*6,y-8-q*60,5+q*12,0,7);g.fill()}}for(let i=0;i<90;i++){const x=(i*947+523)%(WS-200)+100,y=(i*2389+811)%(WS-200)+100;if(Math.abs(x-cam.x)>vw+60||Math.abs(y-cam.y)>vh+60)continue;if(Math.abs(x-200)<160&&Math.abs(y-1300)<160)continue;const k=i%6;g.globalAlpha=1;g.save();g.translate(x,y);g.lineJoin='round';g.strokeStyle='#14100c';g.lineWidth=2;if(k===0||k===1){const r=k?22:34,n=k?9:12;g.rotate(i+t/(k?9000:-14000));g.fillStyle=k?'#5a4a34':'#6a5638';g.beginPath();for(let j=0;j<n*2;j++){const a=j*Math.PI/n,rr=j%2?r:r*.8;g.lineTo(Math.cos(a)*rr,Math.sin(a)*rr*.5)}g.closePath();g.fill();g.stroke();g.fillStyle='#2a2018';g.beginPath();g.ellipse(0,0,r*.28,r*.14,0,0,7);g.fill()}else if(k===2){g.fillStyle='#4a3e30';g.fillRect(-40,-7,80,14);g.strokeRect(-40,-7,80,14);g.fillStyle='#6a5a44';for(const xx of[-40,-8,24]){g.fillRect(xx-2,-9,6,18);g.strokeRect(xx-2,-9,6,18)}g.fillStyle='rgba(255,255,255,.12)';g.fillRect(-40,-6,80,3)}else if(k===3){g.fillStyle='#5a4228';g.fillRect(-14,-22,28,22);g.strokeRect(-14,-22,28,22);g.strokeStyle='#3a2a18';g.beginPath();g.moveTo(-14,-22);g.lineTo(14,0);g.moveTo(14,-22);g.lineTo(-14,0);g.stroke()}else if(k===4){g.fillStyle='#3a3630';g.beginPath();g.ellipse(0,0,26,9,0,0,7);g.fill();g.fillStyle='#5a544c';for(let j=0;j<6;j++){g.save();g.rotate(j*1.1+i);g.fillRect(4,-3,12,4);g.restore()}g.fillStyle='#8a6a3a';g.beginPath();g.arc(-6,-3,4,0,7);g.fill()}else{g.fillStyle='#2a2420';g.fillRect(-3,-38,6,38);g.fillStyle='#4a3a2a';g.fillRect(-7,-42,14,6);const p=.6+.4*Math.sin(t/300+i);g.globalCompositeOperation='lighter';const gr=g.createRadialGradient(0,-44,0,0,-44,30);gr.addColorStop(0,`rgba(255,170,70,${.55*p})`);gr.addColorStop(1,'rgba(255,170,70,0)');g.fillStyle=gr;g.fillRect(-30,-74,60,60);g.globalCompositeOperation='source-over';g.fillStyle='#ffd080';g.beginPath();g.arc(0,-44,3,0,7);g.fill()}g.restore()}g.restore()}\nfunction atmo(t){")
# ---- boss kit 'astra' ----
rep("MT[XBT].bk='snow';","MT[XBT].bk='snow';MT[RB0+4].bk='astra';")
rep("if(T.bk==='golem'&&m.core&&!mobs.has(m.core)){m.core=0;bossEvent('arm',m.x,m.y,0,0,m.t,0,0,m.id);bStag(m,3500)}",
    "if((T.bk==='golem'||T.bk==='astra')&&m.core&&!mobs.has(m.core)){m.core=0;bossEvent('arm',m.x,m.y,0,0,m.t,0,0,m.id);bStag(m,T.bk==='astra'?5000:3500);if(T.bk==='astra')bTxtAt(m.id,'⚙️ แกนปฏิกรณ์แตก! จอมจักรกลหยุดนิ่ง 5 วิ','#8ce6ff')}")
KIT="""else if(T.bk==='astra'){
  if(t>m.bc.a){m.bc.a=t+7000*k;bTxtAt(m.id,'👊 ทุบพื้น!','#ffd070');bossEvent('stomp',m.x,m.y,190,1500,m.t,0,0,m.id);if(ph>=3)bLater(m,1600,()=>bossEvent('quake',m.x,m.y,185,1300,m.t,0,360,m.id))}
  if(t>m.bc.b){m.bc.b=t+8000*k;bTxtAt(m.id,'🔥 ลำแสงเตาปฏิกรณ์!','#ff8a5a');bossEvent('fcone',m.x,m.y,30,1400,m.t,bAng(m,v),460,m.id)}
  if(ph>=2&&t>m.bc.c){m.bc.c=t+18000*k;bTxtAt(m.id,'🛸 เรียกดรอนคุ้มกัน!','#8ce6ff');for(let i=0;i<3;i++){const a=R()*6.283;spawnMob(RB0+6,cl(m.x+Math.cos(a)*160,60,WS-60),cl(m.y+Math.sin(a)*70,60,WS-60),-2)}}
  if(ph>=3&&t>(m.bc.f||(m.bc.f=t+6000))){m.bc.f=t+16000*k;bTxtAt(m.id,'⚙️ เฟืองหมุนคลั่ง! เศษเหล็กร่วง','#ffb070');for(let i=0;i<8;i++){const w=pick();bossEvent('meteor',cl(w.x+(R()-.5)*320,60,WS-60),cl(w.y+(R()-.5)*140,60,WS-60),90,1300+i*160,m.t,0,0,m.id)}}}
 else if(T.bk==='adragon'){"""
rep("else if(T.bk==='adragon'){",KIT)
rep("if(T.bk==='golem'){if(p===2){","if(T.bk==='astra'){if(p>=2){bossEvent('arm',m.x,m.y,1,14000,m.t,0,0,m.id);bTxtAt(m.id,'⚙️ แกนปฏิกรณ์โผล่! ทำลายเพื่อหยุดจอมจักรกล','#8ce6ff');const s=R()<.5?-1:1,c=spawnMob(RB0+5,cl(m.x+s*140,60,WS-60),m.y+36,-2);m.core=c.id;bLater(m,14000,()=>{const c=m.core;m.core=0;if(c&&mobs.has(c))mobs.delete(c)})}}else if(T.bk==='golem'){if(p===2){")
# ---- mob drawing ----
rep("NMOB.bat=nBat;","Object.assign(NMOB,{rdrone:t=>RBM.drone(t),rsold:t=>RBM.soldier(t),rspider:t=>RBM.spider(t),rgolem:t=>RBM.golem(t),rboss:t=>RBM.boss(t)});NMOB.bat=nBat;")
rep("\n/* ===== v0.9.40 Lunar Frames (จักรกลจันทรา): art","\n"+open("tools/v0941_mobs.js").read()+"/* ===== v0.9.40 Lunar Frames (จักรกลจันทรา): art")
# ---- Lunar Frame unlocks now use machine parts ----
rep("strider:{n:'สไตรเดอร์หนัก',ic:'🪖',rl:'ดาเมจแรงสุด',c:'255,170,60',hx:'#ffb850',cost:[300,500000],","strider:{n:'สไตรเดอร์หนัก',ic:'🪖',rl:'ดาเมจแรงสุด',c:'255,170,60',hx:'#ffb850',cost:[40,500000],")
rep("rig:{n:'ไททันกู้ภัย',ic:'🦺',rl:'ช่วยเหลือ',c:'255,220,120',hx:'#ffd870',cost:[300,500000],","rig:{n:'ไททันกู้ภัย',ic:'🦺',rl:'ช่วยเหลือ',c:'255,220,120',hx:'#ffd870',cost:[40,500000],")
rep("valk:{n:'วาลคิรีเวหา',ic:'✈️',rl:'เร็ว · หลบ',c:'255,60,90',hx:'#ff5a78',cost:[500,1000000],","valk:{n:'วาลคิรีเวหา',ic:'✈️',rl:'เร็ว · หลบ',c:'255,60,90',hx:'#ff5a78',cost:[60,1000000],")
rep("${ac>=D.cost[0]&&me.z>=D.cost[1]?'':'disabled'} style=\"min-height:34px;font-size:12px\">ปลดล็อก 🪙${D.cost[0]} + ${D.cost[1].toLocaleString()}z</button>","${invCount('mpart')>=D.cost[0]&&me.z>=D.cost[1]?'':'disabled'} style=\"min-height:34px;font-size:12px\">ปลดล็อก ⚙️${D.cost[0]} + ${D.cost[1].toLocaleString()}z</button><div style=\"font-size:10.5px;color:#8a6a3a\">ชิ้นส่วนจักรกล ${invCount('mpart')}/${D.cost[0]} · ดรอปที่ซากโรงงานจักรกลโบราณ</div>")
rep("const x=me.inv.find(y=>y.id==='acoin');if(!x||invCount('acoin')<D.cost[0]||me.z<D.cost[1])return;delItem(x,D.cost[0]);","if(invCount('mpart')<D.cost[0]||me.z<D.cost[1])return;{let n=D.cost[0];for(const y of me.inv.filter(y=>y.id==='mpart')){const q=Math.min(n,y.q);delItem(y,q);n-=q;if(n<=0)break}}")
rep("• แกนเพิ่ม: ภารกิจประจำสัปดาห์ · ล้มบอสโลก","• แกนเพิ่ม: ภารกิจประจำสัปดาห์ · ล้มบอสโลก · จอมจักรกลอัสตรา<br>• ชิ้นส่วนจักรกลสำหรับปลดล็อก: ดรอปจากหุ่นยนต์ในซากโรงงานจักรกลโบราณ (ต่อจากวิหารดาราร้าง)")
rep("const VER='0.9.40',NEWSD='11 ธ.ค.',NEWSN=27;","const VER='0.9.41',NEWSD='11 ธ.ค.',NEWSN=28;")
rep("แกนจันทราฟรีวันละ 2'];","แกนจันทราฟรีวันละ 2','⚙️ แมพใหม่! ซากโรงงานจักรกลโบราณ Lv 115–135 (ประตูขวาสุดของวิหารดาราร้าง): ดรอนนักล่า เพชฌฆาตไขลาน แมงมุมปิดล้อม ยักษ์เหล็กหลอมลาวา และบอสจอมจักรกลอัสตรา · ดรอปชิ้นส่วนจักรกลไว้ปลดล็อกจักรกลจันทรา'];")
open(P,'w').write(s);print('ok')
