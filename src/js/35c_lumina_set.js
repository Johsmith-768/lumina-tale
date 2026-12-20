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
HY.lucrown=t=>{const pu=.5+.5*Math.sin(t/700);if(GFX>0)cGlow(0,-58,9,'190,240,255',.22+.18*pu);
 const B=x=>-54+(x*x)/182*6.5;
 for(const s of[-1,1])for(let i=0;i<4;i++){const x=s*(3.5+i*3),y=B(x)-.3,a=s*(.35+i*.3);g.save();g.translate(x,y);g.rotate(a);g.beginPath();g.moveTo(0,0);g.quadraticCurveTo(s*2.4,-3.2,0,-7.4+i*.6);g.quadraticCurveTo(-s*2.4,-3.2,0,0);g.closePath();hS(i%2?'#e8bc4a':'#f6d77a',-2.5,-7,2.5,0);g.restore()}
 g.strokeStyle='#8a5e16';g.lineWidth=2.4;g.beginPath();g.moveTo(-13.5,B(13.5));g.quadraticCurveTo(0,-60.5,13.5,B(13.5));g.stroke();g.strokeStyle='#f3cf6a';g.lineWidth=1.1;g.stroke();
 g.beginPath();g.moveTo(0,-61);g.lineTo(2.6,-56.5);g.lineTo(0,-53);g.lineTo(-2.6,-56.5);g.closePath();hS('#bff6ff',-3,-61,3,-53);g.fillStyle='#fff';g.fillRect(-.9,-59,1,1.3)}
HVS.push('lucrown');
function luAura(x,y,t){if(GFX<1)return;g.save();
 for(let i=0;i<3;i++){const a=t/900+i*2.094,bx=x+Math.cos(a)*30,by=y-46+Math.sin(a)*12-Math.sin(t/300+i)*4,fl=Math.abs(Math.sin(t/90+i));if(Math.sin(a)<-.2)continue;
  cGlow(bx,by,8,'255,224,140',.35);g.fillStyle='rgba(255,226,140,.95)';for(const s of[-1,1]){g.beginPath();g.ellipse(bx+s*2.6*fl,by,2.8*fl+.4,3.6,s*.4,0,7);g.fill()}}
 for(let i=0;i<4;i++){const q=((t/1500)+i/4)%1;g.globalAlpha=(1-q)*.8;g.fillStyle=i%2?'#ffd6e4':'#fff2b8';g.save();g.translate(x-14+i*9,y+2-q*10);g.rotate(t/400+i);g.beginPath();g.ellipse(0,0,2.2,1.2,0,0,7);g.fill();g.restore()}
 g.restore()}
const drawPlayerLu0=drawPlayer;
drawPlayer=function(o,x,y,t,mine){const r=drawPlayerLu0(o,x,y,t,mine);if(o&&!o.__w&&!o.dead&&!o.lfk&&(mine?luFull(me):o.lus))luAura(x,y,t);return r};
/* ===== v0.9.92 ดาบขนนกอรุณ lu_sword — mysterious unique 1H sword (no source yet). Feather blade, butterfly guard, sun pommel (WSX.lu_sword).
   luas 6: attack delay ×0.94; once the delay is at the 250 ms cap the bonus turns into ATK +6% (der). lusw 8: normal hit → butterfly swarm 250% on the target
   and around (r 120), +2% HP per monster hit; full Lumina set (lubl) adds +4% chance. ===== */
