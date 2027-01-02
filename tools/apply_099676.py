import re,json,subprocess,sys
P='/home/claude/src/proj/';S=P+'src/js/'
def ed(f,L):
    t=open(S+f,encoding='utf8',newline='').read()
    for a,b in L:assert t.count(a)==1,(f,t.count(a),a[:90]);t=t.replace(a,b)
    open(S+f,'w',encoding='utf8',newline='').write(t)
ed('22c_garden.js',[("g.fillStyle='#f0ffaa';g.globalAlpha=a;dotPut(x,y,1.2,1.2);g.globalAlpha=a*.25;dotPut(x,y,3.4,3.4)}","g.globalAlpha=a;flyPut(x,y,'#f0ffaa',1.2,3.4,.25)}"),
("/* one butterfly","/* one butterfly") if False else ("const DOTC=new Map();","/* v0.99676 a firefly: the spot and its glow are one picture (were two each) */\nconst FLYC=new Map();function flyPut(x,y,k,r,R,ha){const K=k+r+R;let c=FLYC.get(K);if(!c){if(FLYC.size>60)FLYC.clear();c=document.createElement('canvas');c.width=c.height=48;const q=c.getContext('2d');q.fillStyle=k;q.globalAlpha=ha;q.beginPath();q.arc(24,24,21.6,0,7);q.fill();q.globalAlpha=1;q.beginPath();q.arc(24,24,21.6*r/R,0,7);q.fill();FLYC.set(K,c)}const s=R*1.111;g.drawImage(c,x-s,y-s,s*2,s*2)}\nconst DOTC=new Map();")])
ed('22_scenery.js',[("g.fillStyle=a.c;dotPut(a.x,a.y,2,2);g.globalAlpha*=.35;dotPut(a.x,a.y,6,6)}","flyPut(a.x,a.y,a.c,2,6,.35)}")])
ed('27c_perf_rec.js',[("b.n++;b.T+=dt;","if(SMOF.hn!=null)b.nw=(b.nw||0)+Math.max(0,HFN-SMOF.hn);SMOF.hn=HFN;b.n++;b.T+=dt;"),
("'mob'+r.mo,'pl'+r.pl,","'mob'+r.mo,'pl'+r.pl,'new'+Math.round((D.b[r.k].nw||0)*60/Math.max(1,r.sec))+'/m',"),
("+'\\n'+poseTxt()+","+(D.pc?'\\npace '+D.pc.map(q=>q.join(':')).join(' '):'')+'\\n'+poseTxt()+")])
open(S+'38zzw_forest.js','w',encoding='utf8').write(open('/tmp/38zzw.js',encoding='utf8').read())
o=open(P+'src/order.txt').read();open(P+'src/order.txt','w').write(o.replace('js/38zzv_arrive.js\n','js/38zzv_arrive.js\njs/38zzw_forest.js\n'))
f='39_start_news.js';t=open(S+f,encoding='utf8').read();assert "VER='0.99675'" in t;t=t.replace("VER='0.99675'","VER='0.99676'");m=re.search(r'NEWSN=(\d+)',t);t=t.replace(m[0],f'NEWSN={int(m[1])+1}',1)
i=t.index('const NEWS=[');j=t.index('];',i);n='ป่านิลวันเบาเครื่องขึ้น ภาพเหมือนเดิม'
open(S+f,'w',encoding='utf8').write(t[:j]+f",'🌲 {n}'"+t[j:])
p=P+'i18n/en.json';E=json.load(open(p,encoding='utf8'));E[n]='Nilawan Forest is lighter on your device and looks the same';json.dump(E,open(p,'w',encoding='utf8'),ensure_ascii=False,indent=1)
subprocess.run([sys.executable,P+'tools/build.py'],check=True)
