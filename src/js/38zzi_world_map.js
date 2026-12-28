/* ===== v0.99618 the explorers' map (design: old paper, three heights) =====
   Tap the round map (or N, or the menu): sky, land and underground pages. A place opens when the player has been there; its neighbours show as shadows with their level, the rest is under clouds.
   "นำทาง" only shows the way (the gold arrow of the quests), nobody is moved. Pictures: map/*.webp, loaded on the first look (mockups/map/bake.py).
   me.wm {o: opened beforehand for characters made before this page, s: places whose clouds have already parted} */
const WM={on:0,l:1,sel:'',to:'',q:null,sig:'',el:null,said:null,dir:'map/'};
/* n name, l pages: [page, x, y] with 0 sky 1 land 2 underground, d a line about it */
const WMP={
 town:{n:'เมืองลูมินา',m:'field',l:[[1,182,474]],d:'มีตะเกียงจุดรออยู่ตรงทางเข้าเสมอ'},
 forest:{n:'ป่านิลวัน',l:[[1,144,390]],d:'ต้นไม้สูงจนกลางวันยังเย็น'},
 desert:{n:'ทะเลทรายสุริยา',l:[[1,290,466]],d:'ลมพัดทีเดียว รอยเท้าเราก็หายไป'},
 arena:{n:'ลานประลอง',l:[[1,75,478]],r:'Lv 30 ขึ้นไป',d:'แพ้ก็ไม่เสียอะไร มาลองฝีมือกัน'},
 tower:{n:'หอคอย',l:[[1,236,500]],r:'เข้าทางผู้เฝ้าหอคอย',d:'ยิ่งขึ้นสูง ยิ่งต้องพึ่งเพื่อน'},
 peak:{n:'ยอดเขาสายลม',l:[[1,154,545],[0,240,488]],r:'ไม่มีมอนสเตอร์',d:'ที่พักของคนเหนื่อย ลมที่นี่ใจดี'},
 dungeon:{n:'สุสานใต้ทราย',l:[[1,298,388],[2,262,456]],d:'ข้างในเย็นกว่าที่คิด และเงียบกว่านั้น'},
 mushwood:{n:'ป่าเห็ดเรืองแสง',l:[[1,240,338]],d:'กลางคืนไม่ต้องใช้ตะเกียง เห็ดสว่างพอแล้ว'},
 cathedral:{n:'มหาวิหารต้องสาป',l:[[1,66,388]],d:'ระฆังยังดังตรงเวลา ทั้งที่ไม่มีคนตี'},
 icecastle:{n:'ปราสาทน้ำแข็ง',l:[[1,78,283]],d:'หิมะตกข้างในด้วย ไม่มีใครรู้ว่าทำไม'},
 canyon:{n:'หุบผาวายุ',l:[[1,183,238]],d:'ลมแรงจนเสียงตะโกนกลับมาหาเราสองครั้ง'},
 volcano:{n:'ภูเขาไฟอัคนี',l:[[1,283,243]],d:'พื้นร้อนทุกก้าว รองเท้าดีๆ ช่วยได้มาก'},
 abyss:{n:'เมืองใต้สมุทร',l:[[1,312,300],[2,272,226]],d:'หายใจได้ตามปกติ อย่าถามว่าทำไม'},
 starfall:{n:'วิหารดาราร้าง',l:[[0,118,276]],d:'ดาวตกลงมาที่นี่ แล้วไม่ยอมกลับ'},
 mfactory:{n:'โรงงานจักรกล',l:[[1,250,147]],d:'เครื่องจักรยังทำงาน ทั้งที่ไม่มีใครสั่ง'}};
