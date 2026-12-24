/* ---------- achievements + titles ---------- */
/* card album: every card ever obtained is remembered in me.cdx; a full map set gives a small permanent bonus + title */
const ALBM=['field','forest','desert','dungeon','mushwood','cathedral','icecastle','canyon','volcano','abyss','starfall','mfactory'];
const ALBB={field:[{hpP:2},'al_field','นักสะสมแห่งทุ่ง','MaxHP +2%'],canyon:[{agi:1,atkP:1},'al_canyon','ผู้ท้าลมหุบผา','AGI +1 · ATK +1%'],forest:[{agi:1,flee:3},'al_forest','ผู้พิทักษ์ป่า','AGI +1 · FLEE +3'],desert:[{dex:1,hit:3},'al_desert','นักล่าแห่งผืนทราย','DEX +1 · HIT +3'],dungeon:[{vit:1,def:2},'al_dungeon','ผู้พิชิตสุสาน','VIT +1 · DEF +2'],cathedral:[{healP:3,dr_undead:3},'al_cath','ผู้ชำระวิหาร','ฮีลแรงขึ้น 3% · ลดดาเมจอันเดด 3%'],icecastle:[{int:1,mdef:3},'al_ice','ผู้ผ่านพ้นน้ำแข็ง','INT +1 · MDEF +3'],volcano:[{str:1,atkP:2},'al_volc','ผู้ฝ่าเปลวเพลิง','STR +1 · ATK +2%'],abyss:[{de_w:3,sp:50},'al_abyss','ผู้หยั่งสมุทร','ลดดาเมจธาตุน้ำ 3% · MaxSP +50'],starfall:[{matkP:2,atkP:2},'al_star','ผู้ไขดารา','ATK +2% · MATK +2%'],mfactory:[{atkP:1,def:3},'al_mfac','นักสะสมจักรกล','ATK +1% · DEF +3'],mushwood:[{luk:1,hpP:1},'al_mush','นักสำรวจป่าเห็ด','LUK +1 · MaxHP +1%'],etc:[{luk:2},'al_etc','นักสะสมตำนาน','LUK +2']};
const ALBX={c_shard:'icecastle'};/* summoned minions whose map can't be read from the map table */
let ALBC=null,albTab='',albSel='';
function albCards(){if(ALBC)return ALBC;ALBC={};const seen=new Set(),drOf=(t,o)=>{const T=MT[t];if(!T)return;for(const[id,c]of T.dr||[])if(IT[id]&&IT[id].k==='card'&&!seen.has(id)){seen.add(id);o.push([id,t,c])}};
 for(const mid of ALBM){const M=MAPS[mid],o=[],ts=[];for(const b of M.bands||[])for(const[t]of b.t)ts.push(t);if(M.boss){ts.push(M.boss.t);if(MT[M.boss.t]&&MT[M.boss.t].mn)ts.push(MT[M.boss.t].mn)}if(MINI[mid])ts.push(MINI[mid].t);for(const t of ts)drOf(t,o);ALBC[mid]=o}
 for(const[id,mid]of Object.entries(ALBX))if(IT[id]&&!seen.has(id)&&ALBC[mid]){const t=MT.findIndex(T=>(T.dr||[]).some(d=>d[0]===id));seen.add(id);ALBC[mid].push([id,t,t>=0?MT[t].dr.find(d=>d[0]===id)[1]:0])}
 const o=[];for(const id of Object.keys(IT))if(IT[id].k==='card'&&!seen.has(id)){const t=MT.findIndex(T=>(T.dr||[]).some(d=>d[0]===id));o.push([id,t,t>=0?MT[t].dr.find(d=>d[0]===id)[1]:0])}ALBC.etc=o;return ALBC}
