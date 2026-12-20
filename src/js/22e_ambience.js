/* ===== v0.9.924 ambience (owner: prettier, calmer; light tones postponed). All world-space, stateless (positions from time + index), scaled by GFX.
   ambOver(t): pollen motes + drifting leaves (field / forest / mushwood / canyon), fireflies at night (field dusk, garden night), slow cloud shadows on open maps,
   twinkles on the oasis pool. Settings: AMB.on (ambience) and AMB.shk (screen shake) in the settings window. View mode hides the HUD until the next tap. ===== */
const AMB={on:true,shk:true};try{const v=JSON.parse(localStorage.getItem('lumina-amb')||'{}');if(v.on===false)AMB.on=false;if(v.shk===false)AMB.shk=false}catch(e){}
function ambSave(){try{localStorage.setItem('lumina-amb',JSON.stringify(AMB))}catch(e){}}
const AMBM={field:{p:1,c:1},forest:{p:1,c:1,l:1},mushwood:{p:1},canyon:{p:1,c:1},desert:{c:1}};
let ambCS=null;function ambCloud(){if(ambCS)return ambCS;const c=document.createElement('canvas');c.width=256;c.height=128;const x=c.getContext('2d');
 for(const[cx,cy,r]of[[90,70,55],[150,60,62],[200,74,44],[120,84,46]]){const gr=x.createRadialGradient(cx,cy,0,cx,cy,r);gr.addColorStop(0,'rgba(30,40,70,.5)');gr.addColorStop(1,'rgba(30,40,70,0)');x.fillStyle=gr;x.fillRect(0,0,256,128)}return ambCS=c}
const ah=i=>{const s=Math.sin(i*127.1+311.7)*43758.5453;return s-Math.floor(s)};
function ambOver(t){if(!AMB.on||GFX<1||!MAP)return;const M=AMBM[MAP.id];const Wv=W/Z,Hv=H/Z,X0=cam.x-Wv/2,Y0=cam.y-Hv/2;g.save();
 try{
 if(M&&M.c){const cs=ambCloud();g.globalAlpha=.16;for(let i=0;i<3;i++){const sp=9+i*3,L=Wv+700,x=X0-350+((t/1000*sp+ah(i)*L)%L),y=Y0+Hv*(.15+.3*i)+Math.sin(t/9000+i)*40,s=2.2+i*.5;g.drawImage(cs,x-128*s,y-64*s*.6,256*s,128*s*.6)}g.globalAlpha=1}
 if(M&&M.p){const n=GFX>=2?26:12;for(let i=0;i<n;i++){const q=((t/1000)*(.018+ah(i+5)*.02)+ah(i))%1,x=X0+((ah(i+9)*Wv+t/1000*(8+ah(i+3)*10))%Wv),y=Y0+Hv*(1-q)+Math.sin(t/900+i)*10,a=Math.sin(q*Math.PI)*.55;
  g.fillStyle=`rgba(255,248,210,${a})`;g.beginPath();g.arc(x,y,1.1+ah(i+7)*1.4,0,7);g.fill()}}
 if(M&&M.l){const n=GFX>=2?6:3;for(let i=0;i<n;i++){const q=((t/1000)*(.03+ah(i+21)*.02)+ah(i+20))%1,x=X0+ah(i+22)*Wv+q*120+Math.sin(t/700+i)*24,y=Y0+q*Hv;g.save();g.translate(x,y);g.rotate(t/600+i);g.globalAlpha=Math.sin(q*Math.PI)*.8;g.fillStyle=i%2?'#9bc46a':'#d8b25a';g.beginPath();g.ellipse(0,0,4,1.8,0,0,7);g.fill();g.restore()}}
 const night=(MAP.id==='field'&&typeof duskK==='function'&&duskK()>.3)||(MAP.garden&&typeof spNight==='function'&&spNight());
 if(night){const n=GFX>=2?22:10;g.globalCompositeOperation='lighter';for(let i=0;i<n;i++){const x=X0+ah(i+40)*Wv+Math.sin(t/1700+i*1.7)*40,y=Y0+ah(i+41)*Hv+Math.cos(t/2100+i)*30,a=Math.max(0,Math.sin(t/(600+ah(i)*500)+i*2));
  cGlow(x,y,9,'200,255,140',.4*a);g.fillStyle=`rgba(240,255,180,${.9*a})`;g.beginPath();g.arc(x,y,1.5,0,7);g.fill()}g.globalCompositeOperation='source-over'}
 if(MAP.oasis){const O=MAP.oasis;for(let i=0;i<8;i++){const a=ah(i+60)*6.283,r=ah(i+61)*O.r*.42,x=O.x+Math.cos(a)*r,y=O.y+Math.sin(a)*r*.45,s=Math.max(0,Math.sin(t/(300+ah(i)*300)+i*3));if(s>.2&&typeof spark==='function'){g.globalAlpha=s;spark(x,y,1.5+s*2,'#ffffff')}}g.globalAlpha=1}
 }catch(e){}g.restore()}
/* view mode */
function viewMode(on){document.body.classList.toggle('vmode',!!on);if(on){closeDlg&&closeDlg();let h=document.getElementById('vmHint');if(!h){h=document.createElement('div');h.id='vmHint';document.body.appendChild(h)}h.textContent='🌿 โหมดชมวิว · แตะจอเพื่อกลับ';h.style.opacity='1';setTimeout(()=>{if(h)h.style.opacity='0'},2200);
  setTimeout(()=>{const off=e=>{e.stopPropagation();e.preventDefault();viewMode(0);document.removeEventListener('pointerdown',off,true)};document.addEventListener('pointerdown',off,true)},300)}}
{const st=document.createElement('style');st.textContent='body.vmode>*:not(#cv):not(#vmHint){visibility:hidden!important}#vmHint{white-space:nowrap;position:fixed;left:50%;top:18px;transform:translateX(-50%);background:rgba(20,30,40,.6);color:#fff;padding:7px 14px;border-radius:14px;font-size:13px;pointer-events:none;transition:opacity .8s;z-index:99}body:not(.vmode) #vmHint{display:none}';document.head.appendChild(st)}
