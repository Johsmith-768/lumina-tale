import sys
sys.path.insert(0,'tools')
from srcpatch import rep,done
# 1. the town's stalls and lamps are made on entering, not behind the title
rep("sceneReset();genWorld(MAP);edgeGen();tpGen();cpGen();","sceneReset();genWorld(MAP);edgeGen();if(me||window.__drawBg)tpGen()/* behind the title nobody sees them: enter() makes them */;else TP=[];cpGen();")
rep("if(MAP.id!==me.map)setMap(me.map);{const A=MAP.arrive;","if(MAP.id!==me.map)setMap(me.map);else tpGen();{const A=MAP.arrive;")
rep(" if(MAP&&MAP.id==='field')try{tpGen()}catch(e){}"," if(MAP&&MAP.id==='field'&&(me||window.__drawBg))try{tpGen()}catch(e){}")
# 2. the title opens with its scene; the five heroes come in one by one
rep("function sxAct(i,m,c,x,y,s,o,t,f,A){sh4(x,y,s);const B=","let SXB=0;/* first pictures this tick */\nfunction sxAct(i,m,c,x,y,s,o,t,f,A){const B=")
rep("if(L<n+P&&(!L||(A?!L||t-E.b","if(L<n+P&&(!L&&SXB<1||L&&(A?t-E.b")
rep(":SXN%m===i))){const j=L<n?L:L-n-P,",":SXN%m===i))){if(!L){SXB++;E.a=t}const j=L<n?L:L-n-P,")
rep("const K=E.f.length,p=(a,w)=>{g.globalAlpha=w;","const K=E.f.length,V=m>1?Math.min(1,(t-E.a+40)/260):1,p=(a,w)=>{g.globalAlpha=w*V;")
rep(";at4(x,y,s,()=>{if(K<n+P){p(A?",";if(!K)return;g.globalAlpha=V;sh4(x,y,s);g.globalAlpha=1;at4(x,y,s,()=>{if(K<n+P){p(A?")
rep("function sxLive(t){SXN++;","function sxLive(t){SXN++;SXB=0;")
rep("VER='0.9.9939',NEWSD='26 ธ.ค.',NEWSN=206;","VER='0.9.9940',NEWSD='26 ธ.ค.',NEWSN=207;")
rep("โดยเฉพาะตอนถูกอสนีกาฬไล่ล่า'];","โดยเฉพาะตอนถูกอสนีกาฬไล่ล่า','🚪 เปิดเกมเร็วขึ้น โดยเฉพาะครั้งที่สองเป็นต้นไป'];")
done()
