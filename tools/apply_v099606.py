"""v0.99606 two moves for each mini boss (src/js/38zzc_mini_moves.js); levels 6-49 take longer (need x1.8 at most)."""
import json
def ed(p,S):
    s=open(p).read()
    for a,b in S:
        assert s.count(a)==1,(p,s.count(a),a[:100]);s=s.replace(a,b)
    open(p,'w').write(s)
ed('src/order.txt',[("js/38zzb_update.js\n","js/38zzb_update.js\njs/38zzc_mini_moves.js\n")])
ed('src/js/11_host_tower.js',[
("  if(T.bk&&tg)bAI(m,T,t,pl);","  if(T.bk&&tg)bAI(m,T,t,pl);else if(T.mk)mAI(m,T,t,pl);"),
("if(T.bk){const o=bMove(m,T,t,gx,gy,sp);","if(T.bk||T.mk){const o=(T.bk?bMove:mMove)(m,T,t,gx,gy,sp);"),
(" rarTick(t);spTick(t);"," mnTick(t);rarTick(t);spTick(t);"),
])
ed('src/js/20_dragon_wings_rainbow.js',[("(T.bk||T.shd)?bOff(m,t)","(T.bk||T.shd||T.mk)?bOff(m,t)"),("if(T.bk||T.core)bDecor","if(T.bk||T.core||T.mk)bDecor")])
ed('src/js/25_boss_framework.js',[
("const bNoAtk=mm=>{if(MT[mm.t].core)return true;","const bNoAtk=mm=>{if(MT[mm.t].core||MT[mm.t].still)return true;"),
("bTxtAt(mid,'🛡 เกราะหิน! ทำลายแกนหินเรือง','#e8d6b0')","bTxtAt(mid,T.mk?'🛡 โล่กระดูก! รอ 5 วิ':'🛡 เกราะหิน! ทำลายแกนหินเรือง','#e8d6b0')"),
("k==='dive'?'🌊 ดำลงน้ำ!':'🔥 บินขึ้น!'","T.mk?'⛰ มุดดิน! ระวังใต้เท้า':k==='dive'?'🌊 ดำลงน้ำ!':'🔥 บินขึ้น!'"),
("S.ph=p;const txt=bPhTxt(T,p);","S.ph=p;if(T.mk){if(me&&dist(me.x,me.y,+e[2],+e[3])<700){bBanner('★ '+T.n,MNTX[T.mk]||'','#ffd27a',1);sfx('drum',.6)}return true}const txt=bPhTxt(T,p);"),
("if(me&&!me.dead&&bIn(v,me.x,me.y)){const D=der(me);shake=Math.max(shake,8);hurtMe(Math.max(1,Math.round(T.atk*B.m*(.9+R()*.2))-D.mdef),T,null);","if(me&&!me.dead&&bIn(v,me.x,me.y)&&!(T.mv&&t-(me.mvT||0)<450&&t>=(me.mvT||0))){const D=der(me);if(T.mv)me.mvT=t;shake=Math.max(shake,T.mv?5:8);hurtMe(Math.max(1,Math.round((T.mv?mnDmg(T,D)*(B.slow?.6:1):T.atk*B.m)*(.9+R()*.2))-D.mdef),T,null);"),
("if(B.frz&&me.hp>0)bFreeze(t,1500)","if(B.frz&&!T.mv&&me.hp>0)bFreeze(t,1500)"),
("atk:MT[v.bt].atk,bt:v.bt","atk:T.mv||MT[v.bt].atk,bt:v.bt"),
("else if(v.k==='rock'){VFX('dust'","else if(v.k==='spore'||v.k==='doom'||v.k==='sand'){const c=BZK[v.k].c;addFx('ring',v.x,v.y,0,0,600,{r:v.r,c:`rgb(${c})`});VFX('motes',v.x,v.y,0,0,1100,{r:v.r,n:22,shape:'spark',rgb:c,up:-40});if(v.k==='sand')VFX('dust',v.x,v.y+6,0,0,800,{r:v.r,n:9});sfxAt('hit',v.x,v.y,.7)}\n else if(v.k==='rock'){VFX('dust'"),
])
ed('src/js/03_data_extra.js',[("const need=lv=>{let v=0;","/* v0.99606 the first maps last longer: x1 up to Lv5, x1.8 from 12 to 35, x1 again from 50 */\nconst needK=lv=>lv<=5||lv>=50?1:lv<12?1+.8*(lv-5)/7:lv<=35?1.8:1+.8*(50-lv)/15,need=lv=>Math.floor(need1(lv)*needK(lv));\nconst need1=lv=>{let v=0;")])
p='src/js/39_start_news.js';s=open(p).read();s=s.replace("VER='0.99605'","VER='0.99606'").replace("NEWSN=242","NEWSN=244")
a="'✨ มีเวอร์ชันใหม่เมื่อไหร่ เกมขึ้นป้ายให้แตะอัปเดตได้เลย'";assert s.count(a)==1
N=[('⚔️','มินิบอสทั้ง 12 ตัวมีท่าของตัวเองตัวละ 2 ท่า ดูวงเตือนแล้วหลบ','All 12 mini bosses have two moves of their own: watch the warning and step out'),('🌱','ช่วง Lv 6–49 เลเวลขึ้นช้าลง มีเวลาเล่นแต่ละแมปนานขึ้น เลเวลเดิมไม่ลด','Lv 6–49 takes longer, so every map lasts longer. Nobody loses a level')]
s=s.replace(a,a+''.join(",'%s %s'"%(i,t) for i,t,_ in N));open(p,'w').write(s)
p='i18n/en.json';d=json.load(open(p))
for i,t,e in N:d[t]=e;d[i+' '+t]=i+' '+e
open(p,'w').write(json.dumps(d,ensure_ascii=False,indent=1))
ed('src/js/25_boss_framework.js',[("&&bIn(v,me.x,me.y)&&!(T.mv&&t-","&&bIn(v,me.x,me.y)&&!(T.mv&&v.k==='drain')&&!(T.mv&&t-"),("bTxtAt(v.mid,'ดูดเลือด +3%','#c69cff')","bTxtAt(v.mid,T.mk?'ดูดเลือดคืน!':'ดูดเลือด +3%','#c69cff')")])
p='i18n/en.json';d=json.load(open(p))
d.update({'ล็อกเป้า! ขยับหนี':'Locked on! Move away','โล่กระดูก! รอ 5 วิ':'Bone shield! Wait 5 s','มุดดิน! ระวังใต้เท้า':'Underground! Watch your feet','เห็ดระเบิด':'Bomb Mushroom','วิญญาณเลี้ยงชีพ':'Feeding Spirit','หอนเรียกฝูง':'It howls for the pack','หอนเรียกฝูง!':'It howls for the pack!','คำรามก้อง! ยืนชิดตัวจึงรอด':'A mighty roar! Safe only right next to it','ทรายดูด! หลบหลุมทราย':'Sinking sand! Avoid the pits','โล่กระดูก! รอให้หมดแล้วค่อยตี':'Bone shield! Wait until it is gone','เห็ดระเบิด! รีบทำลาย':'Bomb mushrooms! Destroy them fast','แนวน้ำแข็ง 3 เส้น':'Three lines of ice','แนวน้ำแข็ง 3 เส้น!':'Three lines of ice!','วิญญาณเลี้ยงชีพ! ทำลายก่อนมันดูดเลือด':'Feeding spirits! Destroy them before it heals','กลิ้งเด้ง 2 รอบ':'It rolls twice','กลิ้งเด้ง 2 รอบ!':'It rolls twice!','พื้นลุกไหม้! อย่ายืนแช่':'Burning ground! Do not stay there','น้ำวน! เดินออกจากกลาง':'Whirlpool! Walk out of the middle','ฝนดาวตก':'Meteor rain','ฝนดาวตก!':'Meteor rain!','ดูดเลือดคืน!':'It heals!','ดูดเลือดคืน':'It heals'})
open(p,'w').write(json.dumps(d,ensure_ascii=False,indent=1))
# warnings on pale ground (ice, sand): dark line and colour
p='src/js/25_boss_framework.js';s=open(p).read()
i=s.index('function bWarn(');j=s.index('function bGround(');w=s[i:j];n=w.count('`rgba(255,250,240,${pl})`');assert n==4,n
w=w.replace('`rgba(255,250,240,${pl})`','ln').replace("c=B.c,pl=.7+.3*Math.sin(t/70);","c=B.c2||B.c,pl=.7+.3*Math.sin(t/70),ln=B.c2?`rgba(${c},${pl})`:`rgba(255,250,240,${pl})`,kf=B.c2?1.7:1;")
for a,b in[("${.16+.2*p})`;g.fillRect(0,-w,v.L,w*2)","${(.16+.2*p)*kf})`;g.fillRect(0,-w,v.L,w*2)"),("${.08+.1*p})","${(.08+.1*p)*kf})"),("${.16+.18*p})","${(.16+.18*p)*kf})")]:
    assert w.count(a)==1,a;w=w.replace(a,b)
s=s[:i]+w+s[j:];a="Object.assign(BZK,{spore";open(p,'w').write(s)
