/* v0.9.42: Lunar Frame direction + animation state */
const LFC01=v=>v<0?0:v>1?1:v;
function lfAtkA(M,t){if(M.act){const d=M.act.auto?420:700,p=(t-M.act.t0)/d;if(p>=0&&p<1)return{i:M.act.i,p}}if(M.aat){const p=(t-M.aat)/420;if(p>=0&&p<1)return{i:0,p}}return null}
function lfDirUpd(M,o,t){const x=o.x,y=o.__y;if(x==null||y==null)return;if(M._lx==null){M._lx=x;M._ly=y;M.dir=M.dir||'front';M.wk=0;M.vx=0;M.vy=0;return}
 const dx=x-M._lx,dy=y-M._ly;M._lx=x;M._ly=y;const d=Math.hypot(dx,dy);if(d>60)return;M.vx=M.vx*.7+dx*.3;M.vy=M.vy*.7+dy*.3;const sp=Math.hypot(M.vx,M.vy);M.mvg=sp>.3;if(M.mvg)M.wk=(M.wk||0)+d*.11;
 let nd=M.dir||'front';if(lfAtkA(M,t))nd='side';else if(M.mvg)nd=Math.abs(M.vy)>Math.abs(M.vx)*1.15?(M.vy>0?'front':'back'):'side';if(nd!==M.dir){M.dir=nd;M.dt0=t}}
function lfDust(x,k){if(k<=0)return;g.fillStyle=`rgba(150,140,120,${.45*k})`;for(let i=-1;i<=1;i++){g.beginPath();g.arc(x+i*6*(1.6-k),-2-(1-k)*3,(3+i*i)*(1.8-k),0,7);g.fill()}}
function lfBody(k,o,t,M,f){const A={mv:!!M.mvg,wk:M.wk||0,atk:lfAtkA(M,t),hit:M.hitT?LFC01(1-(t-M.hitT)/260):0},tr=M.dt0?t-M.dt0:999;
 g.save();if(tr<170){const q=1-tr/170;g.scale(1+.05*q,1-.08*q)}
 if(M.dir==='front'||M.dir==='back'){LFW.mv=A.mv?1:0;LFW.ph=A.wk;g.save();if(A.mv)g.translate(Math.sin(A.wk)*1.4,-Math.abs(Math.cos(A.wk))*2.2);if(A.hit)g.translate(Math.sin(A.hit*40)*2*A.hit,0);(M.dir==='front'?RBF:RBB)[k](t);g.restore();LFW.mv=0;
  if(A.mv&&k!=='valk')for(const s of[1,-1]){const v=-Math.cos(A.wk+(s>0?0:Math.PI));if(v>.75)lfDust(s*12,(v-.75)*4)}}
 else{g.save();g.scale(f,1);LFA[k](t,A);g.restore()}
 g.restore();
 if(!A.mv&&!A.atk&&GFX>0&&k!=='valk'){const q=((t+(k.length*700))%2800)/2800;if(q<.35){const z=q/.35;for(const s of[-1,1]){g.fillStyle=`rgba(225,225,220,${.5*(1-z)})`;g.beginPath();g.arc(s*(13+z*9),-30-z*16,3+z*7,0,7);g.fill()}}}}
