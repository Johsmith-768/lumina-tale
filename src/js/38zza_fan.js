/* ===== v0.9.9956 the skill buttons: a fan under the thumb (right or left) or one row =====
   On a touch screen the fan is the usual way, with a mouse the row. A slot keeps its number and its key; only its place on the screen is chosen here:
   place 0 = the big button, 1-4 = around it, 5-7 = the other hand. The places follow what is in the slots until the player drags a button in the fan; from then on they stay. */
const FAN={on:0,left:0,o:{}};
try{FAN.o=JSON.parse(localStorage.getItem('lumina-fan')||'{}')||{}}catch(e){}
function fanSet(m){if(!['r','l','row'].includes(m)){let c=0;try{c=matchMedia('(pointer:coarse)').matches}catch(e){}m=c?'r':'row'}FAN.on=m==='row'?0:1;FAN.left=m==='l'?1:0;const r=document.documentElement;r.classList.toggle('fan',!!FAN.on);r.classList.toggle('fanL',!!FAN.left);if(me)renderBar()}
const fanSv=()=>{const k=Object.keys(FAN.o);while(k.length>9)delete FAN.o[k.shift()];try{localStorage.setItem('lumina-fan',JSON.stringify(FAN.o))}catch(e){}};
/* 8 places for a page from what lies in its slots */
function fanAuto(pg,nm){const K=[],lfk=nm?null:me.lfk;for(let i=0;i<8;i++){const h=me.hot[pg*9+i];K.push(lfk&&i<3?(i?'a':'A'):lfk&&i===7?'s':!h?'e':h==='a:atk'?'A':h==='a:tgt'?'T':h==='a:pick'||h.startsWith('c:')?'a':h.startsWith('a:')||h.startsWith('i:')?'s':skCat(h)==='atk'?'a':'s')}
 const P=new Array(8).fill(-1);let m=K.indexOf('A');if(m<0)m=K.indexOf('T');if(m<0)m=K.indexOf('a');if(m>=0)P[m]=0;
 const F=[1,2,3,4],B=[5,6,7];if(m<0)F.push(0);const put=(t,X,Y)=>K.forEach((k,i)=>{if(P[i]<0&&k===t){const v=X.length?X.shift():Y.shift();P[i]=v}});
 for(const t of['a','A','T'])put(t,F,B);put('s',B,F);put('e',F,B);return P}
/* nm = the places without the machine's buttons (skill window) */
function fanP(pg,nm){const o=(nm||!me.lfk)&&FAN.o[me.n],s=o&&o[pg];return typeof s==='string'&&/^[0-7]{8}$/.test(s)&&new Set(s).size===8?[...s].map(Number):fanAuto(pg,nm)}
const fanPos=(pg,nm)=>fanP(pg,nm).map(v=>`fp${v} ${v<5?'fr':'fl'}`);
/* a button was dragged: the places stay as they are now */
const fanHk=k=>FAN.on?`บนปุ่ม · หน้า ${k>=9?2:1}`:`ช่อง ${k%9+1}${k>=9?' · หน้า 2':''}`;
function fanKeep(p){if(!FAN.on||me.lfk&&p==null)return;const pg=p==null?me.hpg|0:p,s=fanP(pg,1).join('');(FAN.o[me.n]=FAN.o[me.n]||{})[pg]=s;fanSv()}
/* a button let go in a gap of the fan is not thrown away */
function fanNear(x,y){if(!FAN.on)return false;for(const b of document.querySelectorAll('#hotrow button')){const r=b.getBoundingClientRect();if(Math.hypot(x-(r.left+r.right)/2,y-(r.top+r.bottom)/2)<r.width/2+26)return true}return false}
/* 10 times a second: enough SP?, the dark ring while waiting. It is written only when it changes, in 20 steps; the short pause after every blow (under .9 s) is not shown */
const SKH={a:0,T:0};
function skHud(t){if(me.acd!==SKH.a){SKH.a=me.acd;SKH.T=me.acd-t}const G=SKH.T>900&&me.acd>t?me.acd-t:0;
 for(const b of document.querySelectorAll('#hotrow .sq[data-sk]')){const id=b.dataset.sk,s=SKL[id];if(!s)continue;const no=me.sp<SV(s.sp,L(me,id));if(b._no!==no){b._no=no;b.classList.toggle('no',no)}
  const J=JYCD[id],w=J?(me[J[0]]||0)-t:0;let p=0,n='';if(w>0){p=w/J[1];n=w}else if(me.cast&&me.cast.id===id)p=1-(t-me.cast.t0)/(me.cast.end-me.cast.t0);else if(G){p=G/SKH.T;n=G}
  p=Math.ceil(cl(p,0,1)*20)*5;n=n?String(Math.ceil(n/1000)):'';const c=b.querySelector('.cd');if(b._p!==p){b._p=p;c.style.setProperty('--p',p+'%');c.classList.toggle('on',p>0)}if(b._n!==n){b._n=n;c.textContent=n}
  const pe=me.pend===id;if(b._pe!==pe){b._pe=pe;b.classList.toggle('pe',pe)}}}
fanSet(FEEL.bm);
$('#dB').addEventListener('click',e=>{const b=e.target.closest&&e.target.closest('[data-barm]');if(!b)return;FEEL.bm=b.dataset.barm;if(me)delete FAN.o[me.n];fanSv();fanSet(FEEL.bm);feelSave();soundUI()});
