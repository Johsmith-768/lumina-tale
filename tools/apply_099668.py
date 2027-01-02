import re,json,subprocess,sys
P='/home/claude/src/proj/';S=P+'src/js/'
def ed(f,L,d=S):
    t=open(d+f,encoding='utf8',newline='').read()
    for a,b in L:assert t.count(a)==1,(f,t.count(a),a[:80]);t=t.replace(a,b)
    open(d+f,'w',encoding='utf8',newline='').write(t)
ed('29_side_chapter.js',[("['jr','📖','บันทึก'],['shelf','📚','ชั้นหนังสือ'],['prl','🌌','บทนำ'],['ny','🎆','ปฏิทิน'],['view','🌿','ชมวิว']]","['shelf','📚','ชั้นหนังสือ'],['ny','🎆','ปฏิทิน']]"),("['sound','🔧','ตั้งค่า','M'],","['sound','🔧','ตั้งค่า','M'],['view','🌿','ชมวิว'],")])
ed('38zzd7_bookshelf.js',[
("function shAll(){","""/* my own two books stand above the tales (v0.99668): the journal with my name and my figure on the cover, and the prologue. They open at once, anywhere, and are not counted */
const shMine=()=>`<div class="tg">หนังสือของฉัน</div><div class="rw my"><button type="button" class="cv" data-shm="jr" aria-label="บันทึกการเดินทาง" style="--c:#7a4630"><span>บันทึกการเดินทาง</span><img alt="" decoding="async" draggable="false" src="${shPic('jr')}"><canvas width="236" height="262"></canvas><em>${esc(me.n)}</em></button><button type="button" class="cv" data-shm="prl" aria-label="บทนำ" style="--c:#2c2a5e"><span>บทนำ</span><img alt="" decoding="async" draggable="false" src="${shPic('prl')}"></button></div><div class="pl"></div>`;
function shMe(){const cv=SH.el.querySelector('.my canvas');if(!cv)return;const c=cv.getContext('2d'),og=g;g=c;c.save();c.translate(112,246);c.scale(3.5,3.5);try{c.fillStyle='rgba(50,30,20,.25)';c.beginPath();c.ellipse(0,0,17,3.6,0,0,7);c.fill();const o=meOpts();drawChar(o.c,o,0)}catch(e){}c.restore();g=og}
function shAll(){"""),
("<b>ชั้นนี้ยังว่างอยู่</b>","<b>ยังไม่มีเรื่องเล่า</b>"),
('class="in g">${top}<div','class="in g">${top}${shMine()}<div'),
("e.innerHTML=SH.sel<0?shAll():shOne(SH.sel);","e.innerHTML=SH.sel<0?shAll():shOne(SH.sel);if(SH.sel<0)shMe();"),
("if(d.shx)shBack();","if(d.shx)shBack();else if(d.shm==='jr'){shClose();jrUI()}else if(d.shm){SH.y=SH.el.scrollTop;prlShow(0)}"),
("if(!SH.on||TLP||","if(!SH.on||TLP||document.getElementById('prl')||"),
("#shf .wr{background","#shf .my .cv canvas{position:absolute;left:12.7%;top:33.3%;width:78.7%;height:58.2%;border-radius:50% 50% 3% 3%/45% 45% 3% 3%;pointer-events:none}#shf .my .cv em{position:absolute;left:13.5%;right:9.4%;bottom:9.2%;font:500 11px/1.5 Mitr,sans-serif;color:#fff3da;background:rgba(70,34,20,.86);border-radius:0 0 3px 3px;padding:1px 4px 2px;text-align:center;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}#shf .wr{background")])
ed('38b_journal.js',[("me.jdy.n|0:1,'วันที่ผจญภัย')}","me.jdy.n|0:1,'วันที่ผจญภัย')}"),("`<div style=\"display:flex;gap:5px;margin-bottom:8px\">${st(","`<button data-shelf=\"1\" style=\"display:block;margin:0 0 8px;min-height:40px;padding:6px 14px;border-radius:12px;background:#efe3c8;color:#6a4020;font-size:13.5px\">‹ ชั้นหนังสือ</button><div style=\"display:flex;gap:5px;margin-bottom:8px\">${st(")])
ed('book_covers.py',[("if len(sys.argv)>2:B=","""B['prl']=('บทนำ',44,'Prologue',42,'#2c2a5e','#e6cf8e','#fff4d2','/tmp/prl5.webp',300,-32,-120)
B['jr']=('บันทึก\\nการเดินทาง',37,'My\\nJournal',40,'#7a4630','#ecc98a','#fff0d2','/tmp/jr.svg',236,0,0)
import json,base64
open('/tmp/prl5.webp','wb').write(base64.b64decode(json.load(open(P+'/src/data/prologue.json'))[4]))
# behind the figure of the player (drawn by the game): morning hills and a road
open('/tmp/jr.svg','w').write('<svg xmlns="http://www.w3.org/2000/svg" width="236" height="262"><defs><linearGradient id="a" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8ec4ee"/><stop offset=".62" stop-color="#ffe9bf"/></linearGradient></defs><path fill="url(#a)" d="M0 0h236v262H0z"/><circle cx="170" cy="92" r="20" fill="#fffbe2"/><path fill="#a9cf9a" d="M0 158Q60 118 120 146T236 128V262H0z"/><path fill="#7db06f" d="M0 186Q70 158 138 178T236 168V262H0z"/><path fill="#5c9356" d="M0 216Q110 196 236 212V262H0z"/><path fill="#f0dcae" d="M128 178Q150 192 112 206T86 262H156Q160 224 150 206T134 178z"/></svg>')
if len(sys.argv)>2:B="""),("src=\"file://{M}tale_{im}-1.webp\"","src=\"file://{im if im[0]=='/' else M+'tale_'+im+'-1.webp'}\"")],P+'tools/')
f='39_start_news.js';t=open(S+f,encoding='utf8').read();assert "VER='0.99667'" in t;t=t.replace("VER='0.99667'","VER='0.99668'");m=re.search(r'NEWSN=(\d+)',t);t=t.replace(m[0],f'NEWSN={int(m[1])+1}',1)
i=t.index('const NEWS=[');j=t.index('];',i);nw='📚 บันทึกการเดินทางกับบทนำ ย้ายไปอยู่แถวบนของชั้นหนังสือ ปกบันทึกเป็นชื่อและรูปตัวละครของคุณ'
open(S+f,'w',encoding='utf8').write(t[:j]+f",'{nw}'"+t[j:])
p=P+'i18n/en.json';E=json.load(open(p,encoding='utf8'))
E.update({nw.replace('📚 ',''):'The journal and the prologue moved to the top row of the books. Your journal has your name and your character on its cover','หนังสือของฉัน':'My books','ยังไม่มีเรื่องเล่า':'No tales yet','ชั้นหนังสือ':'Books','‹ ชั้นหนังสือ':'‹ Books'})
json.dump(E,open(p,'w',encoding='utf8'),ensure_ascii=False,indent=1)
subprocess.run([sys.executable,P+'tools/build.py'],check=True)