const WMS=['town','arena','peak','desert','tower','cathedral','icecastle','canyon','volcano','mushwood','mfactory','starfall','abyss','dungeon','forest','down','up','cloud','pin'];
/* arrows between the pages: [page, x, y, up?, page it leads to, place there, the place it belongs to] */
const WMA=[[1,188,519,1,0,'peak','peak'],[1,316,214,1,0,'starfall','volcano'],[0,168,222,0,1,'volcano','starfall'],[0,192,444,0,1,'peak','peak'],[2,234,398,1,1,'desert','dungeon'],[2,306,402,1,1,'mushwood','dungeon'],[2,272,166,1,1,'volcano','abyss']];
const WMR={'town-forest':'M180 462Q173 428 146 400','town-desert':'M178.3 461.4Q235 471.8 281.5 459.7','town-arena':'M178.3 461.4Q126.7 478.7 75.1 471.8','town-peak':'M178.3 461.4Q181.7 503 154.2 541','forest-icecastle':'M149 409.5Q90.6 361 78.5 281.5','forest-cathedral':'M149 409.5Q107.7 400.8 66.5 392.2','desert-dungeon':'M281.5 459.7Q287.5 424.2 293.5 388.8','dungeon-mushwood':'M293.5 388.8Q279.8 355.9 250.5 331.7','cathedral-mushwood':'M66.5 392.2Q154.2 419.9 250.5 331.7','icecastle-volcano':'M78.5 281.5Q171.4 181.2 283.2 241.7','icecastle-canyon':'M78.5 281.5Q128.4 245.2 183.4 236.5','canyon-volcano':'M183.4 236.5Q236.8 236.5 283.2 241.7','volcano-abyss':'M283.2 241.7Q291 272 298.7 302.2'};
const wmMap=k=>WMP[k]&&WMP[k].m||k,wmHere=()=>!MAP?'town':MAP.tower||MAP.endless||MAP.tt?'tower':MAP.id==='field'?'town':WMP[MAP.id]?MAP.id:'town';
/* the levels of a place, from its own monsters */
const WML={};function wmLv(k){if(k in WML)return WML[k];const M=MAPS[wmMap(k)],L=[];if(M&&!M.tower&&!M.arena)for(const b of M.bands||[])for(const q of b.t||[]){const T=MT[q[0]];if(T&&!T.boss&&!T.un)L.push(T.lv)}return WML[k]=L.length?[Math.min(...L),Math.max(...L)]:null}
const wmLvT=k=>{const r=wmLv(k);return r?`Lv ${r[0]}–${r[1]}`:''};
/* neighbours by the gates; the tower is entered from the town */
let WMNB=null;function wmNb(k){if(!WMNB){WMNB={};for(const a in WMP)WMNB[a]=[];for(const a in WMP)for(const p of(MAPS[wmMap(a)]||{}).portals||[]){const b=p.to==='field'?'town':p.to;if(WMP[b]&&b!==a&&!WMNB[a].includes(b))WMNB[a].push(b)}for(const[a,b]of[['town','tower'],['tower','town']])if(!WMNB[a].includes(b))WMNB[a].push(b)}return WMNB[k]||[]}
function wmInit(){let w=me.wm;if(w&&typeof w==='object'&&Array.isArray(w.o)&&Array.isArray(w.s))return w;w=me.wm={o:[],s:[]};if(me.lv>=14)for(const k in WMP){const r=wmLv(k);if(r?r[0]<=me.lv:k!=='arena'||me.lv>=30)w.o.push(k)}w.s=wmOpened();return w}
function wmOpened(){const S=new Set(['town',...((me.wm&&me.wm.o)||[])]);for(const id of[...(Array.isArray(me.vis)?me.vis:[]),...(Array.isArray(me.jmp)?me.jmp:[]),MAP?MAP.id:'']){const k=id==='field'?'town':MAPS[id]&&(MAPS[id].tower||MAPS[id].endless||MAPS[id].tt)?'tower':id;if(WMP[k])S.add(k)}return[...S]}
/* 2 open, 1 a shadow beside an open place, 0 under clouds */
function wmState(){const O=wmOpened(),R={};for(const k in WMP)R[k]=O.includes(k)?2:wmNb(k).some(q=>O.includes(q))?1:0;return R}
const wmTabs=R=>[0,1,2].filter(l=>l===1||Object.keys(WMP).some(k=>R[k]===2&&WMP[k].l.some(p=>p[0]===l)));
/* the place that suits the player's level */
function wmFit(R){let b='',lo=-1;for(const k in WMP){const r=wmLv(k);if(!r||R[k]<1||r[0]>me.lv+1||me.lv>r[1]+6)continue;if(r[0]>lo){lo=r[0];b=k}}return b}
function wmPath(a,b){const Q=[a],P={[a]:''};while(Q.length){const k=Q.shift();if(k===b){const L=[b];let c=b;while(P[c]){c=P[c];L.unshift(c)}return L}for(const n of wmNb(k))if(!(n in P)){P[n]=k;Q.push(n)}}return[]}

