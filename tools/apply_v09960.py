"""v0.9.9960 the dark edge of a character is worked out from its pixels (no layers going to and fro on the graphics chip); poses of a fight are always kept ones."""
import json
def ed(p,S):
    s=open(p).read()
    for a,b in S:
        assert s.count(a)==1,(p,s.count(a),a[:100]);s=s.replace(a,b)
    open(p,'w').write(s)
p='src/js/25k_char_v2.js'
ed(p,[
("const drawCharBase=drawChar0;","""/* v0.9.9960 the edge below scale 4, by numbers. Phone tests: at 1x (where no edge is made) a fight had 30-60 long frames a minute, from 1.2x up 100-250, however many pixels: every new pose sent three layers to and fro on the graphics chip about 20 times.
   Now the body is drawn by the processor and its alpha is read once: hardened (a^8, so soft glows get no edge), widened by q to the sides, then up and down, as the layers did it. Same picture */
const EDL=new Uint8Array(256);for(let i=0;i<256;i++){let v=i;for(let k=0;k<7;k++)v=Math.round(v*i/255);EDL[i]=v}
const EDB={n:0,h:null,v:null,im:null};
function edgeNum(a,b,bx,by,w,h,q){const s=a.getImageData(bx,by,w,h).data,n=w*h;if(EDB.n<n){EDB.n=n;EDB.h=new Uint8Array(n);EDB.v=new Uint8Array(n)}if(!EDB.im||EDB.im.width!==w||EDB.im.height!==h)EDB.im=b.createImageData(w,h);
 const H=EDB.h,V=EDB.v,I=new Uint32Array(EDB.im.data.buffer),mix=(m,l,r)=>{const x=255-m;return 255-Math.round(x*x*(255-l)*(255-r)/16581375)};
 for(let i=0,j=3;i<n;i++,j+=4){const x=s[j];H[i]=x===255?255:x<90?0:EDL[x]}
 for(let y=0;y<h;y++){const o=y*w;for(let x=0;x<w;x++){const m=H[o+x];if(m===255){V[o+x]=255;continue}const l=x>=q?H[o+x-q]:0,r=x+q<w?H[o+x+q]:0;V[o+x]=m|l|r?l===255||r===255?255:mix(m,l,r):0}}
 for(let y=0;y<h;y++){const o=y*w,U=y>=q?-q*w:0,D=y+q<h?q*w:0;for(let x=0;x<w;x++){const i=o+x,m=V[i];let c=m;if(m!==255){const u=U?V[i+U]:0,d=D?V[i+D]:0;c=m|u|d?u===255||d===255?255:mix(m,u,d):0}I[i]=c?(c<<24|0x1a0c0a)>>>0:0}}
 b.putImageData(EDB.im,0,0)}
const drawCharBase=drawChar0;"""),
("const cp=isCpu(og)?'c':S>=4?'p':'g',A=cv2C(cp+'A',w,h),","const cp=S<4||isCpu(og)?'c':'p',kx=w>320||h>400?'x':'',A=cv2C(cp+'A'+kx,w,h),"),
("B=cv2C(cp+'B',bw,bh),b=B.x;\n","B=cv2C(cp+'B'+kx,bw,bh),b=B.x;\n if(S<4){if(bw>0&&bh>0){edgeNum(a,b,bx,by,bw,bh,Math.max(1,Math.round(r*.8)));a.save();a.setTransform(1,0,0,1,0,0);a.globalCompositeOperation='destination-over';a.drawImage(B.c,0,0,bw,bh,bx,by,bw,bh);a.restore()}}else{\n"),
])
s=open(p).read();i=s.index(" if(S<4){const q=Math.max(1,Math.round(r*.8));/* whole pixels");j=s.index(" else{const n=Math.ceil(r*2.6);",i);s=s[:i]+" {const n=Math.ceil(r*2.6);"+s[j+len(" else{const n=Math.ceil(r*2.6);"):]
a="bx+Math.round(Math.cos(q)*r),by+Math.round(Math.sin(q)*r),bw,bh)}}a.restore();b.restore();\n";assert s.count(a)==1;s=s.replace(a,a[:-1]+"}\n");open(p,'w').write(s)
p='src/js/16_hud_dialog_draw.js'
ed(p,[
# hits while walking or casting, a cast right after a blow, wings on their way up or down: all from the shelf
("hu=o.huT?t-o.huT:1e9,hh=hu>=0&&hu<380&&!(C&&(o.mv||o.sit||o.castP!=null)),","hu=o.huT?t-o.huT:1e9,hh=hu>=0&&hu<380&&!o.mv&&!o.sit&&o.castP==null,sn=atk&&o.castP==null||hh||o.castP!=null/* v0.9.9960: in these poses the wings are simply up or down */,"),
("fk=!WFLY?'':fm<(C?","fk=!WFLY?'':sn?(fm<.5?'f0':'f1'):fm<(C?"),
("const cast=o.castP!=null&&!atk;if(cast&&o.mv)return null;if(atk&&o.castP!=null)return null;","if(atk&&o.castP!=null)atk=false;const cast=o.castP!=null;if(cast&&o.mv)return null;"),
("const fm=WFLY?+o.__flyM||0:0;if(fm>=.06&&fm<=.92)return false;const id=o.name||o.n||o.id;if(!id)return false;","const id=o.name||o.n||o.id;if(!id)return false;"),
("let HLB=2,HLN=0;","let HLB=2,HLN=0,HFLS=0;/* HFLS: a hit is shown by adding the kept picture's own light once more */"),
("const HB=H.B||HB0;g.save();const fl=(o.f||1)<0?-1:1;","const HB=H.B||HB0;g.save();const fl=(o.f||1)<0?-1:1,put=(...a)=>{g.drawImage(...a);if(HFLS){const ga=g.globalAlpha,gc=g.globalCompositeOperation;g.globalCompositeOperation='lighter';g.globalAlpha=ga*HFLS;g.drawImage(...a);g.globalAlpha=ga;g.globalCompositeOperation=gc}};"),
("g.drawImage(H.cv,0,0);g.setTransform(M0)","put(H.cv,0,0);g.setTransform(M0)"),
("g.drawImage(H.cv,HB[0],HB[1],H.cv.width/S,H.cv.height/S)}","put(H.cv,HB[0],HB[1],H.cv.width/S,H.cv.height/S)}"),
])
ed('src/js/21_tower_daily_gm.js',[("if(!hurtPic(o,t,hu)){if(HCL&&!mine){drawChar(o.c,o,t)}else{emiPush({k:'body',c:o.c,o});drawCharFlash(o,t,hu)}}","if(!hurtPic(o,t,hu)){if(window.__nohold||window.__nostore){emiPush({k:'body',c:o.c,o});drawCharFlash(o,t,hu)}/* the old way, for comparing */else{HFLS=hu<100&&!(HCL&&!mine)?.5:0;try{drawChar(o.c,o,t)}finally{HFLS=0}}}")])
p='src/js/39_start_news.js';s=open(p).read();s=s.replace("VER='0.9.9959'","VER='0.9.9960'").replace("NEWSN=233","NEWSN=234")
a="ปุ่มกับตัวหนังสือยังคมเท่าเดิม'";assert s.count(a)==1;n='ตอนสู้ลื่นขึ้นบนมือถือ โดยไม่ต้องลดความคมของภาพ'
s=s.replace(a,a+",'⚡ "+n+"'");open(p,'w').write(s)
p='i18n/en.json';d=json.load(open(p));e='Smoother fights on phones without making the picture softer';d[n]=e;d['⚡ '+n]='⚡ '+e
json.dump(d,open(p,'w'),ensure_ascii=False,indent=1)
# the old way stays for the owner's test
S=[('src/js/25k_char_v2.js',[
("const EDB={n:0,","let EDO=0;/* 1 = the old way with layers, for the test in the owner's menu */\nconst EDB={n:0,"),
("const cp=S<4||isCpu(og)?'c':'p',","const cp=S<4&&!EDO||isCpu(og)?'c':S>=4?'p':'g',"),
(" if(S<4){if(bw>0&&bh>0)"," if(S<4&&cp==='c'){if(bw>0&&bh>0)"),
(" {const n=Math.ceil(r*2.6);"," if(S<4){const q=Math.max(1,Math.round(r*.8));const D=cv2C(cp+'D',bw,bh),d=D.x;d.save();d.setTransform(1,0,0,1,0,0);d.beginPath();d.rect(0,0,bw,bh);d.clip();d.clearRect(0,0,bw,bh);for(const u of[0,0,q,-q])d.drawImage(B.c,0,0,bw,bh,u,0,bw,bh);d.restore();a.beginPath();a.rect(bx,by,bw,bh);a.clip();for(const u of[0,0,q,-q])a.drawImage(D.c,0,0,bw,bh,bx,by+u,bw,bh)}\n else{const n=Math.ceil(r*2.6);"),
]),
('src/js/27b_gpu_probe.js',[
("['ความละเอียด 1.7x',{lr:1.7}],['ความละเอียด 1.44x',{lr:1.44}],['ความละเอียด 1.2x',{lr:1.2}],['ความละเอียด 1x',{lr:1}],['ไม่มีเอฟเฟกต์',{nx:1}],['1.44x ไม่มีเอฟเฟกต์',{lr:1.44,nx:1}],['ซ่อน HUD',{nh:1}],","['ความละเอียด 1.44x',{lr:1.44}],['ความละเอียด 1x',{lr:1}],['ไม่มีเอฟเฟกต์',{nx:1}],['ซ่อน HUD',{nh:1}],['ลืมท่า ขอบใหม่',{cl:1}],['ลืมท่า ขอบเดิม',{cl:1,eo:1}],['ลืมท่า 1x',{cl:1,lr:1}],"),
("function gpWalk(){if(!me||me.dead||!GP.p0)return;if(GP.ft&&gpFight())return;","/* cl: all kept poses are thrown away every second, so the cost of making them shows */\nfunction gpWalk(){if(!me||me.dead||!GP.p0)return;if(GP.cfg&&GP.cfg.cl&&now()-(GP.cl||0)>1000){GP.cl=now();for(const[k,F]of HFS)hDrop(HFS,k,F);HFB=0;HLD.clear();HMF=null}if(GP.ft&&gpFight())return;"),
("GP.lr=GPLR=c.lr||0;","GP.lr=GPLR=c.lr||0;EDO=c.eo?1:0;"),
])]
for p,L in S:ed(p,L)
