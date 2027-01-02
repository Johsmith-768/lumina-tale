import re,json,subprocess,sys
P='/home/claude/src/proj/';S=P+'src/js/'
def ed(f,L,d=S):
    t=open(d+f,encoding='utf8',newline='').read()
    for a,b in L:assert t.count(a)==1,(f,t.count(a),a[:80]);t=t.replace(a,b)
    open(d+f,'w',encoding='utf8',newline='').write(t)
open(S+'38zzd6c_letter.js','w',encoding='utf8').write(open('/tmp/38zzd6c.js',encoding='utf8').read())
ed('order.txt',[('js/38zzd6b_bread.js\n','js/38zzd6b_bread.js\njs/38zzd6c_letter.js\n')],P+'src/')
ed('31_dialogs_quests_trade.js',[("folkUI(n,n.fk==='B'&&brtKnown()?0:R()*3|0)","folkUI(n,n.fk==='B'&&brtKnown()||n.fk==='M'&&ltrNew()?0:R()*3|0)")])
ed('38zzp_folk.js',[("[BRTB1,...Q.d]:Q.d;i=","[BRTB1,...Q.d]:Q.d;if(n.fk==='M')L=ltrL(L);i="),("const Q=FOKQ[n.fk],L=fokNight()","const Q=FOKQ[n.fk];let L=fokNight()"),("b:L[i],h:'',f:","b:n.fk==='M'&&ltrNew()&&!i?'\"พักขาสักเดี๋ยวครับ… คุณเคยพกอะไรไว้นานๆ โดยไม่รู้ว่าเป็นของใครไหม\"':L[i],h:n.fk==='M'?ltrBox():'',f:")])
m="if(n.k==='mkt'&&suqNew()&&!ssHas('mkt'))"
ed('27_flight_frame.js',[(m,"if(n.fk==='M'&&ltrNew())vlMark(0,'?',n.x+18,n.y-80+Math.sin(t/260)*2,1);"+m)])
ed('35_templar.js',[('${brtPage()}','${brtPage()}${ltrPage()}')])
ed('05_state_maps_save.js',[("s.tal=(s.tal|0)&31","s.tal=(s.tal|0)&63"),("x.id==='bread_devil'))s.tal|=16;","x.id==='bread_devil'))s.tal|=16;if(Array.isArray(s.inv)&&s.inv.some(x=>x&&x.id==='cock_stamp'))s.tal|=32;")])
ed('36_ach_album_worldboss.js',[("ACH.push(['hunter',","ACH.push(['letter12','เร็วกว่าไก่','จบเรื่องสั้น จดหมายไม่มีชื่อผู้รับ',p=>[(p.tal|0)&32?1:0,1]]);ACH.push(['hunter',")])
ed('38zzd7_bookshelf.js',[("w:'คนขายขนมหน้าร้านขนมปังมีเรื่องของพ่อจะเล่าให้ฟัง'}];","w:'คนขายขนมหน้าร้านขนมปังมีเรื่องของพ่อจะเล่าให้ฟัง'},\n{k:'letter',T:()=>LTR,ok:()=>ltrKnown(),lv:LTRLV,c:'#2f6c94',it:'cock_stamp',d:'จดหมายฉบับหนึ่งอยู่ก้นกระเป๋ามาสามปี รอคนที่ใช่',w:'หนุ่มส่งจดหมายที่เดินอยู่ในหมู่บ้านมีเรื่องจะเล่าให้ฟัง'}];")])
ed('data/items.json',[('  "bread_devil": {','  "cock_stamp": {"n":"แสตมป์รอยเท้าไก่","k":"etc","ic":"thread","c":"#ffb04a","w":0,"s":0,"nt":1,"d":"ของที่ระลึกจากหนุ่มส่งจดหมาย ไม่มีสเตตัส · ใช้ส่งจดหมายได้จริงไหมไม่รู้ แต่ไก่รับรองแล้ว"},\n  "bread_devil": {')],P+'src/')
f='39_start_news.js';t=open(S+f,encoding='utf8').read();assert "VER='0.99677'" in t;t=t.replace("VER='0.99677'","VER='0.99678'");m=re.search(r'NEWSN=(\d+)',t);t=t.replace(m[0],f'NEWSN={int(m[1])+1}',1)
i=t.index('const NEWS=[');j=t.index('];',i);N='นิทานภาพเรื่องใหม่ จดหมายไม่มีชื่อผู้รับ 12 ภาพ ฟังได้จากหนุ่มส่งจดหมายในหมู่บ้านตั้งแต่ Lv 15 มีของที่ระลึก'
open(S+f,'w',encoding='utf8').write(t[:j]+f",'✉️ {N}'"+t[j:])
LP='หนุ่มส่งจดหมาย'
T={N:'A new picture tale, The Letter Without a Name, 12 pictures. Hear it from the letter carrier in the village from Lv 15; it comes with a keepsake',
'จดหมายไม่มีชื่อผู้รับ':'The Letter Without a Name','เสียงจากหลังพุ่มไม้':'A voice behind the bush',
'จดหมายครับ จดหมาย!… อ๊ะ ระวังข้างหลังครับ!':'Letters! Letters!… Oh, watch out behind you!','ไก่สีน้ำตาลวิ่งไล่มาติดๆ เขาเบี่ยงหลบอย่างคนที่ทำแบบนี้ทุกเช้า':'A brown rooster was right on his heels. He sidestepped it like someone who does this every morning',
'งานนี้มีกฎสองข้อครับ ข้อหนึ่ง ห้ามเปิดจดหมายคนอื่น ข้อสอง วิ่งให้เร็วกว่าไก่':"This job has two rules. One: never open another person's letter. Two: run faster than the rooster",
'เขาเปิดกระเป๋าให้ดู ก้นกระเป๋ามีจดหมายฉบับหนึ่ง มุมซองยับจนนิ่ม':'He opened his bag. At the very bottom lay one letter, its corners worn soft','หน้าซองไม่มีชื่อ มีแค่ลายมือเอียงๆ ว่า “ฝากส่งให้คนที่ใช่ด้วยนะ”':'There was no name on it, only slanted handwriting: “Please take this to the right person”',
'มันอยู่ในกระเป๋าใบนี้มาตั้งแต่วันแรกที่ผมรับงานครับ พกมาทุกวัน สามปีแล้ว':'It was already in the bag on my first day. I have carried it every day for three years',
'ผมถามมาแล้วทั้งหมู่บ้าน':'I have asked the whole village','ข้างในมีเงินไหม ถ้ามี ข้านี่แหละคนที่ใช่!':'Is there money in it? If so, I am the right person!','ถ้าเป็นใบทวงค่าเหล็ก ไม่ใช่ข้าแน่นอน':'If it is a bill for iron, it is definitely not mine',
'ของลูมิหรือเปล่าคะ… อ๊ะ ไม่ใช่ค่ะ ลูมิแค่อยากได้จดหมายบ้าง':'Is it for me?… Oh, no. I just wish I got letters too','แล้วคุณล่ะครับ คิดว่าเป็นของใคร':'What about you? Who do you think it is for?',
'คนที่กำลังรออยู่':'Someone who is waiting','ผมก็คิดอย่างนั้นครับ เลยไม่กล้าหยุดพกสักวัน':'I think so too. That is why I never leave it at home','ของไก่':'The rooster','…ผมถามแล้วครับ มันจิกซอง':'…I did ask. It pecked the envelope','เปิดดูเลยสิ':'Just open it','กฎข้อหนึ่งครับ!':'Rule number one!',
'กลางคืน เขานั่งเขียนจดหมายของตัวเองบ้าง เขียนเสร็จก็เก็บใส่ลิ้นชัก':'At night he sometimes wrote letters of his own. When they were done, he put them in a drawer','ไม่รู้จะส่งให้ใครน่ะครับ':'I do not know who to send them to',
'เขาส่งจดหมายให้คนอื่นมาแล้วหลายพันฉบับ แต่ตู้จดหมายหน้าบ้านเขาว่างมานาน จนนกมาทำรัง':'He had delivered thousands of letters, but his own letter box had been empty so long that a bird had nested in it',
'แล้วเย็นวันหนึ่งฝนก็เทลงมา สะพานลื่น เขาตกลงไปกลางลำธาร จดหมายลอยไปคนละทาง':'Then one evening the rain came pouring down. He slipped off the bridge into the stream, and the letters floated off in every direction',
'ฉบับของป้าพยาบาล! ฉบับของครูฝึก! ฉบับที่แม่พ่อค้าอุปกรณ์เขียนถึงลูก!':"The nurse's letter! The trainer's! The one the gear merchant's mother wrote him!",'…อันหลังอย่าบอกใครนะครับว่าผมบอก':'…Please do not tell anyone I told you that last one',
'เขางมเก็บจนครบทุกฉบับ เหลือฉบับสุดท้าย ฉบับที่ไม่มีชื่อ':'He fished out every single one, until only the last was missing: the one without a name',
'เขาคว้ามันไว้ได้ใต้ต้นไม้ใหญ่ ซองเปียกจนกาวหลุด แล้วมันก็เปิดออกเอง':'He caught it under a great tree. It was so wet that the glue let go, and it opened by itself','ผมไม่ได้เปิดนะครับ ฝนเปิด!':'I did not open it! The rain did!',
'อ่านเลย':'Read it','กฎข้อหนึ่ง… ไม่ได้พูดถึงฝนไว้นี่ครับ':'Rule number one… says nothing about rain','พับเก็บเถอะ':'Fold it up again','เขาหลับตา พับกระดาษ… แล้วลืมตาข้างเดียว':'He closed his eyes and folded the paper… then he opened one eye',
'“ถึงคนที่ถือกระเป๋าใบนี้”':'“To the one who carries this bag”','“ถ้ามันยังปิดอยู่จนซองนิ่ม แปลว่าเจ้าคือคนที่ใช่ ข้าเลือกไม่ผิด”':'“If this was still sealed when its corners went soft, then you are the right person. I chose well”',
'“บ้านไหนยังเปิดไฟอยู่ตอนดึก แวะเคาะหน่อยนะ เขาไม่ได้รอจดหมายหรอก เขารอใครสักคน”':'“If a house still has its light on late at night, knock. They are not waiting for a letter. They are waiting for someone”',
'“ขอบใจที่เดินต่อให้ข้า จากคนส่งจดหมายคนก่อน”':'“Thank you for walking on for me. From the letter carrier before you”','“ป.ล. ระวังไก่”':'“P.S. Beware of the rooster”',
'สามปี… ผมพกจดหมายของตัวเองมาสามปีครับ':'Three years… I carried my own letter for three years','เขาหัวเราะ แล้วก็เช็ดหน้า บอกว่าฝนเข้าตา ทั้งที่ฝนหยุดไปแล้ว':'He laughed, and then he wiped his face. Rain in his eyes, he said, though the rain had already stopped',
'เรื่องนี้อย่าบอกใครนะครับ':'Please do not tell anyone about this','สัญญา':'I promise','หนูไม่ได้สัญญานะคะ':'I did not promise','ไม่รับปาก':'No promises','ปุยก็ไม่รับปากค่ะ':'Fluff makes no promises either',
'เช้าวันต่อมา ตู้จดหมายหน้าบ้านเขาปิดไม่ลง นกต้องย้ายรังขึ้นไปอยู่ข้างบน':'The next morning his letter box would not close. The bird had to move its nest up onto the roof',
'จดหมายจากนายหน้าตลาด':'From the market broker','จดหมายจากช่างตีบวก':'From the refine smith','จดหมายจากป้าพยาบาล':'From the nurse',
'“ขอบใจที่ไม่เคยทวงค่าแสตมป์ ข้าจำได้ แต่ยังไม่จ่าย”':'“Thank you for never asking for the stamp money. I remember it. I am still not paying”','“เจ้าเดินเสียงดัง ข้าเลยตื่นทันทุกเช้า”':'“You walk so loudly that I wake up on time every morning”','“เปียกฝนมาใช่ไหม กินยาด้วย”':'“You got wet in the rain, did you not? Take your medicine”',
'อีกฉบับไม่มีตัวหนังสือเลย มีแต่รอยเท้าไก่':'One more had no words at all, only the footprints of a rooster',
'คืนนั้นเขาเดินกลับบ้าน เห็นบ้านหลังหนึ่งยังเปิดไฟอยู่ เขายืนนิ่งครู่หนึ่ง แล้วเคาะประตู':'Walking home that night, he saw a house with its light still on. He stood there for a moment. Then he knocked',
'ไม่มีจดหมายของยายหรอกครับ ผมแค่เห็นไฟยังเปิดอยู่':'I have no letter for you, Granny. I just saw that your light was on','งั้นก็มาถูกบ้านแล้วจ้ะ เข้ามาสิ ชายังร้อนอยู่เลย':'Then you have come to the right house, dear. Come in, the tea is still hot',
'กลับถึงบ้าน เขาเขียนจดหมายอีกฉบับ คราวนี้ไม่ได้เก็บใส่ลิ้นชัก':'Back home he wrote one more letter. This one did not go into the drawer','เขาปิดซอง ไม่เขียนชื่อ แล้วสอดไว้ที่ก้นกระเป๋า':'He sealed it, wrote no name on it, and slipped it to the bottom of his bag','เผื่อวันหนึ่งมีคนมารับกระเป๋าใบนี้ต่อน่ะครับ':'In case someone takes over this bag one day',
'แล้วเช้าวันใหม่ก็มาถึง ไก่สีน้ำตาลมารอเขาอยู่ก่อนแล้ว':'Then a new morning came. The brown rooster was already waiting for him','ในจดหมายเขียนว่าอะไรน่ะหรือครับ… “ระวังไก่”':'What does the letter say?… “Beware of the rooster”','พูดจบ เขาก็ออกวิ่ง':'And with that, he started to run',
'ฉบับใหม่อยู่ก้นกระเป๋าแล้วครับ ไม่รีบ เดี๋ยวคนที่ใช่ก็มาเอง':'The new one is at the bottom of my bag. No hurry. The right person will come along.','เดี๋ยวนี้ผมเขียนคืนนี้ ส่งพรุ่งนี้เช้าเลยครับ':'These days, what I write at night goes out the next morning.',
'จบเรื่อง':E0.get('จบเรื่อง','Finished ') if (E0:=json.load(open(P+'i18n/en.json',encoding='utf8'))) else '','ได้แสตมป์รอยเท้าไก่':"You received the Rooster's Stamp",'กฎข้อสอง วิ่งให้เร็วกว่าไก่':'Rule two: run faster than the rooster','แสตมป์รอยเท้าไก่':"Rooster's Stamp",
'อันนี้ให้ครับ แสตมป์รุ่นแรกของผม… ไก่เป็นคนประทับ':'This is for you. My very first stamp… the rooster cancelled it himself','หนุ่มส่งจดหมายที่เดินอยู่ในหมู่บ้านมีเรื่องจะเล่าให้ฟัง':'The letter carrier who walks around the village has a story to tell',
'พักขาสักเดี๋ยวครับ… คุณเคยพกอะไรไว้นานๆ โดยไม่รู้ว่าเป็นของใครไหม':'Let me rest my legs a moment… Have you ever carried something for a long time without knowing whose it was?',
'เร็วกว่าไก่':'Faster Than the Rooster','จบเรื่องสั้น จดหมายไม่มีชื่อผู้รับ':'Finish the short story The Letter Without a Name','จดหมายฉบับหนึ่งอยู่ก้นกระเป๋ามาสามปี รอคนที่ใช่':'One letter lay at the bottom of a bag for three years, waiting for the right person',
'ของที่ระลึกจากหนุ่มส่งจดหมาย ไม่มีสเตตัส · ใช้ส่งจดหมายได้จริงไหมไม่รู้ แต่ไก่รับรองแล้ว':'A keepsake from the letter carrier, no stats · Nobody knows if it is valid postage, but the rooster has approved it'}
p=P+'i18n/en.json';E=json.load(open(p,encoding='utf8'));RE=re.compile('[\u0e00-\u0e7f](?:[^<>"\'`\\\\\n{}$]*[\u0e00-\u0e7f])?')
for k,v in T.items():
    m=RE.search(k);a,z=k[:m.start()],k[m.end():]
    if a and v.startswith(a):v=v[len(a):]
    for c in reversed(z):
        if v.endswith(c):v=v[:-1]
    if m[0] in E and E[m[0]]!=v:print('kept',m[0],'=',E[m[0]]);continue
    E[m[0]]=v
json.dump(E,open(p,'w',encoding='utf8'),ensure_ascii=False,indent=1)
ed('book_covers.py',[("'bread8',420,-13,-150)}","'bread8',420,-13,-150),\n'letter':('จดหมาย\\nไม่มีชื่อผู้รับ',33,'The Letter\\nWithout a Name',30,'#2f6c94','#ffe09a','#fff8e4','letter12',330,-44,-214)}")],P+'tools/')
subprocess.run([sys.executable,P+'tools/build.py'],check=True)
