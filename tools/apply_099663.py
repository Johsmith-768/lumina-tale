import re,json,subprocess,sys
P='/home/claude/src/proj/';S=P+'src/'
def ed(f,L):
    t=open(S+f,encoding='utf8',newline='').read()
    for a,b in L:
        assert t.count(a)==1,(f,t.count(a),a[:80]);t=t.replace(a,b)
    open(S+f,'w',encoding='utf8',newline='').write(t)
t=open(S+'js/21b_hunt.js',encoding='utf8').read()
i=t.index('const HBPIC={}');j=t.index('function hbLeft()')
t=t[:i]+"""/* the whole beast, cut to its own edges: no feet or weapon falls outside the frame (v0.99663) */
const HBPIC={};function hbPic(ti){if(HBPIC[ti])return HBPIC[ti];if(!MT[ti])return'';const sz=640,oc=rcv(sz,sz),sg=g;g=oc.getContext('2d',{willReadFrequently:true});g.translate(sz/2,sz*.66);g.scale(2,2);try{drawMob({t:ti,rx:0,ry:0,fl:-1e9,atkA:-1e9,f:1,ph:0,hp:1,st:0},0,true)}catch(e){}finally{g=sg}
 const d=oc.getContext('2d').getImageData(0,0,sz,sz).data;let a=sz,b=sz,c=-1,e=-1;for(let y=0;y<sz;y+=2)for(let x=0;x<sz;x+=2)if(d[(y*sz+x)*4+3]>60){if(x<a)a=x;if(x>c)c=x;if(y<b)b=y;if(y>e)e=y}
 if(c<0)return'';a=Math.max(0,a-4);b=Math.max(0,b-4);c=Math.min(sz,c+6);e=Math.min(sz,e+6);const k=Math.min(1,280/Math.max(c-a,e-b)),o=rcv(Math.ceil((c-a)*k),Math.ceil((e-b)*k));o.getContext('2d').drawImage(oc,a,b,c-a,e-b,0,0,o.width,o.height);return HBPIC[ti]=o.toDataURL()}
const HBCH='<svg viewBox="0 0 64 56" width="58" height="51" aria-hidden="true" style="flex:none"><path d="M7 25C7 11 14 5 23 5h18c9 0 16 6 16 20z" fill="#c9803c" stroke="#4a2810" stroke-width="2.4"/><path d="M12 20c1-7 5-10 11-10h16" fill="none" stroke="#f0b878" stroke-width="2.6" stroke-linecap="round"/><path d="M7 25h50v22a4 4 0 0 1-4 4H11a4 4 0 0 1-4-4z" fill="#a8602a" stroke="#4a2810" stroke-width="2.4"/><path d="M9 36h46" stroke="#7a4218" stroke-width="1.6"/><path d="M15 6.5v44M49 6.5v44" stroke="#4a2810" stroke-width="7.4"/><path d="M15 8v41.6M49 8v41.6" stroke="#f2c04a" stroke-width="4.4"/><path d="M6 25h52" stroke="#4a2810" stroke-width="6.4"/><path d="M7.4 25h49.2" stroke="#f2c04a" stroke-width="3.6"/><rect x="25.5" y="20" width="13" height="14" rx="3" fill="#ffe08a" stroke="#4a2810" stroke-width="2.2"/><circle cx="32" cy="26" r="2.1" fill="#4a2810"/><path d="M32 26v4.4" stroke="#4a2810" stroke-width="2"/></svg>';
"""+t[j:]
i=t.index(" const card=(x,i)=>");j=t.index(" const nd=H.b.filter",i)
t=t[:i]+""" const card=(x,i)=>{const T=MT[x.t]||{n:x.n,lv:0},Y=HB_TY[x.ty],w=hbRw(x),done=x.have>=x.need,M=MAPS[x.map];
  return`<div class="hbc${x.cl?' hbd':''}"><i class="hbpin"></i><div class="hbp"><img src="${hbPic(x.t)}" alt=""></div>
  <div class="hbx"><div class="hbt"><b>ประกาศจับ</b><span style="background:${Y.c}">หมาย${Y.nm}</span></div><div class="hbn">${esc(T.n)}</div><div class="hbm"><span>Lv${T.lv}</span> <span>${esc(M?M.n:'')}</span></div>
  <div class="hbb"><i style="width:${cl(x.have/x.need,0,1)*100}%"></i><b>${Math.min(x.have,x.need)} / ${x.need}</b></div>
  <div class="hbf"><div class="hbr"><span>EXP ${w.exp.toLocaleString()}</span><span>💰 ${w.z.toLocaleString()}</span></div>${x.cl?'':done?`<button class="big" data-hbdo="${i}">ส่งหมาย</button>`:H.rr?'':`<button data-hbrr="${i}" ${me.z>=HB_RR?'':'disabled'}>🔄 เปลี่ยน <small>${HB_RR.toLocaleString()}z</small></button>`}</div></div>
  ${x.cl?'<div class="hbs">สำเร็จ!</div>':''}</div>`};
"""+t[j:]
i=t.index(' <div class="hbch">');j=t.index("${H.ch?'<small",i)
t=t[:i]+""" <div class="hbch">${HBCH}<div class="hbct"><b>หีบหมายล่า</b><span>🪙 เหรียญนักผจญภัย 60</span><span>🃏 การ์ดสุ่มจากมอนในหมาย</span></div>
 """+t[j:]
