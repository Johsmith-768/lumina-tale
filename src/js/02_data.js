/* ---------- data ---------- */
const CLS={
 nv:{n:'มือใหม่',hp:.9,sp:.8,rng:55},
 sw:{n:'นักดาบ',hp:1.6,sp:.7,rng:58,d:'ตีแรง ถึก ระเบิดไฟรอบตัว'},
 mg:{n:'นักเวท',hp:.9,sp:1.7,rng:55,d:'เวทธาตุ ระยะไกล วงกว้าง'},
 ar:{n:'นักธนู',hp:1.1,sp:1,rng:58,d:'ยิงไกล ตีไว ฝนธนู'},
 ac:{n:'พระ',hp:1.25,sp:1.4,rng:58,d:'ฮีล บัฟทั้งปาร์ตี้'},
 kn:{n:'อัศวิน',hp:2,sp:.8,rng:60,d:'แนวหน้า ถึกที่สุด ตีหมู่',base:'sw'},
 wz:{n:'วิซาร์ด',hp:1,sp:2.1,rng:55,d:'เวทวงกว้าง แช่แข็งมอน',base:'mg'},
 ht:{n:'ฮันเตอร์',hp:1.3,sp:1.2,rng:58,d:'เหยี่ยวคู่ใจ กับดัก',base:'ar'},
 pr:{n:'พรีสต์',hp:1.5,sp:1.8,rng:58,d:'ชุบชีวิต เขตศักดิ์สิทธิ์',base:'ac'}};
Object.assign(CLS,{rk:{n:'จอมอัศวิน',hp:2.4,sp:.95,rng:62,d:'พลังดารา ทะลวงหอกร้อยเล่ม ระเบิดเพลิงรอบตัว',base:'sw',prev:'kn',t3:1},
 wl:{n:'ปราชญ์วิญญาณ',hp:1.15,sp:2.4,rng:55,d:'เวทต้องห้าม หินเพลิงถล่มวงกว้าง',base:'mg',prev:'wz',t3:1},
 rg:{n:'พรานพายุ',hp:1.45,sp:1.3,rng:58,d:'นักล่าแม่นยำ พายุลูกธนู',base:'ar',prev:'ht',t3:1},
 ab:{n:'นักบุญรุ่งอรุณ',hp:1.65,sp:2.05,rng:58,d:'แสงศักดิ์สิทธิ์ ฮีลแรงที่สุดในเกม',base:'ac',prev:'pr',t3:1}});
Object.assign(CLS,{th:{n:'โจร',hp:1.15,sp:.9,rng:55,d:'ตีไว หลบเก่ง ขโมยของ ซ่อนตัว ใช้พิษ'},
 as:{n:'นักฆ่า',hp:1.45,sp:1,rng:58,d:'คาทาร์ คริรุนแรง ฟันพริบตา',base:'th'},
 ro:{n:'นักเลงเงา',hp:1.5,sp:1.1,rng:58,d:'ขโมยของ ก๊อปสกิลเพื่อน ใช้มีดหรือธนู',base:'th'},
 gx:{n:'เพชฌฆาตเงา',hp:1.75,sp:1.2,rng:58,d:'นักฆ่าเงา ฟันกากบาท วาร์ปหลังเป้า',base:'th',prev:'as',t3:1},
 sc:{n:'จอมโจรมายา',hp:1.8,sp:1.3,rng:58,d:'ก๊อปได้ทุกสกิลรวมขั้นสาม ขว้างมีดเงา',base:'th',prev:'ro',t3:1}});
Object.assign(CLS,{mc:{n:'พ่อค้า',hp:1.4,sp:.9,rng:58,d:'ต่อราคา ขายแพง แบกเยอะ ทุบด้วยเงิน'},
 bs:{n:'ช่างตีเหล็ก',hp:1.75,sp:1,rng:58,d:'ตีบวกเก่ง บัฟโจมตีไว ทุบพื้นตรึงมอน',base:'mc'},
 mt:{n:'วิศวกรกลเกราะ',hp:2,sp:1.1,rng:60,d:'จักรกลยักษ์ ปืนใหญ่แขน พายุขวาน พ่นไฟ',base:'mc',prev:'bs',t3:1}});
