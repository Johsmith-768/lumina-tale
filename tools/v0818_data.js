/* ---------- v0.8.18: prism items, wings, unique rainbow monsters (appended last: stable indices) ---------- */
Object.assign(IT,{
 pshard:{n:'เศษปริซึม',k:'etc',ic:'pshard',c:'#c8a0ff',w:1,s:50,d:'ผลึกที่แตกออกจากออร่ารุ้งของมอนยูนีก · นำไปแลกของที่ช่างประดิษฐ์ (แท็บปริซึม)'},
 uprism:{n:'ปริซึมหักเหแสง',k:'eq',sl:'acc',ic:'uprism',c:'#a8c8ff',dex:3,luk:3,prz:1,cs:0,w:10,s:1,nt:1,uq:1,d:'ไอเทมยูนีก · การโจมตีทุกครั้งที่ 6 เป็นดาเมจรุ้ง ไม่มีธาตุใดต้านทานได้ และแรงขึ้น 25% · ผูกกับตัวละคร'},
 ucloak:{n:'ผ้าคลุมรุ้งพราย',k:'eq',sl:'garment',ic:'ucloak',c:'#ff9ad8',def:4,flee:8,ucl:1,cs:0,w:30,s:1,nt:1,uq:1,d:'ไอเทมยูนีก · HP ต่ำกว่า 25% ตัวจะโปร่งแสง 3 วินาที มอนหลุดเป้า (พัก 90 วินาที) · ผูกกับตัวละคร'},
 uglass:{n:'แว่นตาปริซึม',k:'eq',sl:'eye',ic:'uglass',ev:'pg',c:'#c8a050',luk:5,pgl:1,cs:0,w:5,s:1,nt:1,uq:1,d:'ไอเทมยูนีก · เห็นมอนยูนีกบนแผนที่ย่อเป็นจุดรุ้ง · ผูกกับตัวละคร'},
 uegg:{n:'ไข่สายรุ้ง',k:'use',ic:'uegg',c:'#f0e6ff',w:5,s:1,nt:1,uq:1,d:'ไอเทมยูนีก · ฟักเป็นสัตว์เลี้ยงสีรุ้งหน้าตาเหมือนมอนยูนีกตัวล่าสุดที่ล้ม (แทนตัวเดิม) · เศษปริซึมดรอป +2 · ผูกกับตัวละคร'},
 wseraph:{n:'ปีกเซราฟ',k:'eq',sl:'eye',ic:'pwing',ev:'ws',c:'#fff1c0',int:2,mdef:3,cs:0,w:20,s:5000,uq:1,d:'ปีกขนนกขาวปลายทอง · ใส่แล้วตัวลอย ร่อนไปมา'},
 wdragon:{n:'ปีกมังกรตะวันตก',k:'eq',sl:'eye',ic:'pwing',ev:'wd',c:'#c8343a',str:2,atk:5,cs:0,w:20,s:5000,uq:1,d:'ปีกพังผืดมังกรสีแดงเข้ม · ใส่แล้วตัวลอย ร่อนไปมา'},
 wluna:{n:'ปีกผีเสื้อมอร์โฟ',k:'eq',sl:'eye',ic:'pwing',ev:'wl',c:'#5aaaff',dex:2,agi:1,cs:0,w:20,s:5000,uq:1,d:'ปีกผีเสื้อสีฟ้ามอร์โฟ ขอบรุ้ง · ใส่แล้วตัวลอย ร่อนไปมา'},
 wastral:{n:'ปีกผลึกดารา',k:'eq',sl:'eye',ic:'pwing',ev:'wa',c:'#8aa8ff',int:2,matkP:2,cs:0,w:20,s:5000,uq:1,d:'ผลึกดาราลอยเป็นปีก · ใส่แล้วตัวลอย ร่อนไปมา'},
 wphoenix:{n:'ปีกฟีนิกซ์',k:'eq',sl:'eye',ic:'pwing',ev:'wp',c:'#ff8a2a',str:1,agi:1,vit:1,int:1,dex:1,luk:1,cs:0,w:20,s:8000,uq:1,d:'ปีกเปลวไฟ · ใส่แล้วตัวลอย ร่อนไปมา'},
 wprism:{n:'ปีกปริซึม',k:'eq',sl:'eye',ic:'pwing',ev:'wr',c:'#ff9ad8',str:2,agi:2,vit:2,int:2,dex:2,luk:2,flee:5,cs:0,w:20,s:12000,uq:1,d:'ปีกขนนกหกสีจากเศษปริซึม · ใส่แล้วตัวลอย ร่อนไปมา'}});
const UQT={};let UREF=null;
{for(const T of MT)if(T.mini&&(!UREF||T.lv>UREF.lv))UREF=T;UREF=UREF||MT[0];const R0=UREF,base=[];
 for(let i=0;i<MT.length;i++){const T=MT[i];if(!T.d||T.boss||T.mini||T.minion||T.wb||T.pvp||T.raid)continue;base.push(i)}
 for(const i of base){const b=MT[i],u=MT.length,card=(b.dr||[]).map(e=>e[0]).find(id=>IT[id]&&IT[id].k==='card'&&!IT[id].ec);let pc='';
  if(card){pc='pc_'+card;if(!IT[pc]){const C=IT[card],P={};for(const k in C){const v=C[k];P[k]=typeof v==='number'&&!['w','s','b','lv'].includes(k)?Math.round(v*1.5):v}
   Object.assign(P,{n:C.n+' ✦ปริซึม',atkP:(P.atkP||0)+3,matkP:(P.matkP||0)+3,prism:1,s:1,nt:1,d:(C.d||'')+' · ร่างปริซึม: ผลแรงขึ้น ×1.5 และ ATK/MATK +3% · ผูกกับตัวละคร'});IT[pc]=P}}
  MT.push(Object.assign({},b,{n:b.n+'สายรุ้ง',lv:R0.lv,hp:R0.hp,atk:Math.round(R0.atk*.9),exp:R0.exp,jx:R0.jx,r:Math.round(b.r*1.6),h:Math.round((b.h||40)*1.75),sc:(b.sc||1)*1.75,ag:0,as:0,cs:0,cr:10,minion:1,un:1,ub:i,pc,
   dr:[['pshard',1],...(pc?[[pc,.03]]:[]),['uprism',.0025],['ucloak',.0025],['uglass',.0025],['uegg',.0025]]}));
  MT.push(Object.assign({},b,{n:b.n+'บริวารรุ้ง',lv:Math.max(b.lv,R0.lv-8),hp:Math.round(R0.hp*.1),atk:Math.round(R0.atk*.5),exp:Math.round(R0.exp*.08),jx:Math.round(R0.jx*.08),ag:0,as:0,cs:0,minion:1,umn:1,ub:i,dr:[['pshard',.3]]}));
  UQT[i]=[u,u+1]}}