/* ---- the way there: feeds the gold arrow ---- */
function wmWay(){if(!WM.to||!me||!MAP)return null;if(WM.q!==QNV){WM.to='';return null}const k=WM.to,done=()=>{WM.to='';toast(`🗺️ ถึงแล้ว: ${WMP[k].n}`);sfx('ui',.6);return null};
 if(k==='town'){if(MAP.id!=='field')return sqWay('field');if(!TOWN||dist(me.x,me.y,TOWN.x,TOWN.y)<TOWN.r)return done();return{x:TOWN.x,y:TOWN.y}}
 if(k==='tower'){if(wmHere()==='tower')return done();if(MAP.id!=='field')return sqWay('field');const n=(NPCS||[]).find(n=>n.k==='tower');if(!n)return null;return dist(me.x,me.y,n.x,n.y)<110?done():{x:n.x,y:n.y}}
 if(MAP.id===k)return done();return sqWay(k)}
const qNavT0=qNavT;qNavT=function(){const q=qNavT0();return wmWay()||q};
function wmGo(k){if(WM.to===k){WM.to='';toast('เลิกนำทางแล้ว');wmDraw();return}WM.to=k;WM.q=QNV=null;sfx('ui',.6);wmClose();toast(`🧭 ตามลูกศรไป ${wmState()[k]===2?WMP[k].n:'ที่ที่ยังไม่เคยไป'}`)}

