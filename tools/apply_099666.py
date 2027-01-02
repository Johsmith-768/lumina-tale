import re,json,subprocess,sys
P='/home/claude/src/proj/';S=P+'src/js/'
def ed(f,L,d=S):
    t=open(d+f,encoding='utf8',newline='').read()
    for a,b in L:assert t.count(a)==1,(f,t.count(a),a[:80]);t=t.replace(a,b)
    open(d+f,'w',encoding='utf8',newline='').write(t)
# names: he bakes, she sells
ed('38zzd5_soup.js',[("SUQC='คนทำขนม'","SUQC='คนขายขนม'"),("'คนทำขนมหยุดนิ่ง","'คนขายขนมหยุดนิ่ง"),("คุณคนทำขนมฝาก","คุณคนขายขนมฝาก")])
ed('38zzd6_wolves.js',[('คนทำขนมในเมืองให้','คนขายขนมในเมืองให้')])
ed('38zzd_side_story.js',[('แต่คนขายขนมปังเห็น','แต่คนอบขนมปังเห็น'),('คุณเดินออกมา คนขายขนมปังยื่น','คุณเดินออกมา คนอบขนมปังยื่น'),("k==='baker'?'คนขายขนมปัง'","k==='baker'?'คนอบขนมปัง'")])
ed('38zzr_bakery.js',[("BKD={n:'คนขายขนมปัง'","BKD={n:'คนอบขนมปัง'"),("BKG={n:'คนทำขนม'","BKG={n:'คนขายขนม'"),("b:L[i],h:`<div","b:L[i],h:brtBox()+`<div")])
ed('38zzs_breadmenu.js',[('aria-label="คุยกับคนทำขนม"','aria-label="คุยกับคนขายขนม"')])
# the tale
ed('31_dialogs_quests_trade.js',[("if(n.k==='bkg'){brdOpen();return}","if(n.k==='bkg'){if(brtNew())brtAsk();else brdOpen();return}"),("folkUI(n,R()*3|0)","folkUI(n,n.fk==='B'&&brtKnown()?0:R()*3|0)")])
ed('38zzp_folk.js',[("const Q=FOKQ[n.fk],L=fokNight()?Q.n:Q.d;i=","const Q=FOKQ[n.fk],L=fokNight()?Q.n:n.fk==='B'&&brtKnown()?[BRTB1,...Q.d]:Q.d;i=")])
m="if(n.k==='mkt'&&suqNew()&&!ssHas('mkt'))"
ed('27_flight_frame.js',[(m,"if(n.k==='bkg'&&brtNew())vlMark(SF,'?',n.x+18,n.y-80+Math.sin(t/260)*2,1);"+m)])
ed('35_templar.js',[('${wfPage()}','${wfPage()}${brtPage()}')])
ed('05_state_maps_save.js',[("s.tal=(s.tal|0)&15","s.tal=(s.tal|0)&31"),("s.tal|=4;","s.tal|=4;if(Array.isArray(s.inv)&&s.inv.some(x=>x&&x.id==='bread_devil'))s.tal|=16;")])
ed('36_ach_album_worldboss.js',[("ACH.push(['hunter',","ACH.push(['bread13','ผู้เผชิญหน้าจอมมารเตาอบ','จบเรื่องสั้น ขนมปังในตำนาน',p=>[(p.tal|0)&16?1:0,1]]);ACH.push(['hunter',")])
ed('38zzd7_bookshelf.js',[("ไม่ไกลจากประตูทางใต้'}];","ไม่ไกลจากประตูทางใต้'},\n{k:'bread',T:()=>BRT,ok:()=>brtKnown(),lv:BRTLV,c:'#a8642e',it:'bread_devil',d:'ทั้งเมืองอยากรู้สูตรลับของพ่อ แต่คนที่ได้รู้คือเด็กชายคนหนึ่ง',w:'คนขายขนมหน้าร้านขนมปังมีเรื่องของพ่อจะเล่าให้ฟัง'}];")])
ed('data/items.json',[('  "wolf_badge": {','  "bread_devil": {"n":"จอมมารแห่งเตาอบ","k":"etc","ic":"thread","c":"#e8983c","w":0,"s":0,"nt":1,"d":"ของที่ระลึกจากร้านขนมปัง ไม่มีสเตตัส กินไม่ได้ · ขนมปังก้อนที่สาม ยังหน้าดุเหมือนวันแรก"},\n  "wolf_badge": {')],P+'src/')
ed('order.txt',[('js/38zzs_breadmenu.js\n','js/38zzs_breadmenu.js\njs/38zzt_bread_tale.js\n')],P+'src/')
f='39_start_news.js';t=open(S+f,encoding='utf8').read();assert "VER='0.99665'" in t;t=t.replace("VER='0.99665'","VER='0.99666'");m=re.search(r'NEWSN=(\d+)',t);t=t.replace(m[0],f'NEWSN={int(m[1])+2}',1)
i=t.index('const NEWS=[');j=t.index('];',i);N=['นิทานภาพเรื่องใหม่ ขนมปังในตำนาน 13 ภาพ ฟังได้ที่ร้านขนมปังตั้งแต่ Lv 10 มีของที่ระลึก','ร้านขนมปังเปลี่ยนชื่อเรียกให้ตรงหน้าที่ พ่อเป็นคนอบขนมปัง ลูกสาวเป็นคนขายขนม']
open(S+f,'w',encoding='utf8').write(t[:j]+''.join(f",'{n}'" for n in N)+t[j:])
# English
p=P+'i18n/en.json';E=json.load(open(p,encoding='utf8'));O={}
for k,v in E.items():
    if 'คนทำขนม' in k:k=k.replace('คนทำขนม','คนขายขนม');v={'Pastry Cook':'Bread Seller','Talk to the pastry cook':'Talk to the bread seller'}.get(v,v.replace('The baker','The bread seller'))
    elif 'คนขายขนมปัง' in k:k=k.replace('คนขายขนมปัง','คนอบขนมปัง')
    O[k]=v
