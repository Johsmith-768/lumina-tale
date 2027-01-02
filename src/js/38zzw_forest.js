/* ===== v0.99676 the forest (owner's log v0.99675: 40 fps in the forest, town and starfall fine) =====
   It puts down twice as many pictures a frame as any other map (510; town 309, starfall 96), 177 of them grass.
   1 grass: all shapes lie on ONE picture (the chip can lay them down in one go instead of changing picture each time), and where a tuft stands is worked out once, not in every frame
   2 what is made ahead for other places waits while the phone is busy: hvy()
   3 the log tells a slow phone from heavy work: 'pace' = the same small sum every 10 s (ms), 'new n/m' = poses made.
   window.__oldtuft = the old grass. Test t466. */
const TFA={k:'',c:null,M:null,T:null,L:null,n:0,pn:0,t:0};
function tfAtlas(th){if(TFA.k===th)return TFA.c;const sp=tuftSprites(th),c=document.createElement('canvas');c.width=TPH*68;c.height=TVAR*44;const x=c.getContext('2d');sp.forEach((r,v)=>r.forEach((s,p)=>x.drawImage(s,p*68+2,v*44+2)));TFA.k=th;return TFA.c=c}
/* a cell's tuft: 0 = none, else x, y, shape */
function tfCell(gx,gy){const M=MAP,S=48,r=scH(gx,gy);if(r>.42)return 0;const x=gx*S+scH(gy,gx)*S,y=gy*S+scH(gx+7,gy)*S;if(TOWN&&(inSq(TOWN,x,y,30)||M.id==='field'&&vlBusy(x,y,4)))return 0;if(M.roads&&(Math.abs(x-1600)<44||Math.abs(y-1600)<44))return 0;if(M.portals.some(p=>Math.abs(p.x-x)<90&&Math.abs(p.y-y)<70))return 0;return[x,y,(r*1000|0)%TVAR]}
{const T0=scnTufts;scnTufts=function(t){if(window.__oldtuft||!MAP||MAP.peak)return T0(t);if(!scnOn()||!scnGrassy())return;const M=MAP,c=tfAtlas(M.theme),S=48,w=scnWind(t),hw=W/Z/2+40,hh=H/Z/2+40,n=Math.floor(M.ws/S)+1,tn=now();
 if(TFA.M!==M||TFA.T!==TOWN||TFA.pn!==M.portals.length||tn-TFA.t>20000||tn<TFA.t){TFA.M=M;TFA.T=TOWN;TFA.pn=M.portals.length;TFA.t=tn;TFA.n=n;TFA.L=new Array(n*n)}
 const x0=Math.max(0,Math.floor((cam.x-hw)/S)),x1=Math.min(n-1,Math.ceil((cam.x+hw)/S)),y0=Math.max(0,Math.floor((cam.y-hh)/S)),y1=Math.min(n-1,Math.ceil((cam.y+hh)/S)),L=TFA.L;
 for(let gy=y0;gy<=y1;gy++)for(let gx=x0;gx<=x1;gx++){const i=gy*n+gx;let e=L[i];if(e===undefined)e=L[i]=tfCell(gx,gy);if(!e)continue;const b=Math.sin(t/700+e[0]*.02+e[1]*.01)*w;g.drawImage(c,Math.round((b+1)/2*(TPH-1))*68+2,e[2]*44+2,64,40,e[0]-16,e[1]-18,32,20)}}}
/* ---- a busy phone ---- the time between frames, smoothed; only things nobody needs yet are held back */
const HVY={a:16.7,l:0,n:0},hvy=()=>HVY.a>20.5&&!window.__nohvy;
{const J0=pjTick,N0=tnTick,P0=pjTown;
 pjTick=function(){const n=performance.now(),d=n-HVY.l;HVY.l=n;if(d>0&&d<200&&!ENT.on)HVY.a+=(d-HVY.a)*.04;J0()};
 pjTown=function(){if(hvy()&&++HVY.n&7)return;P0()};
 tnTick=function(){if(hvy()&&!ENT.on&&MAP&&MAP.id!=='field'&&++HVY.n&3)return;N0()}}
/* ---- the log ---- */
function paceMs(){let x=1,b=1e9;for(let k=0;k<2;k++){const a=performance.now();for(let i=0;i<1200000;i++)x=Math.imul(x^i,1664525)+1013904223|0;b=Math.min(b,performance.now()-a)}TFA.z=x;return b}
setInterval(()=>{if(!SMOON||!SMOD||document.hidden||!me||ENT.on)return;const Q=SMOD.pc||(SMOD.pc=[]);if(Q.length<360)Q.push([Math.round(SMOD.T/1000),+paceMs().toFixed(2)])},10000);
