"""v0.9.19: automatic local backups + hit feel.
 - snapTake(d): on save, at most every 10 min per character, keeps a backup code (bakEnc) — 3 per character, 12 total — in localStorage 'lumina-snap';
   skipped if the level went down (likely damaged). 💾 backup screen lists them; restoring uses the existing restore path (same anti-dupe rule:
   only characters that are gone from the slots can be restored).
 - hit feel: knockback (visual), white silhouette flash, squash, short hit-stop of the monster's animation (45 ms, 95 ms on crit), crit shake + ring,
   small shard burst + ring when a normal monster dies."""
import sys,os
D=os.path.dirname(os.path.abspath(__file__))
P=sys.argv[1] if len(sys.argv)>1 else os.path.join(D,'..','index.html')
s=open(P).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:100],s.count(a));s=s.replace(a,b)
# ---------- backups
rep("function save(force){if(!me||KICKED)return;const d=ser();if(me.gm){gmSave=d;try{localStorage.setItem(GMK,JSON.stringify(d))}catch(e){}}else{slots[me.slot]=d;writeLocal()}",
"""const SNK='lumina-snap';
function snapAll(){try{const a=JSON.parse(localStorage.getItem(SNK)||'[]');return Array.isArray(a)?a.filter(x=>x&&typeof x.code==='string'):[]}catch(e){return[]}}
const snapKey=d=>String(d.fid||'')+'|'+String(d.n||'');
function snapTake(d,force){if(!d||d.gm||!valid(d))return false;const t=Date.now(),k=snapKey(d);let a=snapAll();const mine=a.filter(x=>x.k===k),last=mine[mine.length-1];
 if(!force&&last&&t-last.t<600000)return false;if(last&&(d.lv|0)<(last.lv|0))return false;let code;try{code=bakEnc(d)}catch(e){return false}
 a.push({k,n:clip(String(d.n||'?'),16),lv:d.lv|0,z:d.z|0,c:d.c,t,code});const per={};a=a.reverse().filter(x=>((per[x.k]=(per[x.k]|0)+1)<=3)).reverse().slice(-12);
 for(let i=0;i<4;i++){try{localStorage.setItem(SNK,JSON.stringify(a));return true}catch(e){a.shift()}}return false}
function snapHtml(inGame){const a=snapAll();if(!a.length)return'';return`<section><h4>🕒 จุดสำรองอัตโนมัติ (ในเครื่องนี้)</h4><p>เกมเก็บเซฟไว้ให้เองทุก 10 นาทีที่เล่น ตัวละครละ 3 จุด ใช้กู้ตัวละครที่หายหรือเซฟเสีย</p>
 ${a.map((x,i)=>({x,i})).reverse().map(({x,i})=>`<div class="bb" style="align-items:center;margin:4px 0"><span style="flex:1">${esc(x.n)} · Lv ${x.lv} · ${(x.z|0).toLocaleString()} z · ${esc(ago(x.t))}</span>${inGame?'':`<button data-bk="snap" data-si="${i}">กู้จุดนี้</button>`}</div>`).join('')}${inGame?'<p>กู้ได้ที่หน้าเลือกตัวละคร (ออกจากห้องก่อน)</p>':''}<p id="bkMsg3"></p></section>`}
function save(force){if(!me||KICKED)return;const d=ser();if(me.gm){gmSave=d;try{localStorage.setItem(GMK,JSON.stringify(d))}catch(e){}}else{slots[me.slot]=d;writeLocal();try{snapTake(d)}catch(e){}}""")
rep("${inGame?'<section><h4>📥 กู้เซฟ</h4>","${snapHtml(inGame)}${inGame?'<section><h4>📥 กู้เซฟ</h4>")
rep("if(k==='x')o.remove();","if(k==='x')o.remove();else if(k==='snap'){const x=snapAll()[+b.dataset.si],ti=o.querySelector('#bkIn'),lb=o.querySelector('[data-bk=load]');if(x&&ti&&lb){ti.value=x.code;lb.scrollIntoView({block:'center'});lb.click()}}")
# ---------- hit feel
rep("function dealt(m,dmg,prov,st,sd){m.fl=now();","""function mobWhite(S){if(S.wh)return S.wh;const c=document.createElement('canvas');c.width=S.c.width;c.height=S.c.height;const q=c.getContext('2d');q.drawImage(S.c,0,0);q.globalCompositeOperation='source-in';q.fillStyle='#fff';q.fillRect(0,0,c.width,c.height);return S.wh=c}
function hitFeel(m){const t=now(),cr=m.crT&&t-m.crT<60;m.kbT=t;m.kbA=me?Math.atan2(m.ry-me.y,m.rx-me.x):0;m.hsT=t;m.hsD=cr?95:45;if(cr){shake=Math.max(shake,4);const T=MT[m.t];if(T&&GFX>0)addFx('ring',m.rx,m.ry-T.r*(T.sc||1),0,0,260,{r:22,c:'#fff3b0'})}}
function dealt(m,dmg,prov,st,sd){m.fl=now();try{hitFeel(m)}catch(e){}""")
rep("if(dmg>0){if(act(me,'epo'))dealt(m,d2,0,3,6000);else dealt(m,d2);","if(dmg>0){if(cr)m.crT=now();if(act(me,'epo'))dealt(m,d2,0,3,6000);else dealt(m,d2);")
rep("function drawMob(m,t,bodyOnly){const T=MT[m.t];if(!T)return;","function drawMob(m,t,bodyOnly){const T=MT[m.t];if(!T)return;const tH=m.hsT&&t-m.hsT>=0&&t-m.hsT<(m.hsD||45)?m.hsT:t;")
rep("const q=Math.floor((((t/1000*5+(m.ph||0))%6.2832)+6.2832)%6.2832/6.2832*MFR)%MFR,S=mobSprite(T,m.t,q)","const q=Math.floor((((tH/1000*5+(m.ph||0))%6.2832)+6.2832)%6.2832/6.2832*MFR)%MFR,S=mobSprite(T,m.t,q)")
rep("br=m.dying?0:Math.sin(t/430+(m.ph||0))*.022","br=m.dying?0:Math.sin(tH/430+(m.ph||0))*.022")
rep("g.save();g.translate(m.rx+ap*7*f+(hit?(R()-.5)*4:0),m.ry);g.scale(sx*f*EK,sy*EK);",
    "const kbp=m.kbT?(t-m.kbT)/170:1,kb=kbp>=0&&kbp<1?(1-kbp)*(1-kbp)*(boss?4:9):0,hq=hit&&!m.dying?1-hitP/150:0;g.save();g.translate(m.rx+ap*7*f+(hit?(R()-.5)*4:0)+Math.cos(m.kbA||0)*kb,m.ry+Math.sin(m.kbA||0)*kb*.5);g.scale(sx*f*EK*(1+.1*hq),sy*EK*(1-.08*hq));")
