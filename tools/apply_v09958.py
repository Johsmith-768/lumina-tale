"""v0.9.9958 item icons without waiting for the graphics chip, kept on the device (27d_icon_store.js); the A/B test also in a fight."""
import json
def ed(p,S):
    s=open(p).read()
    for a,b in S:
        assert s.count(a)==1,(p,s.count(a),a[:90]);s=s.replace(a,b)
    open(p,'w').write(s)
ed('src/js/23_item_icons.js',[("c.width=c.height=48*S;const old=g;g=c.getContext('2d');","c.width=c.height=48*S;const old=g;g=c.getContext('2d',{willReadFrequently:true})/* v0.9.9958: every icon is read back twice (mark, PNG); on a phone each reading waited for the graphics chip */;")])
ed('src/js/27_flight_frame.js',[("const icMake=id=>iconU[id]||(iconU[id]=wmIcon(icon(id)).toDataURL());","const icMake=id=>iconU[id]||(iconU[id]=wmIcon(icon(id)).toDataURL(),icKeep(id),iconU[id]);")])
open('src/js/27d_icon_store.js','w').write("""/* ===== v0.9.9958 item icons are kept on this device =====
   An icon is drawn and packed once per game version; after that it comes from the browser's own store, so the first look into the bag after opening the game is quick.
   Only pictures of items are kept (key: version|item); without a store everything works as before. */
const ICS={db:null,q:[],w:0,n:0};
function icKeep(id){if(!ICS.db)return;ICS.q.push(id);if(!ICS.w){ICS.w=1;setTimeout(icFlush,1500)}}
/* a few at a time, in a quiet moment */
function icFlush(){ICS.w=0;if(!ICS.db||!ICS.q.length)return;if(!document.hidden&&me&&me.atkA&&now()-me.atkA<2500){ICS.w=1;setTimeout(icFlush,1500);return}
 try{const s=ICS.db.transaction('i','readwrite').objectStore('i');for(const id of ICS.q.splice(0,12))s.put(iconU[id],VER+'|'+id)}catch(e){ICS.db=null;return}if(ICS.q.length){ICS.w=1;setTimeout(icFlush,300)}}
try{const r=indexedDB.open('lumina-icons',1);r.onupgradeneeded=()=>{r.result.createObjectStore('i')};r.onerror=e=>{e.preventDefault&&e.preventDefault()};
 r.onsuccess=()=>{const db=r.result;db.onversionchange=()=>{db.close();ICS.db=null};try{const R=IDBKeyRange.bound(VER+'|',VER+'|\\uffff'),s=db.transaction('i','readwrite').objectStore('i'),a=s.getAllKeys(R),b=s.getAll(R);
  b.onsuccess=()=>{const K=a.result,V=b.result;K.forEach((k,i)=>{const id=k.slice(VER.length+1),u=V[i];if(IT[id]&&!iconU[id]&&typeof u==='string'&&u.startsWith('data:image/png;base64,')){iconU[id]=u;ICS.n++}});ICS.db=db;
   const o=s.openKeyCursor();o.onsuccess=()=>{const c=o.result;if(!c)return;if(!String(c.key).startsWith(VER+'|'))s.delete(c.key);c.continue()}}}catch(e){}}}catch(e){}
""")
s=open('src/order.txt').read();assert 'icon_store' not in s;open('src/order.txt','w').write(s.replace('js/27_flight_frame.js\n','js/27_flight_frame.js\njs/27d_icon_store.js\n'))
# what the bag and the buttons show is made at the character list, after the poses and monsters
ed('src/js/38zz_prewarm.js',[
("PW.q.push(...mobs2);PW.n=PW.q.length}","PW.q.push(...mobs2);for(const id of new Set([...(m.inv||[]).map(x=>x&&x.id),...(m.hot||[]).filter(h=>typeof h==='string'&&h.startsWith('i:')).map(h=>h.slice(2))]))if(IT[id]&&!iconU[id])PW.q.push(['i',id]);PW.n=PW.q.length}"),
("function pwOne(j){","function pwOne(j){if(j[0]==='i'){icMake(j[1]);return}"),
])
ed('src/js/12_net.js',[("d>(PW.q.length?1800","d>(PW.q.some(q=>q[0]!=='i')?1800"),("(!PW.q.length&&d>200","(!PW.q.some(q=>q[0]!=='i')&&d>200")])
ed('src/page/styles.html',[("will-change:opacity;animation:fanGl 1s ease-in-out infinite alternate}@keyframes fanGl{from{opacity:.25}to{opacity:1}}","}")])
# ---- A/B in a fight
ed('src/js/27b_gpu_probe.js',[
("function gpWalk(){if(!me||me.dead||!GP.p0)return;","/* v0.9.9958 the same in a fight: the character goes for the nearest monster and uses the blows of page 1 in turn; HP and SP stay full meanwhile. What is switched off is different: buttons, numbers, effects */\nconst GPF=[['ซ่อนปุ่มล่าง',{nb:1}],['ซ่อน HUD',{nh:1}],['ไม่มีเลขดาเมจ',{nu:1}],['ไม่มีเอฟเฟกต์',{nx:1}],['ไม่มีแสงบวก',{nl:1}],['ไม่มีบรรยากาศ',{na:1}],['ความละเอียด 1x',{lr:1}],['ปิดทั้งหมด',{ns:1,nl:1,na:1,nh:1,nu:1,nx:1,lr:1}]];\nfunction gpFight(){const D=der(me),t=now();me.hp=D.mhp;me.sp=D.msp;let m=me.at&&mobs.get(me.at);if(!m||m.dead){m=nearestMob(900);if(m)me.at=m.id}if(!m)return false;if(t-(GP.ct||0)>900&&!me.cast&&!me.pend){GP.ct=t;const L=me.hot.slice(0,8).filter(h=>SKL[h]&&skCat(h)==='atk');if(L.length)try{useSk(L[GP.ci=((GP.ci||0)+1)%L.length])}catch(e){}}return true}\nfunction gpWalk(){if(!me||me.dead||!GP.p0)return;if(GP.ft&&gpFight())return;"),
("if(GP.on){if(c.rc)","if(!GP.fx0)GP.fx0=[addFx,VFX,num];addFx=c.nx?()=>{}:GP.fx0[0];VFX=c.nx?()=>{}:GP.fx0[1];num=c.nu?()=>{}:GP.fx0[2];if(GP.on){if(c.rc)"),
("function gpuProbe(){if(GP.on||!me)return;","function gpuProbe(ft){if(GP.on||!me)return;GP.ft=ft===1?1:0;const GPC=GP.ft?GPF:GPW,MS=GP.ft?4000:3000;"),
("const GPC=[['ยืนนิ่ง'","const GPW=[['ยืนนิ่ง'"),
("(phase?ts-t0>3000:","(phase?ts-t0>MS:"),
("'กำลังทดสอบ… ตัวละครจะเดินวนเอง ไม่ต้องแตะจอ (~2 นาที)'","GP.ft?'กำลังทดสอบ… ตัวละครจะสู้เอง ไม่ต้องแตะจอ (~2 นาที)':'กำลังทดสอบ… ตัวละครจะเดินวนเอง ไม่ต้องแตะจอ (~2 นาที)'"),
("+(MAP?MAP.id:'')+' | '+smoGpu()+'\\nbase '","+(MAP?MAP.id:'')+(GP.ft?' fight '+me.c:' walk')+' | '+smoGpu()+'\\nbase '"),
])
ed('src/js/21_tower_daily_gm.js',[
("if(d.gmgpu){closeDlg();setTimeout(gpuProbe,300);return true}" if False else "d.gmgpu){closeDlg();setTimeout(gpuProbe,300);return true}","d.gmgpu){const f=d.gmgpu==='2'?1:0;closeDlg();if(f&&!nearestMob(900)){toast('ไปยืนใกล้มอนก่อน แล้วกดใหม่');return true}setTimeout(()=>gpuProbe(f),300);return true}"),
("""🧪 หาตัวหนัก (~2 นาที, เดินวนเอง)</button>""","""🧪 หาตัวหนัก (~2 นาที, เดินวนเอง)</button><button data-gmgpu="2" style="width:100%;margin:0 0 6px">⚔️ หาตัวหนักตอนสู้ (~2 นาที, สู้เอง)</button>"""),
])
p='src/js/39_start_news.js';s=open(p).read();s=s.replace("VER='0.9.9957'","VER='0.9.9958'").replace("NEWSN=231","NEWSN=232")
a="เลือกที่วางปุ่มตามตำแหน่งจริงได้เลย'";assert s.count(a)==1;n='เปิดกระเป๋าและร้านค้าลื่นขึ้น เกมจำรูปไอเทมไว้ในเครื่อง ครั้งต่อไปขึ้นทันที'
s=s.replace(a,a+",'🎒 "+n+"'");open(p,'w').write(s)
p='i18n/en.json';d=json.load(open(p));e='The bag and shops open more smoothly: item pictures are kept on your device and show at once next time';d[n]=e;d['🎒 '+n]='🎒 '+e
json.dump(d,open(p,'w'),ensure_ascii=False,indent=1)
# portraits of the windows: ahead at the character list; a new look is drawn after the window has opened
P2=[('src/js/31_dialogs_quests_trade.js',[
("return}f();if(!P){P=","return}if(cv.isConnected&&!cv._pw){cv._pw=1;setTimeout(()=>{if(cv.isConnected)porPut(cv,k.slice(0,k.lastIndexOf('|')),f)},20);return}f();if(!P){P="),
("function ivPort(){const cv=$('#ivPor');","function ivPort(cv){cv=cv||$('#ivPor');"),
("function mePor(){const cv=$('#mePor');","function mePor(cv){cv=cv||$('#mePor');"),
]),
('src/js/38zz_prewarm.js',[
("PW.q.push(...mobs2);for","PW.q.push(['w',ivPort,300,600],['w',mePor,PORMW,PORMH],...mobs2);for"),
("const own=!me,m0=me,","if(j[0]==='w'&&me){return}const own=!me,m0=me,"),
("LK=lightK();g=main;PCB=9;","if(j[0]==='w'){const c=document.createElement('canvas');c.width=j[2];c.height=j[3];main.save();j[1](c);return}LK=lightK();g=main;PCB=9;"),
])]
import re
h=re.search(r'id="mePor"[^>]*',open('src/js/31_dialogs_quests_trade.js').read()) or re.search(r'id="mePor"[^>]*',open('src/js/38zb_windows.js').read())
w,hh=re.search(r'width="(\d+)"',h[0])[1],re.search(r'height="(\d+)"',h[0])[1]
P2[1][1][0]=(P2[1][1][0][0],P2[1][1][0][1].replace('PORMW',w).replace('PORMH',hh))
for p,S in P2:ed(p,S)
