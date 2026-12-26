"""v0.9.9949 from the phone log of 9948: peak pictures in a background thread, camp + road pictures handed to the graphics chip, icons in two steps, the log names more causes."""
def ed(p,S):
    s=open(p).read()
    for a,b in S:
        assert s.count(a)==1,(p,s.count(a),a[:80]);s=s.replace(a,b)
    open(p,'w').write(s)
p='src/js/22f_peak.js';s=open(p).read()
i0=s.index("/* v0.9.928 natural ridge");i1=s.index("MAPS.peak={id:'peak'");geo=s[i0:i1]
b0=s.index("const PKWA=pkA(1110,1445);");b1=s.index("/* v0.9.928 meadow like");bo=s[b0:b1]
m1=s.index("let PKG,PKV;\n");c0=s.index(" let S=97;");c1=s.index(" const bake=(tx,ty)=>");d0=s.index(" function*bakeR(");d1=s.index(" PKM.T=TILES;")
dat=s[c0:c1];br=s[d0:d1]
for a,b in(("cv=document.createElement('canvas');cv.width=w*R;cv.height=h*R;const c=","cv=mkS(w*R,h*R);const c="),("cv=document.createElement('canvas');cv.width=8*R;cv.height=7*R;const c=","cv=mkS(8*R,7*R);const c=")):
    assert dat.count(a)==1;dat=dat.replace(a,b)
