import sys,os,re,json
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import srcpatch as S
from srcpatch import rep,add,done
E={}
def r(a,b,en=None,n=1):
    rep(a,b,n)
# 1 greetings
r("'เก็บเลเวลอาชีพให้ถึงก่อน'","'ฝึกอาชีพให้ชำนาญก่อนนะ'");E['ฝึกอาชีพให้ชำนาญก่อนนะ']='Get good at your craft first'
r("'มีเควสต์ใหม่ทุกวัน!','ทำเควสต์ได้รางวัลดีนะ'","'มีงานใหม่ทุกวัน!','งานเสร็จ รางวัลพร้อมจ่ายนะ'");E['มีงานใหม่ทุกวัน']='New work every day';E['งานเสร็จ รางวัลพร้อมจ่ายนะ']='Finish the job and the reward is yours'
r("'อยู่กับกิลด์ได้ EXP เพิ่มนะ'","'ล่ากับกิลด์ เก่งเร็วขึ้นนะ'");E['ล่ากับกิลด์ เก่งเร็วขึ้นนะ']='Hunt with a guild and you grow faster'
r("'มาลองฝีมือกับผู้เล่นอื่นสิ','แพ้ในลานไม่เสีย EXP นะ'","'มาลองฝีมือกับนักผจญภัยคนอื่นสิ','แพ้ในลานไม่เสียอะไรหรอก ลุกใหม่ได้เสมอ'");E['มาลองฝีมือกับนักผจญภัยคนอื่นสิ']='Test yourself against other adventurers';E['แพ้ในลานไม่เสียอะไรหรอก ลุกใหม่ได้เสมอ']='Losing here costs you nothing. Just get up again'
r("'ระบบฝากขายใกล้เปิดแล้ว รอหน่อยนะ'","'รอพี่สาวกลับมาก่อน แล้วข้าจะเปิดโต๊ะรับฝากขาย'");E['รอพี่สาวกลับมาก่อน แล้วข้าจะเปิดโต๊ะรับฝากขาย']='Once my sister is back I will open a consignment table'
r("'เมื่อก่อนตรงนี้เป็นทุ่งโล่งๆ'","'เมื่อก่อนแถวนี้มีแต่ทุ่งกับรูปปั้น'");E['เมื่อก่อนแถวนี้มีแต่ทุ่งกับรูปปั้น']='There was only the field and the statue here once'
r('รู้กระทั่งว่าหมาบ้านไหนดุ','รู้กระทั่งว่าไก่บ้านไหนดุ');E['ผมรู้จักทุกบ้านครับ รู้กระทั่งว่าไก่บ้านไหนดุ']='I know every house here. I even know whose chickens bite'
# 2 windows
r('"ขอให้เทพธิดาคุ้มครองเจ้า! พลังกลับมาเต็มแล้วนะ"','"หายแล้วจ้ะลูก ขอเทพธิดาคุ้มครองนะ"');E['หายแล้วจ้ะลูก ขอเทพธิดาคุ้มครองนะ']='All better, dear. May the goddess watch over you'
r('วันนี้มีงานให้เธอ รีเซ็ตทุกเที่ยงคืน','วันนี้มีงานให้เธอ เที่ยงคืนจะมีใบใหม่มาติด');E['วันนี้มีงานให้เธอ เที่ยงคืนจะมีใบใหม่มาติด']='There is work for you today. New notices go up at midnight'
r('ภารกิจใหญ่ประจำสัปดาห์ รีเซ็ตทุกวันจันทร์','งานใหญ่ประจำสัปดาห์ วันจันทร์จะมีใบใหม่มาติด');E['งานใหญ่ประจำสัปดาห์ วันจันทร์จะมีใบใหม่มาติด']='The big job of the week. A new notice goes up on Monday'
r('ภารกิจสำหรับตัวท็อป สุ่มใหม่ทุกเที่ยงคืน','งานนี้สำหรับคนฝีมือดี เที่ยงคืนจะมีใบใหม่มาติด');E['งานนี้สำหรับคนฝีมือดี เที่ยงคืนจะมีใบใหม่มาติด']='These are for skilled hands. New notices go up at midnight'
r('เอาของดรอปมาให้ข้าประกอบเถอะ','เอาของที่เก็บได้มาสิ เดี๋ยวฉันประกอบให้');E['เอาของที่เก็บได้มาสิ เดี๋ยวฉันประกอบให้']='Bring me what you picked up and I will put it together'
# 3 cards: one pronoun a man
EN=json.load(open('i18n/en.json',encoding='utf8'))
def same(a,b):
    r(a,b);
    for k in list(EN):
        if a in k:E[k.replace(a,b)]=EN[k]