const NEXT={sw:'kn',mg:'wz',ar:'ht',ac:'pr',kn:'rk',wz:'wl',ht:'rg',pr:'ab',th:['as','ro'],as:'gx',ro:'sc',mc:'bs',bs:'mt'},isThird=c=>!!(CLS[c]&&CLS[c].t3),maxLv=p=>isThird(p.c)?120:99,isSecond=c=>!!(CLS[c]&&CLS[c].base),baseOf=c=>CLS[c]&&CLS[c].base||c;
const PAL={mc:{b:'#c88a3a',b2:'#7a4a1a',tr:'#e8c45a'},bs:{b:'#6a4a2a',b2:'#3a2412',tr:'#ff8a3a'},mt:{b:'#4a5a6a',b2:'#22303a',tr:'#ffb43a'},nv:{b:'#b4875a',b2:'#7a5a3a',tr:'#e8d2a6'},sw:{b:'#4d78c8',b2:'#2f4f8f',tr:'#e2c35a'},mg:{b:'#6b3fa6',b2:'#3f2168',tr:'#f0c94a'},ar:{b:'#3d8b4f',b2:'#25603a',tr:'#c79b5a'},ac:{b:'#f4f1ea',b2:'#cfc7b6',tr:'#c8343a'},kn:{b:'#3a4a6a',b2:'#22304a',tr:'#d8b44a'},wz:{b:'#2a3a8a',b2:'#171f52',tr:'#f2c33a'},ht:{b:'#5a6a3a',b2:'#3a4622',tr:'#c8343a'},rk:{b:'#5a2030',b2:'#2a0f18',tr:'#e8c060'},th:{b:'#4a5a4a',b2:'#2a3328',tr:'#c8a040'},as:{b:'#3a2a4a',b2:'#1a1226',tr:'#c8343a'},ro:{b:'#6a3a2a',b2:'#3a1e14',tr:'#d8b44a'},gx:{b:'#2a1a3a',b2:'#120a1e',tr:'#9a5aff'},sc:{b:'#26262e',b2:'#0e0e12',tr:'#c8343a'},wl:{b:'#4a1a6a',b2:'#1e0a30',tr:'#ff6ad5'},rg:{b:'#2f5a3f',b2:'#1a3324',tr:'#f2ead2'},ab:{b:'#fbf8f0',b2:'#7a2a8a',tr:'#ffd84a'},pr:{b:'#f6f2e8',b2:'#2f4f8f',tr:'#d8b44a'}};
const HAIR=['#3a2a20','#c86b2a','#e6c15a','#2c3a6e','#7a2e3a','#2e6b4a','#d9d9e8','#e88ab0'];
const SV=(v,l)=>typeof v==='function'?v(l):(v||0);
const dur=l=>40000+20000*l;
const SKL={
 rkm:{n:'ชำนาญดารา',j:'rk',max:10,pas:1,d:l=>`ATK +${6*l} · MaxHP +${2*l}%`},
 ib:{n:'ระเบิดอัคคี',j:'rk',max:10,sp:l=>30+4*l,tg:'self',acd:1600,d:l=>`ระเบิดเพลิงรอบตัวรัศมีกว้าง ${500+80*l}%`},
 hsp:{n:'หอกร้อยแทง',j:'rk',max:10,sp:l=>40+3*l,tg:'mob',cast:300,acd:900,d:l=>`แทงหอกรัว ${900+120*l}% ใส่เป้าเดียว`},
 wlm:{n:'ชำนาญวิญญาณ',j:'wl',max:10,pas:1,d:l=>`MATK +${3*l}%`},
 crk:{n:'หินเพลิงโลกันตร์',j:'wl',max:10,sp:l=>50+5*l,tg:'mob',rng:330,cast:l=>1600-50*l,acd:1500,d:l=>`หินเพลิงยักษ์ถล่ม ${300+50*l}% วงกว้างมาก`},
 sxp:{n:'วิญญาณแตกกระจาย',j:'wl',max:10,sp:l=>28+4*l,tg:'mob',rng:330,cast:600,acd:1000,d:l=>`พลังวิญญาณระเบิด ${260+34*l}% รอบเป้า`},
 rgm:{n:'ชำนาญพรานพายุ',j:'rg',max:10,pas:1,d:l=>`ATK +${5*l} · HIT +${2*l}`},
 aim:{n:'ศรเล็งตาย',j:'rg',max:10,sp:l=>30+3*l,tg:'mob',cast:400,acd:600,d:l=>`ยิงเจาะจุดตาย ${600+80*l}% (มอนติดกับดักโดนแรงขึ้น 50%)`},
 ars:{n:'พายุศร',j:'rg',max:10,sp:l=>40+4*l,tg:'mob',acd:1200,d:l=>`พายุลูกธนู ${300+50*l}% วงกว้าง`},
 abm:{n:'บทสวดรุ่งอรุณ',j:'ab',max:10,pas:1,d:l=>`MATK +${3*l}% · DEF +${2*l}`},
 adr:{n:'แสงพิพากษา',j:'ab',max:10,sp:l=>30+4*l,tg:'mob',rng:330,cast:600,acd:800,d:l=>`แสงศักดิ์สิทธิ์ ${400+60*l}% ธาตุแสง`},
 hh:{n:'ฮีลสวรรค์',j:'ab',max:10,sp:l=>60+6*l,tg:'party',acd:1500,req:{abm:1},d:l=>`ฮีลใหญ่ทั้งปาร์ตี้ แรงกว่า ฮีล ${150+30*l}%`},
 dbl:{n:'ตีสองครั้ง',j:'th',max:10,pas:1,d:l=>`ถือมีดสั้นตีปกติมีโอกาส ${5*l}% ตี 2 ครั้ง`},
 idg:{n:'หลบไว',j:'th',max:10,pas:1,d:l=>`FLEE +${3*l}`},
 stl:{n:'ขโมยของ',j:'th',max:10,sp:10,tg:'mob',acd:600,d:l=>`ขโมยของจากมอน โอกาส ${10+4*l}% + ส่วนต่าง DEX (ตัวละครหนึ่งตัวขโมยได้ครั้งเดียว บอสขโมยไม่ได้)`},
 hide:{n:'ซ่อนกาย',j:'th',max:10,sp:10,tg:'self',acd:1000,req:{stl:2},d:l=>`ซ่อนตัว ${10+3*l} วิ มอนเลิกไล่ (ตีหรือใช้สกิลจะหลุดซ่อน · กดซ้ำเพื่อเลิกซ่อน)`},
 env:{n:'แทงพิษ',j:'th',max:10,sp:12,tg:'mob',acd:400,d:l=>`แทงพิษ ${100+15*l}% แล้วติดพิษ ${3+l} วิ (เสีย HP ทุกวินาที ใช้กับบอสได้)`},
 ktm:{n:'ชำนาญคาทาร์',j:'as',max:10,pas:1,d:l=>`ATK +${3*l} เมื่อใช้คาทาร์ (คาทาร์ติดคริ 2 เท่าอยู่แล้ว)`},
 snb:{n:'ฟันพริบตา',j:'as',max:10,sp:l=>14+2*l,tg:'mob',acd:800,req:{ktm:4},d:l=>`ฟันรัว 8 ครั้ง รวม ${500+70*l}% (ต้องใช้คาทาร์)`},
 grm:{n:'เขี้ยวเงา',j:'as',max:10,sp:l=>3+l,tg:'mob',rng:220,acd:600,req:{hide:2},d:l=>`แทงจากเงา ${150+30*l}% รอบเป้า ใช้ตอนซ่อนตัวได้โดยไม่หลุดซ่อน (ต้องใช้คาทาร์)`},
 epo:{n:'อาบยาพิษ',j:'as',max:10,sp:20,tg:'self',acd:800,req:{env:1},d:l=>`${30+10*l} วิ ตีปกติทำให้มอนติดพิษ`},
 gank:{n:'มือไว',j:'ro',max:10,pas:1,req:{stl:1},d:l=>`ตีปกติมีโอกาส ${l*1.5}% ขโมยของอัตโนมัติ`},
 bst:{n:'แทงลับหลัง',j:'ro',max:10,sp:16,tg:'mob',acd:500,d:l=>`แทงข้างหลัง ${700+60*l}% (ซ่อนตัวอยู่แรงขึ้น 30%)`},
 raid:{n:'จู่โจมเงา',j:'ro',max:10,sp:20,tg:'self',acd:1200,req:{hide:1},d:l=>`โผล่จากเงาฟันรอบตัว ${300+40*l}% (ต้องซ่อนตัวอยู่)`},
 plag:{n:'ลอกเลียนวิชา',j:'ro',max:10,pas:1,d:l=>`ก๊อปสกิลโจมตีที่เพื่อนใช้ใกล้ ๆ ไว้ใช้เอง 1 สกิล (เลเวลสูงสุด ${l})`},
 gxm:{n:'ชำนาญพิษ',j:'gx',max:10,pas:1,d:l=>`ATK +${5*l} · CRIT +${l}`},
 cxi:{n:'กากบาทพิฆาต',j:'gx',max:10,sp:l=>40+3*l,tg:'mob',cast:400,acd:1000,d:l=>`ฟันกากบาท 7 ครั้ง รวม ${900+120*l}%`},
 rct:{n:'ใบมีดหมุน',j:'gx',max:10,sp:l=>12+l,tg:'self',acd:600,d:l=>`หมุนฟันรอบตัว ${300+50*l}%`},
 dil:{n:'มายาเงา',j:'gx',max:10,sp:30,tg:'mob',rng:420,acd:2000,d:l=>`วาร์ปไปหลังเป้าแล้วฟัน ${400+50*l}%`},
 rpd:{n:'สะท้อนวิชา',j:'sc',max:10,pas:1,d:l=>`ก๊อปได้ทุกสกิลโจมตีรวมขั้นสาม (เลเวลสูงสุด ${l} · สกิลขั้นสามสูงสุด Lv5 แรง 70%) · ATK +${4*l}`},
 tsh:{n:'ยิงสามทิศ',j:'sc',max:10,sp:l=>25+2*l,tg:'mob',rng:330,cast:300,acd:700,d:l=>`ขว้างมีดเงา 3 เล่ม รวม ${900+120*l}% จากระยะไกล`},
 fmn:{n:'เงามรณะ',j:'sc',max:10,sp:l=>28+3*l,tg:'mob',acd:1200,d:l=>`ฟันวงกว้างรอบเป้า ${350+50*l}%`},
 basic:{n:'ทักษะพื้นฐาน',j:'nv',max:9,pas:1,d:l=>'Lv2 ใช้อีโมต · Lv3 นั่งพัก · Lv9 เปลี่ยนอาชีพได้'},
 aid:{n:'ปฐมพยาบาล',j:'nv',max:1,free:1,sp:3,tg:'self',d:()=>'ฟื้น HP 5 (สกิลติดตัว)'},
 swm:{n:'ชำนาญดาบ',j:'sw',max:10,pas:1,d:l=>`ATK +${4*l}`},
 hpr:{n:'ฟื้นพลังชีวิต',j:'sw',max:10,pas:1,d:l=>`ฟื้น HP +${(l*.6).toFixed(1)}/วิ`},
 bash:{n:'ฟาดแรง',j:'sw',max:10,sp:l=>l<6?8:15,tg:'mob',d:l=>`ฟันแรง ${100+30*l}%`},
 prov:{n:'ยั่วยุ',j:'sw',max:10,sp:l=>3+l,tg:'mob',rng:260,acd:300,d:l=>`ยั่วมอน มันจะรับดาเมจจากเรา +${5+3*l}%`},
 mag:{n:'ดาบระเบิดเพลิง',j:'sw',max:10,sp:30,tg:'self',req:{bash:5},acd:1500,d:l=>`ระเบิดไฟรอบตัว ${100+20*l}%`},
 end:{n:'อดทน',j:'sw',max:10,sp:10,tg:'self',req:{prov:5},d:l=>`DEF +${l*2} นาน ${10+3*l} วิ`},
 spr:{n:'ฟื้นพลังเวท',j:'mg',max:10,pas:1,d:l=>`ฟื้น SP +${(l*.35).toFixed(1)}/วิ`},
 fb:{n:'ศรเพลิง',j:'mg',max:10,sp:l=>10+2*l,tg:'mob',rng:330,cast:l=>350+130*l,acd:700,d:l=>`ลูกไฟ ${l} ลูก ลูกละ MATK 100%`},
 cb:{n:'ศรน้ำแข็ง',j:'mg',max:10,sp:l=>10+2*l,tg:'mob',rng:330,cast:l=>350+130*l,acd:700,d:l=>`น้ำแข็ง ${l} ลูก ลูกละ MATK 100%`},
 lb:{n:'ศรสายฟ้า',j:'mg',max:10,sp:l=>10+2*l,tg:'mob',rng:330,cast:l=>350+130*l,acd:700,d:l=>`สายฟ้า ${l} ลูก ลูกละ MATK 100%`},
 nb:{n:'ระเบิดวิญญาณ',j:'mg',max:10,sp:l=>9+l,tg:'mob',rng:330,cast:450,acd:600,d:l=>`พลังจิตแตกกระจาย ${70+10*l}% รอบเป้า`},
 fball:{n:'บอลเพลิง',j:'mg',max:10,sp:25,tg:'mob',rng:330,cast:1100,acd:900,req:{fb:4},d:l=>`ระเบิดไฟวงกว้าง ${100+15*l}%`},
 ts:{n:'พายุฟ้าคะนอง',j:'mg',max:10,sp:l=>24+5*l,tg:'mob',rng:330,cast:l=>500+150*l,acd:1500,req:{lb:4},d:l=>`ฟ้าผ่าต่อเนื่อง ${l} ครั้ง ครั้งละ 80% วงกว้าง`},
 owl:{n:"ตานกฮูก",j:'ar',max:10,pas:1,d:l=>`DEX +${l}`},
 vul:{n:"สายตาแร้ง",j:'ar',max:10,pas:1,req:{owl:3},d:l=>`ระยะยิง +${15*l} · HIT +${l}`},
 ds:{n:'ยิงคู่',j:'ar',max:10,sp:12,tg:'mob',acd:400,d:l=>`ยิง 2 ดอก ดอกละ ${100+10*l}%`},
 as:{n:'ฝนธนู',j:'ar',max:10,sp:15,tg:'mob',acd:900,req:{ds:5},d:l=>`ฝนธนูวงกว้าง ${80+5*l}%`},
 ic:{n:'สมาธิพราน',j:'ar',max:10,sp:l=>20+5*l,tg:'self',req:{vul:1},d:l=>`AGI/DEX +${l+2} นาน ${dur(l)/1000} วิ`},
 dp:{n:'พรคุ้มกัน',j:'ac',max:10,pas:1,d:l=>`DEF +${l}`},
 db:{n:'ปราบมาร',j:'ac',max:10,pas:1,req:{dp:3},d:l=>`ATK +${3*l} · ตีอันเดด/ปีศาจแรงขึ้น ${3*l}%`},
 heal:{n:'ฮีล',j:'ac',max:10,sp:l=>10+3*l,tg:'party',rng:340,acd:500,d:l=>`ฟื้น HP ${me?Math.max(12,Math.floor((me.lv+der(me).s.int)/8)*(4+8*l)):'?'} ให้ตัวเองและปาร์ตี้ใกล้ ๆ · ถ้าเล็งอันเดดอยู่ ยิงแสงใส่ 150% ของค่าฮีล · อันเดดรอบตัวโดนครึ่งหนึ่ง`},
 hl:{n:'แสงศักดิ์สิทธิ์',j:'ac',max:5,sp:l=>12+3*l,tg:'mob',rng:300,cast:l=>1300-100*l,acd:700,d:l=>`ยิงแสงศักดิ์สิทธิ์ ${50+15*l}% MATK ธาตุแสง · อันเดดโดน ×2`},
 inca:{n:'พรวายุ',j:'ac',max:10,sp:l=>15+3*l,tg:'party',req:{heal:3},acd:800,d:l=>`AGI +${l+2} ทั้งปาร์ตี้ ${dur(l)/1000} วิ`},
 bless:{n:'อวยพร',j:'ac',max:10,sp:l=>24+4*l,tg:'party',req:{dp:5},acd:800,d:l=>`STR/INT/DEX +${l} ทั้งปาร์ตี้ ${dur(l)/1000} วิ`},
 ang:{n:'พรเทวา',j:'ac',max:10,sp:l=>20+3*l,tg:'party',req:{dp:3},acd:800,d:l=>`DEF +${l*2} ทั้งปาร์ตี้ ${30*l} วิ`},
 kmast:{n:'ชำนาญอัศวิน',j:'kn',max:10,pas:1,d:l=>`MaxHP +${2*l}%`},
 thq:{n:'เร่งดาบ',j:'kn',max:10,sp:l=>10+4*l,tg:'self',acd:500,d:l=>`ตีเร็วขึ้น 30% นาน ${30*l} วิ (ถือดาบ)`},
 pierce:{n:'แทงทะลวง',j:'kn',max:10,sp:7,tg:'mob',acd:300,d:l=>`แทง ${100+10*l}% · ตัวเล็ก 1 ครั้ง กลาง 2 ใหญ่ 3`},
 bb:{n:'ฟาดกวาดลาน',j:'kn',max:10,sp:l=>12+l,tg:'mob',acd:700,req:{bash:5,mag:3},d:l=>`ฟาดกระเด็นใส่กลุ่ม 2 ครั้ง ครั้งละ ${100+40*l}%`},
 sg:{n:'พายุหิมะ',j:'wz',max:10,sp:l=>70+5*l,tg:'mob',rng:330,cast:l=>1600+200*l,acd:2000,d:l=>`พายุน้ำแข็งค้างบนพื้น 2 วิ 3 ระลอก ระลอกละ ${100+40*l}% · แช่แข็ง ${30+3*l}%`},
 ms:{n:'ฝนอุกกาบาต',j:'wz',max:10,sp:l=>20+4*l,tg:'mob',rng:330,cast:l=>1500+100*l,acd:2000,req:{fball:5},d:l=>`อุกกาบาต ${Math.ceil(l/2)+1} ลูกตกกระจายในวง ลูกละ 150% ไฟ`},
 lov:{n:'อสนีถล่มฟ้า',j:'wz',max:10,sp:l=>60+4*l,tg:'mob',rng:330,cast:l=>2500+200*l,acd:2000,req:{ts:5},d:l=>`สายฟ้าถล่มต่อเนื่อง 4 ครั้ง ครั้งละ ${100+30*l}% วงกว้าง`},
 jt:{n:'ลูกบอลอสนี',j:'wz',max:10,sp:l=>17+3*l,tg:'mob',rng:330,cast:l=>500+200*l,acd:300,req:{lb:3},d:l=>`ลูกบอลสายฟ้า ${l+2} ครั้ง ครั้งละ MATK 100%`},
 bbane:{n:'ปราบสัตว์',j:'ht',max:10,pas:1,d:l=>`ATK +${4*l}`},
 blitz:{n:'เหยี่ยวจู่โจม',j:'ht',max:5,sp:l=>7+3*l,tg:'mob',rng:330,acd:1000,d:l=>`ปล่อยเหยี่ยวจู่โจม ${l} ครั้ง รอบเป้า (ตาม DEX/INT ไม่สนธาตุและเกราะ) · ยิงธนูปกติมีโอกาส LUK÷3 % ให้เหยี่ยวพุ่งเอง (Auto Blitz)`},
 snare:{n:'กับดักบ่วง',j:'ht',max:5,sp:12,tg:'mob',rng:300,acd:800,d:l=>`ดักขามอนให้เดินไม่ได้ ${4+l} วิ`},
 clay:{n:'กับดักระเบิด',j:'ht',max:5,sp:15,tg:'mob',rng:300,acd:1000,req:{snare:1},d:l=>`ระเบิดไฟวงกว้าง (ตาม DEX/INT)`},
 kyrie:{n:'โล่ศรัทธา',j:'pr',max:10,sp:l=>20+l,tg:'party',acd:1500,d:l=>`โล่กันดาเมจ ${10+2*l}% ของ MaxHP ทั้งปาร์ตี้`},
 impo:{n:'หัตถ์ประทานพลัง',j:'pr',max:5,sp:l=>10+3*l,tg:'party',acd:1000,d:l=>`ATK +${5*l} ทั้งปาร์ตี้ 60 วิ`},
 sanct:{n:'เขตศักดิ์สิทธิ์',j:'pr',max:10,sp:l=>12+3*l,tg:'self',cast:5000,acd:1000,req:{heal:1},d:l=>`เขตศักดิ์สิทธิ์ ${3+l} วิ ฟื้น HP ${60+40*l}/วิ ให้ทุกคนในเขต · อันเดดโดนครึ่งหนึ่ง`},
 magnus:{n:'วงแหวนชำระบาป',j:'pr',max:10,sp:l=>40+2*l,tg:'mob',rng:330,cast:l=>3000-100*l,acd:2000,req:{sanct:3},d:l=>`แสงศักดิ์สิทธิ์ 3 ครั้ง ครั้งละ ${100+30*l}% · อันเดดโดนสองเท่า`},
 resu:{n:'ชุบชีวิต',j:'pr',max:4,sp:60,tg:'party',cast:l=>8000-1500*l,acd:1000,d:l=>`ชุบชีวิตเพื่อนที่หมดสติใกล้ ๆ ฟื้น HP ${[10,30,50,80][l-1]}%`}};
