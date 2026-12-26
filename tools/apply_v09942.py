import sys
sys.path.insert(0,'tools')
from srcpatch import rep,done
# ---- 1. less memory held by ready pictures
rep("HB1=[-62,-104,136,130],","HB1=[-62,-104,136,130],HB2=[-64,-105,142,132]/* my own (v0.9.9942): measured over 4,600 poses, x -59..75, y -94..24 */,")
rep("HFMAX=((+navigator.deviceMemory||4)>=6?48:36)*1024*1024","HFMAX=((+navigator.deviceMemory||4)>=6?34:25)*1024*1024/* as many pictures as 48 / 36 held in the wide box */")
rep("if(!mine)F.B=HB1;if(mine)HMB=t;","F.B=mine?HB2:HB1;if(mine)HMB=t;")
rep("let F=MP.get(key);if(F){MP.delete(key);MP.set(key,F)}","if(mine)HLKC=key.slice(0,key.indexOf('|',pcLook(c,o).length)+1);let F=MP.get(key);if(F){F.u=t;MP.delete(key);MP.set(key,F)}")
rep("F.S=S;F.b=F.cv.width*F.cv.height*4;HFN++;","F.S=S;F.u=t;F.b=F.cv.width*F.cv.height*4;HFN++;")
rep("function hDrop(M,k,F){","""/* every 20 s: pictures nobody has asked for in a while go (my old outfit after 1 min, people who left after 1 min, wings and small baked things after 2 min), and big scenery of places I left 90 s ago */
let HLKC='',picAw={};function picSweep(){const t=now();for(const[k,F]of HFS)if(t-F.u>60000&&HLKC&&!k.startsWith(HLKC)&&F!==HMF){HFB-=F.b;hDrop(HFS,k,F)}for(const[k,F]of HFO)if(t-F.u>60000){HOB-=F.b;hDrop(HFO,k,F)}
 for(const[k,c]of SFC)if(t-(c.u||0)>120000){SFC.delete(k);SFCPX-=c.width*c.height}for(const[k,P]of EWP)if(t-P.t>8000){P.cv.width=0;EWP.delete(k)}
 if(me&&MAP){const z=(o,k)=>{if(o&&o[k]){o[k].width=0;o[k]=null}};const away=(k,here)=>{if(here||!picAw[k])picAw[k]=t;return t-picAw[k]>90000};if(away('o',MAP.oasis))z(OAS,'cv');if(away('g',MAP.garden))z(BFG,'cv');if(away('p',MAP.id==='peak')){z(PKM,'O');z(PKM,'PV');if(PKM.T){for(const c of PKM.T.values())c.width=0;PKM.T.clear()}}}}
setInterval(()=>{try{if(!document.hidden)picSweep()}catch(e){}},20000);
function hDrop(M,k,F){""")
rep("let c=SFC.get(k);if(c){if(SFCPX>4.5e6)","let c=SFC.get(k);if(c){c.u=now();if(SFCPX>4.5e6)")
rep(" SFC.set(k,c);SFCPX+="," c.u=now();SFC.set(k,c);SFCPX+=")
rep("SFCMX=(+navigator.deviceMemory||4)>=6?9e6:6e6;","SFCMX=(+navigator.deviceMemory||4)>=6?7e6:5e6;")
# the big working layers of the choose screen (one character 9x) are not needed in the game
rep("function sxFree(){","function sxFree(){if($('#start').hidden)for(const k in CV2){const c=CV2[k].c;if(c.width*c.height>3e5){c.width=c.height=0;delete CV2[k]}}")
# ---- 2. night in a crowd: the light of wings and rings is kept for a moment instead of being made for everybody in every frame
rep("const EWC=[null,null];","let EWB=2;const EWC=[null,null],EWP=new Map()/* per person: his wing light, made again after 110 ms, moved along meanwhile */;")
rep(" for(let i=0;i<2;i++){const cv=EWC[i]||(EWC[i]=document.createElement('canvas'));if(cv.width<w||cv.height<h){cv.width=Math.max(cv.width,w);cv.height=Math.max(cv.height,h)}}\n const A=EWC[0],q=",
""" const id=b&&b.o&&(b.o.name||b.o.n);let P=id?EWP.get(id):null;if(id&&!P){if(EWP.size>=30){const[k0,p0]=EWP.entries().next().value;p0.cv.width=0;EWP.delete(k0)}P={cv:document.createElement('canvas'),t:-1e9,w:0,h:0,dx:0,dy:0,f:0};EWP.set(id,P)}
 const mine=!!me&&id&&String(id).endsWith(me.n),hold=mine?(CROWD?45:0):EWB>0?110:400;/* at most two people get a new one per frame */if(P&&P.t<=t&&t-P.t<hold&&P.w===w&&P.h===h&&P.f===M.a*(b.o.f||1)){P.u=t;g.save();g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.globalCompositeOperation='lighter';g.drawImage(P.cv,0,0,w,h,Math.round(M.e)+P.dx,Math.round(M.f)+P.dy,w/RS,h/RS);g.restore();return}
 for(let i=P?1:0;i<2;i++){const cv=EWC[i]||(EWC[i]=document.createElement('canvas'));if(cv.width<w||cv.height<h){cv.width=Math.max(cv.width,w);cv.height=Math.max(cv.height,h)}}
 if(P){if(P.cv.width!==w||P.cv.height!==h){P.cv.width=w;P.cv.height=h}P.t=t;if(!mine)EWB--;P.w=w;P.h=h;P.dx=x0-Math.round(M.e);P.dy=y0-Math.round(M.f);P.f=M.a*(b.o.f||1)}
 const A=P?P.cv:EWC[0],q=""")
rep("VER='0.9.9941',NEWSD='26 ธ.ค.',NEWSN=208;","VER='0.9.9942',NEWSD='26 ธ.ค.',NEWSN=209;")
rep("เกมจะรู้ตัวและเปลี่ยนเป็นโหมดเบาให้เอง'];","เกมจะรู้ตัวและเปลี่ยนเป็นโหมดเบาให้เอง','🌙 กลางเมืองตอนกลางคืนที่มีคนเยอะลื่นขึ้น และเกมใช้หน่วยความจำน้อยลง'];")
rep("const L=LK;g.save();EMIN=1;try{\n","const L=LK;EWB=2;g.save();EMIN=1;try{\n")
rep('x0=Math.floor(x0);y0=Math.floor(y0);const RS=.5,w=Math.ceil((x1-x0)*RS),h=Math.ceil((y1-y0)*RS);','const RS=.5,w=Math.ceil((x1-x0)*RS-.01)+1,h=Math.ceil((y1-y0)*RS-.01)+1;x0=Math.floor(x0);y0=Math.floor(y0);')
done()
