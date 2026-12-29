# v0.99621 from the owner's phone log of 99620 ('objects' 155 -> 7, but 192 of 279 hitches with a window open, and 72 % sharpness half of the time):
# 1) hiccups while a window is open do not make the scene coarser (they come from the window) 2) behind a big window the scene is drawn every second frame
# 3) the rainbow edge of +10 turns in 12 steps instead of every frame 4) the log has a line 'win' {kind:[seconds, hitches]}
import json,os,glob
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
def ed(f,L):
    p=D+'src/'+f;s=open(p,encoding='utf8',newline='').read()
    for a,b in L:
        assert s.count(a)==1,(f,s.count(a),a);s=s.replace(a,b)
    open(p,'w',encoding='utf8',newline='').write(s)
ed('js/33_gfx_salon_guide.js',[("if(d>40&&d<250)lg++;","if(d>40&&d<250&&!winOpen())lg++;/* v0.99621: a window's own hiccups do not blur the scene */")])
ed('js/27_flight_frame.js',[
 ("function draw(ts){","/* v0.99621: behind a big window only a strip of the scene shows: drawn every second frame while I stand still, the graphics chip is then free for the window */\nlet BHN=0;const winOpen=()=>{const e=$('#dlg');return !!e&&!e.hidden};\nfunction bhWin(){if(!me||!MAP||ENT.on||me.mv||GP.on||window.__nobh)return false;const e=$('#dlg');if(!e||e.hidden||!e.classList.contains('kafd')||e.classList.contains('popd')){BHN=0;return false}return(BHN^=1)===1}\nfunction draw(ts){"),
 ("if(feelHold(pt0))logic()","if(feelHold(pt0)||bhWin())logic()"),
])
ed('page/styles.html',[("animation:tcR 3s linear infinite","animation:tcR 3s steps(12) infinite")])
ed('js/27c_perf_rec.js',[
 (" D.T+=dt;const mi="," if(SMOF.k.endsWith('|ui')){const W=D.w||(D.w={}),k=dlgKind||'?',w=W[k]||(W[k]=[0,0]);w[0]+=dt/1000;if(dt>50)w[1]++}\n D.T+=dt;const mi="),
 ("(D.q?'\\nsharp '","(D.w?'\\nwin '+JSON.stringify(Object.fromEntries(Object.entries(D.w).map(([k,v])=>[k,[Math.round(v[0]),v[1]]]))):'')+(D.q?'\\nsharp '"),
])
N='📱 เปิดหน้าต่างแล้วลื่นขึ้น และฉากไม่เบลอลงเพราะหน้าต่างอีก'
E_='📱 Windows run smoother, and opening them no longer blurs the scene'
p=D+'src/js/39_start_news.js';s=open(p,encoding='utf8').read();i=s.find('const NEWS=[');j=s.find("'];",i);open(p,'w',encoding='utf8').write(s[:j]+"','"+N+s[j:])
v=c=0
for f in glob.glob(D+'src/**/*.*',recursive=True):
    if not f.endswith(('.js','.html','.json')):continue
    s=open(f,encoding='utf8',newline='').read();t=s.replace("VER='0.99620'","VER='0.99621'").replace('NEWSN=267','NEWSN=268')
    if t!=s:v+=s.count("VER='0.99620'");c+=s.count('NEWSN=267');open(f,'w',encoding='utf8',newline='').write(t)
print('ver',v,'news',c)
p=D+'i18n/en.json';d=json.load(open(p,encoding='utf8'));d[N]=E_;d[N.split(' ',1)[1]]=E_.split(' ',1)[1];json.dump(d,open(p,'w',encoding='utf8'),ensure_ascii=False,indent=1)
