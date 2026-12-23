# v0.9.948 Santa's friendship card (festival): request can only be done while Santa is in town, the card works all year.
import os,sys
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');sys.path.insert(0,R+'/tools')
from srcpatch import rep,done
rep("const VER='0.9.947',NEWSD='23 ธ.ค.',NEWSN=102;","const VER='0.9.948',NEWSD='23 ธ.ค.',NEWSN=103;")
rep("แต่ละใบมีน้ำใจพิเศษไม่เหมือนกัน'];","แต่ละใบมีน้ำใจพิเศษไม่เหมือนกัน','🎅 การ์ดมิตรภาพซานต้า! ช่วยงานส่วนตัวของซานต้าลูมินาได้ถึง 7 ม.ค. · LUK +3 · EXP +3% · รับกล่องของขวัญแดงวันละ 1 กล่องตลอดปี'];")
rep("p:'ขายของให้ร้านได้ราคาเพิ่ม 5%'}};","p:'ขายของให้ร้านได้ราคาเพิ่ม 5%'},\n santa:{n:XSANTA.n,look:XSANTA,t:'ของขวัญจากฟ้าหนาว',c:'#c8303a',c2:'#fff0ee',m:'snow',q:'ปีนี้เป็นเด็กดีไหม โฮ่ โฮ่',b:{luk:3,expP:3},s:['LUK +3','EXP +3%'],p:'รับกล่องของขวัญวันละ 1 กล่อง',r:2}};")
rep("ลูมิทำเองค่ะ พกไว้นะคะ'}]}};","""ลูมิทำเองค่ะ พกไว้นะคะ'}]},
 santa:{lv:12,ev:1,st:[
  {t:'ถุงเท้าที่ปลิวหาย',s:'โฮ่ โฮ่… แย่แล้ว ลมหนาวพัดถุงเท้าของเด็ก ๆ ปลิวไปหมด ช่วยเก็บกลับมาให้ซานต้าที',ty:'bring',need:[['xsock',15]],r:'ครบทุกคู่! คืนนี้ไม่มีเด็กคนไหนตื่นมาเจอถุงเท้าว่าง ๆ แล้ว'},
  {t:'ของขวัญที่ไม่มีใครขอ',s:'ลูมิดูแลของให้ทุกคนมาตลอด แต่ไม่เคยเขียนจดหมายขออะไรเลย ช่วยเอากล่องเล็ก ๆ ใบนี้ไปให้เธอที',ty:'talk',to:'stor',a:'ของ… ของลูมิเหรอคะ? ลูมิเก็บกล่องให้คนอื่นมาตั้งนาน ไม่เคยมีใบไหนเขียนชื่อลูมิเลย ขอบคุณนะคะ',r:'โฮ่ โฮ่… เธอยิ้มใช่ไหม นั่นแหละของขวัญของซานต้า'},
  {t:'กวางที่ไม่กล้าบิน',s:'กวางของซานต้าโดนหมาป่าเพลิงไล่จนไม่กล้าออกจากคอก ช่วยไล่พวกมันไปหน่อย ก่อนถึงคืนสำคัญ',ty:'kill',m:3,n:25,r:'กวางบินได้แล้ว! ปีหน้าซานต้าจะจำชื่อเธอไว้บนสุดของรายชื่อเด็กดี รับนี่ไว้นะ'}]}};""")
rep("ncName=k=>String((NPC.find(n=>n.k===k)||{}).n||'')","ncName=k=>String((NPC.find(n=>n.k===k)||NCD[k]||{}).n||'')")
rep("const ncLock=k=>me.lv<","const ncLock=k=>NCQ[k].ev&&!XMA?'ซานต้าจะกลับมาช่วงคริสต์มาส':me.lv<")
rep("r.d=String(o.d||'').slice(0,12);","r.d=String(o.d||'').slice(0,12);r.g=String(o.g||'').slice(0,12);")
rep("{e:'',h:{},q:{},d:'',u:0}","{e:'',h:{},q:{},d:'',u:0,g:''}")
rep("N=NPC.find(n=>n.k===k),W=500","N=D.look||NPC.find(n=>n.k===k),W=500")
rep("x.fillText(N.n.replace(/ \\(.*/,''),250,52)","x.fillText(ncName(k),250,52)")
rep("(sp===1?['#8ad8ff','#fff6c8','#ffb8e0','#b8c8ff']:","(sp===1?['#8ad8ff','#fff6c8','#ffb8e0','#b8c8ff']:sp===2?['#2f9a58','#fff4d0','#e0a83a','#c8303a']:")
s=open(R+'/handoff/drafts/npccard_draft.js').read();i=s.index(" case'snow'");snow=s[i:s.index('break}}',i)+7]
from srcpatch import F,CH
f='js/38h_npc_cards.js';a=F[f].index('function ncM(');b=F[f].index('function ncCard(');M=F[f][a:b].rstrip();assert M.endswith('}}');F[f]=F[f][:a]+M[:-2].rstrip()+'\n'+snow+'\n'+F[f][b:]
rep("""เหลือวันนี้ ${ncLeft()}/3</button>`:''}""","""เหลือวันนี้ ${ncLeft()}/3</button>`:''}${ncOn('santa')?`<button class="big" data-ncc="gift" ${ncS0().g===dayKey()?'disabled':''}>${ncS0().g===dayKey()?'🎁 วันนี้รับกล่องแล้ว พรุ่งนี้มาใหม่':'🎁 รับกล่องของขวัญวันนี้'}</button>`:''}""")
rep("/* Lumi's perk:","/* Santa's perk: one red gift box a day */\nfunction ncGift(){const N=ncS0();if(!ncOn('santa')||N.g===dayKey())return;N.g=dayKey();addItem('xgift_r',1);sfx('buff');toast(`🎁 ได้${IT.xgift_r.n} เปิดได้ในกระเป๋า`);logAdd(`<span class=\"j\">🎅 ${esc(IT.xgift_r.n)} x1</span>`);renderBar();save(true);ncUI()}\n/* Lumi's perk:")
rep("else if(c==='stor')ncStor();","else if(c==='stor')ncStor();else if(c==='gift')ncGift();")
rep("else if(r<.8)add('xsock',5+(R()*11|0));","else if(r<.8)XMA?add('xsock',5+(R()*11|0)):add('orange',3);")
rep("${q?`<small class=\"p\">${ncNeedTxt","${q&&!(NCQ[k].ev&&!XMA)?`<small class=\"p\">${ncNeedTxt")
rep("รับครบ 6 ใบ","รับครบทุกใบ");rep("ได้การ์ดมิตรภาพครบ 6 ใบ","ได้การ์ดมิตรภาพครบทุกใบ")
done()