const BUFN={epo:'อาบยาพิษ',agi:'AGI',bless:'อวยพร',ang:'พรเทวา',end:'อดทน',ic:'Concentration',thq:'Quicken',impo:'Impositio',kyrie:'Kyrie'};
const EMO={'/hi':'สวัสดี','/gg':'GG','/heh':'ฮะฮะ','/ok':'OK','/!':'!','/?':'?','/lv':'♥','/thx':'ขอบคุณ','/sry':'ขอโทษ','/hmm':'…','/omg':'โอ้!'};
const RCN={formless:'ไร้รูปร่าง',undead:'อันเดด',brute:'สัตว์',plant:'พืช',insect:'แมลง',fish:'ปลา',demon:'ปีศาจ',demihuman:'มนุษย์',angel:'เทวดา',dragon:'มังกร'};
const EL={n:'ไม่มีธาตุ',w:'ธาตุน้ำ',e:'ธาตุดิน',f:'ธาตุไฟ',a:'ธาตุลม',h:'ธาตุศักดิ์สิทธิ์',u:'ธาตุอันเดด'},SZ={s:'ตัวเล็ก',m:'ตัวกลาง',l:'ตัวใหญ่'};
/* attack element -> defending element multiplier (water>fire>earth>wind>water) */
const ELT={f:{e:1.5,w:.5,f:.25,u:1.25},w:{f:1.5,a:.5,w:.25},e:{a:1.5,f:.5,e:.25},a:{w:1.5,e:.5,a:.25},h:{u:2}};
const elemK=(a,d)=>(ELT[a]&&ELT[a][d])||1;
const WSZ={katar:{s:.75,m:1,l:.75},none:{s:1,m:1,l:1},dagger:{s:1,m:.75,l:.5},sword:{s:.75,m:1,l:.75},staff:{s:1,m:1,l:1},bow:{s:1,m:1,l:.75},mace:{s:.75,m:1,l:1}};
const WTN={katar:'คาทาร์',dagger:'มีด: แรงกับตัวเล็ก',sword:'ดาบ: แรงกับตัวกลาง',staff:'ไม้เท้า',bow:'ธนู: ยิงไกล',mace:'กระบอง: แรงกับตัวกลาง/ใหญ่'};
const MT=[
 {n:'กลูป',lv:1,hp:50,atk:6,exp:15,jx:12,sp:40,ag:0,d:'slime',r:16,el:'w',sz:'s',dr:[['jel',.7],['red',.12],['sandal',.012],['ribbon',.008],['c_gloop',.005]]},
 {n:'เห็ดพิษ',lv:4,hp:120,atk:12,exp:38,jx:30,sp:38,ag:0,d:'shroom',r:16,el:'e',sz:'s',dr:[['spore',.6],['red',.15],['fly',.06],['cap',.012],['bandana',.01],['c_shroom',.005]]},
 {n:'ผึ้งยักษ์',lv:8,hp:230,atk:20,exp:82,jx:64,sp:80,ag:1,d:'bee',r:16,el:'a',sz:'s',dr:[['sting',.55],['fly',.12],['orange',.08],['hood',.015],['clip',.008],['c_bee',.005]]},
 {n:'หมาป่าเพลิง',lv:13,hp:470,atk:34,exp:185,jx:150,sp:95,ag:1,d:'wolf',r:20,el:'f',sz:'m',dr:[['fang',.55],['orange',.12],['boots',.012],['chainm',.008],['blade',.006],['wand',.006],['cbow',.006],['chain',.006],['muffler',.008],['c_wolf',.005]]},
 {n:'ราชาโกเลม',lv:25,hp:5200,atk:88,exp:3200,jx:2600,sp:55,ag:1,d:'golem',r:38,boss:1,el:'e',sz:'l',dr:[['core',1],['blue',1],['flame',.25],['tiara',.25],['ring',.3],['rosary',.3],['muffler',.5],['c_golem',.1]]}];
