# v0.99620 from the owner's phone log of 99619: 155 hitches 'objects' at the start in the field, then 50 % sharpness for the whole session.
# 1) my own pose pictures were keyed by the real scale (DPR*Z) and the glow switch, so each automatic sharpness step threw them away: more hitches -> next step. Now DPS*Z, like all other pictures.
# 2) during a hiccup trial (SG.on, up to 8 min) steps under .72 could not come back
import json,os,glob
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
def ed(f,L):
    p=D+'src/js/'+f;s=open(p,encoding='utf8',newline='').read()
    for a,b in L:
        assert s.count(a)==1,(f,s.count(a),a);s=s.replace(a,b)
    open(p,'w',encoding='utf8',newline='').write(s)
ed('16_hud_dialog_draw.js',[
 ("M0=g.getTransform(),hs=Math.hypot(M0.a,M0.b)||1,P0=","M0=g.getTransform(),hr=Math.hypot(M0.a,M0.b)||1,hs=hr*(DPS/DPR)/* v0.99620: like the other pictures, not tied to the automatic sharpness */,P0="),
 ("(Math.abs(M0.a)===hs?.002:.05)","(Math.abs(M0.a)===hr?.002:.05)"),
 ("+(o.__w?1:0)+NOSH+NOGLW+(GFX>0?'':'L')+NORIM+HTN+jy","+(o.__w?1:0)+NOSH+(GFX>0?'':'L')+NORIM+HTN+jy"),
 ("k=sigKey(o),s0=SIGT.get(k),h0=HTL;o.atkA=at;","k=sigKey(o),s0=SIGT.get(k),h0=HTL,ng=NOGLW;NOGLW=0;/* drawn once: the glow costs nothing later */o.atkA=at;"),
 ("F.B)}finally{HTL=h0;","F.B)}finally{HTL=h0;NOGLW=ng;"),
])
ed('33_gfx_salon_guide.js',[
 ("if(t-G.up<60000)G.m=Math.min(8,G.m*2);","G.m=t-G.up<60000?Math.min(3,G.m*2):1;"),
 ("the wait doubles (8 min at most)","the wait doubles (3 min at most, since v0.99620; it was 8)"),
 ("k>0&&t>lockT&&!SG.on){","k>0&&t>lockT&&(!SG.on||k>3)/* below .72 the calm rule works during a trial too */){"),
])
# 3) 27c_perf_rec.js: the log also says when the sharpness moved (D.q, line 'sharp'); done by hand after this script
N='📱 ภาพคมชัดนานขึ้น และช่วงแรกที่ทุ่งลูมินาลื่นขึ้นบนมือถือ'
E_='📱 The picture stays sharp longer, and the first minutes in Lumina Field run smoother on phones'
p=D+'src/js/39_start_news.js';s=open(p,encoding='utf8').read();i=s.find('const NEWS=[');j=s.find("'];",i);open(p,'w',encoding='utf8').write(s[:j]+"','"+N+s[j:])
c=v=0
for f in glob.glob(D+'src/**/*.*',recursive=True):
    if not f.endswith(('.js','.html','.json')):continue
    s=open(f,encoding='utf8',newline='').read();t=s.replace("VER='0.99619'","VER='0.99620'").replace('NEWSN=266','NEWSN=267')
    if t!=s:v+=s.count("VER='0.99619'");c+=s.count('NEWSN=266');open(f,'w',encoding='utf8',newline='').write(t)
print('ver',v,'news',c)
p=D+'i18n/en.json';d=json.load(open(p,encoding='utf8'));d[N]=E_;d[N.split(' ',1)[1]]=E_.split(' ',1)[1];json.dump(d,open(p,'w',encoding='utf8'),ensure_ascii=False,indent=1)
