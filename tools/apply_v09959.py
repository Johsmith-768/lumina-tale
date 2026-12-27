"""v0.9.9959 the resolution also follows hiccups (phone A/B in a fight: 1x = 30 long frames a minute instead of 165)."""
import json
def ed(p,S):
    s=open(p).read()
    for a,b in S:
        assert s.count(a)==1,(p,s.count(a),a[:90]);s=s.replace(a,b)
    open(p,'w').write(s)
ed('src/js/33_gfx_salon_guide.js',[
("/* v0.8.34 dynamic resolution:","""/* v0.9.9959 hiccups: the average may be fine (50 fps) while 60-200 frames a minute take over 40 ms, because the graphics chip is late. q = such frames in the last 2 s.
   5 or more in 6 s: coarser (.72, then .5). After 6 s it is judged: not at least 40 % fewer = the pixels are not to blame, sharp again and no new try for 3 min.
   Sharp again after a calm minute; comes the trouble back within a minute, the wait doubles (8 min at most). Returns the new step or -1 */
const SG={L:[],s0:0,nst:0,m:1,on:0,up:-1e9,hold:0};
function sgStep(q,t,k,a){const G=SG;G.L.push(q);if(G.L.length>3)G.L.shift();if(G.L.length<3)return-1;const s=G.L[0]+G.L[1]+G.L[2];
 if(G.s0){if(s>G.s0*.6){G.L=[];if(k<5)return 5;G.s0=0;G.on=0;G.nst=t+180000;return 1}G.s0=0;return-1}
 if(G.on&&s>=5&&k<5&&t<G.hold){G.s0=s;G.L=[];return 5}
 if(!G.on&&s>=5&&k<5&&t>=G.nst){if(t-G.up<60000)G.m=Math.min(8,G.m*2);G.s0=s;G.on=1;G.hold=t+60000*G.m;G.L=[];return k<3?3:5}
 if(G.on&&t>G.hold&&s<=1&&a<18.5){G.on=0;G.up=t;G.L=[];return 1}return-1}
/* v0.8.34 dynamic resolution:"""),
("let k=0,sl=0,sls=0,","let k=0,lg=0,sl=0,sls=0,"),
("if(d<250){fs+=d;fn++}","if(d>40&&d<250)lg++;if(d<250){fs+=d;fn++}"),
("if(fpWarm(performance.now())){good=0;bad=0;em=0}","const lq=lg*2000/(t-t0);lg=0;if(fpWarm(performance.now())){good=0;bad=0;em=0;SG.L=[]}else if(!FPSC&&a>0&&a<=24&&vPerf<16&&(!navigator.webdriver||window.__sgT)&&(SG.k=sgStep(lq,t,k,a))>=0){k=SG.k;bad=0;good=0;lockT=t+20000;NOGLW=k>=1?1:0;if(DRS!==st[k]){DRS=st[k];DRSP=1}}"),
("if(a&&a<18&&!FPSC&&k>0&&t>lockT)","if(a&&a<18&&!FPSC&&k>0&&t>lockT&&!SG.on)"),
])
ed('src/js/00_core.js',[("if(GPLR)DPR=1;","if(GPLR)DPR=Math.min(DPS,GPLR);")])
ed('src/js/27b_gpu_probe.js',[
("GP.lr=GPLR=c.lr?1:0;","GP.lr=GPLR=c.lr||0;"),
("const GPF=[['ซ่อนปุ่มล่าง',{nb:1}],['ซ่อน HUD',{nh:1}],['ไม่มีเลขดาเมจ',{nu:1}],['ไม่มีเอฟเฟกต์',{nx:1}],['ไม่มีแสงบวก',{nl:1}],['ไม่มีบรรยากาศ',{na:1}],['ความละเอียด 1x',{lr:1}],","/* v0.9.9959: buttons, HUD, numbers and atmosphere made no difference on the phone; resolution did, so it is asked in steps */\nconst GPF=[['ความละเอียด 1.7x',{lr:1.7}],['ความละเอียด 1.44x',{lr:1.44}],['ความละเอียด 1.2x',{lr:1.2}],['ความละเอียด 1x',{lr:1}],['ไม่มีเอฟเฟกต์',{nx:1}],['1.44x ไม่มีเอฟเฟกต์',{lr:1.44,nx:1}],['ซ่อน HUD',{nh:1}],"),
])
p='src/js/39_start_news.js';s=open(p).read();s=s.replace("VER='0.9.9958'","VER='0.9.9959'").replace("NEWSN=232","NEWSN=233")
a="ครั้งต่อไปขึ้นทันที'";assert s.count(a)==1;n='ตอนสู้สะดุดน้อยลงบนมือถือ เกมลดความคมของฉากให้เองเมื่อเครื่องตามไม่ทัน แล้วคืนเมื่อลื่น ปุ่มกับตัวหนังสือยังคมเท่าเดิม'
s=s.replace(a,a+",'⚡ "+n+"'");open(p,'w').write(s)
p='i18n/en.json';d=json.load(open(p));e='Fights stutter less on phones: when the device cannot keep up, the game makes the scene a little softer and sharpens it again when things run smoothly. Buttons and texts stay sharp';d[n]=e;d['⚡ '+n]='⚡ '+e
json.dump(d,open(p,'w'),ensure_ascii=False,indent=1)
ed('src/js/27_flight_frame.js',[("function perfFrame(ms){if(!PERF)return;","let DMS=8;/* my own work per frame, ms (running average) */function perfFrame(ms){if(!PERF)return;"),("const d=performance.now()-pt0;if(PERF||GP.on)","const d=performance.now()-pt0;DMS=DMS*.92+d*.08;if(PERF||GP.on)")])
ed('src/js/33_gfx_salon_guide.js',[("&&vPerf<16&&(!navigator","&&DMS<16&&(!navigator")])
