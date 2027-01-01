import sys,os,re,json
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import srcpatch as S
from srcpatch import rep,done
f='js/38zzd6_wolves.js';t=S.F[f]
def r(a,b):
    global t;assert t.count(a)==1,(t.count(a),a);t=t.replace(a,b)
r("I:['wolf1','wolf2','wolf3','wolf4']","/* 0 his plan · 1 the pile · 2 woof · 3 chewing · 4 the lid · 5 the axe · 6 the shadow · 7 the fall · 8 the badge; 5-9 came with v0.99661 (private/wolves_scene3.js). A picture never shows the joke before the line does. */I:['wolf5','wolf1','wolf6','wolf2','wolf7','wolf8','wolf3','wolf4','wolf9']")
r("[0,'กลิ้งลงเนินสองรอบ","{p:1},[0,'กลิ้งลงเนินสองรอบ")
r("{p:1},[0,'ไม่นานนัก","[0,'ไม่นานนัก")
r("[0,'สิ่งที่คุณยายได้ยินคือ","{p:2},[0,'สิ่งที่คุณยายได้ยินคือ")
r("[0,'ห้านาทีต่อมา","{p:3},[0,'ห้านาทีต่อมา")
r("[0,'พอคุณยายหยิบฝาหม้อ","{p:4},[0,'พอคุณยายหยิบฝาหม้อ")
r("{p:2},[0,'คืนนั้น","{p:5},[0,'คืนนั้น")
r("[0,'เงาบนผาหินพุ่งสูงขึ้น","{p:6},[0,'เงาบนผาหินพุ่งสูงขึ้น")
r("[0,'คุณขยับตะเกียง","{p:6},[0,'คุณขยับตะเกียง")
r("{p:3},[0,'ตั้งแต่นั้นมา","{p:1},[0,'ตั้งแต่นั้นมา")
r("[0,'ตุ๊บ!!! นกบิน","{p:7},[0,'ตุ๊บ!!! นกบิน")
r("[0,'ตุ๊บคาบป้ายไม้","{p:8},[0,'ตุ๊บคาบป้ายไม้")
S.F[f]=t;S.CH.add(f)
# a long tale fetches the first four pictures, then always the next three
rep('<img alt="" draggable="false" src="${WM.dir}tale_${q}-1.webp">`).join(\'\')}<div class="t">','<img alt="" draggable="false" data-s="${WM.dir}tale_${q}-1.webp">`).join(\'\')}<div class="t">')
rep("o.querySelectorAll('img').forEach((m,i)=>m.classList.toggle('on',i===P.pic));tlFit()}","o.querySelectorAll('img').forEach((m,i)=>{if(i<=P.pic+3&&m.dataset.s){m.src=m.dataset.s;delete m.dataset.s}m.classList.toggle('on',i===P.pic)});tlFit()}")
rep("VER='0.99660'","VER='0.99661'")
f='js/39_start_news.js';t=S.F[f];m=re.search(r'NEWSN=(\d+)',t);t=t.replace(m[0],f'NEWSN={int(m[1])+1}',1)
i=t.index('const NEWS=[');j=t.index('];',i);nw='เรื่องเจ้าป่าสามหัวมีภาพเพิ่ม 5 ภาพ รวมเป็น 9 · ใครอ่านจบแล้วเปิดดูใหม่ได้จากชั้นหนังสือ'
t=t[:j]+f",'{nw}'"+t[j:];S.F[f]=t;S.CH.add(f)
p='i18n/en.json';EN=json.load(open(p,encoding='utf8'));EN[nw]='The Three-Headed Lord has 5 new pictures, 9 in all · If you have finished it, open it again from the bookshelf'
json.dump(EN,open(p,'w',encoding='utf8'),ensure_ascii=False,indent=1)
done()