a=""":'ยังไม่ครบ'}</button>`}</div>`;"""
assert t.count(a)==1
t=t.replace(a,""":`ส่งแล้ว ${nd}/${H.b.length}`}</button>`}</div><p class="kft">เปิดหีบครบ 4 สัปดาห์ ได้ฉายา <b>นักล่าค่าหัว</b> (${Math.min(me.hbw|0,4)}/4)</p>`;""")
open(S+'js/21b_hunt.js','w',encoding='utf8').write(t)
p='page/styles.html';t=open(S+p,encoding='utf8',newline='').read()
i=t.index('.hbw{background');j=t.index('}',t.index('.hbs{position'))+1;k=t[i:j];extra=[m for m in re.findall(r'\.[a-zA-Z][\w-]*',re.sub(r'\{[^}]*\}','',k)) if not m.startswith('.hb')];assert not extra,extra
m=re.search(r'\.hbch\{[^}]*\}',t);assert m
if not(i<=m.start()<j):t=t.replace(m[0],'');i=t.index('.hbw{background');j=t.index('}',t.index('.hbs{position'))+1
t=t[:i]+""".hbw{background:linear-gradient(#8a5a2e,#6e4320);border-radius:12px;padding:16px 11px 13px;box-shadow:inset 0 0 0 3px #a8784a,inset 0 0 20px rgba(0,0,0,.4)}.hbg{display:grid;grid-template-columns:minmax(0,1fr);gap:15px}
.hbc{position:relative;display:flex;gap:10px;align-items:stretch;background:linear-gradient(#f9ecce,#efd9ac);border:2px solid #b8935a;border-radius:8px;padding:10px;box-shadow:0 3px 0 #9a7642,0 5px 8px rgba(0,0,0,.25),inset 0 0 18px rgba(120,80,30,.16);color:#4a2a08}
.hbpin{position:absolute;top:-7px;left:50%;width:15px;height:15px;margin-left:-7px;border-radius:50%;background:radial-gradient(circle at 35% 35%,#ff8a7a,#b02a1a);box-shadow:0 2px 2px rgba(0,0,0,.35)}
.hbp{flex:none;width:104px;min-height:118px;padding:7px;box-sizing:border-box;background:radial-gradient(#fff8e6,#e8cf9c);border:1.5px solid #b8935a;border-radius:6px;position:relative}.hbp img{position:absolute;inset:7px;width:calc(100% - 14px);height:calc(100% - 14px);object-fit:contain}
.hbx{flex:1;min-width:0;display:flex;flex-direction:column}.hbt{display:flex;align-items:center;justify-content:space-between;gap:6px;white-space:nowrap}.hbt b{font:900 14px serif;color:#7a5424}.hbt span{font-size:11px;font-weight:800;color:#fff;border-radius:9px;padding:2px 9px}
.hbn{font-weight:800;font-size:16px;line-height:1.3;margin-top:2px;text-wrap:balance}.hbm{font-size:12px;line-height:1.35;color:#6e4c22}.hbm span{display:inline-block}.hbm span:first-child{font-weight:800;margin-right:3px}
.hbb{position:relative;margin:6px 0;height:18px;border-radius:9px;background:#cfb27f;overflow:hidden;border:1px solid #9a7642}.hbb i{display:block;height:100%;background:linear-gradient(#ffd75a,#e09a18)}.hbb b{position:absolute;inset:0;text-align:center;font-size:12px;line-height:17px;color:#3a2006}
.hbf{display:flex;align-items:center;justify-content:space-between;gap:8px;margin-top:auto}.hbr{display:flex;flex-direction:column;font-size:12px;font-weight:700;line-height:1.35;color:#5a3a14;white-space:nowrap}.hbf button{flex:none;width:auto;min-width:0;margin:0;padding:0 11px;min-height:38px;font-size:13px;white-space:nowrap}.hbf button small{font-size:11px;font-weight:700;color:inherit}
.hbd .hbp,.hbd .hbx{opacity:.55}.hbs{position:absolute;top:50%;left:50%;transform:translate(-50%,-50%) rotate(-10deg);border:3px solid #c0281a;color:#c0281a;font:900 21px sans-serif;padding:2px 12px;border-radius:6px;background:rgba(255,240,230,.8);white-space:nowrap;pointer-events:none}
.hbch{display:flex;align-items:center;gap:10px;margin-top:12px;padding:10px;border-radius:12px;background:#fff6dc;border:1.5px solid #e0c080}.hbct{flex:1;min-width:0;display:flex;flex-direction:column;font-size:12.5px;line-height:1.45}.hbct b{font-size:15px}"""+t[j:]
open(S+p,'w',encoding='utf8',newline='').write(t)
f='js/39_start_news.js';t=open(S+f,encoding='utf8').read().replace("VER='0.99662',NEWSD='1 ม.ค.'","VER='0.99663',NEWSD='2 ม.ค.'");assert "0.99663" in t;m=re.search(r'NEWSN=(\d+)',t);t=t.replace(m[0],f'NEWSN={int(m[1])+1}',1)
i=t.index('const NEWS=[');j=t.index('];',i);nw='หน้าหมายล่าจัดใหม่ ใบประกาศตรงแนว ตัวหนังสือใหญ่ขึ้น เห็นมอนสเตอร์เต็มตัว'
open(S+f,'w',encoding='utf8').write(t[:j]+f",'{nw}'"+t[j:])
p=P+'i18n/en.json';E=json.load(open(p,encoding='utf8'));E.update({nw:'The Hunt Board has a new layout: notices line up, the text is bigger and every monster is shown whole','การ์ดสุ่มจากมอนในหมาย':'A random card from the hunted monsters','เปิดหีบครบ 4 สัปดาห์ ได้ฉายา':'Open the chest in 4 weeks to earn the title'});json.dump(E,open(p,'w',encoding='utf8'),ensure_ascii=False,indent=1)
subprocess.run([sys.executable,P+'tools/build.py'],check=True)