assert bo.count('c=rcv(N,N)')==1;bo=bo.replace('c=rcv(N,N)','c=mkR(N,N)')
assert br.count('cv=rcv(')==1;br=br.replace('cv=rcv(','cv=mkR(')
core=("/* v0.9.9949 everything needed to draw the peak's pictures, and nothing from outside: the same text also runs in a background thread (PKW), so it must not use other names of the game */\n"
"const PKCORE=function(mkR,mkS){const PKM={cx:900,cy:880,rx:720,ry:560},TW=360,TH=280,X0=180,Y0=320,NC=4,NR=4,SC=1.5;\n"+geo+bo+dat+br+
" const job=k=>k==='PV'?bakeR(X0,Y0,NC*TW,NR*TH,.3):k==='O'?pkBakeO():(([a,b])=>bakeR(X0+a*TW,Y0+b*TH,TW,TH,SC))(k.split(',').map(Number));\n"
" return{pkF,pkA,pkKm,pkEdge,pkPath,PKWA,STR,PD,job,TW,TH,X0,Y0,NC,NR,SC}};\n"
"const PKC=PKCORE(rcv,(w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return c}),{pkF,pkA,pkKm,pkEdge,pkPath,PKWA}=PKC;\n")
s=s[:i0]+core+s[i1:b0]+s[b1:c0]+s[d1:]
a="{const P=PKM;const TW=360,TH=280,X0=180,Y0=320,NC=4,NR=4,SC=1.5;const TILES=new Map();\n";assert s.count(a)==1
s=s.replace(a,"{const P=PKM,{STR,PD,TW,TH,X0,Y0,NC,NR,SC}=PKC,TILES=new Map();\n")
w0=s.index(" PKM.work=(ms,x,y)=>");w1=s.index(" PKG=function(t){")
s=s[:w0]+""" const next=(x,y)=>{if(!PKM.PV)return'PV';if(!PKM.O)return'O';const k=TKEY(x-W/Z/2-40,x+W/Z/2+40,y-H/Z/2-40,y+H/Z/2+40);return k?k[0]+','+k[1]:null};
 const put=(k,c)=>{if(k==='PV')PKM.PV=c;else if(k==='O')PKM.O=c;else TILES.set(k,c)};
 /* the background thread: one picture at a time, handed over ready. PKW: null = not started, false = this browser has none (then small steps here) */
 let PKW=null,PKB=null,PKQ=0,PKE=0;const wOff=()=>{if(PKW)try{PKW.terminate()}catch(e){}PKW=false;PKB=null};
 const wOn=()=>{if(PKW!==null)return PKW;try{if(typeof OffscreenCanvas==='undefined'||typeof Worker==='undefined'||!OffscreenCanvas.prototype.transferToImageBitmap)throw 0;
  const u=URL.createObjectURL(new Blob(["const mk=r=>(w,h)=>{const c=new OffscreenCanvas(w,h);c.getContext('2d',{willReadFrequently:r});return c};const C=("+PKCORE+")(mk(true),mk(true));onmessage=e=>{const[n,k]=e.data;try{const it=C.job(k);let r;do r=it.next();while(!r.done);const b=r.value.transferToImageBitmap();postMessage([n,k,b],[b])}catch(x){postMessage([n,k,null])}}"],{type:'text/javascript'}));
  PKW=new Worker(u);setTimeout(()=>URL.revokeObjectURL(u),8000);PKW.onerror=()=>wOff();PKW.onmessage=e=>{const[n,k,b]=e.data;if(!PKB||PKB.n!==n){if(b)b.close();return}PKB=null;PKE=performance.now();if(!b){wOff();return}const c=document.createElement('canvas');c.width=b.width;c.height=b.height;c.getContext('2d').drawImage(b,0,0);b.close();put(k,c)}}catch(e){PKW=false}return PKW};
 setInterval(()=>{if(PKW&&!PKB&&performance.now()-PKE>60000){PKW.terminate();PKW=null}},15000);
 let PKR=0;/* without the thread: after a step of c ms a rest of 3c, except under the cover */
 PKM.work=(ms,x,y)=>{if(!J&&!PKB){const k=next(x,y);if(!k)return true;if(wOn()){PKB={n:++PKQ,k,t:performance.now()};PKW.postMessage([PKQ,k]);return false}J={it:PKC.job(k),k}}
  if(PKB){if(performance.now()-PKB.t>9000)wOff();return false}
  const a=performance.now();if(!ENT.on&&a<PKR)return false;do{if(!J){const k=next(x,y);if(!k)return true;J={it:PKC.job(k),k}}const r=J.it.next();r.value.getContext('2d').getImageData(0,0,1,1);if(r.done){put(J.k,gcv(r.value));J=null}}while(performance.now()-a<ms);PKR=performance.now()+(performance.now()-a)*3;return false};
 PKM.stop=()=>{J=null;PKB=null};PKM.wk=v=>{if(v===false)wOff();else if(v)PKW=null;return PKW};
"""+s[w1:]
for a,b in(("if(++nn%260===0)yield cv;c.drawImage(TFS","if(++nn%90===0)yield cv;c.drawImage(TFS"),("if(++nn%260===0)yield cv;const st","if(++nn%90===0)yield cv;const st"),("for(let i=0;i<220;i++){if(i%8===7)yield c;","for(let i=0;i<220;i++){if(i%4===3)yield c;"),("for(let i=0;i<90;i++){if(i%8===7)yield c;","for(let i=0;i<90;i++){if(i%4===3)yield c;"),
 ("Math.hypot(me.x-1600,me.y-3110)>900)return;","Math.hypot(me.x-1600,me.y-3110)>(PKM.wk()?1500:900))return;"),("vPerf>24||fpWarm(performance.now())||Math.hypot","PKM.wk()===false&&(vPerf>24||fpWarm(performance.now()))||Math.hypot"),
 ("PKM.work(7,A.x,A.y)},45)","PKM.work(4,A.x,A.y)},45)"),("PKM.work(ENT.on?45:9,cam.x,cam.y)","PKM.work(ENT.on?45:4,cam.x,cam.y)")):
    assert s.count(a)==1,(s.count(a),a);s=s.replace(a,b)
