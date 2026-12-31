/* ===== v0.9.9952 round map top right (design ข) =====
   Small: a disc that follows the player (950 units around), ring = time until the boss (violet) or its HP (red). Tap: the whole map, square. Mail and event are round buttons beside it. */
const MMI=(()=>{const mk=(o,t)=>`<svg viewBox="0 0 24 24" aria-hidden="true"><path d="${o}" fill="#1b1730" stroke="#1b1730" stroke-width="1.900" stroke-linejoin="round"/>${t}</svg>`,K='M12 3.800c4.500 0 7.500 3 7.500 7 0 2.400-1 4-2.500 5v3.700H7v-3.700c-1.500-1-2.500-2.600-2.500-5 0-4 3-7 7.500-7z',G='M4 8.500h6.500C7 8 7 4 9.500 4.500 11 4.800 12 7 12 7s1-2.200 2.500-2.500C17 4 17 8 13.500 8.500H20v4h-1v7H5v-7H4z';
 return{sk:K,skull:mk(K,`<path d="${K}" fill="#fff"/><path d="M12 3.800c4.500 0 7.500 3 7.500 7 0 2.400-1 4-2.500 5v3.700h-5z" fill="#d9ccf2"/><circle cx="9" cy="11.500" r="2" fill="#4a2a80"/><circle cx="15" cy="11.500" r="2" fill="#4a2a80"/>`),
 mail:mk('M4 6.500h16v11H4z','<path d="M4 6.500h16v11H4z" fill="#fff"/><path d="M12 13.500L20 6.500v11z" fill="#cfdcf6"/><path d="M4 6.500l8 7 8-7" fill="none" stroke="#93a6d2" stroke-width="1.500"/>'),
 gift:mk(G,'<path d="M4 8.500h16v4H4z" fill="#fff"/><path d="M5 12.500h14v7H5z" fill="#ffe0e4"/><path d="M12 12.500h7v7h-7z" fill="#f7c0c8"/><path d="M10.500 8.500h3v11h-3z" fill="#e0a02a"/><path d="M10.500 8.500C7 8 7 4 9.500 4.500 11 4.800 12 7 12 7s1-2.200 2.500-2.500C17 4 17 8 13.500 8.500z" fill="#ffd86a"/>')}})();