/* ---- the page ---- */
function wmLoad(){if(WM.css)return;WM.css=1;const e=document.createElement('style'),d=WM.dir;e.textContent=`@font-face{font-family:Itim;src:url(${d}itim-thai.woff2);unicode-range:U+0E00-0E7F,U+200C-200D,U+25CC;font-display:swap}@font-face{font-family:Itim;src:url(${d}itim-latin.woff2);unicode-range:U+0000-024F,U+2000-206F,U+20AC;font-display:swap}
#wm{position:fixed;inset:0;z-index:59;overflow:auto;overscroll-behavior:contain;background:#4c3a28;display:flex;user-select:none;-webkit-user-select:none;animation:wmIn .22s ease-out}#wm[hidden]{display:none}@keyframes wmIn{from{opacity:0;transform:scale(1.03)}}
#wmB{position:relative;margin:auto;flex:none;overflow:hidden;background:#ead3a2 center/100% 100% no-repeat;color:#3a200f;--u:calc(var(--bw)/360*1px)}#wmB *{font-family:Itim,Mitr,sans-serif;box-sizing:border-box}#wmB svg{position:absolute;inset:0;width:100%;height:100%;pointer-events:none}
#wmB h2{position:absolute;left:56px;right:56px;top:calc(15*var(--u) + var(--wt));margin:0;text-align:center;font-weight:400;font-size:calc(25*var(--u));line-height:1.3;color:#4a2c18}
#wm button{font-weight:400;min-height:0;margin:0;cursor:pointer;touch-action:manipulation;text-shadow:none}#wmX{position:absolute;right:12px;top:calc(9*var(--u) + var(--wt));width:44px;height:44px;padding:0;border-radius:50%;border:1.5px solid #6b4426;background:#f6e6bfb0;color:#4a2c18;font-size:19px;box-shadow:none}
#wmT{position:absolute;left:50%;transform:translateX(-50%);top:calc(60*var(--u) + var(--wt));display:flex;border:1.5px solid #6b4426;border-radius:8px;overflow:hidden;background:#f6e6bfe0}#wmT button{height:40px;padding:0 calc(15*var(--u));border:0;border-radius:0;background:none;color:#5c3a24;font-size:calc(15*var(--u));box-shadow:none;white-space:nowrap}#wmT button+button{border-left:1px solid #6b442680}#wmT .on{background:#8e2f22;color:#fdf0d0}
.wmi{background:url(${d}places-1.webp) 0 0/600% 400%;width:calc(53.5*var(--u));height:calc(53.5*var(--u));display:block}
#wm .wmp{position:absolute;padding:0;border:0;background:none;box-shadow:none;border-radius:8px;width:calc(66*var(--u));transform:translate(-50%,calc(-49*var(--u)));display:flex;flex-direction:column;align-items:center;color:inherit;white-space:nowrap;overflow:visible}.wmp b,.wmp i{display:block;font-style:normal;font-weight:400;line-height:1.12;text-shadow:0 0 3px #f6e3b8,0 0 3px #f6e3b8,0 0 4px #f6e3b8,0 0 5px #f6e3b8}.wmp b{font-size:calc(14.5*var(--u))}.wmp i{font-size:calc(12.5*var(--u));color:#6a3a1c}
.wmp.go b,.wmp.go i{color:#a8180e}.wmp.s1 .wmi{filter:brightness(0) sepia(1) opacity(.42)}.wmp.s1 .cl .wmi,.wmp.s0 .cl .wmi{filter:none}.wmp.sel>.wmi{filter:drop-shadow(0 0 3px #fff) drop-shadow(0 0 5px #ffd45e)}.wmp.s1.sel>.wmi{filter:brightness(0) sepia(1) opacity(.65) drop-shadow(0 0 4px #ffd45e)}
.wmp.dn>.wmi{transform:translateY(calc(6*var(--u))) scale(.68)}.wmp.s0>.wmi{visibility:hidden}.cl{position:absolute;left:50%;top:0;pointer-events:none}.cl .wmi{position:absolute;left:0;top:0;transform:translate(calc(-50% + var(--x)*var(--u)),calc(var(--y)*var(--u))) scale(var(--z))}.wmp.s1 .cl .wmi{opacity:.8}
.cl.off .wmi{animation:wmOff 1.5s .5s ease-in forwards}@keyframes wmOff{to{transform:translate(calc(-50% + var(--x)*4*var(--u)),calc(var(--y)*1.5*var(--u))) scale(var(--z));opacity:0}}.wmp.nw>.wmi,.wmp.nw>b,.wmp.nw>i{animation:wmNw .7s 1s backwards ease-out}@keyframes wmNw{from{opacity:0;transform:scale(.7)}}
#wm .wma{position:absolute;padding:0;border:0;background:none;box-shadow:none;width:44px;height:44px;transform:translate(-50%,-50%);display:grid;place-items:center}.wma .wmi{width:calc(28*var(--u));height:calc(28*var(--u))}
#wmM{position:absolute;pointer-events:none;transform:translate(-50%,-72%);animation:wmB 1.5s infinite ease-in-out}#wmM .wmi{width:calc(50*var(--u));height:calc(50*var(--u))}@keyframes wmB{50%{margin-top:-5px}}
.wmn{position:absolute;font-size:calc(13.5*var(--u));line-height:1.2;color:#7a2418;text-shadow:0 0 3px #f6e3b8,0 0 3px #f6e3b8,0 0 4px #f6e3b8;white-space:nowrap;transform:translateX(-50%) rotate(-4deg);pointer-events:none}.wmn.w{color:#ffd9a0;text-shadow:0 0 4px #2a1a10,0 0 4px #2a1a10}
#wm .wmh{position:absolute;padding:0;border:0;background:none;box-shadow:none;transform:translate(-50%,-50%);color:#3a200f}.wmh b{font-weight:400;font-size:calc(14.5*var(--u));text-shadow:0 0 3px #f6e3b8,0 0 3px #f6e3b8,0 0 4px #f6e3b8,0 0 5px #f6e3b8}
#wm.lo #wmC{position:fixed;left:50%;right:auto;width:min(440px,96vw);transform:translateX(-50%);min-height:0;bottom:6px}#wm.lo #wmX{position:fixed;right:calc(50% - 222px)}#wmC{position:absolute;left:10px;right:10px;bottom:calc(12px + env(safe-area-inset-bottom,0px));min-height:calc(92*var(--u));padding:9px 12px;display:flex;align-items:center;gap:10px;background:#f3e2b8;border:1.5px solid #6b4426;border-radius:7px;box-shadow:0 3px 8px #3a200a66}#wmC div{flex:1;min-width:0}#wmC b{display:block;font-weight:400;font-size:calc(20*var(--u));line-height:1.3}#wmC small{display:block;font-size:calc(14*var(--u));line-height:1.3;color:#a02a20}#wmC p{margin:1px 0 0;font-size:calc(14*var(--u));line-height:1.35;color:#4a2c18}#wmC button{flex:none;height:48px;padding:0 calc(16*var(--u));border:0;border-radius:7px;background:#8e2f22;color:#fdf0d0;font-size:calc(18*var(--u));box-shadow:none}
@media (prefers-reduced-motion:reduce){#wm,#wmM,.cl.off .wmi,.wmp.nw>*{animation-duration:.01s!important;animation-delay:0s!important}}`;document.head.appendChild(e)}
const wmIc=k=>{const i=WMS.indexOf(k);return`<span class="wmi" style="background-position:${(i%6)*20}% ${(i/6|0)*100/3}%"></span>`};
const WMC=`<span class="cl"><i class="q" style="--x:-17;--y:-2;--z:1.05"></i><i class="q" style="--x:19;--y:4;--z:.95"></i><i class="q" style="--x:0;--y:16;--z:1.2"></i></span>`,wmCl=off=>WMC.replace('class="cl"',`class="cl${off?' off':''}"`).replace(/<i class="q" style="([^"]*)"><\/i>/g,(_,s)=>wmIc('cloud').replace('style="',`style="${s};`));
const wmAt=(x,y)=>`left:${(x/3.6).toFixed(2)}%;top:${(y/7.48).toFixed(2)}%`;
function wmSize(){const B=WM.box,w=innerWidth,h=innerHeight,low=h<560;WM.el.classList.toggle('lo',low);let bw=Math.min(w,h*.6),bh=h;if(low){bw=Math.min(w,460);bh=bw*1.95}else bh=Math.min(h,bw*2.3);B.style.width=bw+'px';B.style.height=bh+'px';B.style.setProperty('--bw',Math.min(bw*Math.min(1,bh/bw/1.85),560).toFixed(1));B.style.setProperty('--wt',bh>=h-2?'env(safe-area-inset-top,0px)':'0px')}
function wmOpen(sel){if(!me||!MAP)return;wmLoad();wmInit();if(dlgKind||!$('#dlg').hidden)closeDlg();closeMenu();if(!WM.el){const e=WM.el=document.createElement('div');e.id='wm';e.hidden=true;e.innerHTML='<div id="wmB"></div>';document.body.appendChild(e);WM.box=e.firstChild;e.addEventListener('click',wmTap);addEventListener('resize',()=>{if(WM.on)wmSize()})}
 const h=wmHere();WM.sel=sel||h;const L=WMP[WM.sel].l;WM.l=h==='dungeon'||h==='abyss'?2:h==='peak'||h==='starfall'?0:L[0][0];WM.on=1;WM.el.hidden=false;WM.fresh=1;sfx('ui',.6);wmSize();wmDraw()}