rep("const fl=hit?.6*(1-hitP/150):m.dying?Math.max(0,.7-m.dying*3):0;if(fl>0){g.globalCompositeOperation='lighter';g.globalAlpha*=fl;g.drawImage(S.c,S.x,S.y,S.w,S.h);g.globalCompositeOperation='source-over'}",
    "if(hq>0){g.globalAlpha*=.8*hq;g.drawImage(mobWhite(S),S.x,S.y,S.w,S.h)}else{const fl=m.dying?Math.max(0,.7-m.dying*3):0;if(fl>0){g.globalCompositeOperation='lighter';g.globalAlpha*=fl;g.drawImage(S.c,S.x,S.y,S.w,S.h);g.globalCompositeOperation='source-over'}}")
rep(" for(let i=0;i<(T.boss?30:12);i++)addFx('pt',"," if(!T.boss&&GFX>0){VFX('shards',x,y-T.r,0,0,650,{r:T.r*2.2+20,n:9,rgb:'255,250,235',sz:4,grav:1,lift:50});addFx('ring',x,y-T.r*.5,0,0,350,{r:T.r*1.6+14,c:'#ffffff'})}\n for(let i=0;i<(T.boss?30:12);i++)addFx('pt',")
rep("const VER='0.9.18',NEWSD='10 ธ.ค.',NEWSN=7;","const VER='0.9.19',NEWSD='10 ธ.ค.',NEWSN=8;")
i=s.find("const NEWS=[");j=s.find("];",i)
s=s[:j]+",'ตีมันขึ้น: มอนกะพริบขาว ถูกผลักถอย ค้างแวบตอนโดน คริติคอลจอสั่น มอนตายแตกเป็นประกาย · 💾 สำรองเซฟอัตโนมัติทุก 10 นาที (ตัวละครละ 3 จุด) กู้ได้ที่หน้าสำรอง/กู้เซฟ'"+s[j:]
open(P,'w').write(s)
print('ok v0.9.19')
