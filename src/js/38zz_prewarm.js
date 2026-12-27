/* ===== v0.9.9955 ready before the first step =====
   After opening the game every pose of the player and of the monsters was drawn the first time it was needed, so the first minute stuttered. Now this happens at the character list (and in the lobby), a little at a time:
   the chosen character walks, stands, swings and is hit outside the picture, and the monsters of the map it stands on are drawn. What is left when "enter" is pressed goes on under the first cover. */
const PW={k:'',q:[],me:null,map:'',n:0,done:0,busy:0,ms:0};
/* the character as the game would load it; nothing of it is kept or saved */
function pwPlan(){const s=slots[selSlot];if(!valid(s))return;const k=selSlot+'|'+(s.ts||0)+'|'+(s.lv|0)+'|'+GFX+'|'+(DPR*Z).toFixed(3);if(k===PW.k)return;PW.k=k;PW.q=[];PW.done=0;const sn=SANE;let m;try{m=Object.assign(migrate(JSON.parse(JSON.stringify(s))),{slot:selSlot,_eb:null,x:0,y:0,tx:0,ty:0,at:0,sit:false,dead:false,f:1,wk:0,atkA:0,cast:null,pend:'',mv:false,bub:'',bt:0,shout:null,emo:'',et:0,buffs:{},sts:{}})}catch(e){SANE=sn;return}SANE=sn;PW.me=m;PW.map=MAPS[s.map]&&!MAPS[s.map].tower?s.map:'field';
 const T0=Math.max(1,Math.floor(now()/3240))*3240/* never 0: a time of 0 means 'never hit' */,A0=T0+800,add=(o,t)=>PW.q.push(['p',o,t]),mobs1=[],mobs2=[],seen=new Set();
 for(const b of MAPS[PW.map].bands||[])for(const e of b.t||[])if(MT[e[0]]&&!seen.has(e[0])){seen.add(e[0]);for(let q=0;q<MFR;q++)(q?mobs2:mobs1).push(['m',e[0],q])}
 PW.q.push(...mobs1);for(let i=0;i<14;i++)add({mv:true,wk:(i+.5)/14*6.283185},T0+i*60);for(let i=0;i<12;i++)add({},T0+(i+.5)/12*4021);
 for(let i=0;i<16;i++)add({atkA:A0},A0+i*30+(i>14?6:15));for(let i=0;i<13;i++)add({huT:T0},T0+(i+.5)*30);PW.q.push(['w',ivPort,300,600],['w',mePor,186,186],...mobs2);for(const id of new Set([...(m.inv||[]).map(x=>x&&x.id),...(m.hot||[]).filter(h=>typeof h==='string'&&h.startsWith('i:')).map(h=>h.slice(2))]))if(IT[id]&&!iconU[id])PW.q.push(['i',id]);PW.n=PW.q.length}
function pwOne(j){if(j[0]==='i'){icMake(j[1]);return}if(j[0]==='m'){const b=SPB;SPB=9;try{mobSprite(MT[j[1]],j[1],j[2])}finally{SPB=b}return}
 if(j[0]==='w'&&me){return}const own=!me,m0=me,M0=MAP,T1=TOWN,l0=LK,g0=g,p0=PCB,c0=HMC,n0=EMQ.length;if(!own&&me.slot!==PW.me.slot)return;
 try{if(own){me=PW.me;MAP=MAPS[PW.map];TOWN=MAP.town||null}if(j[0]==='w'){const c=document.createElement('canvas');c.width=j[2];c.height=j[3];main.save();j[1](c);return}LK=lightK();g=main;PCB=9;HWM=1;HWT=j[2];main.save();main.setTransform(DPR*Z,0,0,DPR*Z,-9e3,-9e3);const o=Object.assign(meO(j[2]),{mv:false,sit:false,atkA:-1e9,h3P:null,huT:0,castP:null,chT:0,emo:0,dead:false,f:1,bub:'',shout:null},j[1]);drawPlayer(o,0,0,j[2],true)}
 finally{main.restore();HWM=0;HWT=0;HMT=0;HMB=0;HMC=c0;PCB=p0;g=g0;LK=l0;EMQ.length=Math.min(EMQ.length,n0);if(own){me=m0;MAP=M0;TOWN=T1}}}
/* works for at most ms; an error ends the preparation, never the game */
function pwWork(ms){if(PW.busy||!PW.q.length)return;PW.busy=1;const a=performance.now();try{do{pwOne(PW.q.shift());PW.done++}while(PW.q.length&&performance.now()-a<ms)}catch(e){PW.q.length=0;PW.err=String(e&&e.stack||e).slice(0,300)}finally{PW.busy=0;PW.ms+=performance.now()-a}}
setInterval(()=>{if(me||document.hidden||window.__nopw||$('#start').hidden||sxScr!=='sel'&&sxScr!=='lobby')return;pwPlan();pwWork(15)},42);