B='Baker (shouting from the back)'
O.update(dict(zip(N,['A new picture tale, The Legendary Bread, 13 pictures. Hear it at the bakery from Lv 10; it comes with a keepsake','At the bakery everyone is now called by what they do: the father is the Baker, his daughter the Bread Seller'])))
O.update({'ขนมปังในตำนาน':'The Legendary Bread','คนอบขนมปัง (ตะโกนจากหลังร้าน)':B,'คนอบขนมปัง (เสียงเบาจากหลังร้าน)':'Baker (quietly, from the back)','เด็กชาย':'Boy','แม่ของเด็กชาย (กระซิบ)':"The boy's mother (whispering)",
'แถวนี้ไม่มีใครต้องมีนาฬิกาปลุกหรอกค่ะ ขนมปังของพ่อปลุกให้ทุกเช้าเลย':"Nobody around here needs an alarm clock. My father's bread wakes everyone up",
'หน้าร้านมีป้ายไม้เก่าๆ เขียนว่า “ขนมปังของบรูโน อร่อยหรือไม่ จงตัดสินด้วยตัวท่านเอง”':"An old wooden sign hangs out front: “Bruno's bread. Good or not? Judge for yourself”",
'ใต้นั้นมีลายมือเล็กๆ เติมไว้ “กรุณาจ่ายเงินก่อนตัดสินค่ะ”':'Below it, in small neat letters: “Please pay before judging”',
'อร่อยจนคนลือกันทั้งเมืองค่ะ บ้างว่าแป้งมีเวทมนตร์ บ้างว่าพ่อแอบเข้าป่าไปหาของวิเศษ บ้างว่าเตาทำจากหินวิเศษ':'It is so good that people talk. Magic flour, some say. Secret trips to the forest. An oven of enchanted stone',
'ความลับอยู่ที่ลูกสาวเขาต่างหาก! ถ้าอบไม่อร่อย เขาโดนลูกดุแน่!':'The secret is his daughter! If the bread is bad, she scolds him!',
'ลูกสาวของเขายืนอยู่ข้างหลังพอดี':'His daughter happened to be standing right behind him',
'วันนั้นเขาต้องซื้อขนมปังไถ่โทษไปสิบก้อน ซึ่งเขาก็ไม่ได้เสียใจสักนิด':'That day he had to buy ten loaves to make up for it. He was not sorry at all',
'แล้วพี่ล่ะคะ คิดว่าสูตรลับคืออะไร':'And you? What do you think the secret is?','เวทมนตร์':'Magic','เตาหินวิเศษ':'The enchanted oven','กลัวโดนลูกดุ':'Fear of his daughter',
'ข้าร่ายเป็นอยู่บทเดียว “อย่าเพิ่งเปิดเตา!”':'I know only one spell: “Do not open that oven yet!”','หินพวกนั้นข้าเก็บมาจากข้างบ่อน้ำ!':'I picked up those stones beside the well!','…ข้อนี้มีส่วนจริงอยู่บ้าง':'…There may be some truth in that one',
'แล้วเช้าวันหนึ่ง ร้านก็ไม่เปิดค่ะ':'Then one morning, the shop did not open','ไม่มีควันจากปล่องไฟ ไม่มีกลิ่นหอม มีแค่ป้ายแผ่นเดียวว่าวันนี้หยุดพัก':'No smoke from the chimney, no warm smell, only a sign: closed for a rest today',
'ช่างตีบวกตีพลาดไปสามที กิลด์นักผจญภัยจดชื่อคนผิด ส่วนไก่ต้องขันเองเป็นครั้งแรกในรอบหลายปี':'The smith missed three times, the guild wrote down the wrong names, and the rooster had to crow for the first time in years',
'วันนี้ช่างโหดร้ายกับข้าเหลือเกิน…':'What a cruel, cruel day…','เมื่อเช้าเห็นกินไปสามจานแล้วนะคะ':'I saw you eat three plates this morning','นั่นไม่เกี่ยวกัน!':'That has nothing to do with it!',
'บรูโนเป็นอะไรไป! เตาระเบิดหรือ! ของวิเศษหมดแล้วใช่ไหม!':'What happened to Bruno! Did the oven explode? Is the magic all gone?','พ่อแค่อยากนอนตื่นสายบ้างค่ะ':'My father just wanted to sleep in for once',
'ทุกคนเงียบลงทันที มีเสียงกรนดังลงมาจากชั้นบน':'Everyone fell silent. From upstairs came the sound of snoring','ข้าไม่ได้กรน!':'I do not snore!','กรนค่ะ':'You do',
'บ่ายวันนั้น มีเด็กชายคนหนึ่งกำเหรียญมายืนหน้าร้าน':'That afternoon a boy stood before the shop with a coin in his fist','วันนี้ร้านปิดนะ เจ้าหนู':'We are closed today, little one',
'ข้าไม่ได้มาซื้อครับ ข้าอยากทำเป็น… แม่ชอบขนมปังของลุงมาก แต่แม่ป่วย เดินมาไม่ไหว':'I am not here to buy. I want to learn… My mother loves your bread, but she is ill and cannot walk here',
'เขามองเด็กชายอยู่ครู่หนึ่ง แล้ววางถ้วยชา ลุกไปเปิดประตูร้าน':'He looked at the boy for a moment. Then he put down his tea and went to unlock the door',
'แล้วของวิเศษล่ะครับ ใส่ตอนไหน':'When do we put in the magic?','ถ้าแป้งกับเนยเป็นเวทมนตร์ ข้าก็เป็นจอมเวทที่เก่งที่สุดในเมืองแล้ว!':'If flour and butter are magic, then I am the greatest wizard in town!',
'ก้อนแรกแข็งเหมือนหิน ก้อนที่สองไหม้':'The first loaf was as hard as a rock. The second one burned','ก้อนที่สามพองจนล้นเตา เขาเลยตั้งชื่อให้มันว่า จอมมารแห่งเตาอบ':'The third swelled right out of the oven, so he named it the Demon Lord of the Oven',
'แต่ก้อนที่สี่ ออกมากลมสวยอย่างไม่น่าเชื่อ':'But the fourth came out round and golden, hard as it was to believe','รีบเอาไปให้แม่เจ้าเถอะ ตอนยังอุ่นๆ':'Run home to your mother while it is still warm',
'เย็นนั้น แม่ของเขากินจนหมดทุกชิ้น ไม่เหลือแม้แต่เศษ':'That evening his mother ate every piece and left not a single crumb',
'แม่บอกว่าอร่อยที่สุดในโลกเลยครับ! แต่… งั้นของลุงก็ต้องเป็นอันดับสองสิครับ':'She said it was the best in the world! But… then yours must be second best','ฮ่าๆๆ ถ้าอย่างนั้น ข้ายินดีเป็นอันดับสอง!':'Ha ha ha! Then I am glad to be second!',
'แล้วความลับจริงๆ คืออะไรครับ':'So what is the real secret?','ใช้ของดี อย่าใจร้อน แล้วก็นึกถึงหน้าคนที่จะกินมัน เท่านั้นเอง':'Use good things, do not hurry, and think of the face of the one who will eat it. That is all',
'ตั้งแต่วันนั้น ทุกเย็นพ่อจะวางตะกร้าไว้หน้าร้าน ใครหิวก็หยิบได้เลย ไม่คิดเงินค่ะ':'Since that day my father leaves a basket out every evening. Anyone hungry may take some, free of charge',
'คืนหนึ่ง นายหน้าตลาดเดินผ่านมา มองซ้าย มองขวา แล้วหยิบไปหนึ่งก้อน':'One night the broker walked by. He looked left, he looked right, and he took a loaf','เดินไปได้สามก้าว เขาก็หันกลับมา วางเหรียญลงในตะกร้า':'Three steps on, he turned around and put a coin in the basket',
'ข้าหิวก็จริง แต่วันนี้ข้ายังมีเงินนี่นา':'I am hungry, true. But today I still have money','แม่ของเด็กคนนั้นหายดีแล้วค่ะ เมื่อเช้ายังเดินมาซื้อขนมปังเองเลย':"The boy's mother is well again. She came to buy bread herself this morning",
'จริงๆ แล้วของพ่อหนูอร่อยกว่านะ แต่อย่าบอกลูกชายฉันล่ะ':"To be honest, your father's is better. But do not tell my son",'ข้าไม่ได้ยินอะไรทั้งนั้น! ข้าเป็นอันดับสอง!':'I did not hear a thing! I am second best!',
'จอมมารแห่งเตาอบ':'Demon Lord of the Oven','ของที่ระลึกจากร้านขนมปัง ไม่มีสเตตัส กินไม่ได้ · ขนมปังก้อนที่สาม ยังหน้าดุเหมือนวันแรก':'A keepsake from the bakery, no stats, not for eating · The third loaf, as fierce as on its first day',
'🍞 ได้จอมมารแห่งเตาอบ':'🍞 You received the Demon Lord of the Oven','🍞 จบเรื่องขนมปังในตำนาน · ได้จอมมารแห่งเตาอบ':'🍞 Finished The Legendary Bread · received the Demon Lord of the Oven','จบเรื่องขนมปังในตำนาน':'Finished The Legendary Bread','ยินดีเป็นอันดับสอง':'Glad to be second',
'"ก้อนที่สามพ่อยังเก็บไว้เลยค่ะ เอาไปไหมคะ มันชอบจ้องหนูตอนกลางคืน"':'"My father still keeps the third loaf. Would you take it? It stares at me at night"','ของที่ระลึก เก็บไว้ในกระเป๋าแล้ว':'A keepsake, now in your bag',
'"ขนมกำลังจะออกจากเตาพอดีเลยค่ะ ระหว่างรอ อยากฟังเรื่องของพ่อไหมคะ"':'"The bread is almost out of the oven. Would you like to hear a story about my father while you wait?"','นั่งฟัง':E.get('นั่งฟัง','Sit and listen'),
'คนขายขนมหน้าร้านขนมปังมีเรื่องของพ่อจะเล่าให้ฟัง':'The bread seller at the bakery has a story about her father','"ขนมปังข้าเป็นอันดับหนึ่งของโลกนะ! ไม่เชื่อถามแม่ดูสิ!"':'"My bread is the best in the whole world! Ask my mother!"',
'ผู้เผชิญหน้าจอมมารเตาอบ':'Oven Demon Challenger','จบเรื่องสั้น ขนมปังในตำนาน':'Finish the short story The Legendary Bread','ทั้งเมืองอยากรู้สูตรลับของพ่อ แต่คนที่ได้รู้คือเด็กชายคนหนึ่ง':"The whole town wants the baker's secret. The one who learns it is a boy"})
json.dump(O,open(p,'w',encoding='utf8'),ensure_ascii=False,indent=1)
# covers
ed('book_covers.py',[("'wolf1',330,-62,-212)}","'wolf1',330,-62,-212),\n'bread':('ขนมปัง\\nในตำนาน',36,'The Legendary\\nBread',33,'#a8642e','#f6d79a','#fff6e0','bread8',420,-13,-150)}\nif len(sys.argv)>2:B={k:B[k] for k in sys.argv[2].split(',')}")],P+'tools/')
subprocess.run([sys.executable,P+'tools/build.py'],check=True)
# the dictionary keeps a line without the marks at its ends
E=json.load(open(p,encoding='utf8'));A='"\'“”!?…. ()🍞·';X=' !…."'
for full in [k for k in O if k in E and k not in ('เด็กชาย',)]:
    pass
M=open(P+'i18n/missing.txt',encoding='utf8').read().split('\n') if len(sys.argv)>1 else []
for m in M:
    if not m or m in E:continue
    c=[k for k in E if k.strip('"…🍞 !”)')==m.strip('"…🍞 !”)')]
    if not c:print('??',m);continue
    f=c[0];i=f.index(m);a,z=f[:i],f[i+len(m):];v=E[f]
    for s,side in((a,0),(z,1)):
        if s and side==0 and v.startswith(s):v=v[len(s):]
        if s and side==1:
            while z and v and v[-1] in '!”)…"':v=v[:-1]
    del E[f];E[m]=v;print(m[:30],'=>',v)
if M:json.dump(E,open(p,'w',encoding='utf8'),ensure_ascii=False,indent=1)