function albHave(p,mid){const S=new Set(Array.isArray(p.cdx)?p.cdx:[]);return(albCards()[mid]||[]).filter(([id])=>S.has(id)).length}
function albDone(p,mid){const L=albCards()[mid]||[];return L.length>0&&albHave(p,mid)>=L.length}
function cdAdd(id){if(!me||!IT[id]||IT[id].k!=='card')return;if(!Array.isArray(me.cdx))me.cdx=[];if(me.cdx.includes(id))return;me.cdx.push(id);mcReveal(id);for(const mid of Object.keys(ALBB))if((albCards()[mid]||[]).some(c=>c[0]===id)){me._eb=null;if(albDone(me,mid)){toast(`สะสมการ์ดครบชุด ${mid==='etc'?'อื่น ๆ':MAPS[mid].n}! ได้โบนัสถาวร`);sfx('mvp',.7);setTimeout(achCheck,300)}}}
function albSync(){if(!me)return;const ids=[];for(const x of me.inv||[]){if(IT[x.id]&&IT[x.id].k==='card')ids.push(x.id);for(const c of x.c||[])ids.push(c)}for(const x of(STOR&&STOR.inv)||[]){if(IT[x.id]&&IT[x.id].k==='card')ids.push(x.id);for(const c of x.c||[])ids.push(c)}for(const id of ids)if(IT[id]&&IT[id].k==='card'&&!(me.cdx||[]).includes(id)){(me.cdx=me.cdx||[]).push(id);me._eb=null}}
function albumUI(){albSync();const C=albCards(),tabs=[...ALBM,...(C.etc.length?['etc']:[])],S=new Set(me.cdx||[]);if(!tabs.includes(albTab))albTab=tabs.find(m=>m===(MAP&&MAP.id))||'field';
 let tot=0,got=0;for(const m of tabs)for(const[id]of C[m]){tot++;if(S.has(id))got++}const L=C[albTab]||[],k=L.filter(([id])=>S.has(id)).length,B=ALBB[albTab],done=L.length&&k>=L.length,nm=m=>m==='etc'?'อื่น ๆ':MAPS[m].n,titles=Object.keys(ALBB).filter(m=>albDone(me,m)).length;
 const sel=L.find(c=>c[0]===albSel);
 openDlg('สมุดสะสมการ์ด',`<div class="alTop"><b>เก็บแล้ว ${got} / ${tot} ใบ</b><span>ครบชุดแล้ว ${titles} แมพ</span></div><div class="alPb"><i style="width:${tot?got/tot*100:0}%"></i></div>
 <div class="alTabs">${tabs.map(m=>{const c=C[m],h=c.filter(([id])=>S.has(id)).length;return`<button data-alt="${m}" class="${m===albTab?'on':''}${c.length&&h>=c.length?' full':''}">${esc(nm(m))} ${h}/${c.length}</button>`}).join('')}</div>`+
 (sel?`${S.has(sel[0])?mcImg(sel[0],'cdart al'):''}<div class="alDet">${S.has(sel[0])?`<img src="${iconURL(sel[0])}" alt="">`:'<i>?</i>'}<div><b>${S.has(sel[0])?esc(IT[sel[0]].n):'ยังไม่เคยได้'}</b><small>${S.has(sel[0])?esc(IT[sel[0]].d||''):'ความสามารถจะเปิดเมื่อได้การ์ดใบนี้'}</small><small>ดรอปจาก ${sel[1]>=0?esc(MT[sel[1]].n)+' Lv'+MT[sel[1]].lv:'—'}${sel[2]?` · ${(sel[2]*100).toFixed(sel[2]<.01?1:0)}%`:''}</small></div></div>`:'')+
 `<div class="alGrid">${L.map(([id,t,c])=>S.has(id)?`<button class="alCd${id===albSel?' sel':''}" data-alc="${id}">${mcImg(id,'alMc')}<span>${esc(IT[id].n.replace('การ์ด',''))}</span><em>✓</em></button>`:`<button class="alCd no${id===albSel?' sel':''}" data-alc="${id}"><i>?</i><span>${t>=0?esc(MT[t].n):'???'}</span><small>${c?`ดรอป ${(c*100).toFixed(c<.01?1:0)}%`:''}</small></button>`).join('')||'<p class="note">ยังไม่มีการ์ดในหมวดนี้</p>'}</div>`+
 (B&&L.length?`<div class="alBn${done?' ok':''}"><b>โบนัสครบชุด ${esc(nm(albTab))}</b> · ${k}/${L.length}${done?' ✓ ใช้งานอยู่':''}<div class="alPb g"><i style="width:${k/L.length*100}%"></i></div>${esc(B[3])} · ฉายา "${esc(B[2])}"</div>`:'')+
 `<p class="note" style="margin:8px 0 0">การ์ดที่เคยได้บันทึกถาวร ถึงเสียบหรือขายไปแล้วก็ยังนับ · แตะการ์ดเพื่อดูรายละเอียด</p>`,null,'album');{const T=document.querySelector('.alTabs'),o=T&&T.querySelector('.on');if(o)T.scrollLeft=o.offsetLeft-T.offsetWidth/2+o.offsetWidth/2}}
