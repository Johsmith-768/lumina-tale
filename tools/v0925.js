/* ===== v0.9.25: idle stances for unique (signature) and legendary weapons. Only while standing still; walking/attacking returns to the normal grip. Legendary weapons float beside the right hand with an aura ===== */
const SIGT=new Map(),SIGLG={lg_great:[-6,.12,'170,150,255'],lg_staff:[-9,0,'200,120,255'],lg_bow:[-6,0,'150,190,255'],lg_scep:[-9,0,'255,230,150'],lg_katar:[-4,.3,'255,150,90'],lg_dag:[-2,.25,'140,210,255'],lg_ham:[-8,.15,'180,170,255']},
 SIGU={sword:{wx:3,wy:3,ww:2.05,lean:.05},dagger:{wx:2,wy:-1,ww:1.57,lean:.1,dy:1.2},katar:{wx:2,wy:-1,ww:1.57,lean:.1,dy:1.2},staff:{wx:3,wy:-5,ww:.38},mace:{wx:6,wy:6,ww:2.55,lean:.04},bow:{wx:-3,wy:5,bw:.75}};
const sigKey=o=>o.name||o.n||'me';
function sigMark(o,t){if(o&&o.ws&&t)SIGT.set(sigKey(o),t);if(SIGT.size>300)SIGT.clear()}
function sigIdle(o,t,wt,P){if(!o.ws||!isSig(o.ws)||wt==='none'||SIGOFF)return P;const k=sigKey(o);if(!SIGT.has(k))SIGT.set(k,t-1e4);const q=cl((t-SIGT.get(k)-180)/320,0,1);if(q<=0)return P;const L=(a,b)=>a+(b-a)*q,base=wt==='staff'?.2:wt==='mace'?.35:.55;
 const lg=SIGLG[o.ws];if(lg){const bob=Math.sin(t/600+(o.x||0))*2.5;P.wx=L(P.wx||0,12);P.wy=L(P.wy||0,lg[0]+bob);if(wt==='bow')P.bw=L(0,-.1);else P.ww=L(P.ww!=null?P.ww:base,lg[1]+Math.sin(t/900)*.06);if(q>.35){P.nh=1;P.aura=lg[2];P.auq=q}return P}
 const U=SIGU[wt];if(!U)return P;P.wx=L(P.wx||0,U.wx);P.wy=L(P.wy||0,U.wy);if(U.ww!=null)P.ww=L(P.ww!=null?P.ww:base,U.ww);if(U.bw!=null)P.bw=L(0,U.bw);if(U.lean)P.lean=L(P.lean||0,U.lean);if(U.dy)P.dy=L(P.dy||0,U.dy);return P}
let SIGOFF=0;