for a,b in[('กล่องนี้ฉันตีให้เขาเองกับมือ','กล่องนี้ข้าตีให้เขาเองกับมือ'),('ค้อนนี้เป็นของพ่อฉัน','ค้อนนี้เป็นของพ่อข้า'),('เหมือนพ่อกำลังจับมือฉันอยู่','เหมือนพ่อกำลังจับมือข้าอยู่'),('ฉันก็ทำแบบนั้นมาตลอดโดยไม่รู้ตัว','ข้าก็ทำแบบนั้นมาตลอดโดยไม่รู้ตัว'),
 ('ฉันตาแหลมแต่ขาไม่ไหวแล้ว','ข้าตาแหลมแต่ขาไม่ไหวแล้ว'),('ฉันดูคนไม่เคยพลาด','ข้าดูคนไม่เคยพลาด'),('งั้นฉันจะเก็บโล่ไว้อีกสามปี','งั้นข้าจะเก็บโล่ไว้อีกสามปี'),('กลืนเกวียนของฉันไปทั้งคัน','กลืนเกวียนของข้าไปทั้งคัน'),('จากนี้ของของเธอ ฉันรับซื้อ','จากนี้ของของเจ้า ข้ารับซื้อ')]:same(a,b)
# 4 the old name of the village
SK={'js/38zd_town.js','js/38zzo_village.js','js/39_start_news.js'}
RE=re.compile(r'[฀-๿](?:[^<>"\'`\\\n{}$]*[฀-๿])?')
def vil(s):return s.replace('ด่านพัก','หมู่บ้าน').replace('ทั้งด่าน','ทั้งหมู่บ้าน')
for f in S.O:
    if f in SK or not re.search('ด่านพัก|ทั้งด่าน',S.F[f]):continue
    S.F[f]=vil(S.F[f]);S.CH.add(f)
for k,v in EN.items():
    n=vil(k)
    if n!=k and n not in EN:E[n]=re.sub(r'[Oo]utpost|[Ww]aypost|rest stop','Village' if k=='ด่านพักลูมินา · เขตปลอดภัย' else 'village',v)