MT[4].mvp=[['blue',1],['c_golem',.1],['tiara',.3],['flame',.3],['ring',.3]];MT[4].h=128;MT[2].h=44;
MT.push(
 {n:'ภูตต้นไม้',lv:15,hp:700,atk:40,exp:260,jx:210,sp:35,ag:0,d:'ent',r:22,h:66,el:'e',sz:'m',dr:[['wood',.6],['orange',.1],['adv',.02],['mantle',.01],['c_ent',.005]]},
 {n:'ผีเสื้อพิษ',lv:14,hp:420,atk:36,exp:220,jx:180,sp:85,ag:1,d:'moth',r:16,h:56,el:'a',sz:'s',dr:[['c_mmoth',.003],['dust',.6],['blue',.04],['bracelet',.01],['c_moth',.005]]},
 {n:'หมีป่า',lv:20,hp:1300,atk:62,exp:480,jx:390,sp:70,ag:1,d:'bear',r:26,h:58,el:'n',sz:'l',dr:[['pelt',.55],['orange',.15],['helm',.01],['saber',.006],['gbow',.006],['c_bear',.005],['larmor',0.008],['bcape',0.008]]},
 {n:'แมงป่องเพลิง',lv:19,hp:900,atk:55,exp:400,jx:320,sp:80,ag:1,d:'scorp',r:18,h:40,el:'f',sz:'s',dr:[['tail',.55],['orange',.12],['cmantle',.012],['c_scorp',.005],['sdag',0.008]]},
 {n:'หนอนทรายยักษ์',lv:25,hp:2200,atk:80,exp:800,jx:640,sp:45,ag:1,d:'worm',r:28,h:84,el:'e',sz:'l',dr:[['scale',.5],['orange',.2],['gstaff',.006],['helm',.01],['c_worm',.005],['hammer',0.006],['larmor',0.006]]},
 {n:'ภูตลมทะเลทราย',lv:22,hp:1100,atk:60,exp:560,jx:450,sp:90,ag:1,d:'wisp',dv:'swisp',r:18,h:50,el:'a',sz:'m',dr:[['wcry',.5],['blue',.06],['bracelet',.015],['c_wind',.005]]},
 {n:'ทหารโครงกระดูก',lv:27,hp:2000,atk:85,exp:900,jx:720,sp:70,ag:1,d:'skel',r:18,h:52,el:'u',sz:'m',dr:[['bone',.6],['orange',.15],['skull',.012],['smace',.006],['saber',.006],['c_skel',.005],['hammer',0.005],['lboots',0.006],['bring',0.004]]},
 {n:'ค้างคาวถ้ำ',lv:25,hp:1200,atk:70,exp:650,jx:520,sp:110,ag:1,d:'bat',r:14,h:52,el:'a',sz:'s',dr:[['bwing',.55],['blue',.05],['c_bat',.005],['sdag',0.006]]},
 {n:'วิญญาณหลงทาง',lv:31,hp:2600,atk:100,exp:1200,jx:960,sp:60,ag:1,d:'ghost',r:16,h:54,el:'u',sz:'s',dr:[['ecto',.5],['blue',.1],['mantle',.015],['gstaff',.008],['c_ghost',.005]]},
 {n:'ราชาโครงกระดูก',lv:42,hp:22000,atk:190,exp:15000,jx:12000,sp:60,ag:1,d:'sking',r:36,h:112,boss:1,el:'u',sz:'l',dr:[['kbone',1],['blue',1],['smace',.3],['gbow',.3],['saber',.3],['skull',.5],['c_skking',.1],['bring',0.03]],mvp:[['blue',1],['c_skking',.1],['gstaff',.3],['smace',.3],['helm',.3]]});

