/* ===== v0.9.947 friendship cards (NPC cards), first six; santa v0.9.948; round 3 v0.9.957: quest guild hair tower craft arena + cpq fq mwq (far maps, NCQ.at = where). Data and art from handoff/drafts/npccard_draft.js.
   me.nc {e worn card key or '', h {key:1} owned, q {key:{s step 1-3, k count}}, d day + u uses (Lumi's storage)}. One card is worn at a time (cell in xslRow).
   NCD = card (b = eqBonus keys, s/p = text), NCQ = the personal request: 3 steps each, ty bring | talk (another townsperson) | kill (monster index, old indexes never move).
   Perks: heal → respawn(), shop → buyP, refine → rfCost, job → gainExp, eqshop → sellP, stor → ncStor (storage anywhere, 3 a day). ncOn(key) = worn.
   The heart tab above a dialog (ncTab) opens the request; ncMark draws a heart over an NPC only when something can be handed in. GM: ncall / ncrs. ===== */
const NCD={
 stor:{t:'แสงดาวประจำใจ',c:'#5a9ae8',c2:'#e3f1ff',m:'stars',q:'ฝากของไว้กับลูมิได้นะคะ',b:{str:2,agi:2,vit:2,int:2,dex:2,luk:2,mvs:3},s:['ทุกค่าสถานะ +2','เดินเร็วขึ้น 3%'],p:'เปิดคลังได้ทุกที่ วันละ 3 ครั้ง',r:1},
 heal:{t:'หัวใจแห่งเมือง',c:'#e8708e',c2:'#ffe3ea',m:'heart',q:'อย่าฝืนตัวเองนะลูก',b:{vit:3,healP:8},s:['VIT +3','ฮีลแรงขึ้น 8%'],p:'หมดสติแล้วฟื้นด้วย HP เต็ม'},
 shop:{t:'กลิ่นสมุนไพรยามเช้า',c:'#3fa86a',c2:'#e2f8e4',m:'potion',q:'ซื้อยาติดตัวก่อนออกล่านะ',b:{hp:300,agi:2},s:['MaxHP +300','AGI +2'],p:'ซื้อของที่ร้านยาถูกลง 10%'},
 refine:{t:'ค้อนที่ไม่เคยยอมแพ้',c:'#d8702a',c2:'#ffe8cf',m:'anvil',q:'+10 ไม่ได้มาง่าย ๆ นะ',b:{atkP:3,def:3},s:['ATK +3%','DEF +3'],p:'ค่าตีบวกลดลง 10%'},
 job:{t:'ผู้เห็นศักยภาพ',c:'#6a5ad0',c2:'#e9e5ff',m:'book',q:'ฝึกฝนทุกวันนะ',b:{matkP:3,int:2},s:['MATK +3%','INT +2'],p:'Job EXP +5%'},
 eqshop:{t:'พ่อค้าตาแหลม',c:'#3a72c8',c2:'#e0ecff',m:'shield',q:'เกราะดีช่วยชีวิตได้นะ',b:{atk:15,str:2},s:['ATK +15','STR +2'],p:'ขายของให้ร้านได้ราคาเพิ่ม 5%'},
 quest:{t:'แผนที่ไม่มีวันหมด',c:'#c08a28',c2:'#fff1cf',m:'map',q:'วันนี้ล่าอะไรดี?',b:{hit:8,dex:2},s:['HIT +8','DEX +2'],p:'EXP จากเควสต์รายวัน +10%'},
 guild:{t:'ธงที่รวมทุกคน',c:'#3f5aa0',c2:'#e2e9fb',m:'flag',q:'ตั้งกิลด์กับเพื่อนสิ!',b:{hpP:4,mdef:4},s:['MaxHP +4%','MDEF +4'],p:'ล่าด้วยกันหลายคน EXP +3%'},
 hair:{t:'กรรไกรสีชมพู',c:'#e070b0',c2:'#ffe6f4',m:'scissor',q:'วันนี้ผมสวยนะ',b:{luk:3,flee:6},s:['LUK +3','FLEE +6'],p:'เปลี่ยนทรงผมฟรีวันละครั้ง'},
 tower:{t:'ผู้นับทุกชั้น',c:'#7a4ab0',c2:'#efe4fc',m:'tower',q:'หอคอยรอผู้กล้าอยู่',b:{sp:80,cst:4},s:['MaxSP +80','ร่ายเร็วขึ้น 4%'],p:'เหรียญหอคอยที่ได้ +10%'},
 craft:{t:'เฟืองในหัวไม่เคยหยุด',c:'#a8683a',c2:'#fbeadb',m:'gear',q:'เอาวัตถุดิบมาประดิษฐ์ของสิ',b:{dex:2,crit:4},s:['DEX +2','CRIT +4'],p:'ประดิษฐ์แล้วมีโอกาส 10% ได้วัสดุคืน 1 ชิ้น'},
 arena:{t:'เสียงระฆังเริ่มศึก',c:'#c83a3a',c2:'#ffe3df',m:'swords',q:'มาลองฝีมือกับผู้เล่นอื่นสิ',b:{atkP:2,res_stun:15},s:['ATK +2%','ต้านมึน 15%'],p:'ท่าฉลองชัย /win เล่นเองเมื่อชนะในลาน'},
 cpq:{n:CPQN.n,look:CPQN,t:'เทียนเล่มสุดท้าย',c:'#8a7a4a',c2:'#f6f0dc',m:'candle',q:'แสงเล็ก ๆ ก็ยังเป็นแสง',b:{mdef:8,r_undead:10},s:['MDEF +8','ดาเมจใส่อันเดด +10%'],p:'ในมหาวิหาร รับดาเมจลดลง 8%'},
 fq:{n:FQN.n,look:FQN,t:'เพื่อนของเครื่องจักร',c:'#56788a',c2:'#e2eef4',m:'gear',q:'เครื่องเก่ายังมีหัวใจนะ',b:{def:5,vit:2},s:['DEF +5','VIT +2'],p:'ชิ้นส่วนจักรกลดรอปเพิ่ม 15%'},
 mwq:{n:MWN.n,look:MWN,t:'นิทานใต้หมวกเห็ด',c:'#2f9c92',c2:'#dcf8f2',m:'shroom',q:'เดินเบา ๆ เห็ดกำลังหลับ',b:{sp:100,res_psn:30},s:['MaxSP +100','ต้านพิษ 30%'],p:'วัสดุในป่าเห็ดดรอปเพิ่ม 15%'},
 santa:{n:XSANTA.n,look:XSANTA,t:'ของขวัญจากฟ้าหนาว',c:'#c8303a',c2:'#fff0ee',m:'snow',q:'ปีนี้เป็นเด็กดีไหม โฮ่ โฮ่',b:{luk:3,expP:3},s:['LUK +3','EXP +3%'],p:'รับกล่องของขวัญวันละ 1 กล่อง',r:2}};
