import sys
sys.path.insert(0,'tools')
from srcpatch import rep,done
# 1. one account = one character on the map, in the party and in the online count
rep("const mx=a=>Array.isArray(a)?a.reduce(","""/* a page that was closed or lost its line stays in the room until the server notices (up to a minute). Of one account only the newest entry counts, and my own older ones never do (v0.9.9921) */
function dupPeers(L,t0){const S=new Set(),B=new Map();for(const p of L){if(p.sameTab||!p.by||!p.presence)continue;if(cloud.uid&&p.by===cloud.uid&&!window.__twins){S.add(p.peer);continue}const o=B.get(p.by),v=+t0(p.presence)||0;if(!o)B.set(p.by,{k:p.peer,v});else if(v>o.v){S.add(o.k);B.set(p.by,{k:p.peer,v})}else S.add(p.peer)}return S}
const mx=a=>Array.isArray(a)?a.reduce(""")
rep("function onPeers(ch){const live=new Set(),chg=[];\n for(const p of ch.peers){if(p.sameTab){myPeer=p.peer;continue}","function onPeers(ch){const live=new Set(),chg=[],dup=dupPeers(ch.peers,p=>p.jt);\n for(const p of ch.peers){if(p.sameTab){myPeer=p.peer;continue}if(dup.has(p.peer))continue;")
rep("function onLobby(ch){const live=new Set();\n for(const p of ch.peers){if(p.sameTab||p.kind!=='viewer')continue;","function onLobby(ch){const live=new Set(),dup=dupPeers(ch.peers,p=>p.jt);\n for(const p of ch.peers){if(p.sameTab||p.kind!=='viewer'||dup.has(p.peer))continue;")
rep("lob.presence({n:me.n,c:me.c,","lob.presence({jt:me.jt,n:me.n,c:me.c,")
rep("===acH()))sessKick();try{frIngest","===acH()))sessKick();if(dup.has(p.peer)){globPeers.delete(p.peer);live.delete(p.peer);continue}try{frIngest")
rep("function onGlob(ch){const live=new Set();","function onGlob(ch){const live=new Set(),dup=dupPeers(ch.peers,p=>p.s0);")
# 2. behind the statue: the statue goes into the background, so the character and the names stay clear
rep("dt=Math.min(100,Math.max(0,t-LSFT));LSFT=t;LSF=cl(LSF+(bh?-dt:dt)/260,0,1);\n","dt=Math.min(100,Math.max(0,t-LSFT));LSFT=t;LSF=cl(LSF+(bh?-dt:dt)/260,0,1);if(LSF<=0)return;\n")
rep("if(LSF<1&&f){g.globalAlpha=.38+.62*LSF;tsImg(f,x,y);g.globalAlpha=1}","if(LSF<1&&f){g.globalAlpha=LSF;tsImg(f,x,y);g.globalAlpha=1}")
rep("function drawStatue(t){","""/* the same picture on the ground, behind everybody: shows while the front one is faded */
function drawStatueBack(){if(LSF>=1)return;const f=tsBake('lstf'+(sqDone()?1:0)+(GFX>0?1:0),-108,-220,216,262,()=>{});if(!f)return;const{x,y}=SQS;g.fillStyle='rgba(60,36,30,.24)';el(x+3,y+12,92,25);g.globalAlpha=.55*(1-LSF);tsImg(f,x,y);g.globalAlpha=1}
function drawStatue(t){""")
rep("Ls.push([SQS.y+6,()=>drawStatue(t)]);Ls.push([-1e9+3,()=>npcTag(","Ls.push([SQS.y+6,()=>drawStatue(t)]);Ls.push([-1e9+2,drawStatueBack]);if(LSF>=1)Ls.push([-1e9+3,()=>npcTag(")
# 3. the sign of the safe zone: not under the panels of a phone; the map name says it too
rep("label('ด่านพักลูมินา · เขตปลอดภัย',x,y-r-8,'#fff8dc',14)}}","const M=g.getTransform(),cy=(M.b*x+M.d*(y-r-8)+M.f)*innerHeight/g.canvas.height;if(innerWidth>700||cy>245)label('ด่านพักลูมินา · เขตปลอดภัย',x,y-r-8,'#fff8dc',14)}}")
rep("""const ml=`<b style="color:#ffe38a">${esc(MAP.n)}</b>`;""","""const sz=updNet.z=!!(MAP.id==='field'&&inTown(me.x,me.y)),ml=`<b style="color:#ffe38a">${esc(MAP.n)}</b>${sz?'<br><span class="szn">🛡️ เขตปลอดภัย</span>':''}`;""")
rep("async function joinRoom(code){","setInterval(()=>{if(me&&MAP&&updNet.z!==(MAP.id==='field'&&inTown(me.x,me.y)))updNet()},500);\nasync function joinRoom(code){")
rep("VER='0.9.9920',NEWSD='25 ธ.ค.',NEWSN=187;","VER='0.9.9921',NEWSD='25 ธ.ค.',NEWSN=188;")
rep("มีบันทึกทุกครั้งว่าใครทำอะไร'];","มีบันทึกทุกครั้งว่าใครทำอะไร','🔧 แก้ตัวละครซ้อนกัน 2 ตัวหลังโหลดเกมใหม่ เดินหลังรูปปั้นลูมินาเห็นตัวและชื่อชัด และป้ายเขตปลอดภัยไม่โดนบัง'];")
done()
