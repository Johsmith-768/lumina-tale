import sys
P=sys.argv[1] if len(sys.argv)>1 else 'index.html'
s=open(P).read()
def rep(a,b,n=1):
    global s;c=s.count(a);assert c==n,(a[:70],c);s=s.replace(a,b)
rep("const sqLast=SQC.length-1;",open('tools/v0926.js').read()+"const sqLast=SQC.length-1;")
rep("function sqKill(T){const S=sqSt(),q=sqS();if(!S||S.k!=='kill'||","function sqKill(T){const S=sqSt(),q=sqS();if(S&&S.k==='boss'&&MAP&&MAP.id===S.map&&MAPS[S.map].boss&&MT[MAPS[S.map].boss.t]===T){sqNext();return}if(!S||S.k!=='kill'||")
# replace sqTick
i=s.find("function sqTick(){");j=s.find("\nfunction sqTarget(",i)
s=s[:i]+"""function sqTick(){const S=sqSt(),q=sqS();if(!S||!S.P||!MAP||MAP.id!==S.map||me.dead){sqNear=-1;return}let ni=-1;for(let i=0;i<S.P.length;i++)if(dist(me.x,me.y,S.P[i][0],S.P[i][1])<48){ni=i;break}const ent=ni>=0&&ni!==sqNear;sqNear=ni;if(ni<0)return;const[x,y]=S.P[ni];
 const fx=()=>{sfx('lvl',.5);addFx('ring',x,y-10,0,0,600,{r:40,c:'#ffe9a0'});for(let k=0;k<14;k++)addFx('pt',x,y-10,(R()-.5)*160,-R()*200,800,{c:['#fff','#ffe9a0','#ffd0e0'][k%3]})};
 if(S.k==='spot'){if(q.g>>ni&1)return;q.g|=1<<ni;fx();sys('📖 '+S.S[Math.min(ni,S.S.length-1)]);addFx('txt',x,y-70,0,0,2600,{s:'✨',c:'#ffe9a0'});if(sqCnt(S)>=S.P.length)sqNext();else{renderBar();save()}return}
 if(S.k==='mural'){if(!ent)return;fx();sqNext();sqMural(S);return}
 if(S.k==='order'){if(!ent||(q.g>>ni&1))return;const nx=sqCnt(S);if(ni===nx){q.g|=1<<ni;fx();sys('📖 '+S.S[ni]);if(sqCnt(S)>=S.P.length)sqNext();else{renderBar();save()}}else{sfx('miss',.8);if(q.g){q.g=0;sys('📖 เสาแสงดับลงทั้งหมด… ลำดับไม่ถูกต้อง เริ่มใหม่จากทิศตะวันออก');addFx('txt',x,y-70,0,0,1800,{s:'✖',c:'#ff8a6a'})}else sys('📖 เสาต้นนี้ยังไม่ตอบสนอง… ต้องเริ่มจากทิศตะวันออก');renderBar();save()}}}"""+s[j:]
rep("S.k==='spot'&&S.P.length>1?` (${sqCnt(S)}/${S.P.length})`","(S.k==='spot'||S.k==='order')&&S.P.length>1?` (${sqCnt(S)}/${S.P.length})`")
rep("if(S.k==='spot'){const q=sqS();let b=null,bd=1e9;","if(S.k==='order'){const n=sqCnt(S),p=S.P[n];return p?{x:p[0],y:p[1]}:null}if(S.k==='mural')return{x:S.P[0][0],y:S.P[0][1]};if(S.k==='spot'){const q=sqS();let b=null,bd=1e9;")
rep("function drawSqSpots(t,top){const S=sqSt();if(!S||S.k!=='spot'||","function drawSqSpots(t,top){const S=sqSt();if(S&&(S.k==='order'||S.k==='mural')&&MAP&&MAP.id===S.map){drawSqProps(S,t,top);return}if(!S||S.k!=='spot'||")
rep("on&&x.k==='spot'&&x.P.length>1?","on&&(x.k==='spot'||x.k==='order')&&x.P.length>1?")
rep("const VER='0.9.25',NEWSD='11 ธ.ค.',NEWSN=13;","const VER='0.9.26',NEWSD='11 ธ.ค.',NEWSN=14;")
rep("ลอยข้างตัวพร้อมออร่า'];","ลอยข้างตัวพร้อมออร่า','📖 เนื้อเรื่องบท 3 ภาพบนผนัง (ทะเลทรายสุริยา Lv 19+) · บท 4 ผู้มาก่อน (สุสานใต้ทราย Lv 25+) · ปริศนาจุดเสาแสงตามทางดวงอาทิตย์ · ภาพบนผนังเล่าอดีตของลูมินา'];")
open(P,'w').write(s);print('ok')