function wmClose(){if(!WM.on)return;WM.on=0;WM.el.hidden=true}
function wmCard(R){const k=WM.sel;if(k==='hole')return['หลุมใหญ่','ไม่มีใครรู้ว่าลึกแค่ไหน','โยนตะเกียงลงไป แสงเล็กลงจนหายไปเอง',''];if(k==='lamp')return['ตะเกียงริมทาง','ทุกคนมาถึงทางนี้','คนที่หลงทางจริงๆ จะเจอทาง ปลายทางมีตะเกียง',''];
 const P=WMP[k],s=R[k],lv=wmLvT(k);if(!s)return['???','เมฆหนา ยังมองไม่เห็น','ลองไปที่ใกล้ๆ กันก่อน','' ];const go=WM.to===k?'เลิกนำทาง':'นำทาง',btn=`<button data-wm="go">${go}</button>`;
 if(s===1){const a=wmNb(k).find(q=>R[q]===2);return['ที่ที่ยังไม่เคยไป',lv||P.r||'',a?`ไปได้จาก${WMP[a].n}`:'',btn]}
 const here=wmHere()===k;return[P.n,here?'คุณอยู่ที่นี่'+(lv?' · '+lv:''):(k===wmFit(R)?'เหมาะกับคุณ · ':'')+(lv||P.r||''),P.d,here?(MAP.id==='field'&&!inTown(me.x,me.y)?btn:'<button data-wm="near">ดูใกล้ๆ</button>'):btn]}