p='src/data/items.json';t=open(p,encoding='utf8',newline='').read();open(p,'w',encoding='utf8',newline='').write(vil(t))
# 5 memory lines and pair talk: everyone in their own voice
f='js/38c_npc_talk.js';t=S.F[f]
t=t.replace("function npcMem(n){","""/* how a person ends a line (v0.99660): '§s' after a statement, '§q' after a question or นะ. Anyone not listed speaks plainly; a hole in the ground and the wolves have their own talk. */
const NVE={f:['ค่ะ','คะ'],m:['ครับ','ครับ'],p:['จ้ะ','จ๊ะ']},NVK={stor:'f',kout:'f',innw:'f',bkg:'f',innm:'m',heal:'p',hair:'p',mwq:'p'},NVX={wolf:1,rim:1};
const nvSay=(n,s)=>s.replace(/ ?§([sq])/g,(_,k)=>{const e=NVE[NVK[n.k]];return e?e[k==='q'?1:0]:''});
function npcMem(n){return npcMem0(n).map(s=>nvSay(n,s))}
function npcMem0(n){""",1)
for a,b in[("ได้แล้วนี่ เก่งจริงๆ`","ได้แล้วนี่ เก่งจริงๆ§s`"),("คุ้นหน้ากันแล้วล่ะ`","คุ้นหน้ากันแล้วล่ะ§s`"),("ตัวนั้นน่ารักจัง ดูแลดีๆ นะ`","ตัวนั้นน่ารักจัง ดูแลดีๆ นะ§q`"),("เหรอ! ไม่เคยเห็นมาก่อนเลย`","เหรอ! ไม่เคยเห็นมาก่อนเลย§s`"),("มีเรื่องอะไรหรือเปล่า'","มีเรื่องอะไรหรือเปล่า§q'"),
 ("if(me&&!n.fk&&","if(me&&!n.fk&&!NVX[n.k]&&"),("n&&!n.fk&&n.x!=null","n&&!n.fk&&!NVX[n.k]&&n.x!=null"),
 ("const T=ntTopics(),c=T[(R()*T.length)|0];","const T=ntTopics().filter(c=>!c[2]||(c[2].includes(a.k)&&c[3].includes(b.k))),c=T[(R()*T.length)|0];"),("a._b=c[0];","a._b=nvSay(a,c[0]);"),("NTK.b={n:b,s:c[1],","NTK.b={n:b,s:nvSay(b,c[1]),"),
 ("'ได้ยินว่าคาราวานซาฮีร์มาถึงโอเอซิสแล้ว','จริงเหรอ! ต้องรีบไปดูของหายาก'","'ได้ยินว่าคาราวานซาฮีร์มาถึงโอเอซิสแล้ว§s','จริงเหรอ! ต้องรีบไปดูของหายาก§s'"),("'คืนนี้หิ่งห้อยเยอะจัง','ทุ่งลูมินาตอนกลางคืนสวยที่สุดเลย'","'คืนนี้หิ่งห้อยเยอะจัง§s','ทุ่งลูมินาตอนกลางคืนสวยที่สุดเลย§s'"),
 ("'ปีนี้ต้นคริสต์มาสสวยกว่าทุกปีนะ','ใกล้ปีใหม่แล้ว ตื่นเต้นจัง'","'ปีนี้ต้นคริสต์มาสสวยกว่าทุกปีนะ§q','ใกล้ปีใหม่แล้ว ตื่นเต้นจัง§s'"),("${me.n} ไหม?`","${me.n} ไหม§q`"),("ได้น่ะเหรอ รู้สิ!`","ได้น่ะเหรอ รู้สิ§s!`"),("เก่งขึ้นทุกวันเลยนะ`,'นั่นสิ จำได้ว่าตอนมาใหม่ๆ ยังตัวเล็กอยู่เลย'","เก่งขึ้นทุกวันเลยนะ§q`,'นั่นสิ จำได้ว่าตอนมาใหม่ๆ ยังตัวเล็กอยู่เลย§s'"),
 ("'เมื่อกี้เห็นคนจูงสัตว์เลี้ยงสีแปลกๆ ด้วย','ว่ากันว่าโอกาสเจอแค่ 1 ในร้อยเองนะ'","'เมื่อกี้เห็นคนจูงสัตว์เลี้ยงสีแปลกๆ ด้วย§s','สีแบบนั้นหายากมากเลยนะ§q'")]:
    assert t.count(a)==1,(t.count(a),a);t=t.replace(a,b)
i=t.index('const NTKG=');j=t.index('function ntTopics')
t=t[:i]+"""/* [line, answer, who may say the line, who may answer]; no list = anybody */
const NTKG=[['วันนี้ลมเย็นสบายดีนะ§q','นั่นสิ เหมาะกับออกไปล่าเลย§s'],['เมื่อคืนรูปปั้นส่องแสงด้วยนะ§q','เห็นเหมือนกัน สวยมากเลย§s'],['ช่วงนี้มอนในป่าดุขึ้นนะ§q','งั้นต้องซื้อยาติดตัวไว้เยอะๆ§s'],
 ['เมื่อคืนฝันว่าเห็นผีเสื้อแสงจันทร์§s','ว่ากันว่ามันออกมาเฉพาะกลางคืนนะ§q'],['เห็นเด็กใหม่เก็บเงินซื้อดาบทั้งอาทิตย์เลย§s','อย่าลืมบอกให้เหลือไว้ตีบวกด้วยนะ§q'],
 ['เด็กสมัยนี้ตีบวกกันเก่งจัง§s','สมัยข้า +5 ก็ดีใจแล้ว',['refine','eqshop','arena','heal','innm','bkd'],['refine','eqshop','arena','bkd']],
 ['เคยไปสวนผีเสื้อกลางป่าไหม§q','ไปแล้ว นั่งพักแป๊บเดียวหายเหนื่อยเลย§s'],['อยากไปเที่ยวโอเอซิสจัง§s','ทะเลทรายร้อนนะ พกยาฟ้าไปด้วยสิ§q']];
"""+t[j:]
S.F[f]=t;S.CH.add(f)
E.update({'สีแบบนั้นหายากมากเลยนะ':'That colour is really rare','เมื่อคืนรูปปั้นส่องแสงด้วยนะ':'The statue was glowing last night','เห็นเหมือนกัน สวยมากเลย':'I saw it too. So beautiful','เห็นเด็กใหม่เก็บเงินซื้อดาบทั้งอาทิตย์เลย':'A newcomer has been saving for a sword all week','อย่าลืมบอกให้เหลือไว้ตีบวกด้วยนะ':'Tell them to keep some for refining','ทะเลทรายร้อนนะ พกยาฟ้าไปด้วยสิ':'The desert is hot. Take blue potions with you',
 'รู้สิ':'of course','ได้น่ะเหรอ รู้สิ':EN.get('ได้น่ะเหรอ รู้สิ','? Of course'),'ค่ะ':'','คะ':'','ครับ':'','จ้ะ':'','จ๊ะ':''})