const NCQ={
 heal:{lv:12,st:[
  {t:'หม้อยาใบใหญ่',s:'ป้าจะต้มยาแจกเด็ก ๆ ในเมือง ขอสปอร์เห็ดกับเหล็กไนผึ้งหน่อยนะลูก ระวังโดนต่อยล่ะ',ty:'bring',need:[['spore',15],['sting',10]],r:'ขอบใจจ้ะ คืนนี้ไม่มีเด็กคนไหนต้องไอแล้ว'},
  {t:'กล่องยาของเขา',s:'กล่องยาใบนี้บานพับหัก เป็นของสามีป้า เขาเป็นหมอเดินทาง ช่วยเอาไปให้ช่างตีบวกซ่อมที',ty:'talk',to:'refine',a:'กล่องนี้ข้าตีให้เขาเองกับมือ… ซ่อมแล้ว บอกป้าว่าใช้ได้อีกสิบปี',r:'เสียงบานพับยังเหมือนเดิมเลย… เหมือนเขาเพิ่งเปิดมันเมื่อเช้านี้'},
  {t:'ทางที่เขาเคยเดิน',s:'เขาเคยเดินทางไปหาคนไข้ผ่านทุ่งที่มีหมาป่าเพลิง ป้าอยากให้หมอคนต่อไปเดินผ่านได้อย่างปลอดภัย',ty:'kill',m:3,n:30,r:'จากนี้ถ้าหนูล้ม ป้าจะทำให้ลุกขึ้นมาเต็มแรงทุกครั้ง รับนี่ไว้นะลูก'}]},
 shop:{lv:12,st:[
  {t:'สูตรที่ยายทิ้งไว้',s:'ฉันเจอสมุดสูตรยาของยาย หน้าแรกเขียนว่า เยลลี่กลูปกับกิ่งไม้ภูต… มันจะอร่อยจริงเหรอ',ty:'bring',need:[['jel',20],['wood',10]],r:'กลิ่นใช้ได้เลย! ส่วนรสชาติ… ยังไม่มีใครกล้าลอง'},
  {t:'ชิมหน่อยสิ',s:'เอาขวดนี้ไปให้ช่างทำผมลองหน่อยสิ เขาชอบของหอม ๆ อย่าบอกเขานะว่าฉันยังไม่ได้ชิม',ty:'talk',to:'hair',a:'หอมมาก! เดี๋ยวนะ… ผมฉันกลายเป็นสีชมพูแล้ว! อ้อ มันชมพูอยู่แล้วนี่นา',r:'เขายังยิ้มอยู่ใช่ไหม? งั้นก็สำเร็จ!'},
  {t:'สวนที่หายไป',s:'ผีเสื้อพิษในป่านิลวันกินสมุนไพรของฉันหมดเลย ช่วยไล่พวกมันก่อนที่ต้นสุดท้ายจะหายไปที',ty:'kill',m:6,n:30,r:'ต้นอ่อนแตกใบแล้ว! ยายต้องดีใจแน่ ๆ ต่อไปนี้ฉันคิดราคาเพื่อนให้นะ'}]},
 refine:{lv:18,st:[
  {t:'ด้ามค้อนของพ่อ',s:'ค้อนนี้เป็นของพ่อข้า ด้ามมันร้าวมานานแล้ว ขอหนังหมีมาพันกับเขี้ยวหมาป่ามาตอกหมุด',ty:'bring',need:[['pelt',10],['fang',15]],r:'จับแล้วพอดีมือ… เหมือนพ่อกำลังจับมือข้าอยู่'},
  {t:'เสียงค้อน',s:'ให้ช่างประดิษฐ์ฟังเสียงค้อนนี้ที เขาเคยเป็นลูกศิษย์พ่อ เขาจะรู้เองว่ามันยังดีอยู่ไหม',ty:'talk',to:'craft',a:'เสียงนี้… อาจารย์ชอบเคาะสามครั้งก่อนเริ่มงานเสมอ บอกเขาว่าค้อนยังไม่แก่เลย',r:'สามครั้งงั้นเหรอ… ข้าก็ทำแบบนั้นมาตลอดโดยไม่รู้ตัว'},
  {t:'ดาบเล่มแรก',s:'พ่อฝังดาบเล่มแรกที่ตีเสียไว้ในสุสานใต้ทราย ตอนนี้ทหารโครงกระดูกเฝ้ามันอยู่ ช่วยเปิดทางให้ที',ty:'kill',m:11,n:40,r:'ดาบบิ่นทั้งเล่ม… แต่พ่อเก็บมันไว้เพื่อเตือนว่าพลาดได้ ขอแค่ไม่ยอมแพ้ รับนี่ไป'}]},
 job:{lv:22,st:[
  {t:'ศิษย์คนแรก',s:'ข้าเคยมีศิษย์คนหนึ่ง ดื้อที่สุดในเมือง ตอนนี้เป็นผู้เฝ้าหอคอย ช่วยเอาสมุดบันทึกเล่มนี้ไปคืนเขาที',ty:'talk',to:'tower',a:'อาจารย์ยังเก็บไว้อีกหรือ… หน้าสุดท้ายเขียนว่า สักวันเจ้าจะยืนสูงกว่าข้า',r:'เขายังอ่านมันอยู่สินะ… ฮึ่ม ข้าไม่ได้ร้องไห้ ฝุ่นเข้าตา'},
  {t:'บทเรียนเรื่องความเงียบ',s:'การฝึกที่ยากที่สุดคือการฟัง นำผลึกลมกับผลึกวิญญาณมา แล้วข้าจะสอนให้ได้ยินเสียงของมัน',ty:'bring',need:[['wcry',10],['ecto',10]],r:'ได้ยินไหม? มันไม่ได้ร้องไห้ มันกำลังร้องเพลง'},
  {t:'วิญญาณที่ยังฝึกไม่จบ',s:'วิญญาณหลงทางในสุสานใต้ทรายคือนักเรียนรุ่นเก่าที่ยังวนฝึกอยู่ ช่วยบอกพวกเขาว่าเลิกเรียนได้แล้ว',ty:'kill',m:13,n:35,r:'ห้องเรียนเงียบแล้ว… เจ้าคือครูที่ดีคนหนึ่งเหมือนกันนะ รับสิ่งนี้ไว้'}]},
 eqshop:{lv:20,st:[
  {t:'ของแปลกจากทราย',s:'ลูกค้าอยากได้เกราะเกล็ดหนอนทรายกับหางแมงป่อง ข้าตาแหลมแต่ขาไม่ไหวแล้ว ช่วยหามาที',ty:'bring',need:[['scale',12],['tail',12]],r:'ของดีจริง! เห็นไหม ข้าดูคนไม่เคยพลาด'},
  {t:'ลูกค้าประจำ',s:'ผู้คุมลานประลองสั่งโล่ไว้สามปีแล้วไม่เคยมารับ ช่วยไปถามให้หน่อยว่ายังอยากได้อยู่ไหม',ty:'talk',to:'arena',a:'โล่นั่นหรือ… ข้าตั้งใจลืม จะได้มีเหตุผลแวะไปคุยกับเขาทุกปี',r:'เจ้าบ้านั่น… งั้นข้าจะเก็บโล่ไว้อีกสามปีก็แล้วกัน'},
  {t:'กองคาราวาน',s:'หนอนทรายยักษ์กลืนเกวียนของข้าไปทั้งคัน ช่วยเปิดทางให้กองคาราวานเที่ยวต่อไปเถอะ',ty:'kill',m:9,n:30,r:'เกวียนมาถึงครบทุกคัน! จากนี้ของของเจ้า ข้ารับซื้อราคาคนกันเอง'}]},
 stor:{lv:30,fr:3,st:[
  {t:'กล่องที่ไม่มีชื่อ',s:'ในคลังมีกล่องหลายใบที่ไม่มีใครมารับ ลูมิอยากห่อใหม่ให้สวย ขอกิ่งไม้ภูตกับหมวกเห็ดเรืองแสงได้ไหมคะ',ty:'bring',need:[['wood',12],['mwcap',12]],r:'สวยจังเลยค่ะ เหมือนกล่องกำลังรอวันเกิดของใครสักคน'},
  {t:'คนที่ยังรอ',s:'มีกล่องหนึ่งเขียนไว้ว่า ถึงคนที่รอ ลูมิว่ากล่องนี้ต้องเป็นของป้าพยาบาลแน่ ๆ ช่วยเอาไปให้หน่อยนะคะ',ty:'talk',to:'heal',a:'ลายมือเขา… ข้างในมีแค่ดอกไม้แห้งกับคำว่า กลับช้าหน่อยนะ ขอบใจมากนะลูก',r:'ของทุกชิ้นมีคนรออยู่จริง ๆ ด้วย… ลูมิจะเก็บรักษาให้ดีกว่าเดิมค่ะ'},
  {t:'ภูตที่ลืมทางกลับบ้าน',s:'ภูตหิมะในปราสาทน้ำแข็งหนาวจนลืมว่าตัวเองเป็นใคร ช่วยปลดปล่อยให้พวกเขากลับบ้านทีนะคะ',ty:'kill',m:17,n:30,r:'ขอบคุณที่ไม่เคยลืมใครเลยนะคะ การ์ดใบนี้… ลูมิทำเองค่ะ พกไว้นะคะ'}]},
 quest:{lv:15,st:[
  {t:'แผนที่ที่ยังว่าง',s:'แผนที่ฉบับนี้ฉันวาดมาสิบปี ยังเหลือมุมหนึ่งว่างอยู่ ขอผงม้วนกลับเมืองไว้ทำหมึก กับหางแมงป่องไว้ทำปากกาที',ty:'bring',need:[['dust',12],['tail',10]],r:'เส้นคมกริบ! มุมที่ว่างนี้ ฉันจะเก็บไว้ให้เธอเป็นคนเติม'},
  {t:'คู่หูคนเก่า',s:'สมัยก่อนฉันมีคู่หูสำรวจ ตอนนี้เขาไปนั่งคุมทะเบียนกิลด์แล้ว ช่วยเอาแผนที่แผ่นแรกของเราไปให้เขาดูที',ty:'talk',to:'guild',a:'ยังเก็บไว้อีกเหรอ… รอยกาแฟตรงนี้ฉันทำหกเอง บอกเขาว่าขาฉันยังเดินไหวนะ',r:'ขายังไหวงั้นเหรอ… งั้นวันหยุดนี้คงต้องเก็บกระเป๋าสองใบ'},
  {t:'เส้นสุดท้าย',s:'เส้นทางสุดท้ายบนแผนที่ผ่านรังแมงป่องเพลิง ช่วยเปิดทางให้หน่อย แล้วฉันจะได้ขีดเส้นนี้ให้จบ',ty:'kill',m:8,n:30,r:'แผนที่เสร็จแล้ว… แต่ขอบกระดาษยังเหลือที่ว่าง โลกยังไม่หมดจริง ๆ ด้วย รับนี่ไว้สิ'}]},
 guild:{lv:20,st:[
  {t:'ธงผืนเก่า',s:'ธงผืนแรกของเมืองขาดจนปลิวไม่ขึ้นแล้ว ขอหนังหมีมาทำขอบ กับเขี้ยวหมาป่ามาทำหมุดยึดที',ty:'bring',need:[['pelt',8],['fang',12]],r:'ลองสะบัดดูสิ… เสียงแบบนี้แหละ เสียงของบ้าน'},
  {t:'ชื่อที่ซีดจาง',s:'บนธงมีชื่อผู้ก่อตั้งเจ็ดคน ชื่อสุดท้ายซีดจนอ่านไม่ออก ผู้คุมลานประลองน่าจะจำได้ ช่วยไปถามที',ty:'talk',to:'arena',a:'ชื่อนั้นเหรอ… เป็นชื่อข้าเอง ข้าขอให้เขาลบออก เพราะวันนั้นข้าหนีไปก่อน',r:'เขาไม่ได้หนี เขาวิ่งไปตามคนมาช่วยต่างหาก ฉันจะปักชื่อเขากลับเข้าไปใหม่'},
  {t:'คนที่แปด',s:'ผู้ก่อตั้งคนหนึ่งหลับอยู่ในสุสานใต้ทราย ค้างคาวถ้ำกวนเขาทุกคืน ช่วยไล่พวกมันไปที ฉันจะเอาธงไปให้เขาดู',ty:'kill',m:12,n:35,r:'ธงโบกอยู่หน้าที่พักของเขาแล้ว ครบเจ็ดคนพอดี… ไม่สิ แปดคน นับเธอด้วย'}]},
 hair:{lv:12,st:[
  {t:'แชมพูสูตรใหม่',s:'ฉันกำลังคิดแชมพูสูตรใหม่จ้า! ขอเยลลี่กลูปมาทำฟอง กับสปอร์เห็ดให้เป็นสีพาสเทลหน่อยสิ',ty:'bring',need:[['jel',15],['spore',12]],r:'ฟองเยอะจนท่วมร้านเลย! แต่ผมนุ่มมากนะ ลองจับดูสิ'},
  {t:'หวีไม้อันเดียว',s:'ป้าพยาบาลไม่ยอมตัดผมมาหลายปีแล้ว บอกว่ามีคนชอบผมยาวของป้า ช่วยเอาหวีไม้อันนี้ไปให้ป้าทีนะ',ty:'talk',to:'heal',a:'เขาชอบหวีผมให้ป้าก่อนออกเดินทางเสมอ… หวีอันนี้จับแล้วอุ่นดีจังลูก',r:'งั้นฉันจะไม่ถามเรื่องตัดผมอีกแล้ว แค่หวีให้ป้าทุกเช้าก็พอ'},
  {t:'ลูกค้ามีปีก',s:'กลิ่นแชมพูหอมจนผึ้งยักษ์บินมาต่อแถวหน้าร้าน ลูกค้าหนีหมดเลย! ช่วยไล่พวกมันกลับทุ่งที',ty:'kill',m:2,n:30,r:'คิวว่างแล้ว! เก้าอี้ตัวนี้จองชื่อเธอไว้ตลอดเลยนะ'}]},
 tower:{lv:30,st:[
  {t:'ตะเกียงทุกชั้น',s:'ตะเกียงบนหอคอยดับไปทีละดวง ขอผลึกวิญญาณมาทำไส้ กับกระดูกเก่ามาทำโคม แสงต้องขึ้นไปให้ถึงยอด',ty:'bring',need:[['ecto',12],['bone',15]],r:'ชั้นล่างสว่างแล้ว ที่เหลือข้าจะเดินขึ้นไปจุดเอง'},
  {t:'ใครสอนให้นับ',s:'ข้านับขั้นบันไดทุกคืน แต่ลืมไปแล้วว่าใครสอนให้นับ ช่วยถามครูฝึกอาชีพทีว่าใช่เขาไหม',ty:'talk',to:'job',a:'ข้าเอง… วันนั้นเด็กดื้อคนหนึ่งกลัวความสูง ข้าเลยบอกให้นับขั้นแทนการมองลงไป',r:'ที่แท้ข้าก็เคยกลัวความสูง… ตอนนี้ข้าอยู่สูงกว่าใครแล้วนะ อาจารย์'},
  {t:'คนที่ยังปีนไม่ถึง',s:'นักปีนบางคนไม่เคยกลับลงมา พวกเขากลายเป็นโครงกระดูกผู้แสวงบุญในมหาวิหาร ช่วยส่งพวกเขาให้ถึงยอดสักทีเถอะ',ty:'kill',m:48,n:35,r:'ชื่อของพวกเขาอยู่บนผนังชั้นบนสุดแล้ว และข้าเว้นที่ไว้ให้ชื่อเจ้าด้วย'}]},
 craft:{lv:25,st:[
  {t:'นาฬิกาที่ไม่ยอมเดิน',s:'นาฬิกาเรือนนี้ไม่เคยเดินเลยสักวัน ขอผลึกลมมาทำลูกตุ้ม กับกระดูกเก่ามาทำเฟือง ครั้งนี้ต้องได้!',ty:'bring',need:[['wcry',10],['bone',12]],r:'ติ๊ก… ติ๊ก… มันเดินถอยหลัง! ก็ยังถือว่าเดินนะ'},
  {t:'ห้ามกดปุ่มสีแดง',s:'ฉันทำเครื่องบดสมุนไพรให้ร้านยา แต่ลืมบอกว่าห้ามกดปุ่มสีแดง ช่วยรีบไปบอกทีก่อนจะสาย!',ty:'talk',to:'shop',a:'ปุ่มสีแดงเหรอ? อ๋อ… ฉันกดไปแล้ว ตอนนี้เพดานมีรู แสงเข้าดีเลยนะ',r:'รูบนเพดาน… จดไว้ก่อน ปุ่มแดงเท่ากับหน้าต่าง!'},
  {t:'เฟืองชิ้นสุดท้าย',s:'ภูตลมทะเลทรายขโมยเฟืองของฉันไปเล่นทุกคืน ช่วยเอาคืนมาที ชิ้นสุดท้ายของนาฬิกาอยู่ที่พวกมัน',ty:'kill',m:10,n:30,r:'เดินหน้าแล้ว! ฟังสิ มันดังสามครั้ง เหมือนอาจารย์เคาะค้อนก่อนเริ่มงานเลย รับนี่ไปนะ'}]},
 arena:{lv:28,st:[
  {t:'ระฆังเสียงแหบ',s:'ระฆังเริ่มศึกเสียงแหบไปแล้ว ขอเกล็ดหนอนทรายมาขัดให้เงา กับหนังหมีมาพันลูกตุ้ม',ty:'bring',need:[['scale',12],['pelt',10]],r:'ดังกังวาน! ได้ยินไหม เสียงนี้แปลว่า เริ่มใหม่ได้เสมอ'},
  {t:'ผ้าพันมือ',s:'ข้าอยากขอโทษนายทะเบียนกิลด์เรื่องเมื่อนานมาแล้ว แต่ข้าพูดไม่เก่ง ช่วยเอาผ้าพันมือผืนนี้ไปให้เขาที',ty:'talk',to:'guild',a:'ผ้าผืนนี้ฉันพันแผลให้เขาเอง… บอกเจ้าบ้านั่นว่าไม่มีอะไรต้องขอโทษเลย',r:'…ขอบใจที่เอามาบอก วันนี้ข้าจะตีระฆังให้ดังกว่าทุกวัน'},
  {t:'กล้าหรือกลัว',s:'นักสู้ที่ดีต้องกล้าสู้กับสิ่งที่ตัวใหญ่กว่า ไปประลองกับหมีป่ามา แล้วกลับมาเล่าให้ข้าฟังว่ากลัวไหม',ty:'kill',m:7,n:30,r:'กลัวแต่ก็ยังก้าวไป นั่นแหละผู้ชนะ รับนี่ไว้ ข้าจะตีระฆังให้เจ้าทุกครั้งที่ชนะ'}]},
 cpq:{lv:42,at:'มหาวิหารต้องสาป',st:[
  {t:'เทียนที่เหลืออยู่',s:'เทียนในวิหารเหลือเล่มสุดท้ายแล้ว ขอผ้าห่อศพมาฟั่นเป็นไส้ กับผลึกวิญญาณมาหล่อเป็นเทียน',ty:'bring',need:[['shroud',25],['ecto',10]],r:'จุดต่อกันไปทีละเล่ม… ความมืดถอยไปหนึ่งก้าวแล้ว'},
  {t:'เทียนที่ฝากไว้',s:'หมอเดินทางคนหนึ่งเคยแวะพักที่นี่ เขาฝากเทียนไว้หนึ่งเล่มให้ภรรยาที่หมู่บ้านลูมินา ช่วยเอาไปให้เธอที',ty:'talk',to:'heal',a:'เขาจุดเทียนไว้ที่หน้าต่างทุกคืนที่ป้ากลับดึก… ขอบใจนะลูก คืนนี้ป้าจะจุดให้เขาบ้าง',r:'แสงเล่มนั้นถึงบ้านเสียที ข้าเฝ้ามันมาสิบสองปี'},
  {t:'ดวงไฟที่ไม่มีใครสวดให้',s:'ผีดวงเทียนคือเทียนที่ดับไปโดยไม่มีใครสวดให้ ช่วยปลดปล่อยพวกเขาเถิด',ty:'kill',m:51,n:35,r:'ทุกดวงได้พักแล้ว เจ้าถือเล่มสุดท้ายไว้นะ ถ้ามันยังสว่าง วิหารนี้ก็ยังไม่สิ้นหวัง'}]},
 mwq:{lv:36,at:'ป่าเห็ดเรืองแสง',st:[
  {t:'โคมไฟของเห็ดน้อย',s:'ยายจะเล่านิทานให้เห็ดน้อยฟัง แต่มืดเกินไป ขอผงสปอร์ม่วงกับเมือกเรืองแสงมาทำโคมไฟทีนะหลาน',ty:'bring',need:[['mwdust',12],['mwslime',12]],r:'สว่างพอดีเลย ดูสิ เห็ดน้อยยื่นหมวกมาฟังกันใหญ่'},
  {t:'ตอนจบที่หายไป',s:'นิทานของยายขาดตอนจบมานานแล้ว หนูลูมิบอกว่าเก็บหน้าสุดท้ายไว้ในคลัง ช่วยไปถามให้ยายหน่อยสิ',ty:'talk',to:'stor',a:'หน้าสุดท้ายอยู่นี่ค่ะ… เขียนว่า แล้วทุกคนก็กลับมาล้อมวงฟังกันอีกครั้ง',r:'นั่นแหละตอนจบที่ยายลืม… ยายนึกว่ามันเป็นเรื่องเศร้ามาตลอด'},
  {t:'หมีที่ละเมอ',s:'หมีเห็ดละเมอเดินเหยียบเห็ดน้อยของยาย ช่วยปลุกพวกมันให้ตื่นทีนะหลาน',ty:'kill',m:161,n:30,r:'ป่าเงียบแล้ว ได้ยินไหม เห็ดกำลังกรนเบา ๆ รับนี่ไว้ แล้วเดินเบา ๆ ด้วยนะ'}]},
 fq:{lv:115,at:'ซากโรงงานจักรกลโบราณ',st:[
  {t:'พัดลมตัวเก่า',s:'เจ้าพัดลมตัวเก่าหมุนไม่ไหวแล้ว ขอชิ้นส่วนจักรกล กับหินลาวาไว้จุดเตาหลอมที ข้ายังไม่อยากบอกลามัน',ty:'bring',need:[['mpart',20],['lavarock',10]],r:'หมุนแล้ว! ฟังสิ มันฮัมเพลงเดิมที่เคยฮัมเมื่อสามสิบปีก่อน'},
  {t:'คำตอบที่มาช้า',s:'ช่างประดิษฐ์ในเมืองเคยเขียนจดหมายถามข้าว่าเครื่องจักรมีหัวใจไหม ช่วยเอาเฟืองอันนี้ไปให้เขาแทนคำตอบ',ty:'talk',to:'craft',a:'มันยังอุ่นอยู่เลย… งั้นก็มีสินะ! ฉันจะติดไว้กลางนาฬิกาของฉัน',r:'เขาเข้าใจ! คนที่ฟังเสียงเครื่องออก มีไม่กี่คนหรอก'},
  {t:'พักได้แล้ว',s:'เพชฌฆาตไขลานเคยเป็นหุ่นเฝ้าบ้านให้เด็ก ๆ มาก่อน ช่วยหยุดลานของมันที มันทำงานมานานเกินไปแล้ว',ty:'kill',m:35,n:35,r:'เงียบเสียที… เจ้าเป็นเพื่อนของเครื่องจักรแล้วนะ รับนี่ไว้ มันยังอุ่นอยู่'}]},
 santa:{lv:12,ev:1,st:[
  {t:'ถุงเท้าที่ปลิวหาย',s:'โฮ่ โฮ่… แย่แล้ว ลมหนาวพัดถุงเท้าของเด็ก ๆ ปลิวไปหมด ช่วยเก็บกลับมาให้ซานต้าที',ty:'bring',need:[['xsock',15]],r:'ครบทุกคู่! คืนนี้ไม่มีเด็กคนไหนตื่นมาเจอถุงเท้าว่าง ๆ แล้ว'},
  {t:'ของขวัญที่ไม่มีใครขอ',s:'ลูมิดูแลของให้ทุกคนมาตลอด แต่ไม่เคยเขียนจดหมายขออะไรเลย ช่วยเอากล่องเล็ก ๆ ใบนี้ไปให้เธอที',ty:'talk',to:'stor',a:'ของ… ของลูมิเหรอคะ? ลูมิเก็บกล่องให้คนอื่นมาตั้งนาน ไม่เคยมีใบไหนเขียนชื่อลูมิเลย ขอบคุณนะคะ',r:'โฮ่ โฮ่… เธอยิ้มใช่ไหม นั่นแหละของขวัญของซานต้า'},
  {t:'กวางที่ไม่กล้าบิน',s:'กวางของซานต้าโดนหมาป่าเพลิงไล่จนไม่กล้าออกจากคอก ช่วยไล่พวกมันไปหน่อย ก่อนถึงคืนสำคัญ',ty:'kill',m:3,n:25,r:'กวางบินได้แล้ว! ปีหน้าซานต้าจะจำชื่อเธอไว้บนสุดของรายชื่อเด็กดี รับนี่ไว้นะ'}]}};
