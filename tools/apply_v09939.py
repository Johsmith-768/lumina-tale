import sys
sys.path.insert(0,'tools')
from srcpatch import rep,done
BX='{"run":[[-300,-369,317,34],[-299,-361,317,37],[-298,-371,317,34],[-299,-387,317,34],[-299,-387,317,34],[-299,-385,317,37],[-299,-385,317,34],[-302,-382,317,34]],"crouch":[[-289,-374,303,51],[-278,-374,309,51]],"leap":[[-313,-419,351,29],[-323,-457,351,26]],"bite":[[-334,-379,205,47],[-337,-355,213,50],[-315,-363,255,37]],"roar":[[-294,-337,293,37],[-289,-379,301,37],[-353,-411,309,34],[-353,-414,311,34],[-292,-393,304,34]],"walk":[[-300,-361,303,34],[-299,-358,303,37],[-299,-366,303,34],[-299,-379,303,34],[-299,-382,303,34],[-299,-379,303,37],[-299,-377,303,34],[-300,-371,303,34]],"idle":[[-299,-374,303,34],[-300,-371,303,34],[-299,-374,303,34],[-299,-377,303,34]],"fall":[[-299,-313,301,37],[-297,-291,301,39],[-294,-278,319,37],[-291,-249,373,37],[-289,-246,402,34]]}'
# 1. the hunter's pictures: exact box known beforehand (no reading back, less to paint), made ahead of the hunt, spaced by what one costs here
rep("function ahMake(k,i){const key=k+i,e=AHF[k][i],S=.5*pxScale()*(GFX>0?1:.75),L0=370,R0=410,U=490,B=46,cv=rcv(Math.ceil((L0+R0)*S),Math.ceil((U+B)*S)),og=g;",
"/* where each picture lies around the feet: x0 y0 x1 y1 (measured, 4 to spare; tests/t381.py checks that nothing is cut) */\nconst AHBX="+BX+";let AHCm=0;/* what one picture costs here, ms */\nfunction ahMake(k,i){const c0=performance.now(),key=k+i,e=AHF[k][i],S=.5*pxScale()*(GFX>0?1:.75),bx=AHBX[k][i],L0=-bx[0],U=-bx[1],cv=document.createElement('canvas'),og=g;cv.width=Math.ceil((bx[2]-bx[0])*S);cv.height=Math.ceil((bx[3]-bx[1])*S);")
rep("const t=trimCv(cv),s={c:t.c,x:t.x/S-L0,y:t.y/S-U,w:t.w/S,h:t.h/S};AHC.set(key,s);return s}","const s={c:cv,x:-L0,y:-U,w:cv.width/S,h:cv.height/S};AHC.set(key,s);AHCm=AHCm?AHCm*.6+(performance.now()-c0)*.4:performance.now()-c0;return s}")
rep("if(t-AHCt>70){AHCt=t;return ahMake(k,i)}","if(t-AHCt>Math.max(70,Math.min(400,AHCm*6))){AHCt=t;return ahMake(k,i)}")
rep("function ahArtTick(t){const live=AH.s>0||","function ahArtTick(t){const live=AH.s>0||AH.pre>0||")
rep("if(t-AHCt<(AH.s===1?170:110))return;","if(t-AHCt<(AH.pre>0?900:Math.max(AH.s===1?170:110,Math.min(500,AHCm*8))))return;")
rep("if(AH.s===0){if(t>AH.chk){AH.chk=t+600000;if(ahElig()&&R()<1/8)ahWarn()}return}","if(AH.s===0){if(AH.pre>0){if(t>=AH.pre){AH.pre=0;if(ahElig())ahWarn()}return}/* decided, but shown 36 s later: its pictures are made one by one meanwhile */if(t>AH.chk){AH.chk=t+600000;if(ahElig()&&R()<1/8)AH.pre=t+36000}return}")
rep("const AH={s:0,t:0,","const AH={s:0,pre:0,t:0,")
rep("function ahWarn(){if(AH.s)return;AH.s=1;","function ahWarn(){if(AH.s)return;AH.pre=0;AH.s=1;")
# 2. damage numbers: each one painted once, then copied
rep("  g.font=`600 ${Math.round(17*s)}px Mitr,sans-serif`;g.textAlign='center';g.lineWidth=4;g.strokeStyle='rgba(20,10,10,.9)';g.strokeText(n.s,xx,y);g.fillStyle=n.c;g.fillText(n.s,xx,y);\n  if(n.tag){g.font=`600 ${Math.round(11*Math.min(1.25,s))}px Mitr,sans-serif`;g.lineWidth=3;const ty=y-17*Math.min(1.3,s);g.strokeText(n.tag,xx,ty);g.fillStyle=n.tc;g.fillText(n.tag,xx,ty)}g.globalAlpha=1}",
"  numPut(n.s,n.c,Math.round(17*n.big),4,xx,y,s/n.big);\n  if(n.tag)numPut(n.tag,n.tc,11,3,xx,y-17*Math.min(1.3,s),Math.min(1.25,s));g.globalAlpha=1}")
rep("function draw(ts){","""/* v0.9.9939 a number over a head is painted once and then copied while it rises (outlined text every frame is slow); canvases are used again */
const NUMC=new Map();function numPut(s,c,px,lw,x,y,k){const K=Math.max(1,DPR*Z),key=s+'|'+c+'|'+px+'|'+K;let P=NUMC.get(key);if(P){NUMC.delete(key);NUMC.set(key,P)}else{let cv=null;if(NUMC.size>=72){const o=NUMC.keys().next().value;cv=NUMC.get(o).cv;NUMC.delete(o)}cv=cv||document.createElement('canvas');const q=cv.getContext('2d'),f=`600 ${px}px Mitr,sans-serif`;q.font=f;const w=q.measureText(s).width+lw*2+4,a=px*1.35+lw,h=a+px*.6+lw;cv.width=Math.ceil(w*K);cv.height=Math.ceil(h*K);q.setTransform(K,0,0,K,0,0);q.font=f;q.textAlign='center';q.lineWidth=lw;q.strokeStyle='rgba(20,10,10,.9)';q.strokeText(s,w/2,a);q.fillStyle=c;q.fillText(s,w/2,a);P={cv,x:w/2,y:a,w:cv.width/K,h:cv.height/K};NUMC.set(key,P)}
 g.drawImage(P.cv,x-P.x*k,y-P.y*k,P.w*k,P.h*k)}
/* the first use of a sign that the game's font lacks makes the browser search for one (a stall in the first fight): done once behind the closed cover instead */
let GLYW=0;function glyWarm(){if(GLYW)return;GLYW=1;try{const q=document.createElement('canvas').getContext('2d');q.canvas.width=q.canvas.height=24;const S=new Set(['▲×1.5','▼×0.5','＝×1','0123456789,%+-!','★☆⚡🛡✨💥☠💀🎵🔥❄💧🌿']);for(const T of[ELI,RCI,SZL])for(const k in T)if(typeof T[k]==='string')S.add(T[k]);for(const f of['700 10px','800 10px','10px','600 17px'])for(const s of S){q.font=f+' Mitr,sans-serif';q.measureText(s);q.fillText(s,2,18)}q.strokeText('0123456789',0,18);q.getImageData(0,0,1,1)}catch(e){}}
function draw(ts){""")
rep("function entBegin(){ENT.on=1;","function entBegin(){glyWarm();ENT.on=1;")
rep("VER='0.9.9938',NEWSD='26 ธ.ค.',NEWSN=205;","VER='0.9.9939',NEWSD='26 ธ.ค.',NEWSN=206;")
rep("โดยเฉพาะสวนดอกไม้ในป่าและโอเอซิสกลางทะเลทราย'];","โดยเฉพาะสวนดอกไม้ในป่าและโอเอซิสกลางทะเลทราย','⚔️ การต่อสู้ลื่นขึ้น โดยเฉพาะตอนถูกอสนีกาฬไล่ล่า'];")
rep('B=k.length<5&&/^(gl.|puff|twk)$/.test(k)?62:22,cv','B=/^(gl.|puff|twk|pool)$/.test(k)?62:22/* glows need room below too */,cv')
done()
