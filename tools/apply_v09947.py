import sys
sys.path.insert(0,'tools')
from srcpatch import rep,done
# 1. monster pictures: the outline is read back; made in main memory, so nobody waits for the graphics chip (it was read 10 times per kind of monster on entering a map)
rep("if(!fMC)fMC=[document.createElement('canvas')];","if(!fMC)fMC=[rcv(1,1)];")
rep("if(!I||I.k!=='card')return'';const c=document.createElement('canvas');c.width=500;c.height=760;","if(!I||I.k!=='card')return'';const c=rcv(500,760);")
# 2. peak: about 13,000 flowers and tufts are stamped; in one go the phone needed 2.4 s. Now in small steps, each finished (read back) before the next, inside a time budget; begun already when the player comes near the way up
rep("function pkBakeO(){const s=.5,","function*pkBakeO(){const s=.5,")
rep("for(let i=0;i<220;i++){const a=r()*6.283,k=1+r()*.9,","for(let i=0;i<220;i++){if(i%8===7)yield c;const a=r()*6.283,k=1+r()*.9,")
rep("x.strokeStyle='rgba(60,45,35,.35)';x.lineWidth=5;for(let i=0;i<90;i++){","yield c;x.strokeStyle='rgba(60,45,35,.35)';x.lineWidth=5;for(let i=0;i<90;i++){")
rep("for(let i=0;i<90;i++){const a=.3+r()*2.5,","for(let i=0;i<90;i++){if(i%8===7)yield c;const a=.3+r()*2.5,")
rep("x.lineWidth=2;x.stroke()}return gcv(c)}","x.lineWidth=2;x.stroke()}return c}")
rep(" function bake(tx,ty){return bakeR("," const bake=(tx,ty)=>bakeR(")
rep("TW,TH,SC)}\n function bakeR(","TW,TH,SC);\n function*bakeR(")
rep("  for(const[x,y,k]of TF){if(!vis(x,y,10))continue;","  yield cv;let nn=0;for(const[x,y,k]of TF){if(!vis(x,y,10))continue;if(++nn%260===0)yield cv;")
rep("  // pond\n  if(vis(","  yield cv;\n  if(vis(")
rep("  // flowers (garden style)\n  for(const[x,y,col,s]of FL){if(!vis(x,y,12))continue;","  yield cv;for(const[x,y,col,s]of FL){if(!vis(x,y,12))continue;if(++nn%260===0)yield cv;")
rep("  c.restore();return gcv(cv)}\n PKM.T=TILES;","""  c.restore();return cv}
 PKM.T=TILES;
 /* the next picture to make: small overview, clouds and rim, then the tiles on the screen (all of them while waiting in the field) */
 let J=null;const TKEY=(vx0,vx1,vy0,vy1)=>{for(let ty=0;ty<NR;ty++)for(let tx=0;tx<NC;tx++){const ox=X0+tx*TW,oy=Y0+ty*TH;if(ox>vx1||ox+TW<vx0||oy>vy1||oy+TH<vy0||TILES.has(tx+','+ty))continue;return[tx,ty]}return null};
 PKM.work=(ms,x,y)=>{const a=performance.now();do{if(!J){if(!PKM.PV)J={it:bakeR(X0,Y0,NC*TW,NR*TH,.3),put:c=>{PKM.PV=c}};else if(!PKM.O)J={it:pkBakeO(),put:c=>{PKM.O=c}};else{const k=TKEY(x-W/Z/2-40,x+W/Z/2+40,y-H/Z/2-40,y+H/Z/2+40);if(!k)return true;J={it:bake(k[0],k[1]),put:c=>{TILES.set(k[0]+','+k[1],c)}}}}
  const r=J.it.next();r.value.getContext('2d').getImageData(0,0,1,1);if(r.done){J.put(gcv(r.value));J=null}}while(performance.now()-a<ms);return false};
 PKM.stop=()=>{J=null};""")
rep("/* one big picture a frame */PKG=function(t){let bk=0;if(!PKM.O){PKM.O=pkBakeO();return}if(!PKM.PV){PKM.PV=bakeR(X0,Y0,NC*TW,NR*TH,.3);bk=1}","PKG=function(t){PKM.work(ENT.on?45:9,cam.x,cam.y);if(!PKM.O){g.fillStyle='#dcecff';g.fillRect(0,0,1800,1800)}if(!PKM.PV){g.fillStyle='#7cc064';pkPath(g,1);g.fill();if(PKM.O)g.drawImage(PKM.O,0,0,1800,1800);return}")
rep("const k=tx+','+ty;let cv=TILES.get(k);if(!cv&&!bk){cv=bake(tx,ty);TILES.set(k,cv);bk=1}if(cv)","const cv=TILES.get(tx+','+ty);if(cv)")
rep("  g.drawImage(PKM.O,0,0,1800,1800);","  if(PKM.O)g.drawImage(PKM.O,0,0,1800,1800);")
rep("function pkGround(t){PKG(t)}","function pkGround(t){PKG(t)}\n/* near the way up in the field: made ahead, a little at a time */\nsetInterval(()=>{if(!me||document.hidden||!MAP||MAP.id!=='field'||vPerf>24||fpWarm(performance.now())||Math.hypot(me.x-1600,me.y-3110)>900)return;picAw.p=now();const A=MAPS.peak.arrive;PKM.work(7,A.x,A.y)},45);")
rep("if(away('p',MAP.id==='peak')){","if(away('p',MAP.id==='peak')){if(PKM.stop)PKM.stop();")
rep("if(d>800||(d>200&&ENT.n>2&&ENT.need<=0&&!PWQ.length))entEnd()","if(d>(MAP&&MAP.peak&&!PKM.O?1400:800)||(d>200&&ENT.n>2&&ENT.need<=0&&!PWQ.length&&!(MAP&&MAP.peak&&!PKM.O)))entEnd()")
# 3. icons ahead of time only while the player stands still with no window open
rep("me.atkA&&now()-me.atkA<2500)return;const x=me.inv.find(","me.atkA&&now()-me.atkA<2500||me.mv||me.at||!$('#dlg').hidden)return;const x=me.inv.find(")
rep("VER='0.9.9946',NEWSD='26 ธ.ค.',NEWSN=217;","VER='0.9.9947',NEWSD='27 ธ.ค.',NEWSN=218;")
rep("เปิดกระเป๋าและหน้าต่างต่าง ๆ ไวขึ้น'];","เปิดกระเป๋าและหน้าต่างต่าง ๆ ไวขึ้น','🏔️ เข้าแมพไวขึ้น โดยเฉพาะยอดเขาสายลม ไม่ค้างตอนขึ้นไปถึงแล้ว'];")
done()