const ITJ=/*@json:data/items.json*/{};
const IT=Object.assign({},ITJ.basics);
Object.assign(IT,ITJ.drops_early);
MT.push(
 {n:'หมาป่าน้ำแข็ง',lv:42,hp:4200,atk:150,exp:2600,jx:2100,sp:100,ag:1,d:'iwolf',r:20,h:42,el:'w',sz:'m',dr:[['icefang',.55],['orange',.15],['fboots',.01],['frostblade',.004],['lbow',.004],['c_iwolf',.005]]},
 {n:'โกเลมน้ำแข็ง',lv:50,hp:9000,atk:210,exp:5200,jx:4200,sp:45,ag:1,d:'igolem',r:34,h:112,el:'w',sz:'l',dr:[['icecore',.5],['orange',.2],['fplate',.01],['tsword',.004],['c_igolem',.005]]},
 {n:'ภูตหิมะ',lv:46,hp:3600,atk:170,exp:3400,jx:2700,sp:90,ag:1,d:'snowsp',r:16,h:50,el:'w',sz:'s',dr:[['snowdust',.55],['blue',.08],['srobe',.01],['astaff',.004],['c_spirit',.005]]},
 {n:'อัศวินน้ำแข็ง',lv:55,hp:8000,atk:240,exp:6500,jx:5200,sp:70,ag:1,d:'fknight',r:18,h:56,el:'u',sz:'m',dr:[['frostplate',.5],['orange',.2],['scape',.01],['hmace',.004],['fplate',.006],['c_fknight',.005]]},
 {n:'ราชินีหิมะ',lv:65,hp:90000,atk:320,exp:60000,jx:48000,sp:55,ag:1,d:'squeen',r:36,h:148,boss:1,raid:1,el:'w',sz:'l',dr:[['qtear',1],['blue',1],['ftiara',.2],['qring',.2],['scape',.4],['frostblade',.25],['c_queen',.1]],mvp:[['blue',1],['c_queen',.1],['ftiara',.3],['qring',.3],['astaff',.2],['tsword',.2],['lbow',.2],['hmace',.2]]},
 {n:'เกล็ดน้ำแข็ง',lv:40,hp:2500,atk:120,exp:500,jx:400,sp:85,ag:1,d:'shard',r:16,h:52,el:'w',sz:'s',minion:1,dr:[['snowdust',.3],['c_shard',.02]]});
const VB=MT.length;MT.push(
 {n:'ซาลาแมนเดอร์',lv:70,hp:12000,atk:300,exp:9000,jx:7200,sp:90,ag:1,d:'salam',r:22,h:40,el:'f',sz:'m',dr:[['escale',.55],['orange',.25],['fcape',.006],['dboots',.006],['c_salam',.005]]},
 {n:'อิมป์เพลิง',lv:78,hp:10000,atk:340,exp:11000,jx:8800,sp:110,ag:1,d:'imp',r:16,h:62,el:'u',sz:'s',dr:[['impwing',.55],['blue',.1],['istaff',.004],['dring',.003],['c_imp',.005]]},
 {n:'โกเลมลาวา',lv:88,hp:30000,atk:420,exp:19000,jx:15000,sp:45,ag:1,d:'lgolem',r:34,h:96,el:'f',sz:'l',dr:[['lavarock',.5],['orange',.3],['darmor',.008],['lmace',.004],['c_lgolem',.005]]},
 {n:'มังกรเพลิงน้อย',lv:100,hp:38000,atk:520,exp:28000,jx:22000,sp:85,ag:1,d:'drake',r:30,h:78,el:'f',sz:'l',dr:[['dfang',.5],['orange',.3],['dsword',.004],['dbow',.004],['dhelm',.005],['c_drake',.005]]},
 {n:'ราชามังกรอัคนี',lv:115,hp:1500000,atk:760,exp:320000,jx:250000,sp:70,ag:1,d:'fdragon',r:46,h:136,boss:1,raid:1,el:'f',sz:'l',mn:VB+5,dr:[['dheart',1],['blue',1],['dcrown',.15],['dring',.3],['darmor',.4],['dsword',.25],['istaff',.25],['dbow',.25],['lmace',.25],['c_fdragon',.1]],mvp:[['blue',1],['c_fdragon',.1],['dcrown',.3],['dring',.3],['dhelm',.3]]},
 {n:'วิญญาณเปลวเพลิง',lv:95,hp:6000,atk:380,exp:1500,jx:1200,sp:100,ag:1,d:'imp',r:16,h:62,el:'f',sz:'s',minion:1,dr:[['impwing',.3],['c_imp',.02]]});
/* volcano rebalance: lava-zone regulars give 1.5x EXP and have 20% less HP so it out-earns the Ice Castle at 70+ */
for(let i=VB;i<VB+4;i++){const T=MT[i];T.exp=Math.round(T.exp*1.5);T.jx=Math.round(T.jx*1.5);T.hp=Math.round(T.hp*.8)}
{const mg=(d,o)=>{for(const T of MT)if(T.d===d)T.mg=o};mg('snowsp',{r:250,c:'#a8ecff',n:'Frost Bolt',m:1});mg('ghost',{r:240,c:'#c08cff',n:'Soul Strike',m:1});mg('imp',{r:260,c:'#ff7a2a',n:'บอลเพลิง',m:.95});mg('wisp',{r:240,c:'#e8f6ff',n:'Wind Blade',m:1})}
const TWB=MT.length;MT.push({n:'อัศวินผู้คุมหอคอย',lv:60,hp:60000,atk:270,exp:36000,jx:29000,sp:65,ag:1,d:'fknight',r:30,h:80,boss:1,raid:1,el:'w',sz:'l',dr:[['qtear',.6],['blue',1],['fplate',.15],['scape',.2],['frostblade',.1],['c_fknight',.06]],mvp:[['blue',1],['c_fknight',.1],['qring',.15],['ftiara',.15],['astaff',.1],['tsword',.1]]});
const SB=MT.length;MT.push(
 {n:'ภูตแสงดาว',lv:104,hp:26000,atk:480,exp:39000,jx:30000,sp:95,ag:1,d:'ghost',hue:170,r:16,h:54,el:'h',sz:'s',mg:{r:260,c:'#ffe08a',n:'Star Bolt',m:1},dr:[['stardust',.5],['blue',.12],['ststaff',.004],['stglass',.003],['stamulet',0.004]]},
 {n:'อัศวินดารา',lv:108,hp:52000,atk:600,exp:49500,jx:39000,sp:70,ag:1,d:'fknight',hue:60,r:18,h:56,el:'h',sz:'m',dr:[['tsword105',.004],['stardust',.5],['orange',.3],['stsword',.004],['starmor',.004],['stcape',.003],['c_stk',.005],['stshield',0.004]]},
 {n:'ค้างคาวราตรี',lv:106,hp:22000,atk:520,exp:34500,jx:27000,sp:130,ag:1,d:'bat',hue:220,r:14,h:52,el:'u',sz:'s',dr:[['stardust',.45],['fly',.1],['stdag',.004],['stboots',.004],['stkatar',.003]]},
 {n:'โกเลมอุกกาบาต',lv:112,hp:80000,atk:680,exp:69000,jx:54000,sp:45,ag:1,d:'lgolem',hue:225,r:34,h:96,el:'e',sz:'l',dr:[['tsword105',.004],['stardust',.55],['orange',.3],['stmace',.004],['stbow',.004],['starmor',.004],['stham',0.004]]},
 {n:'มังกรดาราอนันต์',lv:125,hp:2200000,atk:900,exp:520000,jx:400000,sp:70,ag:1,d:'fdragon',hue:235,r:46,h:136,boss:1,raid:1,el:'h',sz:'l',mn:0,dr:[['starcore',1],['blue',1],['stcrown',.15],['stsword',.25],['ststaff',.25],['stbow',.25],['stmace',.25],['stdag',.25],['stkatar',.25],['starmor',.4],['c_sdr',.1],['stham',0.03],['stamulet',0.03],['xh_bone',.08],['xs_bone',.08],['astcore',.2]],mvp:[['astcore',1],['blue',1],['c_sdr',.1],['stcrown',.3],['stglass',.3],['stcape',.3],['xh_bone',.15],['xs_bone',.15]]},
 {n:'ประกายดารา',lv:110,hp:9000,atk:520,exp:2000,jx:1600,sp:100,ag:1,d:'shard',hue:60,r:16,h:52,el:'h',sz:'s',minion:1,dr:[['stardust',.3]]});
