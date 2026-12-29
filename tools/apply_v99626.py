# v0.99626: players on top of each other (21c_overlap.js, new) + poses of a fight made ahead (hWarm, PW)
import os,glob
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
def ed(f,L):
    p=D+'src/'+f;s=open(p,encoding='utf8',newline='').read()
    for a,b in L:
        assert s.count(a)==1,(f,s.count(a),a[:90]);s=s.replace(a,b)
    open(p,'w',encoding='utf8',newline='').write(s)
o=open(D+'src/order.txt').read();assert '21c_' not in o;open(D+'src/order.txt','w').write(o.replace('js/21b_hunt.js\n','js/21b_hunt.js\njs/21c_overlap.js\n',1))
ed('js/21_tower_daily_gm.js',[
 ("const TY=TXK-1;label(o.name,x,y+18+NPY+TY*12,o.gm?'#ff7a6a':mine?'#ffe38a':'#fff',12);if(mine)h3Pips(x,y+6+NPY,t);","ndName(o,x,y,t,mine,NPY);"),
 (" if(o.ttl)label('«'+o.ttl+'»',x,y+39+NPY+TY*24,'#ffd54a',10.5);if(o.gd){const yy=y+NPY+(o.ttl?13:0);gdTag(o,x,yy)}\n",""),
 (" const hp=cl(o.hp/o.mhp,0,1);g.fillStyle='rgba(20,20,30,.75)';g.fillRect(x-19,y+22+NPY+TY*14,38,5);g.fillStyle=hp<.3?'#ff5a4a':'#5fe36a';g.fillRect(x-18,y+23+NPY+TY*14,36*hp,3);\n","")])
ed('js/20_dragon_wings_rainbow.js',[("g.translate(0,24);drawWings(k,{mv,f,fl:st.fl,bs:st.bs},t,hi);g.restore();","g.translate(0,24);{const wa=o.lnk&&o.lnk.__wa!=null?o.lnk.__wa/(o.lnk.__ba||1):1;if(wa<1)g.globalAlpha*=wa}drawWings(k,{mv,f,fl:st.fl,bs:st.bs},t,hi);g.restore();")])
ed('js/27_flight_frame.js',[("const hd=!!p.hid;if(hd){g.save();g.globalAlpha=.16}EMH=hd;drawPlayer({c:CLS[p.c]?p.c:'nv',f:o.f","const ba=o.__ba<1,hd=!!p.hid||ba;if(hd){g.save();g.globalAlpha=p.hid?.16:o.__ba}EMH=hd;drawPlayer({c:CLS[p.c]?p.c:'nv',f:o.f"),
 (" gmk('จัดลำดับ');pfm(1);"," ndPlan(t,vis);Ls.push([9e8,ndFlush]);\n gmk('จัดลำดับ');pfm(1);")])
