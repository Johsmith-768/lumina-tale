/* ===== v0.99679 fight sounds, style "combo" (owner picked B of the listening page, 2 Jan 2027). A layer on top of 38zzi, for MY blows only; other people keep the plain ones, so mine stand out.
   1 snd/fight2-1.mp3 (tools/fight2_make.py): harder punch, slash, smash, thunk, critical. FSM2 = which clip of 38zzi becomes which one; the material of the monster still sounds under it.
   2 blows close together (2.4 s) climb a scale of five notes; FSK = the notes that fit the tune of the map (tools/tune_keys.py). From the 12th on only every second blow has a note, softer; after 40 every fourth.
   3 a monster I bring down gives a short reward; three within 6 s a fanfare, at most one in 25 s; the boom of the big skills.
   AU.fo: 0 combo, 2 plain (v0.99631), 1 classic. Without the second file everything stays plain. Test t469. */
Object.assign(FS.ix,{"2sw":[[0.15,0.276,84],[0.516,0.253,76],[0.859,0.252,73]],"2swh":[[1.201,0.348,134],[1.639,0.363,128],[2.092,0.349,129]],"2punch":[[2.531,0.242,5],[2.863,0.24,5],[3.193,0.239,5]],"2slash":[[3.522,0.302,31],[3.914,0.293,28],[4.297,0.296,15]],"2smash":[[4.683,0.4,5],[5.173,0.4,22],[5.663,0.4,23]],"2thunk":[[6.153,0.203,7],[6.446,0.216,5],[6.752,0.198,7]],"2crit":[[7.04,0.526,35],[7.656,0.608,42]],"2note":[[8.354,0.426,6]],"2ko":[[8.87,0.617,8],[9.577,0.63,5]],"2multi":[[10.297,1.162,426]],"2rise":[[11.549,0.778,524]],"2boom":[[12.417,1.601,81]],"2hurt":[[14.108,0.22,6]]});
const FSK={tune_desert:2,tune_icecastle:-5,tune_mushwood:-5,tune_starfall:4,tune_mfactory:-7,tune_volcano:-7},FSPEN=[0,2,4,7,9,12,14,16,19,21,24],FSM2={cut:['2slash',.9],blunt:['2smash',.95],stick:['2thunk',1],crit:['2crit',.95],hurt:['2hurt',.95],sw_sword:['2sw',.8],sw_two:['2swh',.85],sw_dag:['2sw',.75,1.3],sw_kat:['2sw',.75,1.25],sw_mace:['2swh',.8],sw_staff:['2swh',.6,1.25],sw_none:['2sw',.6,.85]},
 FSMT={soft:1,body:1,hard:1,stone:1,metal:1,air:.6},FSBM={crk:.64,sxp:.56,hsp:.48,ib:.05,ms:.1,lov:.06,magnus:.2,gns:.4,jmu:.8,blitz:.38,fmn:.34},FSHD={ar:.18,ds:.18,tsh:.17,aim:.25,fball:.3,nb:.12,as:.16,ars:.22},
 FSNO=new Set('prov heal aid hcr sanct adr hide jyg jyd msp psn charge lusw snare'.split(' '));