const NCK=Object.keys(NCD),ncKey=n=>n?(n.k==='kout'?'stor':n.k):'',ncName=k=>String((NPC.find(n=>n.k===k)||NCD[k]||{}).n||'').replace(/ \(.*/,'');
function ncSan(o){const r={e:'',h:{},q:{},d:'',u:0,g:'',hd:''};if(!o||typeof o!=='object'||Array.isArray(o))return r;for(const k of NCK){if(o.h&&o.h[k])r.h[k]=1;const q=o.q&&o.q[k];if(!r.h[k]&&q&&typeof q==='object'&&(q.s|0)>=1)r.q[k]={s:cl(q.s|0,1,3),k:cl(q.k|0,0,999)}}if(typeof o.e==='string'&&r.h[o.e]===1)r.e=o.e;r.d=String(o.d||'').slice(0,12);r.g=String(o.g||'').slice(0,12);r.hd=String(o.hd||'').slice(0,12);r.u=cl(o.u|0,0,99);return r}
const ncS0=()=>me.nc&&me.nc.h&&me.nc.q?me.nc:(me.nc=ncSan(me.nc)),ncOn=k=>!!(me&&me.nc&&me.nc.e===k&&me.nc.h&&me.nc.h[k]),ncHave=()=>Object.keys(ncS0().h).length;
const ncStep=k=>{const q=ncS0().q[k];return q&&NCQ[k]?NCQ[k].st[q.s-1]:null};
function ncReady(k){const S=ncStep(k),q=S&&me.nc.q[k];return!!S&&(S.ty==='bring'?cqHas(S.need):S.ty==='talk'?q.k>0:q.k>=S.n)}
/* who sent something for this NPC */
const ncFrom=k=>NCK.filter(a=>{const S=ncStep(a);return S&&S.ty==='talk'&&S.to===k&&!me.nc.q[a].k});
const ncLock=k=>NCQ[k].ev&&!XMA?'ซานต้าจะกลับมาช่วงคริสต์มาส':me.lv<NCQ[k].lv?`ต้อง Base Lv ${NCQ[k].lv} ขึ้นไป`:NCQ[k].fr&&ncHave()<NCQ[k].fr?`ลูมิอยากให้คุณมีเพื่อนในเมืองก่อน · มีการ์ดมิตรภาพ ${ncHave()}/${NCQ[k].fr} ใบ`:'';
function ncKill(t){if(!me||!me.nc)return;for(const k of NCK){const S=ncStep(k);if(!S||S.ty!=='kill'||S.m!==t)continue;const q=me.nc.q[k];if(q.k>=S.n)continue;q.k++;if(q.k===S.n){toast(`💗 เสร็จแล้ว! กลับไปหา${ncName(k)}`);sfx('buff');save(true)}else if(q.k%10===0)toast(`💗 ${MT[t].n} ${q.k}/${S.n}`)}}
const ncAt=k=>NCQ[k]&&NCQ[k].at||'',ncNeedTxt=(k,S)=>{const q=me.nc.q[k];return S.ty==='bring'?S.need.map(([id,n])=>`${esc(IT[id].n)} ${Math.min(invCount(id),n)}/${n}`).join(' · '):S.ty==='talk'?(q.k?`คุยกับ${ncName(S.to)}แล้ว`:`ไปคุยกับ${ncName(S.to)}${ncAt(S.to)?` (${ncAt(S.to)})`:''} แล้วกดแถบ 💗`):`${esc(MT[S.m].n)} ${Math.min(q.k,S.n)}/${S.n}`};
/* where a need can be found */
const ncWhere=S=>S.ty==='talk'?'':S.need&&S.need[0][0]==='xsock'?'มอนทุกตัวในช่วงคริสต์มาส':(()=>{const ids=S.ty==='kill'?[S.m]:MT.map((T,i)=>(T.dr||[]).some(e=>S.need.some(n=>n[0]===e[0]))&&!T.boss&&!T.minion?i:-1).filter(i=>i>=0),L=[];for(const i of ids)for(const M of Object.values(MAPS))if((M.bands||[]).some(b=>(b.t||[]).some(e=>e[0]===i))){const s=S.ty==='kill'?M.n:`${MT[i].n} (${M.n})`;if(!L.includes(s))L.push(s)}return L.slice(0,3).join(' · ')})();
const ncS=(w,c)=>{g.lineWidth=w;g.lineCap=g.lineJoin='round';g.strokeStyle=c;g.stroke()},ncP=(p,z)=>{g.beginPath();p.forEach((a,i)=>i?(a.length>4?g.bezierCurveTo(...a):a.length>2?g.quadraticCurveTo(...a):g.lineTo(...a)):g.moveTo(...a));if(z!==0)g.closePath()};
/* one motif, about 100 px, centre 0,0 */
function ncM(m,c){const F=(k)=>{g.fillStyle=k;g.fill()};switch(m){
 case'heart':ncP([[0,38],[-58,2,-40,-46,0,-18],[40,-46,58,2,0,38]]);F(c);g.fillStyle='#fff';g.fillRect(-5,-20,10,34);g.fillRect(-17,-8,34,10);break;
 case'potion':ncP([[-12,-44],[12,-44],[12,-16],[40,6,34,40,14,42],[-14,42],[-34,40,-40,6,-12,-16]]);F('#fff');ncS(5,c);ncP([[-28,12],[-10,4,8,20,28,10],[34,34,20,40,12,40],[-12,40],[-24,38,-30,28,-28,12]]);F(c);g.fillStyle='#fff';g.beginPath();g.arc(-6,26,4,0,7);g.arc(9,20,3,0,7);g.fill();ncP([[-15,-52],[15,-52],[15,-42],[-15,-42]]);F('#b07a4a');break;
 case'anvil':ncP([[-50,-6],[-28,-14],[40,-14],[40,4],[14,10],[14,24],[30,36],[-26,36],[-12,24],[-12,10],[-36,8,-50,-6]]);F(c);g.save();g.translate(8,-32);g.rotate(-.5);g.fillStyle='#8a5a34';g.fillRect(-3,-6,7,50*-1);g.fillStyle=c;g.fillRect(-19,-16,38,20);g.restore();for(let i=0;i<5;i++){const a=-2.6+i*.5;g.beginPath();g.moveTo(-14+Math.cos(a)*14,-20+Math.sin(a)*14);g.lineTo(-14+Math.cos(a)*26,-20+Math.sin(a)*26);ncS(4,'#ffc84a')}break;
 case'book':ncP([[0,-22],[-18,-36,-48,-32],[-48,28],[-18,24,0,38],[18,24,48,28],[48,-32],[18,-36,0,-22]]);F('#fff');ncS(5,c);ncP([[0,-22],[0,38]],0);ncS(4,c);for(const s of[-1,1])for(let i=0;i<3;i++){ncP([[s*10,-10+i*13],[s*38,-17+i*13]],0);ncS(3,c)}break;
 case'shield':ncP([[0,-46],[20,-34,40,-34],[42,14,0,46],[-42,14,-40,-34],[-20,-34,0,-46]]);F(c);ncS(5,'#fff');ncP([[0,-30],[0,30]],0);ncS(6,'#fff');ncP([[-26,-8],[26,-8]],0);ncS(6,'#fff');break;
 case'stars':for(const[x,y,r]of[[0,-4,38],[36,-34,14],[-38,26,12]]){g.beginPath();for(let i=0;i<10;i++){const a=-1.571+i*.6283,q=i%2?r*.44:r;g.lineTo(x+Math.cos(a)*q,y+Math.sin(a)*q)}g.closePath();F('#ffe07a');ncS(4,c)}break;
 case'map':ncP([[-46,-30],[-16,-38],[16,-28],[46,-38],[46,28],[16,38],[-16,28],[-46,36]]);F('#fff7e0');ncS(5,c);ncP([[-16,-38],[-16,28]],0);ncS(2.5,c);ncP([[16,-28],[16,38]],0);ncS(2.5,c);g.setLineDash([7,7]);ncP([[-34,18],[-20,-14,4,6],[18,18,30,-14]],0);ncS(4,'#d8503a');g.setLineDash([]);break;
 case'flag':ncP([[-30,-48],[-30,48]],0);ncS(7,'#8a6a44');ncP([[-26,-44],[10,-54,14,-36],[24,-26,46,-36],[34,-12,46,10],[20,20,10,8],[-6,-2,-26,6]]);F(c);g.fillStyle='#fff';g.beginPath();for(let i=0;i<10;i++){const a=-1.571+i*.6283,q=i%2?6:14;g.lineTo(8+Math.cos(a)*q,-16+Math.sin(a)*q)}g.fill();break;
 case'scissor':for(const s of[-1,1]){ncP([[s*-16,-48],[s*10,18]],0);ncS(9,'#b8c4d4');g.beginPath();g.arc(s*18,32,13,0,7);ncS(7,c)}g.fillStyle='#fff';g.beginPath();g.arc(0,-6,4,0,7);g.fill();break;
 case'tower':ncP([[-24,46],[-18,-18],[-26,-18],[-26,-36],[-13,-36],[-13,-28],[-6,-28],[-6,-36],[6,-36],[6,-28],[13,-28],[13,-36],[26,-36],[26,-18],[18,-18],[24,46]]);F(c);g.fillStyle='#ffe07a';for(const y of[-8,14]){g.beginPath();g.arc(0,y,6,Math.PI,0);g.rect(-6,y,12,10);g.fill()}break;
 case'gear':for(const[x,y,r,k]of[[-8,6,34,c],[32,-28,20,'#e0a84a']]){g.beginPath();for(let i=0;i<32;i++){const a=i*.19635,q=(i%4<2)?r:r*.78;g.lineTo(x+Math.cos(a)*q,y+Math.sin(a)*q)}g.closePath();F(k);g.beginPath();g.arc(x,y,r*.36,0,7);F('#fff')}break;
 case'swords':for(const s of[-1,1]){g.save();g.scale(s,1);g.rotate(.72);ncP([[-5,20],[-5,-44],[0,-54],[5,-44],[5,20]]);F('#dfe8f4');ncS(3,c);g.fillStyle='#e0a83a';g.fillRect(-16,18,32,7);g.fillStyle=c;g.fillRect(-4,25,8,20);g.restore()}break;
 case'candle':for(const[x,h]of[[-24,34],[0,54],[24,26]]){g.fillStyle='#fff';g.fillRect(x-8,40-h,16,h);g.strokeStyle=c;g.lineWidth=3.5;g.strokeRect(x-8,40-h,16,h);ncP([[x,14-h],[x+11,28-h,x,34-h],[x-11,28-h,x,14-h]]);F('#ffb43a')}break;
 case'shroom':for(const[x,y,k]of[[-4,0,1],[32,22,.5]]){g.save();g.translate(x,y);g.scale(k,k);ncP([[-11,4],[-15,44],[15,44],[11,4]]);F('#fff6e6');ncS(4,c);ncP([[-44,8],[-40,-44,0,-44],[40,-44,44,8],[0,20,-44,8]]);F(c);g.fillStyle='#d8fff4';for(const[a,b,r]of[[-20,-14,7],[4,-26,8],[23,-8,5]]){g.beginPath();g.arc(a,b,r,0,7);g.fill()}g.restore()}break;
 case'snow':g.fillStyle=c;g.fillRect(-34,-12,68,52);g.fillRect(-40,-24,80,18);g.fillStyle='#ffe07a';g.fillRect(-7,-24,14,64);for(const s of[-1,1]){ncP([[0,-24],[s*10,-52,s*34,-46],[s*34,-28,0,-24]]);F('#ffe07a')}break}}
function ncCard(x,k,X,Y,S){const og=g,D=NCD[k],N=D.look||NPC.find(n=>n.k===k),W=500,H=760,sp=D.r;g=x;x.save();x.translate(X,Y);x.scale(S,S);const fo=(w,z)=>`${w} ${z}px Mitr`,rr=(a,b,w,h,r)=>{x.beginPath();x.roundRect(a,b,w,h,r)};
 try{x.save();x.shadowColor='rgba(20,20,60,.4)';x.shadowBlur=22;x.shadowOffsetY=8;rr(0,0,W,H,34);let q=x.createLinearGradient(0,0,W,H);(sp===1?['#8ad8ff','#fff6c8','#ffb8e0','#b8c8ff']:sp===2?['#2f9a58','#fff4d0','#e0a83a','#c8303a']:['#fff0b8','#d8a43a','#fff6d8','#b87f22']).forEach((c,i)=>q.addColorStop(i/3,c));x.fillStyle=q;x.fill();x.restore();
 rr(12,12,W-24,H-24,25);x.fillStyle=D.c;x.fill();rr(18,18,W-36,H-36,21);q=x.createLinearGradient(0,18,0,H);q.addColorStop(0,'#fff');q.addColorStop(1,D.c2);x.fillStyle=q;x.fill();
 // art window
 x.save();rr(32,84,W-64,372,20);x.clip();q=x.createLinearGradient(0,84,0,456);q.addColorStop(0,D.c);q.addColorStop(.55,D.c2);q.addColorStop(1,'#fff');x.fillStyle=q;x.fillRect(32,84,W-64,372);
 x.save();x.translate(250,262);x.globalAlpha=.3;for(let i=0;i<18;i++){x.rotate(Math.PI/9);x.beginPath();x.moveTo(0,0);x.lineTo(-22,-330);x.lineTo(22,-330);x.closePath();x.fillStyle='#fff';if(i%1===0)x.fill()}x.restore();
 q=x.createRadialGradient(250,262,20,250,262,210);q.addColorStop(0,'rgba(255,255,255,.95)');q.addColorStop(1,'rgba(255,255,255,0)');x.fillStyle=q;x.fillRect(32,84,W-64,372);
 for(const[a,b,s,r,o]of[[92,160,1,-.2,1],[410,168,1,.2,1],[72,318,.45,.3,.5],[432,330,.45,-.3,.5]]){x.save();x.translate(a,b);x.rotate(r);x.scale(s,s);x.globalAlpha=o;ncM(D.m,D.c);x.restore()}
 x.fillStyle='rgba(255,255,255,.85)';x.beginPath();x.ellipse(250,452,280,40,0,0,7);x.fill();x.fillStyle=D.c;x.globalAlpha=.25;x.beginPath();x.ellipse(250,430,86,14,0,0,7);x.fill();x.globalAlpha=1;
 for(let i=0;i<16;i++){const a=52+(i*97)%396,b=100+(i*61)%300,r=1.6+i%3;x.fillStyle='rgba(255,255,255,.95)';x.fillRect(a-r*3,b-.8,r*6,1.6);x.fillRect(a-.8,b-r*3,1.6,r*6)}
 x.save();x.translate(250,428);x.scale(3.9,3.9);drawChar(N.c,{f:1,wk:0,mv:false,hair:N.hair,hs:N.hs|0,skn:N.skn,wt:N.wt,atkA:-1e9,x:0,hv:N.hv,mo:N.mo},870);x.restore();
x.restore();
 rr(32,84,W-64,372,20);x.lineWidth=5;x.strokeStyle=D.c;x.stroke();
 // words
 x.textAlign='center';x.textBaseline='middle';x.fillStyle='#2c2a4a';x.font=fo(600,33);x.fillText(ncName(k),250,52);
 const tw=(x.font=fo(600,23),x.measureText(D.t).width)+52;rr(250-tw/2,434,tw,44,22);x.fillStyle=D.c;x.fill();x.lineWidth=3;x.strokeStyle='#fff';x.stroke();x.fillStyle='#fff';x.fillText(D.t,250,457);
 D.s.forEach((s,i)=>{const a=36+i*218;rr(a,494,210,52,16);x.fillStyle='#fff';x.fill();x.lineWidth=2.5;x.strokeStyle=D.c;x.stroke();x.fillStyle='#2c2a4a';let z=25;do{x.font=fo(600,z--)}while(x.measureText(s).width>192);x.fillText(s,a+105,521)});
 rr(36,558,428,92,18);x.fillStyle=D.c;x.fill();x.fillStyle='rgba(255,255,255,.9)';x.font=fo(500,19);x.fillText('♥ น้ำใจพิเศษ',250,580);x.fillStyle='#fff';{let z=26;do{x.font=fo(600,z--)}while(x.measureText(D.p).width>402);x.fillText(D.p,250,619)}
 x.fillStyle='#55527a';x.font=fo(400,22);x.fillText('“'+D.q+'”',250,679);x.fillStyle=D.c;x.font=fo(600,17);x.fillText(sp===2?'การ์ดเทศกาล · ผูกตัวละคร':sp===1?'การ์ดพิเศษ · ผูกตัวละคร':'การ์ดมิตรภาพ · ผูกตัวละคร',250,718);
 }finally{x.restore();g=og}}

const NCC={},NCT={};
function ncBig(k){if(NCC[k])return NCC[k];const c=document.createElement('canvas');c.width=516;c.height=780;ncCard(c.getContext('2d'),k,8,6,1);let f=1;try{f=!document.fonts||document.fonts.check('600 20px Mitr')}catch(e){}const u=c.toDataURL();if(f)NCC[k]=u;return u}
function ncThumb(k){if(NCT[k])return NCT[k];const c=document.createElement('canvas');c.width=c.height=132;const x=c.getContext('2d');x.scale(.44,.44);ncCard(x,k,-100,-140,1);return NCT[k]=c.toDataURL()}
/* ---------- the request ---------- */
const NCRW=[3000,6000,12000];
function ncqUI(n,msg){if(!me||!n)return;const k=ncKey(n),fr=ncFrom(k)[0];
 if(fr&&!msg){const S=ncStep(fr);openDlg('💗 '+ncName(k),`<div class="ncw"><div class="nct"><img src="${NCD[k]?ncThumb(k):NCD[fr]?ncThumb(fr):''}" alt=""><div><b>ของฝากจาก${ncName(fr)}</b><small>${esc(S.t)}</small></div></div><p class="ncs2">“${esc(S.a)}”</p><button class="big" data-ncq="talk:${fr}">รับฝากคำตอบกลับไป</button></div>`,n,'ncq');return}
 if(!NCQ[k]){openNpc(n);return}
 const N=ncS0(),own=N.h[k],q=N.q[k],lk=ncLock(k),S=ncStep(k),done=own?3:q?q.s-1:0,D=NCD[k];
 const hd=`<div class="nct"><img src="${ncThumb(k)}" alt=""><div><b>${ncName(k)}</b><span class="nch">${[0,1,2].map(i=>`<i class="${i<done?'on':''}">♥</i>`).join('')}</span></div></div>`;
 let b='';if(own)b=`<p class="ncs2">“${esc(D.q)}”</p><p class="note">เป็นเพื่อนกันแล้ว · ได้การ์ดมิตรภาพของคนนี้แล้ว</p><button class="big" data-ncq="card:${k}">ดูการ์ด</button>`;
 else if(!q)b=lk?`<p class="note" style="text-align:center;margin:14px 0">🔒 ${lk}</p>`:`<p class="ncs2">“${esc(NCQ[k].st[0].s)}”</p><p class="note">งานส่วนตัว 3 ขั้น · ทำครบได้การ์ดมิตรภาพ</p><button class="big" data-ncq="go:${k}">ได้เลย ช่วยเอง</button>`;
 else{const ok=ncReady(k),wh=ncWhere(S);b=`<p class="ncs2">“${esc(S.s)}”</p><div class="qr"><b>ขั้น ${q.s}/3: ${esc(S.t)}</b><small>${ncNeedTxt(k,S)}</small>${wh?`<small>พบที่: ${esc(wh)}</small>`:''}</div><button class="big" data-ncq="give:${k}" ${ok?'':'disabled'}>${ok?(S.ty==='bring'?'มอบของ':'บอกว่าเรียบร้อยแล้ว'):'ยังไม่ครบ'}</button>`}
 openDlg('💗 '+ncName(k),`<div class="ncw">${hd}${msg?`<p class="ncs2 ok">“${esc(msg)}”</p>`:''}${b}<button class="ncb" data-ncq="back">◀ กลับ</button></div>`,n,'ncq')}
function ncDo(a){const[c,k]=a.split(':'),n=dlgNpc,N=ncS0();
 if(c==='back'){if(n)openNpc(n);else ncUI();return}
 if(c==='card'){ncCardUI(k);return}
 if(!n)return;
 if(c==='go'){if(ncKey(n)!==k||N.q[k]||N.h[k]||ncLock(k))return;N.q[k]={s:1,k:0};sfx('buff');save(true);ncqUI(n);return}
 if(c==='talk'){const S=ncStep(k);if(!S||S.ty!=='talk'||S.to!==ncKey(n)||N.q[k].k)return;N.q[k].k=1;sfx('buff');toast(`💗 กลับไปเล่าให้${ncName(k)}ฟัง`);save(true);if(NCQ[ncKey(n)]||ncFrom(ncKey(n)).length)ncqUI(n);else openNpc(n);return}
 if(c==='give'){if(ncKey(n)!==k||!ncReady(k))return;const S=ncStep(k),q=N.q[k],i=q.s-1;if(S.ty==='bring')cqTake(S.need);me.z+=NCRW[i];const ex=Math.min(300000,Math.floor(need(me.lv)*.015*(i+1)));sfx('buff');
  if(q.s<3){q.s++;q.k=0;gainExp(ex,Math.floor(ex*.7));logAdd(`<span class="j">💗 ${ncName(k)}: +${NCRW[i].toLocaleString()} z · +${ex.toLocaleString()} EXP</span>`);renderBar();save(true);ncqUI(n,S.r);return}
  delete N.q[k];N.h[k]=1;const first=!N.e;if(first)N.e=k;me._eb=null;gainExp(ex,Math.floor(ex*.7));fixHp();sfx('mvp');addFx('ring',me.x,me.y,0,0,1000,{r:100,c:'#ffb8cc'});for(let j=0;j<24;j++)addFx('pt',me.x,me.y-50,(R()-.5)*200,-R()*220,1200,{c:j%2?'#ff9ab8':'#ffe9a0'});
  try{jrAdd('f',`ได้การ์ดมิตรภาพของ${ncName(k)}`,S.r.slice(0,60),1)}catch(e){}logAdd(`<span class="j">💗 ได้การ์ดมิตรภาพของ${ncName(k)}!</span>`);renderBar();save(true);ncCardUI(k,S.r)}}
/* ---------- one card, big ---------- */
function ncCardUI(k,msg){if(!NCD[k]||!ncS0().h[k])return;const on=ncOn(k),n=dlgNpc;openDlg(msg?'💗 ได้การ์ดใหม่!':'💗 การ์ดมิตรภาพ',`<div class="ncw">${msg?`<p class="ncs2 ok">“${esc(msg)}”</p>`:''}<img class="ncbig" width="516" height="780" src="${ncBig(k)}" alt="${ncName(k)}"><div class="ia"><button data-ncc="eq:${k}" class="${on?'':'pri'}" style="flex:1">${on?'ถอดออก':'ใส่การ์ดนี้'}</button><button data-ncc="list" style="flex:1">การ์ดทั้งหมด</button></div></div>`,null,'nc')}
const ncLeft=()=>{const N=ncS0();return N.d===dayKey()?Math.max(0,3-N.u):3};
/* list order: worn, owned, can be handed in, started, open, locked */
const ncRank=k=>{const N=ncS0();return ncOn(k)?0:N.h[k]?1:N.q[k]?(ncReady(k)?2:3):ncLock(k)?5:4},ncOrd=()=>NCK.map((k,i)=>[ncRank(k),i,k]).sort((a,b)=>a[0]-b[0]||a[1]-b[1]).map(a=>a[2]);
function ncUI(){if(!me)return;const N=ncS0(),h=ncHave();openDlg('💗 การ์ดมิตรภาพ',`<div class="ncw"><p class="note" style="margin:0 0 8px">มี ${h}/${NCK.length} ใบ · ใส่ได้ทีละ 1 ใบ · ได้จากการช่วยงานส่วนตัวของชาวเมือง (คุยแล้วกดแถบ 💗 บนหน้าต่าง)</p>${ncOn('stor')?`<button class="big" data-ncc="stor" ${ncLeft()?'':'disabled'}>📦 เปิดคลังของลูมิ · เหลือวันนี้ ${ncLeft()}/3</button>`:''}${ncOn('santa')?`<button class="big" data-ncc="gift" ${ncS0().g===dayKey()?'disabled':''}>${ncS0().g===dayKey()?'🎁 วันนี้รับกล่องแล้ว พรุ่งนี้มาใหม่':'🎁 รับกล่องของขวัญวันนี้'}</button>`:''}${ncOrd().map(k=>{const D=NCD[k],own=N.h[k],q=N.q[k],on=ncOn(k);return`<button class="ncr${own?'':' no'}${on?' on':''}" style="--nc:${D.c}" ${own?`data-ncc="view:${k}"`:'disabled'}><img src="${ncThumb(k)}" alt=""><span><b>${ncName(k)}${on?' · ใส่อยู่':''}</b>${own?`<small>${D.s.join(' · ')}</small><small class="p">♥ ${D.p}</small>`:`<small>${q?`งานส่วนตัว ขั้น ${q.s}/3${ncReady(k)?' · ไปส่งงานได้แล้ว':''}`:'ยังไม่ได้เริ่มงานส่วนตัว'}</small>${q&&!(NCQ[k].ev&&!XMA)?`<small class="p">${ncNeedTxt(k,ncStep(k))}</small>`:`<small class="p">${ncLock(k)?'🔒 '+ncLock(k):`ไปคุยที่${ncAt(k)||'หมู่บ้านลูมินา'}ได้เลย`}</small>`}`}</span></button>`}).join('')}<button class="ncb" data-ncc="back">◀ กลับไปหน้าไอเทม</button></div>`,null,'nc')}
/* Santa's perk: one red gift box a day */
function ncGift(){const N=ncS0();if(!ncOn('santa')||N.g===dayKey())return;N.g=dayKey();addItem('xgift_r',1);sfx('buff');toast(`🎁 ได้${IT.xgift_r.n} เปิดได้ในกระเป๋า`);logAdd(`<span class="j">🎅 ${esc(IT.xgift_r.n)} x1</span>`);renderBar();save(true);ncUI()}
/* round 3 perks: quest → questClaim, guild → onKill, hair → ncHair (hairUI/hairOk), tower → etClear coins, craft → craftDo, arena → ncWin (EMO /win + pose), cpq → ncGuard (hurtMe), fq/mwq → ncDrop (rollDrops) */
const ncHair=()=>ncOn('hair')&&ncS0().hd!==dayKey(),ncGuard=()=>MAP&&MAP.id==='cathedral'&&ncOn('cpq')?8:0,ncDrop=id=>ncOn('fq')?id==='mpart'?1.15:1:ncOn('mwq')&&/^mw(cap|dust|slime|fur)$/.test(id)?1.15:1;
function ncCraft(r){if(!ncOn('craft')||['prism','coin'].includes(r[4])||R()>=.1)return'';const L=r[2].filter(([m])=>IT[m].k!=='eq');if(!L.length)return'';const m=L[R()*L.length|0][0];addItem(m,1);logAdd(`<span class="j">💗 ช่างประดิษฐ์คืนให้: ${esc(IT[m].n)} x1</span>`);return` · ได้คืน ${IT[m].n} x1`}
function ncWin(){if(!ncOn('arena')||!me||me.dead)return;setTimeout(()=>{if(!me||me.dead)return;myChat=[++cs,'','/win'];me.emo=EMO['/win'];me.et=now();sfx('mvp',.8);for(let i=0;i<22;i++)addFx('pt',me.x,me.y-60,(R()-.5)*220,-R()*240,1100,{c:i%2?'#ffe07a':'#ff8a7a'})},350)}
/* Lumi's perk: the storage tab from anywhere outside the arena and the towers */
function ncStor(){if(!ncOn('stor')||!ncLeft()||!MAP||me.dead)return;if(MAP.arena||MAP.endless||MAP.tower){toast('ใช้ในลานประลองและหอคอยไม่ได้');return}const N=ncS0();if(N.d!==dayKey()){N.d=dayKey();N.u=0}N.u++;save();const n={n:'ลูมิ (คลังของ)',k:'stor',rm:1,get x(){return me.x},get y(){return me.y}};kv='stor';kSel='';kQ='';kN=1;kPaid=null;kUseP=0;storCT=0;storUI(n);storOp(()=>'')}
document.addEventListener('click',e=>{const b=e.target.closest&&e.target.closest('[data-ncq],[data-ncc],#ncTb');if(!b||!me||b.disabled)return;if(b.id==='ncTb'){if(dlgNpc)ncqUI(dlgNpc);return}if(b.dataset.ncq){ncDo(b.dataset.ncq);return}
 const[c,k]=b.dataset.ncc.split(':');if(c==='back'){invSel='';invUI()}else if(c==='list')ncUI();else if(c==='view')ncCardUI(k);else if(c==='stor')ncStor();else if(c==='gift')ncGift();else if(c==='eq'){const N=ncS0();if(!N.h[k])return;N.e=N.e===k?'':k;me._eb=null;fixHp();sfx('equip');renderBar();save(true);ncUI()}});
/* ---------- heart tab on top of a dialog + heart over the NPC ---------- */
function ncTab(){let E=document.getElementById('ncTb');const d=$('#dlg'),n=dlgNpc,k=ncKey(n),on=!!(me&&n&&!n.rm&&!d.hidden&&dlgKind!=='ncq'&&dlgKind!=='ss'&&dlgKind!=='nc'&&(NCQ[k]||ncFrom(k).length)&&!(me.tut&&me.tut<=5));if(!on){if(E)E.hidden=true;return}
 if(!E){E=document.createElement('button');E.id='ncTb';document.body.appendChild(E)}const fr=ncFrom(k)[0],N=ncS0(),q=N.q[k],hot=!!fr||(q&&ncReady(k)),t=fr?`💗 ของฝากจาก${ncName(fr)}`:N.h[k]?'💗 เพื่อนกันแล้ว':q?(ncReady(k)?'💗 ส่งงานได้แล้ว':`💗 งานส่วนตัว ${q.s}/3`):ncLock(k)?'🔒 งานส่วนตัว':'💗 งานส่วนตัว';if(E.textContent!==t)E.textContent=t;E.classList.toggle('hot',!!hot);E.hidden=false;const r=d.getBoundingClientRect();E.style.left=Math.round(r.left+10)+'px';E.style.top=Math.max(2,Math.round(r.top-31))+'px'}
function ncMark(n,t){if(!me||!me.nc)return;const k=ncKey(n);if(!(ncFrom(k).length||(NCQ[k]&&ncReady(k))))return;const y=n.y-84+Math.sin(t/260)*2,s=1+.07*Math.sin(t/200);g.save();g.translate(n.x-22,y);g.scale(s,s);g.fillStyle='#fff';g.strokeStyle='#e8708e';g.lineWidth=2;g.beginPath();g.arc(0,0,13,0,7);g.fill();g.stroke();g.beginPath();g.moveTo(0,7);g.bezierCurveTo(-13,-2,-7,-10,0,-4);g.bezierCurveTo(7,-10,13,-2,0,7);g.fillStyle='#e8486e';g.fill();g.restore()}
function ncGm(a){if(a==='ncrs'){me.nc=ncSan(null);me._eb=null;fixHp();save(true);return'ล้างการ์ดและงานส่วนตัวแล้ว'}const N=ncS0();for(const k of NCK)N.h[k]=1;N.q={};me._eb=null;save(true);return'ได้การ์ดมิตรภาพครบทุกใบ'}
