/* ===== v0.9.76 equipment looks match their icons (owner check 19 Dec)
   ก heads: 3 crowns get their own colours (were all the gold crown), dragon horn helm drawn red with horns; icons of built-in hat looks drawn from the hat art
   ข plain maces (mace/chain/hammer/w4mac/smace) become signature weapons: hand look = icon (class-agnostic)
   ค Lv65 Wind Canyon weapons get their own signature looks ===== */
function crownC(t,body,band,gem,g1,g2,star){g.beginPath();g.moveTo(-9.5,-50);g.lineTo(-10,-61);g.lineTo(-4.5,-55.5);g.lineTo(0,-65);g.lineTo(4.5,-55.5);g.lineTo(10,-61);g.lineTo(9.5,-50);g.closePath();hS(body,-10,-65,10,-50);
 cP(-10,-52.5,20,3,1);hS(band,-10,-52.5,10,-49.5,.8);for(const[x,y]of[[-10,-61],[0,-65],[10,-61]]){g.beginPath();g.arc(x,y,1.3,0,7);hS(shd(body,.45),x-1,y-1,x+1,y+1,.6)}
 hGem(0,-56,2.2,gem);hGem(-5.5,-51,1.2,g1);hGem(5.5,-51,1.2,g2);g.fillStyle='rgba(255,255,255,.55)';g.beginPath();g.moveTo(-7,-58);g.lineTo(-6,-52);g.lineTo(-5,-52);g.closePath();g.fill();if(star)hSpark(7,-60,2.4,t,1)}
HY.crown_stone=t=>crownC(t,'#a8a39a','#7e796f','#e2352f','#9aa3ad','#9aa3ad',0);
HY.crown_star=t=>{if(GFX>0)cGlow(0,-58,16,'170,150,255',.25+.1*Math.sin(t/400));crownC(t,'#d8d0ff','#9a86ff','#fff3a0','#9a86ff','#9a86ff',1)};
HY.crown_levi=t=>{crownC(t,'#5ad8d0','#2f8f8a','#bff6ff','#3ac0c0','#3ac0c0',1);g.strokeStyle='rgba(220,255,255,.8)';g.lineWidth=.8;g.beginPath();for(let x=-8;x<=8;x+=4)g.arc(x,-51,2,Math.PI,0);g.stroke()};
HY.dhorn=t=>{for(const s of[-1,1]){g.beginPath();g.moveTo(s*8,-54);g.quadraticCurveTo(s*17,-58,s*17,-68);g.quadraticCurveTo(s*13,-60,s*5,-58);g.closePath();hS('#f1e6c8',s*5,-68,s*17,-54,.9)}
 g.beginPath();g.arc(0,-46,12.6,Math.PI*1.02,Math.PI*1.98);g.closePath();hS('#c8321e',-12,-59,12,-46);g.fillStyle='rgba(255,220,200,.45)';el(-4,-54,4,1.6);
 cP(-12.5,-48,25,3.6,1.2);hS('#7a1a10',-12,-48,12,-44.5,.9);g.fillStyle='#ffb020';for(const x of[-9,-3,3,9])el(x,-46.2,.8,.8);
 g.beginPath();g.moveTo(0,-61);g.lineTo(2.2,-56);g.lineTo(0,-52);g.lineTo(-2.2,-56);g.closePath();hS('#ffb020',-2,-61,2,-52,.7);if(GFX>0)cGlow(0,-56,6,'255,90,40',.5)};
