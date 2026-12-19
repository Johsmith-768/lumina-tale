/* draft (19 Dec 2026): weapon stances — runs inside the game closure (debug page) and patches poseOf / cWeapon / cAccH at runtime.
   kat: twin katars (second one on the back hand), boxer guard, alternating punches, both on hit 3
   bow: bow low at rest, raised + string drawn to the back hand + nocked arrow while attacking
   two: two-handed sword on the shoulder, both hands on the grip, big overhead-to-low swing
   ham: big hammer on the shoulder, overhead smash with a squash at the end
   stf: staff planted upright at rest, raised high with a glowing tip while casting */
const STW={two:new Set(['tsword','tsword85','tsword105','lg_great']),ham:new Set(['hammer','gmace','stham','lg_ham','cg_mace'])};
function stOf(o,wt){if(!o||window.__stoff)return'';if(wt==='katar')return'kat';if(wt==='bow')return'bow';if(wt==='staff')return'stf';
 if(wt==='sword'&&(o.two||STW.two.has(o.ws)))return'two';if(wt==='mace'&&(o.ham||STW.ham.has(o.ws)))return'ham';return''}
const STE=q=>q<.5?2*q*q:1-Math.pow(-2*q+2,2)/2;
/* back arm angle that puts the back hand on point (x,y) of the body frame (shoulder at -8.4,-31, arm 15 long) */
const stArm=(x,y)=>Math.atan2(-(x+8.4),y+31);
window.__pz0=window.__pz0||poseOf;
poseOf=function(o,t,wt,c){const P=window.__pz0(o,t,wt,c);const k=stOf(o,wt);if(!P||!k||o.dead||o.sit||o.castP!=null&&k!=='stf'||P.fl)return P;
 const at=o.atkA?t-o.atkA:1e9,A=at>=0&&at<420,mv=!!o.mv,ph=+o.wk||0,br=Math.sin(t/640+idPh(o));P.st=k;const R=stPose(P,k,o,t,wt,at,A,mv,ph,br);if(R){R.arm=-1.57}return R};
function stPose(P,k,o,t,wt,at,A,mv,ph,br){
 if(k==='kat'){const n=o.stN!=null?o.stN:Math.floor((o.atkA||0)/97)%3,q=A?Math.sin(Math.PI*Math.min(1,at/260)):0,f=n===1?0:q,b=n===0?0:q;
  P.ww=1.2-.15*f+(mv?Math.sin(ph)*.08:0);P.wx=1+12*f;P.wy=-4+(mv?Math.sin(ph)*1.2:br*.6);P.arm=null;P.offR=1.45;P.offX=12*b;P.lean=.08+(A?.1*q:0);P.dy=(P.dy||0)+1.5;
  P.armA=stArm(-1+P.offX*.7,-18+(mv?-Math.sin(ph)*1.2:0));P.arm=P.armA;P.sl=null;return P}
 if(k==='bow'){if(A){const pq=at<260?STE(at/260):1-STE(Math.min(1,(at-260)/160));P.bw=-.05;P.wy=-3;P.wx=1;P.pull=-15*pq;P.arrow=at<270;P.lean=-.06*pq}else{P.bw=.3+(mv?Math.sin(ph)*.06:0);P.wy=5;P.wx=-1;P.pull=0;P.arrow=0}
  P.arm=A?stArm(7+P.wx+P.pull,-24+P.wy):P.arm;P.hand2=A;return P}
 if(k==='two'){let ww,wx,wy;if(A){const q=STE(Math.min(1,at/300)),bq=at>300?STE((at-300)/120):0;ww=-1.25+3.3*q-.6*bq;wx=2+4*Math.sin(Math.PI*q);wy=-4+6*q;P.lean=.2*Math.sin(Math.PI*Math.min(1,at/340));P.dx=4*Math.sin(Math.PI*Math.min(1,at/340));P.sl=at/300}
  else{ww=-1.05+(mv?Math.sin(ph)*.05:br*.03);wx=-3;wy=-5+(mv?Math.sin(ph)*1:0);P.sl=null}
  P.ww=ww;P.wx=wx;P.wy=wy;const gx=7+wx+Math.sin(ww)*-4,gy=-24+wy+Math.cos(ww)*4;P.arm=stArm(gx,gy);P.hand2=1;P.hx=gx;P.hy=gy;return P}
 if(k==='ham'){let ww,wx,wy;if(A){const up=at<160?STE(at/160):1,dn=at>=160?STE(Math.min(1,(at-160)/110)):0;ww=-.8+.6*up+2.3*dn;wx=-3+3*up+5*dn;wy=-8-6*up+16*dn;if(at>270&&at<380){const s=Math.sin(Math.PI*(at-270)/110)*.1;P.sy=1-s;P.sx=1+s}P.dy=-3*up*(1-dn);P.sl=null}
  else{ww=-.8+(mv?Math.sin(ph)*.05:br*.03);wx=-3;wy=-8+(mv?Math.sin(ph)*1:0)}
  P.ww=ww;P.wx=wx;P.wy=wy;const gx=7+wx+Math.sin(ww)*-5,gy=-24+wy+Math.cos(ww)*5;P.arm=stArm(gx,gy);P.hand2=1;P.hx=gx;P.hy=gy;return P}
 if(k==='stf'){if(o.castP!=null){P.ww=0;P.wx=2;P.wy=-12+Math.sin(t/200)*1;P.tipGlow=1}else if(A){const q=Math.sin(Math.PI*Math.min(1,at/420));P.ww=.15+.5*q;P.wx=3+3*q;P.wy=2-4*q}else{P.ww=-.02+(mv?Math.sin(ph)*.06:0);P.wx=5.5;P.wy=4+(mv?Math.sin(ph)*1.2:0)}return P}
 return P}