# fights: the legs hang the same way in every blow, so one set of pictures is enough for wings up and wings down
p=D+'src/js/16_hud_dialog_draw.js';s=open(p,encoding='utf8').read()
a="sn?(fm<.5?'f0':'f1'):";assert s.count(a)==1;s=s.replace(a,"sn?'f0'/* v0.99626: was f0 or f1; only the angle of the legs differed and it doubled the pictures of a fight */:")
a='>=6?34:25)*1024';assert s.count(a)==1;s=s.replace(a,'>=6?42:25)*1024')
i=s.index("let HWR=0;\nfunction hWarm(");j=s.index("/* the flash of a hit from the store",i)
s=s[:i]+r"""let HWR=0;
/* v0.99626: everything a fight needs, in the order it is met: being hit, swings, the light after a blow of a signature weapon, casting, flying, walking. HWJ = what is left for this look */
let HWJ=[],HWS=0;
const hWP=(o,c)=>{const L0=CLS[c]&&CLS[c].base||c;return(o.ws&&isSig(o.ws)&&wt0(c,o)!=='none'&&SIGLG[o.ws]?600:L0==='mg'?520:L0==='ac'?900:L0==='mc'?760:640)*6.283185307},hWcast=()=>(me.hot||[]).some(h=>SKL[h]&&SKL[h].cast);
function hWlist(c,o){const J=[],lv=chLv(o),na=lv>=10?2:1,sg=!!(o.ws&&isSig(o.ws)&&wt0(c,o)!=='none'),add=(k,n)=>{for(let i=0;i<n;i++)J.push([k,i,n])};for(let i=0;i<7;i++)J.push(['H',i]);for(let i=6;i<13;i++)J.push(['h',i]);if(wt0(c,o)!=='katar')add('a',16*na);if(hWcast())add('c',lv>=7?40:20);
 if(sg){add('b',Math.round(hWP(o,c)/170));add('t',15)}if(WFLY)add('f',Math.round(hWP(o,c)/110));else add('w',14*(lv>=7?4:2));return J}
/* makes one picture; false = this kind does not fit the look */
function hWone(c,o,q,S,id){const pn=NOSH,ph=HTN,[z,i,n]=q,P=hWP(o,c),o2=Object.assign({},o,{atkA:-1e9,huT:0,chT:0,emo:0,castP:null,h3P:null,mv:false,wk:0,sit:false,__flyM:0}),T0=Math.round(6e6/P)*P;let t2=T0,busy=true,atk=false,ga=-1;
 if(z==='H'||z==='h'){o2.huT=5e6;t2=5e6+(i+.5)*30}else if(z==='a'){o2.atkA=3240*1500+(i>>4)*1620+800;t2=o2.atkA+((i&15)+.5)*30;atk=true}
 else if(z==='b'){t2=T0+(i+.5)/n*P;ga=300;busy=false}else if(z==='t'){t2=T0+(i%3+.5)/3*P;ga=600+((i/3|0)+.5)*70;busy=false}
 else if(z==='c'){const Q=(chLv(o)>=7?2:1)*160*6.283185307;o2.castP=.5;t2=Math.round(6e6/Q)*Q+(i+.5)/n*Q}
 else if(z==='f'){o2.__flyM=1;t2=T0+(i+.5)/n*P;busy=false}else if(z==='w'){o2.mv=true;o2.wk=(i+.5)/14*6.283185307;t2=6e6;busy=false}
 o2.__flyT=t2;const k=sigKey(o),s0=SIGT.get(k);if(ga>=0)SIGT.set(k,t2-ga);else if(z==='f')SIGT.delete(k);NOSH=z==='H'?1:pn;HTN=z==='H'?1:0;HWM=1;try{hStore(c,o2,t2,S,atk,busy,-1,true,id)}finally{HWM=0;NOSH=pn;HTN=ph;if(s0===undefined)SIGT.delete(k);else SIGT.set(k,s0)}}
function hWarm(c,o,t,S,id){HWR=t;if(me.mv)HWS=t;if(MKN&&!ENT.on||HTN||t-HWT<Math.max(110,Math.min(900,HMC*5))&&t>=HWT||t-HMT<40&&t>=HMT||o.huT&&t-o.huT<1500||o.atkA&&t-o.atkA<1200||jyJob(c))return;const key=pcLook(c,o)+'|'+S.toFixed(3)+(o.__w?1:0)+hWcast();if(key!==HWK){HWK=key;HWI=0;HWJ=hWlist(c,o)}
 if(HWI>=HWJ.length)return;/* near monsters at once; in a quiet place or a town after 3 s of standing */if(!HWI&&(!mobs.size||TOWN&&Math.hypot(me.x-TOWN.x,me.y-TOWN.y)<420)&&!(t-HWS>3000)){HWT=t+400;return}
 HWT=t;for(let z=0;z<12&&HWI<HWJ.length;z++){if(HFB>HFMAX*.94&&HWI>40){HWI=HWJ.length;return}/* the shelf is full: more would push out what was just made */const n0=HFN;hWone(c,o,HWJ[HWI++],S,id);if(HFN>n0)break}}
"""+s[j:]
open(p,'w',encoding='utf8').write(s)
# the character list: casting and the light after a blow too
ed('js/38zz_prewarm.js',[
 ("for(let i=0;i<13;i++)add({huT:T0},T0+(i+.5)*30);","for(let i=0;i<13;i++)add({huT:T0},T0+(i+.5)*30);for(let i=0;i<35;i++)PW.q.push(['p',{},0,(i+.5)/35,'b']);if((m.hot||[]).some(h=>SKL[h]&&SKL[h].cast))for(let i=0;i<40;i++)PW.q.push(['p',{castP:.5},0,(i+.5)/40,'c']);"),
 ("if(j[0]==='P'){const L0","let sk0=0;if(j[4]==='b'){if(!(o.ws&&isSig(o.ws)&&wt0(o.c,o)!=='none'))return;const P=hWP(o,o.c),n=Math.round(P/170);if(j[3]>=1.02*n/35)return;j[2]=Math.round(4e6/P)*P+((j[3]*35|0)+.5)/n*P;HWT=j[2];sk0=sigKey(o);SIGT.set(sk0,j[2]-300)}else if(j[4]==='c'){const Q=2*160*6.283185307;j[2]=Math.round(4e6/Q)*Q+j[3]*Q;HWT=j[2]}if(j[0]==='P'){const L0"),
 ("drawPlayer(o,0,0,j[2],true)}\n","drawPlayer(o,0,0,j[2],true);if(sk0)SIGT.delete(sk0)}\n"),
 ("pwPlan();pwWork(15)},42)","pwPlan();pwWork(22)},42)")])
NEW=['👥 ยืนซ้อนกันก็อ่านชื่อออก: ชื่อเพื่อนหลบกันเอง และเพื่อนที่ยืนบังเราจะจางลง','⚡ เริ่มสู้ลื่นขึ้น: เกมเตรียมภาพท่าโจมตี ร่ายเวท และบินไว้ล่วงหน้า']
p=D+'src/js/39_start_news.js';s=open(p,encoding='utf8').read();i=s.find('const NEWS=[');j=s.find("'];",i);open(p,'w',encoding='utf8').write(s[:j]+''.join("','"+n for n in NEW)+s[j:])
v=c=0
for f in glob.glob(D+'src/**/*.*',recursive=True):
    if not f.endswith(('.js','.html','.json')):continue
    s=open(f,encoding='utf8',newline='').read();t=s.replace("VER='0.99625'","VER='0.99626'").replace('NEWSN=278','NEWSN=280')
    if t!=s:v+=s.count("VER='0.99625'");c+=s.count('NEWSN=278');open(f,'w',encoding='utf8',newline='').write(t)
print('ver',v,'news',c)