HVS.push('crown_stone','crown_star','crown_levi','dhorn');
IT.tiara.hv='crown_stone';IT.stcrown.hv='crown_star';IT.lcrown.hv='crown_levi';IT.dhelm.hv='dhorn';
/* plain maces: spiked ball / flail / smith hammer */
function sgBall(t,head,band,flail){cP(-1.5,-20,3,27,1.5);cF(band?'#d8c08a':'#6b4a2a',-1.5,-20,1.5,7);if(band){g.fillStyle='#8a6a3a';for(let y=-16;y<5;y+=4)g.fillRect(-1.5,y,3,1)}
 let cx=0,cy=-25;if(flail){const sw=Math.sin(t/260)*.35;g.strokeStyle=OL;g.lineWidth=1;for(let i=0;i<4;i++){const y=-21-i*2.6,x=Math.sin(sw)*i*2.2;g.beginPath();g.ellipse(x,y,1.1,1.6,0,0,7);g.fillStyle='#b8c0cc';g.fill();g.stroke()}cx=Math.sin(sw)*11;cy=-33}
 g.fillStyle=OL;for(let i=0;i<8;i++){const a=i*Math.PI/4+.2;g.beginPath();g.moveTo(cx+Math.cos(a-.22)*5,cy+Math.sin(a-.22)*5);g.lineTo(cx+Math.cos(a)*9,cy+Math.sin(a)*9);g.lineTo(cx+Math.cos(a+.22)*5,cy+Math.sin(a+.22)*5);g.fill()}
 g.beginPath();g.arc(cx,cy,5.8,0,7);cF(head,cx-6,cy-6,cx+6,cy+6);g.fillStyle='rgba(255,255,255,.55)';el(cx-2,cy-2.4,1.6,1)}
function sgHam(t,head,line,rgb){cP(-1.6,-21,3.2,29,1.5);cF('#6b4a2a',-1.6,-21,1.6,8);cP(-10,-30,20,10,2.4);cF(head,-10,-30,10,-20);cP(-10.6,-31,3,12,1);cF(shd(head,-.25),-10.6,-31,-7.6,-19);cP(7.6,-31,3,12,1);cF(shd(head,-.25),7.6,-31,10.6,-19);
 if(line){g.strokeStyle=line;g.lineWidth=1.2;g.beginPath();g.moveTo(-5,-28);g.lineTo(-2,-25);g.lineTo(-4,-22);g.moveTo(4,-29);g.lineTo(2,-25.5);g.lineTo(5,-22);g.stroke();if(rgb&&GFX>0){g.save();g.globalCompositeOperation='lighter';cGlow(0,-25,11,rgb,.3+.1*Math.sin(t/300));g.restore()}}}
function sgHoly(t){cP(-1.5,-20,3,27,1.5);cF('#c9a24a',-1.5,-20,1.5,7);if(GFX>0){g.save();g.globalCompositeOperation='lighter';cGlow(0,-26,12,'255,240,170',.35+.1*Math.sin(t/300));g.restore()}
 for(const s of[-1,1]){g.beginPath();g.moveTo(0,-24);g.quadraticCurveTo(10*s,-30,12*s,-22);g.quadraticCurveTo(7*s,-23,0,-20);g.closePath();cF('#fff7d6',0,-30,12*s,-20)}
 cP(-2,-35,4,14,1.2);cF('#ffd84a',-2,-35,2,-21);cP(-6,-31,12,3.5,1.2);cF('#ffd84a',-6,-31,6,-27.5);g.beginPath();g.arc(0,-29,2.6,0,7);cF('#fff2a0',-2.6,-31.6,2.6,-26.4)}
Object.assign(WSX,{smace:t=>sgHoly(t),mace:t=>sgBall(t,'#a9b2bf'),chain:t=>sgBall(t,'#8e98a8',0,1),w4mac:t=>sgBall(t,'#e9d8a6',1),hammer:t=>sgHam(t,'#8a8f98'),
 /* Lv65 Wind Canyon tier */
 cg_sword:t=>sgCrys(t,'#efe4cc','#c9b48a','wind'),cg_dag:t=>sgFang(t,'#b8f0a0','#7cc46a','wind'),cg_kat:t=>sgKat(t,'#e9e1cf','rgba(255,250,235,.9)','#b07a4a','wind'),
 cg_staff:t=>sgOrb(t,'#4a3a2a','#e8f0ff','#9fb4dc','190,210,255','wind'),cg_mace:t=>sgHam(t,'#b07a4a','#e9e1cf','230,210,170')});
WSB.cg_bow=['#4a5a7a','#e8f0ff','#8aa8e8','190,210,255'];
