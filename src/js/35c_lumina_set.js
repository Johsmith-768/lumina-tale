/* ===== v0.9.90 เซ็ตพรแห่งลูมินา — mysterious unique set (no source yet, GM only, nt). Pieces lu_crown/lu_robe/lu_cape/lu_boots/lu_feather (items.json group lumina_set).
   2: all stats +3, HP +6% · 3: ATK/MATK +6%, heal +10% · 4: move +8%, damage taken -5% (ludr) · 5: lubl "พรลูมินา" (HP<25% → +30% HP, 2 s invulnerable via me.lfInv, 3 min cd)
   Full set: net flag lus → golden butterflies around the player + petals at the feet (luAura, after drawPlayer). Head art HY.lucrown (gold leaf wreath + sky gem). ===== */
Object.assign(IT,ITJ.lumina_set);
SETS.push({id:'lublss',n:'เซ็ตพรแห่งลูมินา',it:['lu_crown','lu_robe','lu_cape','lu_boots','lu_feather'],t:[[2,{str:3,agi:3,vit:3,int:3,dex:3,luk:3,hpP:6}],[3,{atkP:6,matkP:6,healP:10}],[4,{mvs:8,ludr:5}],[5,{lubl:1}]]});
for(const id of SETS[SETS.length-1].it)SETOF[id]=SETS[SETS.length-1];
STK2.push(['ludr','ลดดาเมจที่ได้รับ %'],['lubl','พรลูมินา: HP ต่ำกว่า 25% ฟื้น 30% + อมตะ 2 วิ (ทุก 3 นาที)']);
function luFull(p){try{return setCnt(p,SETOF.lu_crown)>=5}catch(e){return false}}
function luBless(D){me.luT=now()+180000;const a=Math.round(D.mhp*.3);me.hp=Math.min(D.mhp,me.hp+a);me.lfInv=Math.max(me.lfInv||0,now()+2000);
 num(me.x,me.y-64,'+'+a,'#6dff8a',1.2);addFx('txt',me.x,me.y-100,0,0,1600,{s:'พรแห่งลูมินา!',c:'#ffe08a'});addFx('ring',me.x,me.y,0,0,700,{r:70,c:'#ffe08a'});for(let i=0;i<12;i++)addFx('pt',me.x,me.y-30,(R()-.5)*160,-R()*160,900,{c:i%2?'#ffe08a':'#ffd6e4'});sfx('buff')}
HY.lucrown=t=>{const pu=.5+.5*Math.sin(t/700);if(GFX>0)cGlow(0,-70,14,'190,240,255',.25+.2*pu);
 g.strokeStyle='#8a5e16';g.lineWidth=2.6;g.beginPath();g.ellipse(0,-56,17,5.5,0,Math.PI*1.02,Math.PI*1.98);g.stroke();g.strokeStyle='#f3cf6a';g.lineWidth=1.3;g.stroke();
 for(let i=0;i<9;i++){const a=Math.PI*(1.06+i*.11),x=Math.cos(a)*17,y=-56+Math.sin(a)*5.5,r=a-Math.PI*.5+(i-4)*.12;g.save();g.translate(x,y);g.rotate(r-Math.PI/2);g.beginPath();g.moveTo(0,0);g.quadraticCurveTo(3,-4,0,-10);g.quadraticCurveTo(-3,-4,0,0);g.closePath();hS(i%2?'#e8bc4a':'#f6d77a',-3,-10,3,0);g.restore()}
 g.beginPath();g.moveTo(0,-74);g.lineTo(3.6,-67.5);g.lineTo(0,-63);g.lineTo(-3.6,-67.5);g.closePath();hS('#bff6ff',-4,-74,4,-63);g.fillStyle='#fff';g.fillRect(-1,-71,1.2,1.6)};
HVS.push('lucrown');
function luAura(x,y,t){if(GFX<1)return;g.save();
 for(let i=0;i<3;i++){const a=t/900+i*2.094,bx=x+Math.cos(a)*30,by=y-46+Math.sin(a)*12-Math.sin(t/300+i)*4,fl=Math.abs(Math.sin(t/90+i));if(Math.sin(a)<-.2)continue;
  cGlow(bx,by,8,'255,224,140',.35);g.fillStyle='rgba(255,226,140,.95)';for(const s of[-1,1]){g.beginPath();g.ellipse(bx+s*2.6*fl,by,2.8*fl+.4,3.6,s*.4,0,7);g.fill()}}
 for(let i=0;i<4;i++){const q=((t/1500)+i/4)%1;g.globalAlpha=(1-q)*.8;g.fillStyle=i%2?'#ffd6e4':'#fff2b8';g.save();g.translate(x-14+i*9,y+2-q*10);g.rotate(t/400+i);g.beginPath();g.ellipse(0,0,2.2,1.2,0,0,7);g.fill();g.restore()}
 g.restore()}
const drawPlayerLu0=drawPlayer;
drawPlayer=function(o,x,y,t,mine){const r=drawPlayerLu0(o,x,y,t,mine);if(o&&!o.__w&&!o.dead&&!o.lfk&&(mine?luFull(me):o.lus))luAura(x,y,t);return r};
