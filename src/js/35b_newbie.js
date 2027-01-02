/* ---------- v0.9.70 new-player path ----------
   * menu buttons open with level (MLK); reaching a gate shows a toast + a dot on ☰ until the menu is opened
   * story arrow (sq.nv) is on by default below Lv 40 (once per character, sq.nd remembers the choice)
   * the story arrow finds the next portal across several maps, and points at the nearest monster / the boss
   * boss timers stay hidden while the player is far below the boss level
   * the "menu is here" hint sits under the HUD instead of over the story line */
const MLK={friend:5,ach:5,ny:5,pet:10,album:10,guild:15,vend:15,lf:30};
const MLKN={friend:'เพื่อน',ach:'สมุดสะสม (ความสำเร็จ)',ny:'ปฏิทินปีใหม่',pet:'สัตว์เลี้ยง',album:'สมุดสะสม (การ์ด)',guild:'กิลด์',vend:'เปิดร้าน',lf:'จักรกลจันทรา',star:'ดาว'};
const mlkOpen=a=>a==='col'?mlkOpen('ach'):a==='star'?!!me&&isThird(me.c):!(MLK[a]&&me&&me.lv<MLK[a]);
let mlkKey='';
function mlkApply(){if(!me)return;
 const nq=nqOn(),k=me.lv+'|'+(isThird(me.c)?1:0)+(nq?'q':'');if(k!==mlkKey){mlkKey=k;for(const b of document.querySelectorAll('#menupop [data-act]'))b.hidden=nq?!NQM.includes(b.dataset.act):!mlkOpen(b.dataset.act);for(const g of document.querySelectorAll('#menupop .mng'))g.hidden=!g.querySelector('button:not([hidden])')}
 const mb=document.getElementById('iMenu');if(mb)mb.classList.toggle('mnew',!!me.__mlkNew);
 {const B=document.getElementById('bossI');if(B&&!B.hidden&&BOSS&&MAP&&!MAP.tower&&!MAP.arena&&!MAP.endless&&MAPS[MAP.id]&&MAPS[MAP.id].boss){const T=MT[MAPS[MAP.id].boss.t];if(T&&T.lv-me.lv>15)B.hidden=true}}
 {const w=document.getElementById('wbI');if(w)w.style.display=WBT>=0&&MT[WBT]&&me.lv<MT[WBT].lv-20?'none':''}
 {const h=document.getElementById('mhint');if(h){let y=0;for(const s of['#info','.sqh','.tut']){const e=document.querySelector(s);if(e&&e.offsetParent!==null){const r=e.getBoundingClientRect();if(r.bottom>y)y=r.bottom}}if(y)h.style.top=Math.round(y+10)+'px'}}}
function mlkLv(lv){if(nqOn())return;const n=Object.keys(MLK).filter(a=>MLK[a]===lv);if(!n.length)return;me.__mlkNew=1;mlkKey='';toast(`🔓 เปิดเมนูใหม่: ${n.map(a=>MLKN[a]).join(', ')} (กด ☰)`);logAdd(`<span class="l">🔓 Lv ${lv} เปิดเมนู: ${n.map(a=>esc(MLKN[a])).join(', ')}</span>`)}
/* shortest map route: the map to walk into next on the way to `to` */
function mapHop(from,to){if(!from||!to||from===to||!MAPS[to])return null;const Q=[from],prev={[from]:''};
 while(Q.length){const m=Q.shift();for(const p of(MAPS[m]&&MAPS[m].portals)||[]){const n=p.to;if(!n||!MAPS[n]||n in prev)continue;prev[n]=m;if(n===to){let c=to;while(prev[c]!==from)c=prev[c];return c}Q.push(n)}}return null}
function sqNavDefault(q){if(q&&!q.nd&&me){q.nd=1;if(me.lv<40)q.nv=1}}
{const b=document.getElementById('iMenu');if(b)b.addEventListener('click',()=>{if(me)me.__mlkNew=0})}
