/* ---------- world ---------- */
let WS=3200,TOWN={x:1600,y:1600,r:400,h:440},BOSS=null,BANDS=[],MAP=null,NPCS=[];let FOUNT=62;
/* the safe place is a square since v0.99653: h = half a side, k = more room round it */const inSq=(T,x,y,k)=>Math.abs(x-T.x)<T.h+k&&Math.abs(y-T.y)<T.h+k;
const inTown=(x,y)=>!!TOWN&&inSq(TOWN,x,y,0);
const deco=[],flw=[];
function genWorld(M){deco.length=0;flw.length=0;let sd=M.seed;const sr=()=>(sd=sd*16807%2147483647)/2147483647;if(M.arena){AGC=null;arenaWorld(M,sr);deco.sort((a,b)=>a.y-b.y);return}
 const avoid=(x,y)=>(M.town&&inSq(M.town,x,y,70))||(M.roads&&(Math.abs(x-1600)<75||Math.abs(y-1600)<75))||M.portals.some(p=>dist(x,y,p.x,p.y)<130)||(M.boss&&dist(x,y,M.boss.x,M.boss.y)<140)||(M.garden&&Math.hypot(x-M.garden.x,(y-M.garden.y)/.82)<M.garden.r+30)||(M.oasis&&Math.hypot(x-M.oasis.x,(y-M.oasis.y)/M.oasis.e)<M.oasis.r+40)||(M.owall&&x>M.owall.x-40&&x<M.owall.x+M.owall.w+40&&y>M.owall.y-30&&y<M.owall.y+M.owall.h+80);
 for(let i=0;i<M.decoN;i++){const x=40+sr()*(M.ws-80),y=40+sr()*(M.ws-80),k=sr();if(avoid(x,y))continue;const th=M.theme;
  if(th==='grass'){if(k<.42)flw.push({x,y,c:['#fff','#ffd84a','#ff8fb0','#b9a7ff'][i%4]});else deco.push({x,y,k:k<.7?'tree':k<.84?'bush':k<.9?'fence':k<.94?'stump':k<.97?'hay':'rock',s:.8+sr()*.5})}
  else if(th==='forest'){if(k<.22)flw.push({x,y,c:['#f3ecb0','#c8a0ff','#ffffff'][i%3]});else deco.push({x,y,k:k<.68?'ftree':k<.76?'mush':k<.84?'bush':k<.89?'fern':k<.93?'glowshroom':k<.96?'stump':'log',s:.85+sr()*.55})}
  else if(th==='sand'){if(k<.4)flw.push({x,y,c:'dune',s:.6+sr()})}else{}
  if(th==='sand'&&k>=.4)deco.push({x,y,k:k<.58?'cactus':k<.76?'rock':k<.86?'ruin':k<.92?'bigskull':'bone',s:.8+sr()*.5});
  if(th==='ice'){if(k<.32)flw.push({x,y,c:'snow',s:.6+sr()});else deco.push({x,y,k:k<.5?'snowpine':k<.7?'icespire':k<.8?'crystal':k<.9?'statue':'bluefire',s:.85+sr()*.4})}
  if(th==='lava'){if(k<.28)flw.push({x,y,c:'lava',s:.6+sr()*.8});else deco.push({x,y,k:k<.5?'vrock':k<.7?'obsid':k<.82?'vent':k<.92?'sulfur':'bone',s:.8+sr()*.5})}
  if(th==='sea'){if(k<.28)flw.push({x,y,c:'dune',s:.5+sr()*.8});else deco.push({x,y,k:k<.46?'coral':k<.58?'coral2':k<.72?'kelp':k<.8?'clam':k<.87?'pillar':k<.94?'rock':'anchor',s:.8+sr()*.45})}
  if(th==='stone'){if(k<.35)flw.push({x,y,c:'crack',s:.6+sr()});else deco.push({x,y,k:k<.36?'pillar':k<.58?'torch':k<.72?'skull':k<.82?'grave':k<.9?'web':'rock',s:.8+sr()*.4})}}
 deco.sort((a,b)=>a.y-b.y)}