Object.assign(IT,ITJ.lumina_sword);
BK.push('luas','lusw');
STK2.push(['luas','ตีเร็วขึ้น % (ตีเต็มเพดานแล้ว → ATK %)'],['lusw','ตีปกติปล่อยฝูงผีเสื้ออรุณ %']);
function sgFeather(t){const L=37;g.beginPath();g.moveTo(-2.2,-4);g.bezierCurveTo(-4.4,-14,-3.6,-28,0,-L);g.bezierCurveTo(3.6,-28,4.4,-14,2.2,-4);g.closePath();cF('#fbf6e8',-4.4,-L,4.4,-4);
 g.save();g.clip();g.strokeStyle='rgba(176,140,60,.5)';g.lineWidth=.55;for(let y=-7;y>-L+3;y-=2.6){g.beginPath();g.moveTo(-5,y-2.6);g.lineTo(0,y);g.lineTo(5,y-2.6);g.stroke()}
 g.fillStyle='rgba(184,156,255,.35)';g.fillRect(-5,-L,10,12);g.restore();
 g.strokeStyle='#c99a32';g.lineWidth=.9;g.beginPath();g.moveTo(0,-4);g.lineTo(0,-L+2);g.stroke();
 for(const s of[-1,1]){g.beginPath();g.moveTo(0,-3);g.bezierCurveTo(s*2,-8.5,s*7.5,-8,s*7,-4.2);g.bezierCurveTo(s*6.6,-2,s*3,-2.2,0,-3);g.closePath();cF('#d8c8ff',Math.min(0,s*7.5),-8.5,Math.max(0,s*7.5),-2);
  g.beginPath();g.moveTo(0,-2.6);g.bezierCurveTo(s*3.6,-2,s*5.6,.6,s*4.2,1.6);g.bezierCurveTo(s*2.4,1.8,s*.8,-.6,0,-2.6);g.closePath();cF('#b89cff',Math.min(0,s*5.6),-2.6,Math.max(0,s*5.6),1.8)}
 wGem(0,-3,1.3,'#fff2b8',t);cP(-1.4,-1,2.8,8,1.2);cF('#f2ead8',-1.4,-1,1.4,7);
 g.save();g.translate(0,8.4);g.fillStyle='#e8bc4a';for(let i=0;i<8;i++){const a=i/8*6.283+t/1500;g.beginPath();g.moveTo(Math.cos(a)*1.8,Math.sin(a)*1.8);g.lineTo(Math.cos(a+.25)*3.6,Math.sin(a+.25)*3.6);g.lineTo(Math.cos(a-.25)*3.6,Math.sin(a-.25)*3.6);g.closePath();g.fill()}orb(0,0,1.9,'#ffb24a');g.restore();
 if(GFX>0&&!SGI){g.save();for(let i=0;i<2;i++){const q=((t/1600)+i/2)%1,x=Math.sin(t/300+i*3)*6,y=-L*.35-q*L*.6,f=Math.abs(Math.sin(t/80+i));g.globalAlpha=1-q;g.fillStyle=i?'#ffe9a0':'#d8c8ff';for(const s of[-1,1]){g.beginPath();g.ellipse(x+s*1.2*f,y,1.3*f+.2,1.6,s*.4,0,7);g.fill()}}g.restore()}}
WSX.lu_sword=t=>sgFeather(t);
Object.assign(FXN,{lusw:'ฝูงผีเสื้ออรุณ!!'});Object.assign(FXA,{lusw:'magnus'});
MFX.lusw=(x1,y1,x2,y2,c,t)=>{VFX('circle',x2,y2,0,0,800,{r:120,rgb:'255,226,150'});VFX('motes',x2,y2-20,0,0,1100,{r:90,n:22,shape:'spark',rgb:'255,236,170',up:70});VFX('motes',x2,y2-20,0,0,1100,{r:70,n:14,shape:'spark',rgb:'210,190,255',up:90});return null};
function luswProc(m,e){if(!e.lusw)return false;if(R()*100>=e.lusw+(e.lubl?4:0))return false;me.shout={s:'ฝูงผีเสื้ออรุณ!!',t:now()};pushFx('lusw',me.x,me.y-30,m.rx,m.ry,0);
 aoe(m.rx,m.ry,120,mm=>{const D=der(me);if(!me.dead&&me.hp>0){const h=Math.round(D.mhp*.02);me.hp=Math.min(D.mhp,me.hp+h)}return pd(mm,250,'n')},250);return true}