MT[SB+4].mn=SB+5;
/* v0.9.41 ซากโรงงานจักรกลโบราณ (Ancient Clockwork Factory) · Lv 115–135 */
const RB0=MT.length;MT.push(
 {n:'ดรอนนักล่า',lv:115,hp:30000,atk:560,exp:52000,jx:40000,sp:120,ag:1,d:'rdrone',r:16,h:72,el:'a',sz:'s',rc0:'formless',mg:{r:280,c:'#ff4030',n:'Laser',m:0},dr:[['mpart',.45],['orange',.25],['blue',.04],['c_rdrone',.004]]},
 {n:'เพชฌฆาตไขลาน',lv:120,hp:62000,atk:720,exp:80000,jx:62000,sp:80,ag:1,d:'rsold',r:20,h:92,el:'n',sz:'m',rc0:'formless',dr:[['mpart',.55],['orange',.3],['blue',.05],['c_rsold',.004]]},
 {n:'แมงมุมปิดล้อม',lv:125,hp:72000,atk:780,exp:92000,jx:72000,sp:90,ag:1,d:'rspider',r:30,h:52,el:'n',sz:'l',rc0:'formless',mg:{r:250,c:'#ffa040',n:'Cannon',m:0},dr:[['mpart',.6],['orange',.3],['blue',.05],['c_rspider',.004]]},
 {n:'ยักษ์เหล็กหลอมลาวา',lv:130,hp:140000,atk:920,exp:132000,jx:102000,sp:45,ag:1,d:'rgolem',r:34,h:92,el:'f',sz:'l',rc0:'formless',dr:[['mpart',.8],['mpart',.4],['orange',.35],['blue',.06],['lcore',.004],['c_rgolem',.004]]},
 {n:'จอมจักรกลอัสตรา',lv:135,hp:3200000,atk:1050,exp:720000,jx:560000,sp:65,ag:1,d:'rboss',r:50,h:170,boss:1,raid:1,el:'n',sz:'l',rc0:'formless',mn:0,dr:[['mpart',1],['mpart',1],['mpart',1],['lcore',1],['blue',1],['orange',1],['astcore',.25],['c_astra',.1]],mvp:[['lcore',1],['mpart',1],['mpart',1],['blue',1]]},
 {n:'แกนปฏิกรณ์',lv:135,hp:90000,atk:1,exp:0,jx:0,sp:0,ag:0,d:'gcore',hue:30,r:22,h:52,minion:1,core:1,bmin:1,el:'n',sz:'s',rc0:'formless',dr:[]},
 {n:'ดรอนคุ้มกัน',lv:115,hp:30000,atk:520,exp:8000,jx:6000,sp:120,ag:1,d:'rdrone',r:16,h:72,el:'a',sz:'s',rc0:'formless',mg:{r:280,c:'#ff4030',n:'Laser',m:0},minion:1,bmin:1,dr:[]});

for(const T of MT){T.hp=Math.round(T.hp*1.2/10)*10;T.atk=Math.round(T.atk*1.15)}
{const RC={slime:'formless',shroom:'plant',bee:'insect',wolf:'brute',golem:'formless',ent:'plant',moth:'insect',bear:'brute',scorp:'insect',worm:'brute',wisp:'formless',skel:'undead',bat:'brute',ghost:'undead',sking:'undead',iwolf:'brute',igolem:'formless',snowsp:'formless',fknight:'undead',squeen:'demon',shard:'formless',salam:'brute',imp:'demon',lgolem:'formless',drake:'dragon',fdragon:'dragon'};
 const AS=['bee','wolf','iwolf','bat','skel','salam','scorp'],CS=['ghost','wisp','snowsp','imp','fknight','drake'];
 for(const T of MT){T.rc=T.rc0||RC[T.d]||'formless';if(AS.includes(T.d))T.as=1;if(CS.includes(T.d))T.cs=1}}
/* mini-bosses: a tougher leader of a local species, one per field map, no MVP but a race card */
{const CR={wolf:6,iwolf:8,bat:6,bee:5,scorp:6,salam:6,drake:6};const SA={bear:['stun',8],golem:['stun',6],igolem:['stun',6],lgolem:['stun',8],fknight:['stun',8],sking:['stun',10],scorp:['psn',15],shroom:['psn',10],moth:['psn',12],worm:['psn',10],snowsp:['frz',10],iwolf:['frz',8],squeen:['frz',25]};
 for(const T of MT){if(CR[T.d])T.cr=CR[T.d];if(T.boss)T.cr=10;if(SA[T.d])T.sa=SA[T.d]}}
let WBT=-1;const MINI={};{const mk=(map,d,n,card,cn,cd,rk)=>{const b=MT.find(T=>T.d===d&&!T.boss&&!T.minion);if(!b)return;const id=MT.length;
  MT.push(Object.assign({},b,{cr:10,n,lv:b.lv+5,hp:b.hp*8,atk:Math.round(b.atk*1.5),exp:b.exp*6,jx:b.jx*6,r:Math.round(b.r*1.35),h:Math.round((b.h||40)*1.35),sc:1.35,mini:1,as:1,dr:[[card,.05],['orange',1],...b.dr.filter(e=>IT[e[0]]&&IT[e[0]].k==='eq').map(e=>[e[0],Math.min(.3,e[1]*25)])]}));
  IT[card]={n:'การ์ด'+n,k:'card',for:'weapon',ic:'card',c:'#ffb454',['r_'+rk]:20,w:1,s:3000,d:`เสียบอาวุธ: ดาเมจกับมอนเผ่า${RCN[rk]} +20%`};MINI[map]={t:id}};
 mk('field','wolf','จ่าฝูงหมาป่าเพลิง','c_mwolf','',0,'insect');mk('forest','bear','ราชันย์หมีป่า','c_mbear','',0,'brute');mk('desert','worm','แม่หนอนทราย','c_mworm','',0,'undead');
 mk('dungeon','skel','ขุนพลโครงกระดูก','c_mskel','',0,'formless');mk('icecastle','iwolf','จ่าฝูงหมาป่าน้ำแข็ง','c_miwolf','',0,'dragon');mk('volcano','salam','ซาลาแมนเดอร์ยักษ์','c_msalam','',0,'demon')}