/* bow: deeper pull + nocked arrow; extra hand on top for two-handed grips / bow string */
window.__cw0=window.__cw0||cWeapon;
cWeapon=eval('('+window.__cw0.toString().replace("const pull=a?Math.sin(a*Math.PI)*-7:0;","const pull=CPZ&&CPZ.pull!=null?CPZ.pull:a?Math.sin(a*Math.PI)*-7:0;").replace(/^function cWeapon/,'function')+')');
window.__cw1=cWeapon;
window.__sb0=window.__sb0||sgBow;sgBow=eval('('+window.__sb0.toString().replace("const pull=a?Math.sin(a*Math.PI)*-7:0;","const pull=CPZ&&CPZ.pull!=null?CPZ.pull:a?Math.sin(a*Math.PI)*-7:0;").replace(/^function sgBow/,'function')+')');
/* arms drawn over the body for these stances (owner: "ให้เห็นแขนชัดๆ"): far arm + near arm as bent capsules, then weapon, then hands */
function stPal(c,o){const SK=o.skn&&SKN[o.skn]||CLK[c]||null,J=SK?Object.assign({},CJ[c]||CJ.nv,SK.p):(CJ[c]||CJ.nv);return J.sl||J.b}
function stLimb(x0,y0,x1,y1,col,bend){const mx=(x0+x1)/2,my=(y0+y1)/2,dx=x1-x0,dy=y1-y0,L=Math.hypot(dx,dy)||1,ex=mx-dy/L*bend,ey=my+dx/L*bend;g.lineCap='round';
 g.strokeStyle=OL;g.lineWidth=6.4;g.beginPath();g.moveTo(x0,y0);g.quadraticCurveTo(ex,ey,x1,y1);g.stroke();g.strokeStyle=col;g.lineWidth=4.2;g.stroke();g.strokeStyle='rgba(255,255,255,.22)';g.lineWidth=1.2;g.beginPath();g.moveTo(x0,y0-1);g.quadraticCurveTo(ex,ey-1,x1,y1-1);g.stroke()}

/* two-segment arm with a clear elbow (owner: "ขอศอกงอชัดๆ"): 2-bone IK, elbow on the lower side */
function stArm2(x0,y0,x1,y1,col,up,rel,out){let dx=x1-x0,dy=y1-y0,d=Math.hypot(dx,dy)||.01;const l1=rel?Math.max(6,d*.535):8.6,l2=l1;const D=Math.min(d,l1+l2-.6),ux=dx/d,uy=dy/d;
 const a=(l1*l1-l2*l2+D*D)/(2*D),h=Math.sqrt(Math.max(0,l1*l1-a*a))+(d>l1+l2-.6?1.6:0);let nx=-uy,ny=ux;if(out?nx<0:rel?nx>0:(ny<0)!==!!up){nx=-nx;ny=-ny}
 const ex=x0+ux*a+nx*h,ey=y0+uy*a+ny*h;const seg=(ax,ay,bx,by,c,w)=>{g.strokeStyle=OL;g.lineWidth=w+2.2;g.beginPath();g.moveTo(ax,ay);g.lineTo(bx,by);g.stroke();g.strokeStyle=c;g.lineWidth=w;g.stroke()};
 g.lineCap='round';seg(x0,y0,ex,ey,col,4.6);seg(ex,ey,x1,y1,shd(col,.12),4);
 g.beginPath();g.arc(ex,ey,2.9,0,7);cF(shd(col,-.32),ex-2.9,ey-2.9,ex+2.9,ey+2.9);g.strokeStyle='rgba(255,255,255,.42)';g.lineWidth=1.3;g.beginPath();g.moveTo(x0+1,y0-1.2);g.lineTo(ex+.6,ey-1.4);g.moveTo(ex+.5,ey-1.3);g.lineTo(x1-(x1-ex)*.35,y1-(y1-ey)*.35-1.2);g.stroke();
 /* cuff near the hand */const cx=x1-(x1-ex)*.28,cy=y1-(y1-ey)*.28;g.strokeStyle=shd(col,-.3);g.lineWidth=5;g.beginPath();g.moveTo(cx-(y1-ey)*.06,cy+(x1-ex)*.06);g.lineTo(cx+(y1-ey)*.06,cy-(x1-ex)*.06);g.stroke()}