open(p,'w').write(s)
ed('src/js/38x_scene_art2.js',[("dn[j]+4,.9,rr)}}g=og}","dn[j]+4,.9,rr)}}g=og;ROADC=gcv(ROADC)/* v0.9.9949 was kept in main memory and sent to the graphics chip on every frame */}"),("+3,1,R)}g=og}","+3,1,R)}g=og;CAMPF=gcv(CAMPF)}"),
("function sceneReset(){","""/* the camp and road of the field are made while the player looks at the character list, not on the first step into the field */
let CPRE=0;setInterval(()=>{if(CPRE>1||me||document.hidden||GRDN<=2||$('#start').hidden||sxScr!=='sel')return;const w=CPRE++,T0=TOWN,M0=MAP,g0=g;try{const c=document.createElement('canvas');c.width=c.height=4;g=c.getContext('2d');MAP=MAPS.field;TOWN=MAPS.field.town;if(w){if(!CAMPF)campDraw()}else if(!ROADC)roadDraw()}catch(e){ROADC=CAMPF=null}finally{g=g0;MAP=M0;TOWN=T0}},900);
function sceneReset(){""")])
ed('src/js/27_flight_frame.js',[("const f=()=>icMake(x.id);if(window.requestIdleCallback)","const f=()=>{if(iconC[x.id])icMake(x.id);else icon(x.id)}/* two short steps: draw now, pack next time */;if(window.requestIdleCallback)")])
ed('src/js/27c_perf_rec.js',[
("const SMOM={st:'หน้าเริ่ม',in:'เข้าแมพ',","const SMOM={st:'หน้าเริ่ม',cv:'ใต้ม่าน',in:'เข้าแมพ',"),
("if(ENT.on||n-SMOF.mt<5000)return MAP.id+'|in';","if(ENT.on)return MAP.id+'|cv';if(n-SMOF.mt<5000)return MAP.id+'|in';"),
("/* where and when this frame belongs */","""/* v0.9.9949 what happened just before a stall that is not ours: share of stalls with it in the last moment, against its share of all frames. pic = a new picture, dom = the page changed, snd, save, hit = own attack, fx = many effects */
const SMTG={},SMTN=['pic','dom','snd','save','hit','fx'],smoT=k=>{if(SMOON)SMTG[k]=performance.now()};let SMTO=0;
function smoHooks(){if(SMTO)return;SMTO=1;const c=document.createElement;document.createElement=function(n){if(SMOON&&n==='canvas')smoT('pic');return c.apply(this,arguments)};new MutationObserver(l=>{if(SMOON&&l.some(m=>!(m.target.id==='smodot')))smoT('dom')}).observe(document.body,{subtree:true,childList:true,attributes:true,characterData:true});const s0=sfx;sfx=function(){smoT('snd');return s0.apply(this,arguments)};const v0=save;save=function(){smoT('save');return v0.apply(this,arguments)}}
function smoTags(dt,hit){const D=SMOD,n=performance.now(),q=D.g||(D.g={n:0,h:0,a:{},b:{},lo:0,sty:0});if(me&&now()-(me.atkA||-1e9)<dt+60)SMTG.hit=n;if(fxs.length>8)SMTG.fx=n;const w=hit?dt+30:80,o=hit?q.b:q.a;hit?q.h++:q.n++;for(const k of SMTN)if(n-(SMTG[k]||-1e9)<w)o[k]=(o[k]||0)+1}
function smoTagTxt(D){const q=D.g;if(!q||!q.h)return'';return'\\ntag '+q.h+' '+SMTN.map(k=>k+' '+Math.round((q.b[k]||0)/q.h*100)+'/'+Math.round((q.a[k]||0)/Math.max(1,q.n)*100)).join(' ')+' | loaf '+q.lo+' style '+q.sty}
/* where and when this frame belongs */"""),
("function smoStart(){","function smoStart(){smoHooks();"),
("  const H={d:Math.round(dt)","  if(c===SMOGPU&&me)smoTags(dt,1);const H={d:Math.round(dt)"),
(" if(!(b.n&63)){"," if(!(b.n&15)&&me)smoTags(dt,0);if(!(b.n&63)){"),
("for(const e of L.getEntries()){let x=null;","for(const e of L.getEntries()){if(SMOD.g&&e.duration>50)for(const[a,z,H]of SMOF.rc)if(H.c===SMOGPU&&!H.L&&e.startTime<z&&e.startTime+e.duration>a){H.L=1;SMOD.g.lo++;if(e.styleAndLayoutStart&&e.startTime+e.duration-e.styleAndLayoutStart>e.duration*.4)SMOD.g.sty++}let x=null;"),
("+(gwLog.length?'\\ngpu '","+smoTagTxt(D)+(gwLog.length?'\\ngpu '"),
("{SMOON=1;setTimeout(smoDot,0)}","{SMOON=1;setTimeout(()=>{smoHooks();smoDot()},0)}")])
# later edits made by hand in src: CPRE also makes the statue (step 3, every 500 ms)
