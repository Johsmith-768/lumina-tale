/* ---------- world ---------- */
let WS=3200,TOWN={x:1600,y:1600,r:290},BOSS=null,BANDS=[],MAP=null,NPCS=[],grass=null;let FOUNT=62;
const inTown=(x,y)=>!!TOWN&&dist(x,y,TOWN.x,TOWN.y)<TOWN.r;
const deco=[],flw=[];
function genWorld(M){deco.length=0;flw.length=0;let sd=M.seed;const sr=()=>(sd=sd*16807%2147483647)/2147483647;if(M.arena){AGC=null;arenaWorld(M,sr);deco.sort((a,b)=>a.y-b.y);return}
 const avoid=(x,y)=>(M.town&&dist(x,y,M.town.x,M.town.y)<M.town.r+70)||(M.roads&&(Math.abs(x-1600)<75||Math.abs(y-1600)<75))||M.portals.some(p=>dist(x,y,p.x,p.y)<130)||(M.boss&&dist(x,y,M.boss.x,M.boss.y)<140)||(M.garden&&Math.hypot(x-M.garden.x,(y-M.garden.y)/.82)<M.garden.r+30)||(M.stg&&Math.hypot(x-SQS.x,(y-SQS.y-20)/.5)<125)||(M.oasis&&Math.hypot(x-M.oasis.x,(y-M.oasis.y)/M.oasis.e)<M.oasis.r+40)||(M.owall&&x>M.owall.x-40&&x<M.owall.x+M.owall.w+40&&y>M.owall.y-30&&y<M.owall.y+M.owall.h+80);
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
function mkPat(th,tint){const c=document.createElement('canvas');c.width=c.height=256;const q=c.getContext('2d');let z=th.length*977+13;const r=()=>(z=z*16807%2147483647)/2147483647;
 if(th==='sea'){q.fillStyle='#2e6b78';q.fillRect(0,0,256,256);for(let i=0;i<14;i++){q.fillStyle=i%2?'rgba(16,56,76,.32)':'rgba(130,200,196,.15)';const x=r()*256,y=r()*256,rx=24+r()*30,ry=10+r()*14;for(const ox of[-256,0,256])for(const oy of[-256,0,256]){q.beginPath();q.ellipse(x+ox,y+oy,rx,ry,0,0,7);q.fill()}}q.strokeStyle='rgba(190,245,240,.14)';q.lineWidth=1.5;for(let i=0;i<22;i++){const x=r()*226,y=10+r()*236;q.beginPath();q.moveTo(x,y);q.bezierCurveTo(x+9,y-7,x+20,y+6,x+30,y-2);q.stroke()}for(let i=0;i<520;i++){q.fillStyle=['#285e6a','#3a7c88','#336f7a','#4a8a90'][i%4];q.fillRect(r()*256,r()*256,2,2)}}
 else{q.fillStyle='#4a4e57';q.fillRect(0,0,256,256);q.strokeStyle='rgba(20,20,26,.55)';q.lineWidth=2;for(let y=0;y<256;y+=32){q.beginPath();q.moveTo(0,y);q.lineTo(256,y);q.stroke();for(let x=(y/32%2)*32;x<256;x+=64){q.beginPath();q.moveTo(x,y);q.lineTo(x,y+32);q.stroke()}}for(let i=0;i<500;i++){q.fillStyle=i%2?'rgba(255,255,255,.05)':'rgba(0,0,0,.12)';q.fillRect(r()*256,r()*256,3,3)}}
 if(tint){q.globalCompositeOperation='multiply';q.fillStyle=tint;q.fillRect(0,0,256,256);q.globalCompositeOperation='source-over'}return main.createPattern(c,'repeat')}

