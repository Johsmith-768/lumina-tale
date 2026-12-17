/* ===== v0.9.34 Lumina banners: navy banner with the crescent-and-star, in the outpost and beside every rest-stop Lumi ===== */
const LFO=[[-120,-205],[120,-205],[-255,45],[255,45]];
function lfPos(){const L=[];if(!MAP)return L;if(MAP.id==='field'&&TOWN){const{x,y}=TOWN;for(const[dx,dy]of LFO)L.push({x:x+dx,y:y+dy})}try{for(const n of kOut(MAP))L.push({x:n.x-46,y:n.y-4})}catch(e){}return L}
function drawLFlag(x,y,t){g.save();g.translate(x,y);g.fillStyle='rgba(0,0,0,.22)';el(0,1,9,3.2);
 const pg=g.createLinearGradient(-2,0,2,0);pg.addColorStop(0,'#6a4424');pg.addColorStop(.5,'#b07a44');pg.addColorStop(1,'#5a3818');g.fillStyle=pg;g.fillRect(-1.6,-80,3.2,80);g.strokeStyle='rgba(40,24,10,.8)';g.lineWidth=.8;g.strokeRect(-1.6,-80,3.2,80);
 g.fillStyle='#8a5a2a';g.fillRect(-13,-75,26,2.6);g.fillStyle='#e8c050';g.beginPath();g.arc(-13,-73.7,1.6,0,7);g.arc(13,-73.7,1.6,0,7);g.fill();
 const w=s=>Math.sin(t/520+x*.01+s)*2.2;g.beginPath();g.moveTo(-11,-72.4);g.lineTo(11,-72.4);g.quadraticCurveTo(11+w(.5)*.6,-52,11+w(1),-30);g.lineTo(0+w(1.4)*.8,-36);g.lineTo(-11+w(1),-30);g.quadraticCurveTo(-11+w(.5)*.6,-52,-11,-72.4);g.closePath();
 const bg=g.createLinearGradient(-11,-72,11,-30);bg.addColorStop(0,'#2a3e8a');bg.addColorStop(1,'#141c4a');g.fillStyle=bg;g.fill();g.strokeStyle='#e8c050';g.lineWidth=1.4;g.stroke();g.strokeStyle='rgba(20,14,30,.7)';g.lineWidth=.6;g.stroke();
 g.strokeStyle='rgba(232,192,80,.6)';g.lineWidth=.6;g.beginPath();g.moveTo(-8.5,-69);g.lineTo(8.5,-69);g.stroke();
 lmMoon(w(.8)*.5-.5,-54,6.6,'#fff4b8','#e0a830',t,.25);
 lmMoon(0,-84,3.6,'#fff4b8','#c8962a',t,.35);g.restore()}