const ACH=[
 ['et50','ผู้พิชิตหอคอย','หอคอยไร้ที่สิ้นสุด ชั้น 50',p=>[(p.cn&&p.cn.etb)|0,50]],['et100','ราชันหอคอยนิรันดร์','หอคอยไร้ที่สิ้นสุด ชั้น 100',p=>[(p.cn&&p.cn.etb)|0,100]],
 ['k100','นักล่ามือใหม่','ล่ามอน 100 ตัว',p=>[p.cn.k|0,100]],['k1000','นักล่าตัวยง','ล่ามอน 1,000 ตัว',p=>[p.cn.k|0,1000]],['k5000','ผู้ผ่านพันศึก','ล่ามอน 5,000 ตัว',p=>[p.cn.k|0,5000]],
 ['boss1','ผู้ล้มบอส','ร่วมล้มบอส 1 ครั้ง',p=>[p.cn.b|0,1]],['boss10','นักล่าบอส','ร่วมล้มบอส 10 ครั้ง',p=>[p.cn.b|0,10]],['mvp','ฮีโร่','เป็นฮีโร่ล้มบอส',p=>[p.cn.mv|0,1]],
 ['wb','ผู้ปกป้องเมือง','ร่วมล้มบอสโลก',p=>[p.cn.wb|0,1]],['tw','ผู้พิชิตหอคอย','พิชิตหอคอยบททดสอบ',p=>[p.cn.tw|0,1]],
 ['card10','นักสะสมการ์ด','เก็บการ์ดได้ 10 ใบ',p=>[p.cn.cd|0,10]],['rf10','ช่างตีเทพ','ตีบวกอุปกรณ์ถึง +10',p=>[Math.max(0,...p.inv.map(x=>x.r|0)),10]],
 ['lv99','ผู้เชี่ยวชาญ','Base Lv 99',p=>[p.lv,99]],['lv120','ตำนานแห่งลูมินา','Base Lv 120',p=>[p.lv,120]],['t3','ผู้ก้าวข้ามขีดจำกัด','เปลี่ยนเป็นอาชีพขั้นสาม',p=>[isThird(p.c)?1:0,1]],
 ['pet','คู่หูต่างสายพันธุ์','สัตว์เลี้ยงสนิท "รักมาก"',p=>[p.pet&&p.pet.cl>=900?1:0,1]],['vend','พ่อค้าหัวใส','ขายของในร้านได้ 20 ครั้ง',p=>[p.cn.vs|0,20]],['rich','เศรษฐี','มีเงิน 1,000,000 z',p=>[p.z,1000000]]];
for(const[mid,[,id,n]]of Object.entries(ALBB))if((albCards()[mid]||[]).length)ACH.push([id,n,'สะสมการ์ดครบชุด: '+(mid==='etc'?'อื่น ๆ':MAPS[mid].n),p=>{const L=albCards()[mid]||[];return[albHave(p,mid),L.length||1e9]}]);
ACH.push(['ny27','ผู้ต้อนรับปี 2027','ปฏิทินปีใหม่ 2027 ครบ 5 วัน',p=>[(p.cn&&p.cn.nyd)|0,5]]);
ACH.push(['hunter','นักล่าค่าหัว','เปิดหีบหมายล่าครบ 4 สัปดาห์',p=>[Math.min(p.hbw|0,4),4]]);for(const[k,n]of[['str','ขีดสุดแห่งพลัง'],['agi','ขีดสุดแห่งความเร็ว'],['vit','ขีดสุดแห่งความอึด'],['int','ขีดสุดแห่งปัญญา'],['dex','ขีดสุดแห่งความแม่นยำ'],['luk','ขีดสุดแห่งโชคชะตา']])ACH.push(['s99'+k,n,`อัป ${k.toUpperCase()} พื้นฐานถึง 99`,p=>[p.st&&p.st[k]>=99?1:0,1]]);ACH.push(['iron','ผู้ปลุกหัวใจเหล็ก','จบบทพิเศษ หัวใจเหล็กใต้แสงจันทร์',p=>[(p.cn&&p.cn.fqd)|0,1]]);ACH.push(['lumina','ผู้ได้รับพรลูมินา','ตามหาเทพธิดาลูมินาครบ 8 บท',p=>[(p.cn&&p.cn.sqd)|0,1]]);
const ACHM=Object.fromEntries(ACH.map(a=>[a[0],a]));
function cnt(k,v){if(!me)return;me.cn=me.cn||{};me.cn[k]=(me.cn[k]|0)+(v||1)}
function achCheck(){if(!me||me.gm)return;albSync();me.cn=me.cn||{};me.ach=me.ach||{};for(const[id,n,,f]of ACH){if(me.ach[id])continue;const[c,g2]=f(me);if(c>=g2){me.ach[id]=Date.now();sfx('mvp',.7);addFx('txt',me.x,me.y-120,0,0,2600,{s:'ความสำเร็จ: '+n,c:'#ffd54a'});toast(`ปลดล็อกฉายา "${n}"! ตั้งได้ที่ ☰ → ความสำเร็จ`);logAdd(`<span class="j">ความสำเร็จ: ${esc(n)}</span>`);save(true)}}}
setInterval(achCheck,3000);
function achUI(){me.cn=me.cn||{};me.ach=me.ach||{};const got=ACH.filter(a=>me.ach[a[0]]).length;
 openDlg('ความสำเร็จ · ฉายา',`<p style="margin:0 0 6px">ปลดล็อกแล้ว <b>${got}/${ACH.length}</b> · ฉายาตอนนี้: <b class="gold">${me.ttl&&ACHM[me.ttl]?esc(ACHM[me.ttl][1]):'ไม่มี'}</b></p>${me.ttl?'<button data-ttl="" style="width:100%;margin-bottom:6px">ไม่ใช้ฉายา</button>':''}
  <div class="vlist">${ACH.map(([id,n,d,f])=>{const ok=!!me.ach[id],[c,g2]=f(me),p=cl(c/g2,0,1);return`<div class="vrow" style="opacity:${ok?1:.75}"><span style="font-size:20px">${ok?'🏅':'🔒'}</span><span class="vn"><b>${esc(n)}</b><br><small>${esc(d)} · ${Math.min(c,g2).toLocaleString()}/${g2.toLocaleString()}</small><span class="bar" style="display:block;height:5px;margin:3px 0 0"><i style="width:${p*100}%"></i></span></span>${ok?`<button data-ttl="${id}" ${me.ttl===id?'disabled':''}>${me.ttl===id?'ใช้อยู่':'ใช้ฉายา'}</button>`:''}</div>`}).join('')}</div>`,null,'ach')}