# 6 villagers greet by night too
add('js/38zzp_folk.js',"""const FOKGN={fkF:['ไก่เข้าเล้าหมดแล้ว','ดาวเยอะ พรุ่งนี้ฝนไม่ตกแน่'],fkB:['แม่เรียกกินข้าวแล้ว!','พรุ่งนี้มาสู้กันใหม่นะ!'],fkL:['ปุยง่วงแล้วค่ะ','ฝันดีนะคะ'],fkG:['ดอกไม้หลับหมดแล้วจ้ะ','ดึกแล้ว เดินระวังนะจ๊ะ'],fkM:['วันนี้ส่งครบทุกฉบับแล้วครับ','ได้นั่งสักทีครับ'],fkS:['ชู่ว… เพลงนี้ต้องเล่นเบาๆ','ลา ลา… ฝันดีนะคะ']};
const npcSayFk0=npcSay;npcSay=function(n,t){const N=n.fk&&fokNight()&&FOKGN[n.k];if(!N)return npcSayFk0(n,t);const D=NPCL[n.k];NPCL[n.k]=N;try{return npcSayFk0(n,t)}finally{NPCL[n.k]=D}};
""","function folkUI(n,i)")
E.update({'ไก่เข้าเล้าหมดแล้ว':'The chickens are all in for the night','ดาวเยอะ พรุ่งนี้ฝนไม่ตกแน่':'So many stars. No rain tomorrow','แม่เรียกกินข้าวแล้ว':'Mum is calling me to dinner','พรุ่งนี้มาสู้กันใหม่นะ':'Let us fight again tomorrow','ปุยง่วงแล้วค่ะ':'Puff is sleepy','ฝันดีนะคะ':'Sweet dreams','ดอกไม้หลับหมดแล้วจ้ะ':'The flowers are all asleep, dear','ดึกแล้ว เดินระวังนะจ๊ะ':'It is late. Mind your step, dear','วันนี้ส่งครบทุกฉบับแล้วครับ':'Every letter delivered today','ได้นั่งสักทีครับ':'I can sit down at last','ชู่ว… เพลงนี้ต้องเล่นเบาๆ':'Shh… this one is played softly','ลา ลา… ฝันดีนะคะ':'La la… sweet dreams'})
# version + news
r("VER='0.99659'","VER='0.99660'");f='js/39_start_news.js';t=S.F[f];m=re.search(r'NEWSN=(\d+)',t);N=int(m[1]);t=t.replace(m[0],f'NEWSN={N+1}',1)
i=t.index('const NEWS=[');j=t.index('];',i);nw='ชาวหมู่บ้านพูดเป็นตัวเองมากขึ้น ตอนค่ำมีคำทักใหม่ และคุยกันถูกนิสัยถูกเวลา'
t=t[:j]+f",'{nw}'"+t[j:];S.F[f]=t;S.CH.add(f);E[nw]='The villagers sound more like themselves, with new evening greetings and talk that fits who they are'
for k,v in E.items():EN[k]=v
json.dump(EN,open('i18n/en.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
done()