/* a round button beside the map: id, sign, colours, what a tap does. First in the list = on top */
function mmBtn(id,ic,cls,nm,fn){let e=document.getElementById(id);if(!e){e=document.createElement('button');e.type='button';e.id=id;e.className='rb '+cls;e.setAttribute('aria-label',nm);e.innerHTML=MMI[ic]+'<em></em>';e.onclick=ev=>{ev.stopPropagation();fn()};const B=$('#mmb');id==='nyI'?B.prepend(e):B.append(e)}return e}
$('#mmk').innerHTML=MMI.skull;
/* v0.9.9953 the disc is small and full of tiny round shapes: drawn in main memory and handed over as one picture. As a graphics-chip canvas every redraw interrupted the big game picture */
$('#mm').getContext('2d',{willReadFrequently:true});let MMSG='',MMOFF=0;
/* what the disc shows, to two units: nothing moved = nothing drawn */
function mmSig(){let h=(me.x>>3)*31+(me.y>>3),n=0;for(const m of mobs.values())if(!m.dead&&Math.abs(m.rx-me.x)<990&&Math.abs(m.ry-me.y)<990){h=(h*33+(m.rx>>4)*7+(m.ry>>4))|0;n++}for(const o of others.values())h=(h*33+(o.rx>>4)*7+(o.ry>>4))|0;return MAP.id+h+'|'+n+'|'+(mmBossOk()?1:0)}
const MMV={R:950,x:0,y:0,a:0,id:''},MMK=new Path2D(MMI.sk);let MMC='';
function mmSkull(q,x,y,u,al,live){q.save();q.globalAlpha=al;q.translate(x,y);q.scale(u*.62,u*.62);q.translate(-12,-12);q.lineJoin='round';q.lineWidth=live?5:3.4;q.strokeStyle=live?'#ff4a3a':'#1b1730';q.stroke(MMK);q.fillStyle='#fff';q.fill(MMK);q.fillStyle='#4a2a80';for(const c of[9,15]){q.beginPath();q.arc(c,11.500,2.200,0,7);q.fill()}q.restore()}
function mmDraw(t){const c=$('#mm'),q=c.getContext('2d');if(!me||!MAP||MMOFF)return;const big=c.classList.contains('big');if(t>=0&&!big&&c.width===270){const k=mmSig();if(k===MMSG&&MMV.id===MAP.id)return;MMSG=k}else MMSG='';if(big&&MAP.id==='field'&&inTown(me.x,me.y)){townMap(c,q);return}
 const N=big?720:270,u=big?2.250:3;if(c.width!==N)c.width=c.height=N;const V=MMV,dx=me.x-V.x,dy=me.y-V.y,d=Math.hypot(dx,dy);if(V.id!==MAP.id||d>500){V.id=MAP.id;V.x=me.x;V.y=me.y}else if(d>6){V.a=Math.atan2(dy,dx)+Math.PI/2;V.x=me.x;V.y=me.y}
 const s=big?N/WS:N/2/V.R,ox=big?0:N/2-me.x*s,oy=big?0:N/2-me.y*s,X=x=>x*s+ox,Y=y=>y*s+oy,rim=N/2-5*u;
 q.setTransform(1,0,0,1,0,0);q.globalAlpha=1;if(!big){q.fillStyle='#10162c';q.fillRect(0,0,N,N)}q.save();q.beginPath();q.rect(ox,oy,WS*s,WS*s);q.clip();q.fillStyle=MAP.mm;q.fillRect(0,0,N,N);
 q.fillStyle='#c9a46a';if(MAP.roads){q.fillRect(ox,Y(1568),WS*s,64*s);q.fillRect(X(1568),oy,64*s,WS*s)}if(TOWN){q.fillStyle='#ece2c8';q.beginPath();q.arc(X(TOWN.x),Y(TOWN.y),TOWN.r*s,0,7);q.fill()}if(MAP.arena){const A=MAP.arena;q.fillStyle='#c9a46a';q.beginPath();q.ellipse(X(A.x),Y(A.y),A.rx*s,A.ry*s,0,0,7);q.fill()}if(MAP.id==='field'){q.fillStyle='#c9a46a';q.fillRect(ox,Y(1568),1600*s,64*s)}if(MAP.id==='forest'){q.fillStyle='#10131f';q.strokeStyle='#8d765c';q.lineWidth=1.2*u;q.beginPath();q.arc(X(HC[0]),Y(HC[1]),HC[2]*s,0,7);q.fill();q.stroke()}q.restore();
 if(!big){q.strokeStyle='rgba(255,255,255,.55)';q.lineWidth=u*.8;q.strokeRect(ox,oy,WS*s,WS*s)}else{q.strokeStyle='rgba(255,255,255,.6)';q.lineWidth=u*.8;q.strokeRect((cam.x-W/2/Z)*s,(cam.y-H/2/Z)*s,W/Z*s,H/Z*s)}
 /* a place outside the disc sits on its rim, in its direction */
 const at=(x,y)=>{let a=X(x),b=Y(y);if(!big){const l=Math.hypot(a-N/2,b-N/2);if(l>rim){a=N/2+(a-N/2)/l*rim;b=N/2+(b-N/2)/l*rim}}return[a,b]},dot=(a,b,r,f,o,w)=>{q.beginPath();q.arc(a,b,r*u,0,7);q.fillStyle=f;q.fill();if(o){q.strokeStyle=o;q.lineWidth=w*u;q.stroke()}},off=(a,b)=>!big&&Math.hypot(a-N/2,b-N/2)>N/2+4*u;
 const UG=der(me).eb.pgl;let live=null;const Ms=[];for(const m of mobs.values()){if(m.dead)continue;const T=MT[m.t];if(T.boss){live=live||[];live.push(m);continue}const a=X(m.rx),b=Y(m.ry);if(off(a,b))continue;Ms.push([a,b,T,m])}
 q.fillStyle='#ff5a4a';q.strokeStyle='#2a1020';q.lineWidth=.6*u;q.beginPath();for(const[a,b,T]of Ms){if(T.un||T.mini)continue;const r=1.750*u;q.moveTo(a+r,b);q.arc(a,b,r,0,7)}q.stroke();q.fill();
 for(const[a,b,T]of Ms){if(T.un&&UG)dot(a,b,2.800,`hsl(${(t/4)%360},95%,60%)`,'#fff',.8);else if(T.mini||T.un)dot(a,b,2.500,T.mini?'#ffb43a':'#ff5a4a','#2a1020',.8)}
 for(const p of MAP.portals){const[a,b]=at(p.x,p.y);dot(a,b,3,'#5ff3ff','#fff',1)}
 if(live)for(const m of live){const[a,b]=at(m.rx,m.ry);mmSkull(q,a,b,u,1,1)}else if(BOSS&&mmBossOk()){const[a,b]=at(BOSS.x,BOSS.y);mmSkull(q,a,b,u,.8,0)}
 for(const o of others.values()){const[a,b]=at(o.rx,o.ry);dot(a,b,2.500,'#4f9cff','#fff',.9)}
 q.save();q.translate(X(me.x),Y(me.y));q.rotate(V.a);q.scale(u,u);q.beginPath();q.moveTo(0,-5.800);q.lineTo(4.400,4);q.lineTo(0,1.800);q.lineTo(-4.400,4);q.closePath();q.lineJoin='round';q.lineWidth=2.200;q.strokeStyle='#10162a';q.stroke();q.fillStyle='#fff';q.fill();q.restore()}
/* the boss of this map is shown unless it is far above the player's level (as before: more than 15 levels) */
function mmBossOk(){if(!BOSS||!MAP||MAP.tower||MAP.arena||MAP.endless)return false;const T=MT[BOSS.t];return!(T&&me&&T.lv-me.lv>15)}
function mmBoss(t){let h='',f=0,al=0;if(mmBossOk()){let bm=null;for(const m of mobs.values())if(!m.dead&&MT[m.t].boss&&!MT[m.t].wb){bm=m;break}
  if(bm){al=1;f=cl(bm.hp/mxh(bm),0,1);h=Math.max(1,Math.round(f*100))+'%'}else{const l=bossAt?Math.max(0,Math.ceil((bossAt-t)/1000)):0;f=l?cl(1-l*1000/(BOSS.re||6e5),0,1):0;h=l?`${l/60|0}:${String(l%60).padStart(2,'0')}`:'…'}}
 const k=h+'|'+Math.round(f*72)+'|'+al;if(k===MMC)return;MMC=k;const p=$('#mmt');p.hidden=!h;$('#mmtx').textContent=h;p.classList.toggle('al',!!al);const r=$('#mmr');r.style.strokeDashoffset=(295.300*(1-Math.round(f*72)/72)).toFixed(1);r.style.opacity=f>0?1:0;r.setAttribute('stroke',al?'#ff5a4a':'#b27cf5')}
$('#mm').addEventListener('click',()=>{const b=$('#mm').classList.contains('big');$('#mmw').classList.toggle('big',b);mmT=0;mmDraw(now())});