IT.c_shroom.r_plant=15;IT.c_shroom.d='เสียบอาวุธ: ATK +10 · ดาเมจกับเผ่าพืช +15%';IT.c_bear.r_brute=15;IT.c_bear.d='เสียบอาวุธ: ATK +20 · ดาเมจกับเผ่าสัตว์ +15%'; /* stats now carry job and round-number bonuses: monsters got 20% sturdier to match */
Object.assign(IT,ITJ.ice_castle);
Object.assign(IT,ITJ.guild);
Object.assign(IT,ITJ.gear_mid);
Object.assign(IT,ITJ.daggers);
{const dAdd=(d,id,c)=>{const T=MT.find(x=>x.d===d);if(T)T.dr.push([id,c])};dAdd('wolf','kris',.006);dAdd('skel','jur',.006);dAdd('snowsp','gladius',.004);dAdd('igolem','ikatar',.004);dAdd('drake','ddag',.004);dAdd('drake','dkatar',.004);dAdd('fdragon','ddag',.25);dAdd('fdragon','dkatar',.25)}
Object.assign(IT,ITJ.shields);
Object.assign(IT.c_ent,{for:'head',vit:2,hpP:0,res_stun:50,d:'เสียบหมวก: VIT +2, ต้านมึน 50%'});
Object.assign(IT.c_igolem,{for:'head',def:0,hpP:0,mdef:5,res_frz:50,d:'เสียบหมวก: MDEF +5, ต้านแช่แข็ง 50%'});
Object.assign(IT.c_moth,{res_psn:50,d:'เสียบผ้าคลุม: FLEE +10, ต้านพิษ 50%'});
Object.assign(IT.c_worm,{for:'shield',def:2,dr_brute:25,d:'เสียบโล่: DEF +2, ลดดาเมจจากเผ่าสัตว์ 25%'});
Object.assign(IT.c_drake,{for:'shield',szl:0,dr_dragon:30,d:'เสียบโล่: ลดดาเมจจากเผ่ามังกร 30%'});
Object.assign(IT.c_lgolem,{def:4,hpP:0,de_f:25,d:'เสียบเสื้อ: DEF +4, ลดดาเมจธาตุไฟ 25%'});
Object.assign(IT.c_ghost,{mdef:8,d:'เสียบผ้าคลุม: FLEE +12, MaxSP +30, MDEF +8'});
Object.assign(IT.c_spirit,{matkP:5,d:'เสียบรองเท้า: MaxSP +80, FLEE +5, MATK +5%'});
Object.assign(IT.c_gloop,{healP:10,d:'เสียบเสื้อ: MaxHP +100, LUK +1, ฮีลแรงขึ้น 10%'});
Object.assign(IT.c_skel,{dr_undead:0});
Object.assign(IT,ITJ.pets_smith);
for(const[mp,w]of[['field','w4dag'],['forest','w4mac'],['desert','w4bow'],['dungeon','w4swd'],['icecastle','w4stf'],['volcano','w4kat']]){const M=MINI[mp];if(M&&MT[M.t])MT[M.t].dr.push([w,.03],['smithc',.25])}
for(const T of MT)if(T.boss&&!T.minion)(T.dr||(T.dr=[])).push(['smithc',.5]);
Object.assign(IT.c_imp,{acF:5,d:'เสียบผ้าคลุม: FLEE +15 · ตีปกติมีโอกาส 5% ร่าย ศรเพลิง Lv3 เอง'});
Object.assign(IT.c_iwolf,{acC:5,d:'เสียบอาวุธ: ดาเมจกับมอนธาตุน้ำ +20% · ตีปกติ 5% ร่าย ศรน้ำแข็ง Lv3 เอง'});
Object.assign(IT.c_wind,{acL:5,d:'เสียบอาวุธ: อาวุธกลายเป็นธาตุลม · ตีปกติ 5% ร่าย ศรสายฟ้า Lv3 เอง'});
Object.assign(IT.c_bat,{ls:3,d:'เสียบเครื่องประดับ: AGI +3 · ดูดเลือด 3% ของดาเมจตีปกติ'});
Object.assign(IT.c_skking,{ls:4,d:'เสียบผ้าคลุม: ATK +10%, MATK +10% · ดูดเลือด 4% ของดาเมจตีปกติ'});
Object.assign(IT.c_ghost,{ks:8,d:'เสียบผ้าคลุม: FLEE +12, MaxSP +30 · ฆ่ามอนได้ SP +8'});
Object.assign(IT.c_ent,{kh:40,d:(IT.c_ent.d||'')+' · ฆ่ามอนได้ HP +40'});
Object.assign(IT.c_queen,{acN:8,d:'เสียบเสื้อ: MaxHP +20%, ATK +15%, MATK +15% · โดนตี 8% ร่าย Frost Nova แช่แข็งมอนรอบตัว'});
Object.assign(IT.c_fdragon,{acM:5,d:'เสียบเครื่องประดับ: ATK +20%, MATK +20% · ตีปกติ 5% ร่าย Meteor ใส่เป้าและรอบข้าง'});
for(const k of['mace','chain','lmace','w4mac','dagger','w4dag'])if(IT[k]&&IT[k].jobs&&!IT[k].jobs.split(' ').includes('mc'))IT[k].jobs+=' mc';
Object.assign(IT,ITJ.skins);
IT.wbox={n:'หีบบอสโลก',k:'use',ic:'box',c:'#c34cff',w:5,s:0,d:'เปิดสุ่มรับการ์ด ผลึกช่างตี ยา หรือเงิน'};
{const b=MT.find(T=>T.d==='drake'&&!T.mini&&!T.boss&&!T.minion);if(b){WBT=MT.length;MT.push(Object.assign({},b,{n:'มังกรโบราณจู่โจม',lv:70,hp:600000,atk:Math.round(b.atk*2.2),exp:b.exp*90,jx:b.jx*90,r:Math.round(b.r*1.6),h:Math.round((b.h||50)*2.3),sc:2.3,boss:1,raid:1,wb:1,mini:0,cr:8,dv:'ancient',dr:[['smithc',.5],['orange',1],['c_wbdrg',.05]],mvp:[['smithc',1],['c_wbdrg',.25],['wbox',1]]}))}}
for(const[f,id,a,b]of[[T=>T.wb,'sk_dragon',.01,.05],[T=>T.d==='fdragon'&&T.lv===115,'sk_sol',.01,.04],[T=>T.d==='fdragon'&&T.lv===125,'sk_seraph',.008,.03]]){const T=MT.find(f);if(T){T.dr=(T.dr||[]).concat([[id,a]]);T.mvp=(T.mvp||[]).concat([[id,b]])}}
Object.assign(IT,ITJ.late_maps);
const CB=MT.length;MT.push(
 {n:'โครงกระดูกผู้แสวงบุญ',lv:34,hp:2900,atk:115,exp:1550,jx:1240,sp:70,ag:1,d:'skel',hue:30,r:18,h:52,el:'u',sz:'m',dr:[['shroud',.5],['orange',.12],['hwater',.06],['rosary',.008],['chain',.008],['c_pilg',.005]]},
 {n:'ดวงวิญญาณสวดมนต์',lv:38,hp:3300,atk:128,exp:1950,jx:1560,sp:60,ag:1,d:'ghost',hue:40,r:16,h:54,el:'u',sz:'s',dr:[['c_thirst',.003],['shroud',.45],['hwater',.1],['blue',.05],['mantle',.012],['c_pray',.005]]},
 {n:'อัศวินศพ',lv:51,hp:7800,atk:205,exp:4900,jx:3900,sp:65,ag:1,d:'fknight',hue:250,r:18,h:56,el:'u',sz:'m',dr:[['shroud',.5],['orange',.2],['pmantle',.006],['helm',.012],['tmace',.003],['c_dkn',.005],['gmace',0.006],['sarmor',0.005],['kshield',0.006]]},
 {n:'ผีดวงเทียน',lv:47,hp:3900,atk:168,exp:3050,jx:2450,sp:90,ag:1,d:'wisp',hue:20,rc0:'undead',r:18,h:50,el:'u',sz:'s',dr:[['shroud',.4],['hwater',.15],['blue',.06],['pmantle',.005],['c_cwisp',.005],['bstaff',0.005],['fbow',0.006]]},
 {n:'แม่ชีวิญญาณ',lv:62,hp:9600,atk:255,exp:7700,jx:6150,sp:60,ag:1,d:'ghost',hue:280,r:16,h:54,el:'u',sz:'s',mg:{r:230,c:'#c58af0',n:'Dark Prayer',m:1},dr:[['c_thirst',.004],['shroud',.45],['hwater',.15],['hrosary',.004],['pmantle',.006],['c_nun',.005],['shdag',0.005],['bstaff',0.006],['sarmor',0.005]]},
 {n:'ปีศาจเงา',lv:66,hp:11200,atk:292,exp:8900,jx:7100,sp:110,ag:1,d:'imp',hue:230,r:16,h:62,el:'u',sz:'s',dr:[['shroud',.4],['orange',.25],['tmace',.004],['hrosary',.003],['c_simp',.005],['shdag',0.008],['skatar',0.006],['gmace',0.005],['fbow',0.005]]},
 {n:'ราชันย์ศพ',lv:75,hp:180000,atk:380,exp:90000,jx:72000,sp:60,ag:1,d:'sking',hue:260,r:36,h:112,boss:1,el:'u',sz:'l',mn:0,dr:[['kbone',1],['blue',1],['hwater',1],['ccrown',.2],['tmace',.25],['hrosary',.25],['pmantle',.3],['c_ckng',.1]],mvp:[['blue',1],['c_ckng',.1],['ccrown',.3],['hrosary',.3]]},
 {n:'ทหารองครักษ์ศพ',lv:62,hp:7000,atk:250,exp:900,jx:700,sp:70,ag:1,d:'skel',hue:260,r:18,h:52,el:'u',sz:'m',minion:1,dr:[['shroud',.3]]});
