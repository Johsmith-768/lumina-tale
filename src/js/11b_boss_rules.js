/* ===== v0.99604 fair rules for bosses (map bosses, world boss, tower bosses, summoned ones):
   - only those who took part get the reward: a hit (or provoke) in the last minute, or 1% of its HP, or 3 heals / buffs for someone who fights it
   - no limit of 8 people; whoever fell in the fight and still lies there gets it too (3 minutes)
   - the time to the next boss is remembered in this browser: leaving the map and coming back does not start it again
   - the world boss is gone for the hour once it was beaten in this room; one chest per character and hour
   HP of the bosses is NOT changed. m.pt = {p6:[time of the last deed, number of supports]} lives with the host. ===== */
const BPT=60000,BPD=180000,bigB=T=>!!(T&&T.boss&&!T.minion);
function bPart(m,p,w){const P=m.pt||(m.pt={}),q=P[p]||(P[p]=[0,0]);q[0]=now();q[1]+=w||0}
function bTook(m,p,dead){const q=m.pt&&m.pt[p];return!!q&&(now()-q[0]<(dead?BPD:BPT)||((m.dm||{})[p]||0)>=mxh(m)*.01||q[1]>=3)}
/* somebody helped (healed, buffed, woke up) somebody: counts for every boss that one is fighting */
function bSup(from,to){if(from===to)return;for(const m of mobs.values())if(m.pt&&m.pt[to]&&bigB(MT[m.t]))bPart(m,from,1)}
let bSupN=0;function bSupMine(){for(const h of sups)if(h[0]>bSupN){bSupN=h[0];bSup(my6(),h[1])}}
/* may I still hope for the reward while I lie here? (text of the dead window) */
let bMyT=-1e9;const bHope=()=>{if(now()-bMyT>BPT||!others.size)return false;for(const m of mobs.values())if(bigB(MT[m.t])&&dist(m.rx,m.ry,me.x,me.y)<900)for(const o of others.values())if(!o.p.dead&&dist(+o.p.x,+o.p.y,m.rx,m.ry)<900)return true;return false};
/* ---- time of the next boss, by map ---- */
const BTK='lumina-bosstm';let BTM={};try{const o=JSON.parse(localStorage.getItem(BTK)||'{}');if(o&&typeof o==='object'&&!Array.isArray(o))BTM=o}catch(e){}
function bTKeep(){if(!me||!MAP||!BOSS||MAP.arena||!(bossAt>now()+1000))return;const at=Math.round(Date.now()+bossAt-now());if(Math.abs((+BTM[MAP.id]||0)-at)<4000)return;BTM[MAP.id]=at;try{localStorage.setItem(BTK,JSON.stringify(BTM))}catch(e){}}
setInterval(bTKeep,3000);
/* how long the first boss takes after I came in: never been here = as always; still counting = what is left; it is due = a minute */
function bT0(){const at=+BTM[MAP.id]||0;if(!at)return BOSS.first;const l=at-Date.now();return l>0?Math.min(l,BOSS.re):Math.min(BOSS.first,60000)}
/* ---- world boss: beaten in this room and hour ---- */
const WBKK='lumina-wbk';let WBK={};try{const o=JSON.parse(localStorage.getItem(WBKK)||'{}');if(o&&typeof o==='object')WBK=o}catch(e){}
const wbDone=h=>WBK.h===h&&WBK.c===(me&&me.code||'');
function wbMark(h){if(wbDone(h))return;WBK={h,c:me&&me.code||''};try{localStorage.setItem(WBKK,JSON.stringify(WBK))}catch(e){}}
function wbChest(){const h=wbPhase().h;me._wbr=(me.wbh|0)===h;/* again this hour: the hero's extra chest is off too */if(me._wbr){logAdd('<span class="j">หีบบอสโลกได้ชั่วโมงละครั้ง รอบนี้คุณได้แล้ว</span>');return}me.wbh=h;addItem('wbox',1);logAdd('<span class="j">ได้หีบบอสโลก!</span>')}
