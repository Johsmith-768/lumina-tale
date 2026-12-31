/* ===== v0.9.56: 3-hit rhythm for basic attacks. Hits 1-2 deal 95%, hit 3 deals 120% plus a weapon move (still one hit for cards/procs).
   Chain resets after a pause (max(1.2 s, 2.6 x attack delay)), on a new target, or when a skill is used. Visual art: tools/h3_draft.js ===== */
const H3K=['none','sword','bow','dagger','mace','katar','staff'],H3I={none:0,sword:1,bow:2,dagger:3,mace:4,katar:5,staff:6};
const H3P={none:120,sword:120,bow:120,dagger:105,mace:120,katar:90,staff:120};  // dagger adds a 3 x 5% bleed, katar hit 3 always crits
function h3Step(m,D){const t=now(),w=Math.max(1200,(D.delay||600)*2.6),H=me.h3;const n=H&&H.tg===m.id&&t-H.t<w?H.n%3+1:1;me.h3={n,t,tg:m.id};return n}
function h3Bleed(m,base){for(let i=1;i<=3;i++)setTimeout(()=>{if(!me||!mobs.has(m.id))return;const T=MT[m.t],b=Math.max(1,Math.round(base*.048));dealt(m,b);num(m.rx+12,m.ry-T.r,fmtD(b),'#ff5a5a',.78,0,{tag:'เลือดไหล',tc:'#ffb0b0'})},i*1000)}
function h3Fx(w,x1,y1,x2,y2,c,mine){const t=now(),gy=y2+26,cr=c&1;
 if(w==='sword'){VFX('spin',x1,y1+28,0,0,520,{r:70,n:3,pal:'steel',spd:55,lift:22});VFX('slash',x1,y1-2,0,0,420,{pal:'steel',r:78,a0:-2.6,a1:2.9,w:20});VFX('shards',x2,y2,0,0,520,{r:60,n:10,rgb:'230,236,255',sz:4,lift:20});if(mine)SHK(x2,y2,4)}
 else if(w==='bow'){for(let i=-1;i<=1;i++)addFx('arrow',x1+12,y1-2,x2,y2+i*22,190+Math.abs(i)*40,{big:1});VFX('streaks',x2,y2,0,0,420,{t0:t+200,r:40,n:12,pal:'gold',h:60})}
 else if(w==='dagger'){VFX('thrust',x1+8,y1+2,x2,y2,300,{pal:'blood',w:7,ext:70,len:120});VFX('shards',x2,y2,0,0,700,{t0:t+120,r:46,n:12,rgb:'220,30,40',sz:4,grav:1,lift:20});addFx('txt',x2,y2-58,0,0,1100,{s:'🩸 เลือดไหล',c:'#ff9a9a'})}
 else if(w==='mace'){VFX('crack',x2,gy,0,0,800,{r:70,n:9,pal:'gold'});VFX('boom',x2,gy-10,0,0,520,{pal:'holy',r:60,n:18});VFX('dust',x2,gy+4,0,0,700,{r:70,n:12});if(mine)SHK(x2,y2,7);if(c&32)addFx('txt',x2,y2-58,0,0,1100,{s:'💫 มึน!',c:'#ffe07a'})}
 else if(w==='katar'){VFX('slash',x2,y2,0,0,360,{pal:'void',r:60,a0:-2.3,a1:.6,w:16});VFX('slash',x2,y2,0,0,360,{t0:t+110,pal:'void',r:60,a0:-.8,a1:2.4,w:16,rot:Math.PI});if(mine)VFX('flash',x2,y2,0,0,260,{t0:t+150,rgb:'200,120,255',a:.45})}
 else if(w==='staff'){addFx('bolt',x2,y2,0,0,320,{c:'#ffe9a0'});VFX('glow',x2,y2,0,0,600,{r:70,rgb:'255,230,150',a:.7});VFX('boom',x2,y2+10,0,0,520,{t0:t+180,pal:'holy',r:56,n:16})}
 else{addFx('slash',x2,y2,0,0,260);VFX('shards',x2,y2,0,0,420,{r:40,n:8,rgb:'255,240,200',sz:3,lift:16})}}
// remote + local display of hit 3 (pushFx kind 'h3'; c: 1 crit, 2 double, bits 2-4 weapon, 32 stun)
function h3Play(x1,y1,x2,y2,dmg,c,o){const w=H3K[(c>>2)&7]||'none',t=now(),who=o||me;if(who){who.atkA=t;who.h3P={k:w,t}}
 h3Fx(w,x1,y1,x2,y2,c,!o);fxSound(fsOn()?'h3':w==='bow'?'ar':w==='mace'||w==='sword'?'bash':'sw',x1,y1,x2,y2,dmg,c,o);
 if(o&&!DNO.o)return;const dl=w==='bow'?230:w==='staff'?200:w==='katar'?150:80;
 if(dmg<0){num(x2,y2-10,'Miss','#8fd3ff',o?.75:.9,dl);return}if(!(dmg>0))return;
 if(!o){dAvg=dAvg?dAvg*.92+dmg*.08:dmg;comboAdd(x2,y2,dmg,dl);feelHit(dmg,c&1,dl);if(c&1)shake=Math.max(shake,3)}
 num(x2,y2-10,fmtD(dmg),w==='dagger'?'#ff7070':(c&1)?'#ffde3b':'#ffd25a',o?1.05:1.4,dl,{b:1,tag:'ฮิต 3!',tc:'#ffe9a0'})}
// body pose for hit 3 (drawn inside drawPlayer, origin at the feet)
function h3Pose(o,t){const h=o.h3P;if(!h||o.dead||o.lfk)return;const a=(t-h.t)/380;if(!(a>=0&&a<1))return;const f=o.f||1,s=Math.sin(Math.PI*a);
 if(h.k==='sword'){if(jyJob(o.c))return;const c=Math.cos(a*Math.PI*2);g.scale(Math.abs(c)<.15?.15*Math.sign(c||1):c,1)}
 else if(h.k==='bow'){g.translate(0,0);g.rotate(-.16*s*f)}
 else if(h.k==='dagger')g.translate(f*18*s,0);
 else if(h.k==='mace'){g.translate(0,-22*Math.sin(Math.PI*Math.min(1,a*1.25)));if(a>.75)g.scale(1+.12*(1-a)*4,1-.12*(1-a)*4)}
 else if(h.k==='katar'){g.translate(f*26*s,0);g.globalAlpha*=a<.5?1-.5*s:1}
 else if(h.k==='staff')g.translate(0,-9*s)}
// the 1-2-3 pips under your own name
function h3Pips(x,y,t){const H=me&&me.h3;if(!H||me.lfk)return;const D=der(me),w=Math.max(1200,(D.delay||600)*2.6),age=t-H.t;if(age>w)return;const al=age>w-300?(w-age)/300:1;
 g.save();g.globalAlpha=al;for(let i=1;i<=3;i++){const on=i<=H.n,cx=x+(i-2)*11,big=on&&i===3&&H.n===3&&age<350;g.beginPath();g.arc(cx,y,big?4.6:3.4,0,7);g.fillStyle=on?(i===3?'#ff7a2a':'#ffd23a'):'rgba(20,24,40,.45)';g.fill();g.lineWidth=1.2;g.strokeStyle=on?'#fff6d0':'rgba(255,255,255,.55)';g.stroke()}g.restore()}
