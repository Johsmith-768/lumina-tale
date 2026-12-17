// draft: 3rd hit of the 3-hit rhythm, per weapon (mockup; uses the game's VFX kinds). G = game hooks.
window.H3=(G=>{const me=()=>G.me;
 const big=(m,T,v,dl,col)=>G.num(m.rx,m.ry-T.r-10,G.fmtD(v),col||'#ffd25a',1.4,dl||0,{b:1,tag:'ฮิต 3!',tc:'#ffe9a0'});
 return{
 sword(m,T,v){const p=me();G.VFX('spin',p.x,p.y,0,0,520,{r:70,n:3,pal:'steel',spd:55,lift:22});G.VFX('slash',p.x,p.y-30,0,0,420,{pal:'steel',r:78,a0:-2.6,a1:2.9,w:20});G.VFX('shards',m.rx,m.ry-T.r,0,0,520,{r:60,n:10,rgb:'230,236,255',sz:4,lift:20});G.SHK(m.rx,m.ry,4);big(m,T,v,80)},
 bow(m,T,v){const p=me(),x1=p.x+12,y1=p.y-30;for(let i=-1;i<=1;i++){G.addFx('arrow',x1,y1,m.rx,m.ry-T.r+i*22,190+Math.abs(i)*40);}G.VFX('streaks',m.rx,m.ry-T.r,0,0,420,{t0:G.now()+200,r:40,n:12,pal:'gold',h:60});big(m,T,v,230)},
 dagger(m,T,v){const p=me();G.VFX('thrust',p.x+8,p.y-26,m.rx,m.ry-T.r,300,{pal:'blood',w:7,ext:70,len:120});G.VFX('shards',m.rx,m.ry-T.r,0,0,700,{t0:G.now()+120,r:46,n:12,rgb:'220,30,40',sz:4,grav:1,lift:20});big(m,T,v,120,'#ff6a6a');
  G.addFx('txt',m.rx,m.ry-T.r*2-24,0,0,1100,{s:'🩸 เลือดไหล 3 วิ',c:'#ff9a9a'});for(let i=1;i<=3;i++)G.num(m.rx+14,m.ry-T.r,G.fmtD(Math.round(v*.08)),'#ff5a5a',.8,i*330,{tag:'เลือดไหล',tc:'#ffb0b0'})},
 mace(m,T,v){G.VFX('crack',m.rx,m.ry,0,0,800,{r:70,n:9,pal:'gold'});G.VFX('boom',m.rx,m.ry-10,0,0,520,{pal:'holy',r:60,n:18});G.VFX('dust',m.rx,m.ry+4,0,0,700,{r:70,n:12});G.SHK(m.rx,m.ry,7);big(m,T,v,60);G.addFx('txt',m.rx,m.ry-T.r*2-24,0,0,1100,{s:'💫 มึน!',c:'#ffe07a'})},
 katar(m,T,v){const p=me();G.VFX('slash',m.rx,m.ry-T.r,0,0,360,{pal:'void',r:60,a0:-2.3,a1:.6,w:16});G.VFX('slash',m.rx,m.ry-T.r,0,0,360,{t0:G.now()+110,pal:'void',r:60,a0:-.8,a1:2.4,w:16,rot:Math.PI});G.VFX('flash',m.rx,m.ry-T.r,0,0,260,{t0:G.now()+150,rgb:'200,120,255',a:.45});big(m,T,v,160,'#ffde3b')},
 staff(m,T,v){const p=me();G.addFx('bolt',m.rx,m.ry-T.r,0,0,320,{c:'#ffe9a0'});G.VFX('glow',m.rx,m.ry-T.r,0,0,600,{r:70,rgb:'255,230,150',a:.7});G.VFX('boom',m.rx,m.ry-T.r+10,0,0,520,{t0:G.now()+180,pal:'holy',r:56,n:16});big(m,T,v,220,'#fff0a0')}
 }})(__g);