function wmDraw(){if(!WM.on)return;const R=wmState(),w=me.wm,T=wmTabs(R);if(!T.includes(WM.l))WM.l=1;const l=WM.l,fit=wmFit(R),here=wmHere();let h='';WM.box.style.backgroundImage=`url(${WM.dir}${['sky','land','under'][l]}-1.webp)`;WM.sig=here+R[here];
 if(WM.to){const pa=wmPath(here,WM.to);let r='';if(l===1)for(let i=1;i<pa.length;i++){const d=WMR[pa[i-1]+'-'+pa[i]]||WMR[pa[i]+'-'+pa[i-1]];if(d)r+=`<path d="${d}"/>`}if(r)h+=`<svg viewBox="0 0 360 748" preserveAspectRatio="none" fill="none" stroke="#b8281c" stroke-width="3" stroke-dasharray="8 5" stroke-linecap="round">${r}</svg>`}
 const N=[];for(const k in WMP)for(const p of WMP[k].l)if(p[0]===l)N.push([p[2],k,p[1]]);N.sort((a,b)=>(R[a[1]]>1)-(R[b[1]]>1)||a[0]-b[0]);
 for(const[y,k,x]of N){const s=R[k],nw=s===2&&!w.s.includes(k),two=l===1&&(k==='dungeon'||k==='abyss'),lv=wmLvT(k);h+=`<button class="wmp s${s}${WM.sel===k?' sel':''}${k===fit?' go':''}${nw?' nw':''}${two&&s===2?' dn':''}" data-wmk="${k}" style="${wmAt(x,y)}" aria-label="${s===2?WMP[k].n:'???'}">${wmIc(two&&s===2?'down':k)}${s===2?`<b>${WMP[k].n}</b>${lv?`<i>${lv}</i>`:''}`:s?`<b>???</b>${lv?`<i>${lv}</i>`:''}`:''}${s<2?wmCl(0):nw?wmCl(1):''}</button>`;if(nw)setTimeout(()=>{if(WM.on&&me&&me.wm&&!me.wm.s.includes(k))me.wm.s.push(k)},900)}
 for(const[a,x,y,up,b,k,own]of WMA)if(a===l&&R[own]===2&&T.includes(b)&&R[k]>0)h+=`<button class="wma" data-wmj="${b}|${k}" style="${wmAt(x,y)}" aria-label="${up?'ขึ้นไป':'ลงไป'} ${R[k]===2?WMP[k].n:'???'}">${wmIc(up?'up':'down')}</button>`;
 if(l===1)h+=`<button class="wmh" data-wmk="hole" style="${wmAt(164,336)};width:27%;height:9%"><b>หลุมใหญ่</b></button><button class="wmh" data-wmk="lamp" style="${wmAt(123,492)};width:44px;height:44px" aria-label="ตะเกียงริมทาง"></button><span class="wmn" style="${wmAt(58,588)}">ทุกคนมาถึง<br>ทางนี้</span>`;
 if(l===2)h+=`<span class="wmn w" style="${wmAt(150,338)}">เชือกหมดแค่นี้</span>`;
 const P=WMP[here].l.find(p=>p[0]===l);if(P){let x=P[1]+24,y=P[2]-15;if(MAP.id==='field'&&!inTown(me.x,me.y)){x+=(me.x-1600)/1600*46;y+=(me.y-1600)/1600*34}h+=`<span id="wmM" style="${wmAt(x,y)}">${wmIc('pin')}</span>`}
 const c=wmCard(R);h+=`<h2>แผนที่ของนักสำรวจ</h2><button id="wmX" data-wm="x" aria-label="ปิด">✕</button>${T.length>1?`<div id="wmT">${T.map(t=>`<button data-wmt="${t}" class="${t===l?'on':''}">${['บนฟ้า','แผ่นดิน','ใต้ดิน'][t]}</button>`).join('')}</div>`:''}<div id="wmC"><div><b>${c[0]}</b>${c[1]?`<small>${c[1]}</small>`:''}${c[2]?`<p>${c[2]}</p>`:''}</div>${c[3]}</div>`;WM.box.innerHTML=h}
function wmTap(e){if(!me)return;const b=e.target.closest('button');if(!b){if(e.target===WM.el)wmClose();return}const d=b.dataset;
 if(d.wm==='x')wmClose();else if(d.wm==='go')wmGo(WM.sel);else if(d.wm==='near'){wmClose();if(!$('#mm').classList.contains('big')){WM.pass=1;$('#mm').click();WM.pass=0}}
 else if(d.wmt!=null){WM.l=+d.wmt;const h=wmHere();if(!WMP[WM.sel]||!WMP[WM.sel].l.some(p=>p[0]===WM.l)){const R=wmState();WM.sel=WMP[h].l.some(p=>p[0]===WM.l)?h:Object.keys(WMP).filter(k=>WMP[k].l.some(p=>p[0]===WM.l)).sort((a,b)=>R[b]-R[a])[0]}sfx('ui',.5);wmDraw()}
 else if(d.wmj){const[l,k]=d.wmj.split('|');WM.l=+l;WM.sel=k;sfx('ui',.5);wmDraw()}
 else if(d.wmk){const k=d.wmk;if(WM.sel===k&&WM.l===1&&(k==='dungeon'||k==='abyss')&&wmState()[k]===2)WM.l=2;WM.sel=k;sfx('ui',.4);wmDraw()}}