/* ---------- world boss: every hour at :30 a dragon attacks south of town ---------- */
const WBX=1600,WBY=2330;let wbHourDone=-1;
function wbPhase(){const ms=Date.now(),h=Math.floor(ms/3600000),m=(ms%3600000)/60000;return{h,active:m>=30&&m<45,next:m<30?(30-m)*60:m>=45?(90-m)*60:0,left:m>=30&&m<45?(45-m)*60:0}}
function wbHost(){if(WBT<0||!MAP||MAP.id!=='field'||!isHost()||!peersSeen)return;const P=wbPhase();let alive=null;for(const m of mobs.values())if(m.t===WBT){alive=m;break}
 if(P.active&&!alive&&wbHourDone!==P.h){spawnMob(WBT,WBX,WBY,9);wbHourDone=P.h;sys(`🐉 ${MT[WBT].n} บุกทางใต้ของเมือง!`)}
 if(!P.active&&alive){mobs.delete(alive.id)}}
function wbHud(){const el=document.getElementById('wbI');if(!el)return;if(WBT<0||!MAP||MAP.id!=='field'){el.textContent='';return}const P=wbPhase();let alive=null;for(const m of mobs.values())if(m.t===WBT){alive=m;break}
 const f=s=>`${s/60|0}:${String(s%60|0).padStart(2,'0')}`;el.textContent=alive?`🐉 บอสโลกบุก! ${Math.round(alive.hp/MT[WBT].hp*100)}% · ${f(P.left)}`:P.active?(wbHourDone===P.h?'🐉 บอสโลกถูกล้มแล้ว':'🐉 บอสโลกกำลังมา…'):P.next<=600?`🐉 บอสโลกใน ${f(P.next)}`:''}
setInterval(wbHud,1000);
function openWBox(){const r=R();let msg='';if(r<.3){const cs=Object.keys(IT).filter(k=>IT[k].k==='card'&&!/^c_m/.test(k)&&(IT[k].s||0)<5000);const c=cs[R()*cs.length|0];addItem(c,1);msg='การ์ด '+IT[c].n}else if(r<.55){addItem('smithc',1);msg='ผลึกช่างตี'}else if(r<.75){addItem('orange',20);msg='ยาส้ม x20'}else if(r<.9){addItem('lure',1);addItem('pfood',10);msg='ขนมล่อสัตว์ + อาหารสัตว์ x10'}else{const z=20000+me.lv*300;me.z+=z;msg=z.toLocaleString()+' z'}
 toast('เปิดหีบบอสโลก ได้ '+msg);logAdd(`<span class="j">หีบบอสโลก: ${esc(msg)}</span>`);sfx('card')}

/* ---------- refine glow on weapons ---------- */
function refineGlow(wr,t,len){if(!(wr>=7))return;const C=wr>=10?`hsl(${(t/8)%360},100%,70%)`:wr>=9?'#ffd25a':wr>=8?'#7dffb0':'#8fd3ff',R2=8+(wr-6)*3,p=.6+.4*Math.sin(t/220);
 g.save();g.globalAlpha=.62*p;const gr=g.createRadialGradient(0,-len/2,1,0,-len/2,R2+len/2);gr.addColorStop(0,C);gr.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=gr;g.beginPath();g.ellipse(0,-len/2,R2,len/2+R2*.6,0,0,7);g.fill();g.globalAlpha=1;
 for(let i=0;i<(wr-5);i++){const q=((t/700)+i/(wr-5))%1;g.fillStyle=C;g.globalAlpha=1-q;el(Math.sin(i*2.7+t/300)*R2*.5,-len*q,1.4,1.4)}g.restore()}

