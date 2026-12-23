# v0.9.970: new อสนีกาฬ from handoff/drafts/asani/beast2.js + fx.js
def R(t,a,b,n=1):
    assert t.count(a)==n,(t.count(a),a[:100]);return t.replace(a,b)
s=open('handoff/drafts/asani/beast2.js').read();fx=open('handoff/drafts/asani/fx.js').read()
def cut(a,b,src=s):
    x=src.index(a);return src[x:src.index(b,x)]
head=s[:s.index("/* --- common body --- */")]
slit="const "+cut("slit=(x,y,l,h,c)=>{","\nconst three=")+"\n"+cut("const three=(c)=>{","/* ===== A:")
cbits=cut("const link=(x,y,a,z)=>","const C=ph=>{").replace(",GO=","")
gold="const GO=['#fff6c0','#f0b43a','#8a4e16'],BF='90,180,255';\n"
dbits=cut("/* ===== D (owner:","const D=ph=>{")
e2=cut("/* ===== the posed beast.","const FN={A,B,C,D};")
bl="const BL='110,205,255';\n"
art=head+slit+bl+gold+cbits+dbits+e2+"}\n"
art=R(art,"let ASB=null,ASP=null;","let ASP=null;")
i=fx.index("const A=ASP,go=");fxa=fx[:i]+"}\n";fxa=R(fxa,"let AFX=null,ANI=null;const TAU2=6.28318;","let AFX=null;")
play=r'''
/* ---- pictures of every pose, made one by one while the storm warns; dropped after the hunt ---- */
const AHC=new Map();let AHCs=0,AHCt=0,AHCu=0;
const AHF=(()=>{const P=ASP.P,m=ASP.mix,A=ASP,F={idle:[],walk:[],run:[],crouch:[],leap:[],bite:[],roar:[],fall:[]};
 for(let i=0;i<4;i++)F.idle.push([()=>P.stalk,i*1.571]);for(let i=0;i<8;i++){F.walk.push([()=>A.walk(i/8),i*.785]);F.run.push([()=>A.walk(i/8,1),i*.785])}
 F.crouch=[[()=>m(P.stalk,P.crouch,.6),1],[()=>P.crouch,2,'crouch']];F.leap=[[()=>m(P.crouch,P.leap,.7),1,'leap'],[()=>P.leap,2,'leap']];F.bite=[[()=>P.bite,1],[()=>P.snap,2,'snap'],[()=>m(P.snap,P.stalk,.6),3]];
 F.roar=[[()=>m(P.stalk,P.roar0,1),0],[()=>m(P.roar0,P.roar,.6),1],[()=>P.roar,2,'roar',.05],[()=>Object.assign({},P.roar,{nr:P.roar.nr+.03,dx:9}),3,'roar',.3],[()=>m(P.roar,P.stalk,.6),4]];
 F.fall=[[()=>m(P.stalk,P.fall1,.6),0],[()=>P.fall1,1],[()=>m(P.fall1,P.down,.45),2],[()=>m(P.fall1,P.down,.8),3],[()=>P.down,4]];return F})(),AHO=['run','crouch','leap','bite','roar','walk','idle','fall'];
function ahMake(k,i){const key=k+i,e=AHF[k][i],S=.5*pxScale()*(GFX>0?1:.75),L0=310,R0=370,U=400,B=44,cv=rcv(Math.ceil((L0+R0)*S),Math.ceil((U+B)*S)),og=g;g=cv.getContext('2d');g.setTransform(S,0,0,S,L0*S,U*S);const xa=XMA;try{const p=Object.assign({},ASP.P0,e[0]());if(e[2]&&e[2]!=='roar'&&e[2]!=='snap')AFX(e[2],0,0);ASP.draw(p,e[1],3+i*5);if(e[2]==='roar'||e[2]==='snap')AFX(e[2],1,e[3]||0)}finally{g=og}const t=trimCv(cv),s={c:t.c,x:t.x/S-L0,y:t.y/S-U,w:t.w/S,h:t.h/S};AHC.set(key,s);return s}
/* the picture asked for; if it is not made yet, the nearest one that is */
function ahPic(k,i){AHCu=now();const s0=pxScale()*10+GFX;if(AHCs!==s0){AHCs=s0;AHC.clear()}const n=AHF[k].length;i=((i%n)+n)%n;const s=AHC.get(k+i);if(s)return s;const t=now();if(t-AHCt>70){AHCt=t;return ahMake(k,i)}for(let d=1;d<n;d++){const q=AHC.get(k+(i+d)%n)||AHC.get(k+(i-d+n)%n);if(q)return q}for(const o of AHO){const q=AHC.get(o+0);if(q)return q}return null}
/* called every tick */
function ahArtTick(t){const live=AH.s>0||AH.dd||[...mobs.values()].some(m=>m.ah===2);if(!live){if(AHC.size&&t-AHCu>6000)AHC.clear();return}if(t-AHCt<(AH.s===1?170:110))return;const s0=pxScale()*10+GFX;if(AHCs!==s0){AHCs=s0;AHC.clear()}for(const k of AHO)for(let i=0;i<AHF[k].length;i++)if(!AHC.has(k+i)){AHCt=t;AHCu=t;ahMake(k,i);return}}
/* which pose now: from what the hunter is doing and how fast it really moves */
function ahPose(m,t){const dt=Math.min(120,t-(m._t||t));if(dt>0){const v=Math.hypot(m.rx-(m._x==null?m.rx:m._x),m.ry-(m._y==null?m.ry:m._y));if(v<260){m._v=(m._v||0)*.8+(v/dt*1000)*.2;m._w=(m._w||0)+v/(m._v>105?100:58)}m._x=m.rx;m._y=m.ry;m._t=t}else if(m._t==null){m._t=t;m._x=m.rx;m._y=m.ry}
 if(m._p===2&&!m.pz)m._b=t;m._p=m.pz;
 if(m.ro>t){const u=1-(m.ro-t)/1300;return['roar',u<.16?0:u<.3?1:u<.82?2+(((t/90)|0)&1):4]}
 if(m.pz===1)return['crouch',m.pt-t>390?0:1];if(m.pz===2)return['leap',m.pt-t>210?0:1];const b=t-(m._b||-1e9);if(b<420)return['bite',b<80?0:b<300?1:2];
 if(m.fz>t||(m._v||0)<14)return['idle',(t/170)|0];return m._v>105?['run',(m._w*8)|0]:['walk',(m._w*8)|0]}
function ahPut(s,x,y,f){const W=.5;if(!s)return;g.save();g.translate(x,y);if(f>0)g.scale(-1,1);g.drawImage(s.c,(s.x+10)*W,s.y*W,s.w*W,s.h*W);g.restore()}
/* the fallen beast: sealed again, gone in gold dust */
function ahFallDraw(t){const D=AH.dd;if(!D)return;const u=t-D.t0;if(u>3000||D.map!==MAP.id){AH.dd=null;return}g.save();g.globalAlpha=u<1900?1:Math.max(0,1-(u-1900)/1000);ahPut(ahPic('fall',Math.min(4,(u/150)|0)),D.x,D.y,D.f);g.globalAlpha=1;if(u>450){g.translate(D.x,D.y);g.scale(D.f>0?-.5:.5,.5);AFX('down',1,(u-450)/2400)}g.restore()}
'''
open('src/js/38za_asani_art.js','w').write("/* ===== v0.9.970 อสนีกาฬ redrawn (owner 23 ธ.ค.): the beast the golden guardians once sealed. Broken collar, clawed seals, a sail of lightning, a serpent for a tail; every pose has bones (ASP) ===== */\n"+art+fxa+play)
o=open('src/order.txt').read()
if '38za_' not in o:open('src/order.txt','w').write(o.replace('js/38z_edges.js\n','js/38z_edges.js\njs/38za_asani_art.js\n'))
f='src/js/38d_asani.js';s=open(f).read()
i=s.index("const ahBeastDraw=(c,X,Y,sc,seed,opt)=>{");j=s.index("function ahGuardBake(k,S){");s=s[:i]+s[j:]
i=s.index("function ahFrame(i,t){");j=s.index("function ahDraw(m,t){");s=s[:i]+s[j:]
s=R(s,"const fi=((t/110)|0)%4,cv=ahFrame(fi,t)||AH.gc.slice(3).find(Boolean);const fz=m.fz>t,W=0.5;","const[pk,pi]=ahPose(m,t),fz=m.fz>t;")
i=s.index(" g.fillStyle='rgba(0,0,0,.35)';g.beginPath();g.ellipse(0,4,100,13,0,0,7);g.fill();");j=s.index(" const bw=110,hp=",i)
s=s[:i]+""" if(m.pz===1)g.translate((R()-.5)*2,0);else if(m.pz===2){const k=cl(1-(m.pt-t)/300,0,1);g.translate(0,-Math.sin(k*3.1416)*16)}
 if(fz)g.globalAlpha=.75;if(t-m.fl<120)g.translate((R()-.5)*5,0);ahPut(ahPic(pk,pi),0,0,f);g.restore();
"""+s[j:]
s=s.replace("m.ry-142","m.ry-186").replace("m.ry-141","m.ry-185").replace("m.ry-148","m.ry-192")
s=R(s,"function ahOver(t){\n","function ahOver(t){ahFallDraw(t);\n")
s=R(s,"function ahAI(m,dt,t){AH.hp=m.hp;m.sn=null;if(m.fz>t)return;const dx=me.x-m.x,dy=me.y-m.y,d=Math.hypot(dx,dy)||1;","function ahAI(m,dt,t){AH.hp=m.hp;m.sn=null;if(m.fz>t)return;const dx=me.x-m.x,dy=me.y-m.y,d=Math.hypot(dx,dy)||1;\n if(m.ro>t)return;if(!AH.rd&&d<340&&!m.pz){AH.rd=1;m.ro=t+1300;m.cd2=Math.max(m.cd2,t+1300);sfx('zap');shake=Math.max(shake,8);return}")
s=R(s,"AH.s=2;AH.end=now()+AHDUR;","AH.s=2;AH.rd=0;AH.end=now()+AHDUR;")
s=R(s,"function ahWin(m){","function ahFall(m,f){AH.dd={x:m.rx,y:m.ry,f,t0:now(),map:MAP.id}}\nfunction ahWin(m){ahFall(m,me&&me.x>m.rx?1:-1);")
s=R(s,"MT[AHT].lv|0])(AH.m):0;","MT[AHT].lv|0,AH.m.ro>now()?1:0])(AH.m):0;")
s=R(s," if(!ok){if(o.ahId){"," if(!ok){if(o.ahId){if(m&&Array.isArray(pr.ahw)&&!pr.dead)ahFall(m,m.rf||1);")
s=R(s,"m.lv=cl(e[9]|0,1,200);","m.lv=cl(e[9]|0,1,200);if(e[10]){if(!(m.ro>now()-500))m.ro=now()+1300}")
s=R(s,"function ahTick(dt){if(!me||!MAP)return;const t=now();","function ahTick(dt){if(!me||!MAP)return;const t=now();ahArtTick(t);")
open(f,'w').write(s)
f='src/js/39_start_news.js';s=open(f).read();s=R(s,"VER='0.9.969',NEWSD='23 ธ.ค.',NEWSN=125","VER='0.9.970',NEWSD='23 ธ.ค.',NEWSN=126");i=s.index('];',s.index('const NEWS=['))
N="อสนีกาฬโฉมใหม่: อสูรที่แหกผนึกทองคำ แผงหลังสายฟ้า หางพญาอสรพิษ มีท่าเดิน วิ่ง คำราม กระโจน งับ และล้มลง"
s=s[:i]+",'⚡ "+N+"'"+s[i:];open(f,'w').write(s)
import json;d=json.load(open('i18n/en.json'));d[N]="The storm hunter has a new look: a beast that broke its golden seal, with a sail of lightning and a great serpent for a tail. It now walks, runs, roars, pounces, bites and falls";json.dump(d,open('i18n/en.json','w'),indent=1,ensure_ascii=False)
