import sys
sys.path.insert(0,'tools')
import srcpatch as sp
from srcpatch import rep,done
def cut(f,a,b,new,inc=False):
    t=sp.F[f];assert t.count(a)==1,(f,t.count(a),a[:60]);i=t.index(a);j=t.index(b,i)+(len(b) if inc else 0);sp.F[f]=t[:i]+new+t[j:];sp.CH.add(f)
S='js/39_start_news.js'
rep("for(const x of document.querySelectorAll('[data-sx=fs]'))x.textContent=isFS()?'⛶ ย่อจอ':'⛶ เต็มจอ';","")
cut(S,"function sxShow(k){","function saveNote()","""function sxShow(k){sxScr=k;sxMenu=false;for(const[n,id]of[['title','#sxTitle'],['sel','#sxSel'],['new','#sxNew'],['lobby','#sxLob']])$(id).hidden=k!==n;$('#lbChat').hidden=true;lbModal('');if(document.activeElement&&document.activeElement.blur)document.activeElement.blur();sxFit();if(k==='lobby'){globJoin();lbRender();return}if(k==='new'){$('#sxHave').hidden=!sxFirst();sxTab='hs';renderNew();if(!$('#nm').value)$('#nm').value=rndName()}else renderSlots()}
""")
cut(S,"function sxPager(){","function renderSlots(){","")
cut(S,"function renderSlots(){","$('#sxTitle').addEventListener('click'","""function renderSlots(){if($('#start').hidden)return;looks=slots.map(lookOf);$('#sxSaveT').textContent=cloud.ready?'':'กำลังโหลดเซฟ…';$('#saveSt').textContent=`${slots.filter(valid).length} / ${NSLOT} ตัว ${saveNote()}`;$('#sxNewsL').textContent=NEWS[NEWS.length-1].replace(/^[^\\u0E00-\\u0E7Fa-zA-Z0-9]+/,'');$('#sxVer').textContent='v'+VER;$('#sxLang').textContent=LANG==='en'?'ไทย':'EN';$('#sxSnd').classList.toggle('off',!!AU.mute);
 const s=slots[selSlot],ok=valid(s),any=slots.some(valid);for(const b of document.querySelectorAll('.xar'))b.hidden=slots.filter(valid).length<(ok?2:1);
 if(ok){const C=CLS[s.c]||CLS.nv,mp=MAPS[s.map]?MAPS[s.map].n:'',pc=cl((s.exp|0)/need(Math.max(1,s.lv|0))*100,0,100);$('#sxPl').innerHTML=`<div class="n">${esc(clip(s.n,14))}</div><div class="j">${C.n} · Lv ${s.lv|0} · Job ${s.jlv|0}</div><div class="m">${[mp?'📍 '+esc(mp):'',s.ts?ago(s.ts):''].filter(Boolean).join(' · ')}</div><div class="xb"><i style="width:${pc.toFixed(1)}%"></i></div>`}
 else $('#sxPl').innerHTML=`<div class="n">${any?'ช่องว่าง':'ยังไม่มีตัวละคร'}</div><div class="j">${any?'แตะรูปด้านล่างเพื่อเลือกตัว':'สร้างตัวแรกแล้วเริ่มผจญภัยเลย'}</div>`;
 const R=$('#slots'),sl=R.scrollLeft,L=slots.map((v,i)=>i).sort((a,b)=>valid(slots[b])-valid(slots[a])||a-b);
 R.innerHTML=L.map(i=>valid(slots[i])?`<button class="xav${i===selSlot?' on':''}" data-slot="${i}" aria-label="${esc(slots[i].n)}"><canvas data-por="${i}"></canvas><em>${slots[i].lv|0}</em></button>`:`<button class="xav e" data-slot="${i}" data-new="1" aria-label="สร้างตัวละครใหม่">+</button>`).join('');
 for(const c of R.querySelectorAll('[data-por]')){const lk=looks[+c.dataset.por];if(lk)sxPor(c,lk.c,lookO(lk),58,58,29,103,1.5)}
 R.scrollLeft=sl;{const o=R.querySelector('.on');if(o){const a=o.offsetLeft-10,b=o.offsetLeft+68-R.clientWidth;if(R.scrollLeft>a)R.scrollLeft=a;else if(R.scrollLeft<b)R.scrollLeft=b}}
 const due=bakDue();$('#sxMore').classList.toggle('due',due);
 $('#selBox').innerHTML=`${ok?`<button class="xgo" id="bPlay" ${cloud.ready?'':'disabled'}>${cloud.ready?'เข้าเล่นเลย':'กำลังโหลดเซฟ…'}</button><button class="xlb" id="bEnter" ${cloud.ready?'':'disabled'}>ล็อบบี้</button>`:`<button class="xgo" id="bNewC">สร้างตัวละคร</button>`}<div class="sxLinks${sxMenu?' open':''}"><button data-sx="help">📖 วิธีเล่น</button><button data-sx="bak"${due?' class="due"':''}>💾 สำรอง/กู้เซฟ</button>${cloud.gm?`<button id="bGM" class="gm">👑 โหมด GM${gmSave&&valid(gmSave)?` · ${esc(CLS[gmSave.c].n)} Lv ${gmSave.lv|0}`:''}</button>`:''}${ok?`<button id="bDel" class="del">${delArm?'แตะอีกครั้งเพื่อลบถาวร':'🗑 ลบตัวละคร'}</button>`:''}</div>`;
 try{window.__accPlace&&window.__accPlace()}catch(e){}
 if(ok&&s.code&&document.activeElement!==$('#code'))$('#code').value=s.code}
/* new character: real pictures of every hair style and eye shape in the chosen hair colour */
function renderNew(){$('#sxHair').innerHTML=HAIR.map((c,i)=>`<button data-h="${i}" class="${i===hr?'on':''}" style="background:${c}" aria-label="สีผม ${i+1}"></button>`).join('');
 for(const b of document.querySelectorAll('#sxTb button'))b.classList.toggle('on',b.dataset.ntb===sxTab);$('#sxHs').hidden=sxTab!=='hs';$('#sxEs').hidden=sxTab!=='es';
 $('#sxHs').innerHTML=HSN.map((n,i)=>`<button data-hs="${i}" class="${i===hsel%5?'on':''}"><canvas></canvas><span>${n}</span></button>`).join('');$('#sxEs').innerHTML=EYN.map((n,i)=>`<button data-es="${i}" class="${i===(hsel/5|0)?'on':''}"><canvas></canvas><span>${n}</span></button>`).join('');
 $('#sxHs').querySelectorAll('canvas').forEach((c,i)=>sxPor(c,'nv',{hair:HAIR[hr],hs:i+5*(hsel/5|0)},78,60,39,76,1.12));$('#sxEs').querySelectorAll('canvas').forEach((c,i)=>sxPor(c,'nv',{hair:HAIR[hr],hs:hsel%5+5*i},78,60,36,122,2.05));
 $('#bGo').disabled=!cloud.ready;$('#bGo').textContent=cloud.ready?'เริ่มผจญภัย':'กำลังโหลดเซฟ…'}
""")
cut(S,"$('#sxTitle').addEventListener('click'","/* nobody has a character here yet","""$('#sxTitle').addEventListener('click',e=>{const b=e.target.closest('[data-sx]');if(b&&b.dataset.sx==='lang'){setLang(LANG==='en'?'th':'en');return}if(b&&b.dataset.sx==='fs'){toggleFS();return}if(b&&b.dataset.sx==='snd'){auInit();toggleMute();b.classList.toggle('off',!!AU.mute);return}if(e.target.closest('#sxNewsAll')){newsAll();return}auInit();sfx('ui',.7);if(sxFirst()&&cloud.ready){selSlot=0;sxShow('new')}else sxShow('sel');globJoin()});
""")
cut(S," if(k==='copy'){const tx"," else if(k==='back')"," if(k==='ttl')sxShow('title');else if(k==='more'){sxMenu=!sxMenu;renderSlots()}\n")
rep("else if(k==='bak')bakUI(false);","else if(k==='bak'){sxMenu=false;bakUI(false);if(sxScr==='sel')renderSlots()}")
rep("else if(k==='help')$('#sxHelp').hidden=false;","else if(k==='help'){sxMenu=false;renderSlots();$('#sxHelp').hidden=false}")
cut(S,"$('#slots').addEventListener('click'","$('#sxNew').addEventListener('click'","""$('#slots').addEventListener('click',e=>{const b=e.target.closest('[data-slot]');if(!b)return;selSlot=+b.dataset.slot;delArm=0;sxMenu=false;sfx('ui',.5);if(b.dataset.new)sxShow('new');else{writeLocal();renderSlots()}});
/* arrows and a swipe over the stage: the next character */
function sxStep(d){const L=slots.map((v,i)=>i).filter(i=>valid(slots[i]));if(!L.length)return;const k=L.indexOf(selSlot);selSlot=L[(k<0?0:k+d+L.length)%L.length];delArm=0;sfx('ui',.5);writeLocal();renderSlots()}
{let x0=null,y0=0;const S=$('#sxSel');S.addEventListener('click',e=>{const b=e.target.closest('[data-snv]');if(b){sxStep(+b.dataset.snv);return}if(sxMenu&&!e.target.closest('.sxLinks,#sxMore')){sxMenu=false;delArm=0;renderSlots()}});
 S.addEventListener('pointerdown',e=>{x0=e.target.closest('button,#slots,#selBox')?null:e.clientX;y0=e.clientY});S.addEventListener('pointerup',e=>{if(x0===null)return;const d=e.clientX-x0;if(Math.abs(d)>46&&Math.abs(d)>Math.abs(e.clientY-y0)*1.4)sxStep(d<0?1:-1);x0=null})}
""")
rep(" if(b.dataset.h!=null){hr=+b.dataset.h;renderNew()}"," if(b.dataset.ntb){sxTab=b.dataset.ntb;renderNew()}else if(b.dataset.h!=null){hr=+b.dataset.h;renderNew()}")
rep("const M=sxFirst()&&codeOf()==='main'&&roomList().find(r=>r.k==='main');sxShow('lobby');if(M&&!M.pw&&M.n<M.mx)lbEnter(M)}","const M=sxFirst()&&codeOf()==='main';sxShow('lobby');if(M)sxPlay()}")
rep(" else if(b.id==='bEnter'){if(!cloud.ready)return;pendChar=null;sxShow('lobby')}"," else if(b.id==='bNewC'){if(valid(slots[selSlot]))return;sxShow('new')}\n else if(b.id==='bPlay'){if(!cloud.ready)return;pendChar=null;b.disabled=true;b.textContent='กำลังเข้าเกม…';sxPlay()}\n else if(b.id==='bEnter'){if(!cloud.ready)return;pendChar=null;sxShow('lobby')}")
rep("let delT=0;\n","""let delT=0;
/* straight into the common room; when it is full, the lobby opens instead */
async function sxPlay(){const M=roomList().find(r=>r.k==='main');if(M&&M.n>=M.mx){sxShow('lobby');toast('ห้องรวมเต็มแล้ว เลือกห้องอื่นหรือสร้างห้องได้เลย');return}await lbEnter(M||MAINRM);if(!me&&!$('#start').hidden){if(sxScr==='sel')renderSlots()}}
""")
cut(S,"function drawSlots(){","for(const T of[IT,CLS,MAPS","function drawSlots(ts){if($('#start').hidden)return;requestAnimationFrame(drawSlots);if(document.hidden||(sxT0&&ts-sxT0<(GFX>0?30:90)))return;sxT0=ts||0;try{sxScene();sxLive(now())}catch(e){g=main}}\n")
rep("let delT=0;\n","let delT=0,sxT0=0;\n")
rep("renderSlots();requestAnimationFrame(drawSlots);cloudLoad();","sxFit();renderSlots();requestAnimationFrame(drawSlots);cloudLoad();")
# lobby
L='js/37_lobby_friends.js'
rep("$('#lbOn').innerHTML=glob?`<span class=\"lbDot\"></span> ออนไลน์ <b>${on}</b> คน`","$('#lbOn').innerHTML=glob?`<span class=\"lbDot\"></span> ออนไลน์ ${on} คน`")
cut(L," $('#lbMe').innerHTML=s?","function lbModal(h)",""" const lv=s?s.lv|0:1,all=roomList().filter(r=>!r.h),M=all.find(r=>r.k==='main'),o2=all.filter(r=>r.k!=='main'),f=o2.filter(r=>lbTab==='all'||(lbTab==='lv'&&lv>=r.ml&&r.n<r.mx)||(lbTab==='open'&&!r.pw)||(lbTab==='pvp'&&r.pv));
 $('#lbMain').innerHTML=`<div><b>${esc(M.t)}</b><small>ห้องรวม ทุกเลเวล · ${M.n}/${M.mx} คน</small></div><button class="xgo" data-lbj="main">${M.n>=M.mx?'เต็ม':'เข้าเลย'}</button>`;
 $('#lbTabs').innerHTML=[['all',`ทั้งหมด ${o2.length}`],['lv','เข้าได้'],['open','ไม่ล็อก'],['pvp','PvP']].map(([k,n])=>`<button data-lbt="${k}" class="${lbTab===k?'on':''}">${n}</button>`).join('');
 f.sort((a,b)=>b.n-a.n);
 $('#lbList').innerHTML=f.map(r=>{const full=r.n>=r.mx,low=lv<r.ml,mp=(r.pl.find(p=>p.mp)||{}).mp,host=r.by||(r.pl[0]&&r.pl[0].n)||'';
  return`<button class="lbRm${full?' full':''}" data-lbj="${esc(r.k)}"><div class="ic${r.pv?' pv':''}">${r.ic}</div><div class="tx"><div class="n">${esc(r.t)}</div><div class="m">${[r.pv?'PvP':'',r.ml?`Lv ${r.ml} ขึ้นไป`:'ทุกเลเวล',esc(host),mp&&MAPS[mp]?esc(MAPS[mp].n):''].filter(Boolean).join(' · ')}</div></div><div class="r">${r.n}/${r.mx}<small${full||low||r.pw?' class="no"':''}>${full?'เต็ม':low?'เลเวลไม่ถึง':r.pw?'🔒 ใส่รหัส':'เข้าได้'}</small></div></button>`}).join('')||`<div class="lbEmpty">${o2.length?'ยังไม่มีห้องในหมวดนี้':'ยังไม่มีห้องของผู้เล่น สร้างห้องชวนเพื่อนได้เลย'}</div>`;
 $('#lbLast').innerHTML=lbLog.length?lbLog[lbLog.length-1]:'💬 ยังไม่มีใครคุย แตะเพื่อทักทาย';
 $('#lbLog').innerHTML=lbLog.slice(-20).map(x=>`<div>${x}</div>`).join('')||'<div style="opacity:.75">ยังไม่มีใครคุย</div>';$('#lbLog').scrollTop=1e5}
""")
rep(" if(k==='lback'){pendChar=null;sxShow('sel')}"," if(k==='lchat'){const c=$('#lbChat');c.hidden=!c.hidden;$('#lbLog').scrollTop=1e5;return}\n if(k==='lback'){pendChar=null;sxShow('sel')}")
# nothing of the world is visible behind the start screens any more
rep("try{draw0();scnLeaves()}catch(e){drawErr(e,'frame')","try{if(me||$('#start').hidden||window.__drawBg){draw0();scnLeaves()}}catch(e){drawErr(e,'frame')")
rep("VER='0.9.987',NEWSD='24 ธ.ค.',NEWSN=154;","VER='0.9.988',NEWSD='24 ธ.ค.',NEWSN=157;")
rep("น้ำพุวาดเบาลง'];","น้ำพุวาดเบาลง','👆 หน้าเลือกตัวละครมีปุ่ม เข้าเล่นเลย ไปห้องรวมทันที ไม่ต้องผ่านล็อบบี้ · ปัดซ้ายขวาเพื่อเปลี่ยนตัว','💇 สร้างตัวละครเห็นทรงผมและดวงตาจากภาพจริงก่อนเลือก','🌙 หน้าเกม สร้างตัว เลือกตัว และล็อบบี้ โฉมใหม่ทั้งหมด'];")
done()