/* the round map opens this page; the enlarged map of the place itself is behind "ดูใกล้ๆ" and closes with a tap as before */
$('#mm').parentNode.addEventListener('click',e=>{if(e.target!==$('#mm')||WM.pass||!me||$('#mm').classList.contains('big'))return;e.stopPropagation();e.preventDefault();wmOpen()},true);
$('#bar').addEventListener('click',e=>{const b=e.target.closest('[data-act="map"]');if(b&&me)wmOpen()});
addEventListener('keydown',e=>{if(!me||e.repeat||e.ctrlKey||e.metaKey||e.altKey||/^(INPUT|TEXTAREA)$/.test(e.target.tagName))return;const k=e.key.toLowerCase();if(WM.on&&k==='escape'){wmClose();e.stopImmediatePropagation();return}if(k==='n'){if(WM.on)wmClose();else wmOpen();e.stopImmediatePropagation()}},true);
setInterval(()=>{if(!me||!MAP){wmClose();return}const w=wmInit();if(me.dead){wmClose();return}const O=wmOpened();if(!WM.said||WM.saidN!==me.n+me.slot){WM.said=new Set(O);WM.saidN=me.n+me.slot}for(const k of O)if(!WM.said.has(k)){WM.said.add(k);sys(`🗺️ แผนที่เปิดเพิ่ม: ${WMP[k].n}`)}if(WM.on){const h=wmHere();if(WM.sig!==h+2)wmDraw()}},1000);

/* ---- how the townspeople came here, and what they believe ---- */
for(const[k,L]of Object.entries({refine:['เดินตามกลิ่นถ่านมา นึกว่าร้านตัวเอง'],heal:['ป้าตามเสียงคนไอมาจ้ะ ลืมดูทางไปเลย'],shop:['ฉันเกิดที่นี่จ้า คนที่หลงมาน่ะยายฉัน','ตอนเด็กๆ ฉันเชื่อว่ายายไปจุดไฟรอเราอยู่'],job:['เดินอ่านหนังสือเพลิน เงยหน้ามาก็ถึงที่นี่แล้ว'],eqshop:['ข้าหลงมาพร้อมของเต็มเกวียน ขายหมดเลยไม่ได้กลับ'],quest:['นักสำรวจไม่หลงทาง… แค่แผนที่มันผิด'],guild:['ใครถือแผนที่ตอนหลงน่ะเหรอ ไปถามกิลด์นักผจญภัยสิ'],hair:['หนีฝนเข้าซอย พอฝนหยุด ซอยหายไปแล้ว'],tower:['ข้านับก้าวมาตลอด ถึงก้าวที่หมื่นก็ลืมว่าจะไปไหน'],craft:['ทดลองเข็มทิศรุ่นใหม่… มันชี้มาที่นี่ตลอดเลย'],arena:['ข้าวิ่งหนีคู่ต่อสู้มาถึงที่นี่! ห้ามบอกใครนะ'],mkt:['ข้าไม่ได้หลงมา ข้ามาดูทำเล'],cvan:['คนอื่นหลงมาครั้งเดียว ข้าหลงมาได้ทุกเดือน นี่แหละฝีมือ','สหายที่จากไป แค่ล่วงหน้าไปตั้งค่ายรอ'],santa:['โฮ่ โฮ่! กวางมันหลง ข้าไม่ได้หลง'],
 stor:['ลูมิเหรอคะ… มาถึงก่อนใครนิดหน่อยค่ะ'],kout:['ไม่เคยเห็นตะเกียงดวงไหนจุดตัวเองเลยค่ะ'],cpq:['เทียนข้าดับกลางทาง แล้วก็เห็นอีกดวงอยู่ข้างหน้า','คนที่จากไปเขาแค่ไปพัก เราช่วยส่งเท่านั้น'],mwq:['ยายเดินตามเห็ดมา ดอกต่อดอก','ดอกเก่าร่วงไป ดอกใหม่ก็ขึ้นข้างๆ กันจ้ะ'],fq:['ลุงไม่เคยหลงนะ… ตื่นมาก็อยู่ที่นี่แล้ว','เพื่อนเก่าไปไหนไม่รู้ แต่ค้อนของเขายังอุ่นอยู่']}))NPCL[k]=(NPCL[k]||[]).concat(L);