function stHand(x,y){g.beginPath();g.arc(x,y,2.8,0,7);cF(CSK,x-3,y-3,x+3,y+3)}
cWeapon=function(wt,o,t,c){const P=CPZ;if(!P||!P.st){window.__cw1(wt,o,t,c);return}const col=stPal(c,o),fx=7+(P.wx||0),fy=-24+(P.wy||0);
 let bx=null,by=null;if(P.st==='bow'&&P.hand2){const c2=Math.cos(P.bw||0),s2=Math.sin(P.bw||0);bx=fx+P.pull*c2;by=fy+P.pull*s2}else if(P.st==='bow'){bx=-4;by=-17}else if(P.hx!=null){bx=P.hx;by=P.hy}else if(P.st==='kat'){bx=-1+(P.offX||0)*.8;by=-19}else if(P.st==='stf'){if(o.castP!=null){bx=fx-1.5;by=fy+9}else{const sw=o.mv?Math.sin(+o.wk||0)*3:0;bx=-8.5-sw;by=-16.5+Math.abs(sw)*.3}}
 const rel=P.st==='stf'&&o.castP==null;if(bx!=null)stArm2(-6.5,-30.5,bx,by,shd(col,-.18),0,rel);
 if(P.st==='kat'){g.save();g.translate(bx,by);g.rotate(P.offR||1.45);const sv=CPZ;CPZ={ww:0,wx:-7,wy:24};try{window.__cw1('katar',Object.assign({},o,{atkA:0}),t,'as')}finally{CPZ=sv}g.restore();stHand(bx,by)}
 const stf=P.st==='stf'&&o.castP==null;if(stf){stArm2(7.6,-30,fx,fy,col,0,1,1);stHand(fx,fy)}else stArm2(6.5,-30.5,fx,fy,col,0,rel);
 window.__cw1(wt,o,t,c);
 if(stf){g.save();g.translate(fx,fy);g.strokeStyle=OL;g.lineWidth=3.2;g.lineCap='round';g.beginPath();g.moveTo(-1.6,-1.2);g.lineTo(2.2,-1.6);g.stroke();g.strokeStyle=CSK;g.lineWidth=1.8;g.stroke();g.restore()}
 if(P.st==='bow'&&P.arrow){g.save();g.translate(fx,fy);g.rotate(P.bw||0);const x0=P.pull;g.strokeStyle='#6b4a2a';g.lineWidth=1.6;g.beginPath();g.moveTo(x0,0);g.lineTo(x0+26,0);g.stroke();g.beginPath();g.moveTo(x0+30,0);g.lineTo(x0+25,-2.4);g.lineTo(x0+25,2.4);g.closePath();g.fillStyle='#d8dde6';g.fill();g.strokeStyle=OL;g.lineWidth=.6;g.stroke();
  g.fillStyle='#e8eef6';g.beginPath();g.moveTo(x0+1,0);g.lineTo(x0+5,-2.6);g.lineTo(x0+7,0);g.lineTo(x0+5,2.6);g.closePath();g.fill();g.restore()}
 if(!stf)stHand(fx,fy);if(bx!=null&&P.st!=='kat')stHand(bx,by);
 if(P.tipGlow&&GFX>0){g.save();g.globalCompositeOperation='lighter';cGlow(fx,fy-24,12,'190,220,255',.55+.2*Math.sin(t/160));g.restore()}};
/* the far arm drawn behind the body is hidden while a stance is active (the visible one is drawn above) */
window.__ah0=window.__ah0||cAccH;cAccH=function(o,t){window.__ah0(o,t)};