const FC={b:null,z:0,bad:0,busy:0,my:0,n:0,t:-1e9,nt:0,x:0,y:0,K:[],mt:-1e9,bt:-1e9,ct:-1e9,kt:-1e9,ph:0},fcOn=()=>!!FC.b&&fsOn()&&!AU.fo;
async function fcLoad(){if(FC.b||FC.busy||FC.bad>2||!FS.buf||AU.fo||AU.mute||!AU.vol.sfx||!me)return;FC.busy=1;try{const r=await fetch(PSN.dir+'fight2-1.mp3');if(!r.ok)throw Error(r.status);const u=await r.arrayBuffer(),C=window.OfflineAudioContext||window.webkitOfflineAudioContext,b=await new C(1,1,32000).decodeAudioData(u),x=b.getChannelData(0),n=Math.min(x.length,b.sampleRate*.35|0);let m=0,i=0;for(let j=0;j<n;j++)m=Math.max(m,Math.abs(x[j]));while(i<n&&Math.abs(x[i])<m*.5)i++;if(m<.3||b.duration<12)throw Error('short');FC.z=i/b.sampleRate;FC.b=b}catch(e){FC.bad++;sndLog('e','fight2')}FC.busy=0}
setInterval(()=>{try{fcLoad()}catch(e){}},1700);
{const P0=fsPlay;
 /* a clip of mine is swapped for the harder one; the body that is hit gets a punch on top */
 fsPlay=function(n,v,x,dl,rt,sk){if(FC.my&&n[0]!=='2'&&fcOn()){const M=FSM2[n];if(M){const t=performance.now();if(n==='crit'){if(t-FC.ct<450)v*=.55;FC.ct=t}return P0(M[0],v*M[1]*.9,x,dl,(rt||1)*(M[2]||1),sk)}if(FSMT[n]){P0('2punch',v*.65*FSMT[n],x,dl,rt);return P0(n,v*.55,x,dl,rt)}}return P0(n,n[0]==='2'?v*.9:v,x,dl,rt,sk)};
 const F0=FC.F0=fsFx;fsFx=function(k,x1,y1,x2,y2,dmg,c,o){if(o||!fcOn())return F0(k,x1,y1,x2,y2,dmg,c,o);FC.my=1;let r;try{r=F0(k,x1,y1,x2,y2,dmg,c,o)}finally{FC.my=0}if(r!==false&&!FSNO.has(k)&&!(dmg<0))fcBlow(k,x2||x1,y2||y1);return r};
 const S0=sfx;sfx=function(k,vol){if((k==='hurt'||k==='crit')&&fcOn()){FC.my=1;try{S0(k,vol)}finally{FC.my=0}}else S0(k,vol)};
 const D0=fsDie;fsDie=function(T,x,y){if(!fcOn()||!me)return D0(T,x,y);const t=now(),near=dist(x,y,FC.x,FC.y)<170||!others.size&&dist(me.x,me.y,x,y)<560;if(t-FC.t>1300||!near)return D0(T,x,y);FC.ph=1;try{D0(T,x,y)}finally{FC.ph=0}fcKill(T,x,t)};
 /* the plain fall is softer under the reward */const P1=fsPlay;fsPlay=function(n,v,...a){return P1(n,FC.ph&&n!=='d_boss'&&n[0]==='d'?v*.6:v,...a)}}
/* the music steps back for a moment */
function fcDuck(v,at,len){const u=NGM.cur;if(!u||AU.old)return;const t=AU.ctx.currentTime,q=u.g;u.t0=u.t0||t;if(t-u.t0<4)return;/* not while it fades in */q.gain.setTargetAtTime(v,t+at,.04);q.gain.setTargetAtTime(1,t+at+len,.3)}
const fcKey=()=>NGM.cur&&FSK[NGM.cur.n]||0;
/* one blow of mine that lands: n = how many in a row */
function fcBlow(k,x,y){const t=now();FC.x=x;FC.y=y;const d=t-FC.t;FC.t=t;const B=FSBM[k];if(B!=null&&t-FC.bt>1200){FC.bt=t;fsPlay('2boom',.62,x,B);fcDuck(.35,B,.7)}if(d<120)return;FC.n=d<2400?FC.n+1:1;const n=FC.n;if(n<2||t-FC.nt<250||n>12&&n%(n>40?4:2))return;FC.nt=t;
 const i=n<13?n-2:[7,9,8,10][(n>>1)%4];fcNote(FSPEN[Math.min(i,10)],n<13?Math.min(.85,.46+n*.035):n>40?.34:.5,x,(FSHD[k]||.05)+.01)}
function fcNote(p,v,x,dl){FC.ex=1;try{return fsPlay('2note',v,x,dl,2**((p+fcKey())/12))}finally{FC.ex=0}}
function fcKill(T,x,t){const boss=T.boss&&!T.minion;FC.K=FC.K.filter(q=>t-q<6000);FC.K.push(t);FC.ex=1;try{const q=2**(fcKey()/12);if(t-FC.kt>230)fsPlay('2ko',.8,x,.07,q);FC.kt=t;if(boss||FC.K.length>2&&t-FC.mt>25000){FC.K.length=0;FC.mt=t;fsPlay('2multi',boss?.85:.65,x,boss?.7:.42,q);fcDuck(.4,boss?.7:.42,1)}}finally{FC.ex=0}}
