import re,json,subprocess,sys
P='/home/claude/src/proj/';S=P+'src/js/'
def ed(f,L):
    t=open(S+f,encoding='utf8',newline='').read()
    for a,b in L:assert t.count(a)==1,(f,t.count(a),a[:90]);t=t.replace(a,b)
    open(S+f,'w',encoding='utf8',newline='').write(t)
ed('16_hud_dialog_draw.js',[
("const ib=q=>'ibt'.includes(q.slice(-1)),sty=nb||","const ib=q=>'ibt'.includes(q.slice(-1));let sty=nb||"),
("?HMF:null),jb=mine&&pjOn()","?HMF:null);if(!sty&&mine&&!HWM&&!atk&&!hh&&!window.__nonear&&pjOn()){sty=hNear(key.slice(0,key.length-st.length),st);if(sty){HMF=sty;HMK=mk}}const jb=mine&&pjOn()"),
("/* the ring on the ground, shared by everyone","""/* v0.99675 back from a swing, a hit or a spell: a ready picture of the same stance (or the same step) stays until the right one is there. Each of them was drawn whole: a small jerk after every blow. b = key up to the stance, st = 'i3/37' */
function hNear(b,st){const m=/^(.*?)(\\d+)\\/(\\d+)$/.exec(st);if(!m)return null;const i=+m[2],n=+m[3],at=(p,j,k)=>HFS.get(b+p+((j%k)+k)%k+'/'+k),find=(p,i,k)=>{for(let d=0;d<=k>>1;d++){const F=at(p,i+d,k)||at(p,i-d,k);if(F)return F}return null};
 if(m[1]==='w')for(let k=14;k<n;k+=14){const F=at('w',i+k,n);if(F)return F}/* the same step of another round */
 let F=find(m[1],i,n);if(!F&&/^[bt]/.test(m[1]))for(const k of HFS.keys())if(k.startsWith(b+'i')||k.startsWith(b+'b')){F=HFS.get(k);break}return F}
/* the ring on the ground, shared by everyone""")])
f='39_start_news.js';t=open(S+f,encoding='utf8').read();assert "VER='0.99674'" in t;t=t.replace("VER='0.99674'","VER='0.99675'");m=re.search(r'NEWSN=(\d+)',t);t=t.replace(m[0],f'NEWSN={int(m[1])+1}',1)
i=t.index('const NEWS=[');j=t.index('];',i);n='สู้ในชุดที่เพิ่งเปลี่ยนลื่นขึ้น ไม่กระตุกหลังฟันแต่ละครั้ง'
open(S+f,'w',encoding='utf8').write(t[:j]+f",'⚔️ {n}'"+t[j:])
p=P+'i18n/en.json';E=json.load(open(p,encoding='utf8'));E[n]='Fighting in a new outfit is smoother: no small jerk after each blow';json.dump(E,open(p,'w',encoding='utf8'),ensure_ascii=False,indent=1)
subprocess.run([sys.executable,P+'tools/build.py'],check=True)