MT[CB+6].mn=CB+7;MT[CB+6].dr.unshift(['cseal',1]);
/* cathedral monsters: appended last so older monster indices (saved quests, network ids) stay stable; same post-processing as the main list */
{const RC={skel:'undead',ghost:'undead',fknight:'undead',imp:'demon',sking:'undead',wisp:'formless'},AS=['skel'],CS=['ghost','wisp','imp','fknight'],SA={fknight:['stun',8],sking:['stun',10]};
 for(let i=CB;i<MT.length;i++){const T=MT[i];T.hp=Math.round(T.hp*1.2/10)*10;T.atk=Math.round(T.atk*1.15);T.rc=T.rc0||RC[T.d]||'formless';if(AS.includes(T.d))T.as=1;if(CS.includes(T.d))T.cs=1;if(SA[T.d])T.sa=SA[T.d];if(T.boss){T.cr=10;if(!T.minion)T.dr.push(['smithc',.5])}}}
/* sunken city monsters (Lv 80-100), appended last for stable indices */
const AB=MT.length;MT.push(
 {n:'มนุษย์เงือกทหาร',lv:80,hp:12000,atk:340,exp:18000,jx:14400,sp:95,ag:1,d:'merman',r:20,h:72,el:'w',sz:'m',rc:'brute',as:1,dr:[['tsword85',.005],['pearl',.5],['orange',.25],['finboots',.006],['wsword',.004],['c_merman',.005],['wsabre',0.004],['wdag',0.004]]},
 {n:'ปูยักษ์ปะการัง',lv:86,hp:26000,atk:400,exp:26000,jx:20800,sp:50,ag:1,d:'crab',r:30,h:52,el:'w',sz:'l',rc:'brute',dr:[['tsword85',.005],['cshell',.55],['orange',.3],['carmor',.007],['c_crab',.005],['wsabre',0.004],['wkatar',0.004]]},
 {n:'แมงกะพรุนวิญญาณ',lv:92,hp:16000,atk:430,exp:30000,jx:24000,sp:55,ag:1,d:'jelly',r:18,h:64,el:'w',sz:'s',rc:'formless',cs:1,mg:{r:220,c:'#7ae0ff',n:'Water Pulse',m:1},dr:[['jgel',.5],['blue',.12],['tidestaff',.004],['pring',.004],['c_jelly',.005],['wmace',0.004],['wbow',0.003]]},
 {n:'ไซเรนแห่งซากเมือง',lv:98,hp:27000,atk:480,exp:40000,jx:32000,sp:80,ag:1,d:'siren',r:18,h:72,el:'w',sz:'m',rc:'demon',cs:1,sa:['stun',6],mg:{r:240,c:'#b0f0ff',n:'Siren Song',m:1},dr:[['sscale',.5],['blue',.15],['pring',.006],['tidestaff',.005],['c_siren',.005],['wbow',0.004],['wstaff',0.004]]},
 {n:'ลีไวอาธานผู้หลับใหล',lv:112,hp:1300000,atk:700,exp:300000,jx:230000,sp:65,ag:1,d:'levi',r:48,h:140,boss:1,raid:1,cr:10,el:'w',sz:'l',rc:'dragon',dr:[['lscale',1],['blue',1],['lcrown',.15],['tidestaff',.3],['wsword',.3],['carmor',.35],['pring',.3],['c_levi',.1],['smithc',.5]],mvp:[['blue',1],['c_levi',.1],['lcrown',.3],['pring',.3]]},
 {n:'มนุษย์เงือกองครักษ์',lv:95,hp:7000,atk:380,exp:1500,jx:1200,sp:100,ag:1,d:'merman',alt:1,r:20,h:72,el:'w',sz:'m',rc:'brute',minion:1,dr:[['pearl',.3]]});
MT[AB+4].mn=AB+5;
for(const[n,c]of[['ภูตแสงดาว','c_sspirit'],['ค้างคาวราตรี','c_nbat'],['โกเลมอุกกาบาต','c_mgolem']]){const T=MT.find(T=>T.n===n&&!T.mini);if(T)T.dr.push([c,.005])}
{const mk2=(map,base,n,card,lv)=>{const b=MT.find(T=>T.n===base&&!T.boss&&!T.minion&&!T.mini);if(!b||MINI[map])return;const id=MT.length;
  MT.push(Object.assign({},b,{cr:10,n,lv,hp:b.hp*8,atk:Math.round(b.atk*1.5),exp:b.exp*6,jx:b.jx*6,r:Math.round(b.r*1.35),h:Math.round((b.h||40)*1.35),sc:1.35,mini:1,as:1,dr:[[card,.05],['orange',1],['smithc',.25],...b.dr.filter(e=>IT[e[0]]&&IT[e[0]].k==='eq').map(e=>[e[0],Math.min(.3,e[1]*25)])]}));MINI[map]={t:id}};
 mk2('cathedral','แม่ชีวิญญาณ','บิชอปไร้วิญญาณ','c_bishop',60);mk2('abyss','มนุษย์เงือกทหาร','หัวหน้ากองทัพเงือก','c_mercap',95);mk2('starfall','อัศวินดารา','นักล่าดาวตก','c_shunt',115);mk2('mfactory','ดรอนนักล่า','ดรอนผู้บัญชาการ','c_rcmd',125)}
{const dA=(d,id,c)=>{for(const T of MT)if(T.d===d&&!T.mini)T.dr.push([id,c])};dA('skel','bshield',.008);dA('fknight','bshield',.01);dA('drake','dshield',.005);dA('fdragon','dshield',.3);dA('skel','epatch',.006);dA('bat','epatch',.006);dA('scorp','shades',.006);dA('wisp','shades',.006);dA('ghost','nmask',.006);dA('iwolf','nmask',.005);dA('snowsp','iglass',.004);dA('drake','dmask',.004);dA('ent','flcrown',.008);dA('moth','flcrown',.006);dA('moth','hglass',.006);dA('bee','hglass',.004);dA('imp','mmask',.004)}
const SHOPS={shop:['red','orange','green','blue','fly','bfly','lure','pfood'],eqshop:['dagger','kris','sdag','jur','sword','rod','bow','mace','hammer','larmor','bcape','lboots','ribbon','bandana','cotton','adv','guard','hood','sandal','rglass','rose','candy','catband','mstache','bgum']};
const SLOTS=['weapon','shield','head','armor','garment','shoes','acc1','acc2','eye','mouth','skin'];
const SLN={weapon:'อาวุธ',shield:'โล่',head:'หมวก',armor:'เสื้อ',garment:'ผ้าคลุม',shoes:'รองเท้า',acc1:'เครื่องประดับ',acc2:'เครื่องประดับ',acc:'เครื่องประดับ',eye:'ตา',mouth:'ปาก',skin:'สกิน'};
const WTS=['none','dagger','sword','staff','bow','mace','katar'],HVS=['ribbon','bandana','cap','crown','helm','skull','fcrown','qhat','cat','flower','abyss','coni','aseraph','waste','void','chrono','bone','valk','plague','shogun'];
const BK=['prz','ucl','pgl','aef','aew','mvs','cst','expP','acF','acC','acL','acM','acN','ls','sdr','kh','ks','str','agi','vit','int','dex','luk','atk','atkP','matkP','def','mdef','r_formless','r_undead','r_brute','r_plant','r_insect','r_demon','r_dragon','dr_brute','dr_dragon','dr_undead','dr_demon','de_f','de_w','de_u','res_stun','res_psn','res_frz','healP','hp','hpP','sp','crit','flee','hit','szs','szm','szl','elw','elf','ele','ela','elu','eln'];
