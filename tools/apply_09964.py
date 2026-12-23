# v0.9.964 characters that had to be drawn live every frame (+7 gear, wings, attacks, casts) are held for 33–130 ms and only moved; auto glow-off works again.
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from srcpatch import rep,done
rep("const VER='0.9.963',NEWSD='23 ธ.ค.',NEWSN=118;","const VER='0.9.964',NEWSD='23 ธ.ค.',NEWSN=119;")
rep("ในห้องคนขับสไตรเดอร์คือตัวละครของคุณเอง'];","ในห้องคนขับสไตรเดอร์คือตัวละครของคุณเอง','⚡ ลื่นขึ้นเมื่อใส่ของตีบวก +7 ขึ้นไป ใส่ปีก หรือกำลังโจมตี โดยเฉพาะตอนอยู่รวมกันหลายคน'];")
# 1 glow-off: since the character layer (0.9.8x) g is never the screen canvas while a body is drawn
rep("let NOGLW=0;","let NOGLW=0,GLM=0;/* GLM=1 while a character for the screen is being drawn (its canvas is a layer, not main) */")
rep("function gbBegin(col,bl){if(NOGLW&&g===main)return;","function gbBegin(col,bl){if(NOGLW&&(GLM||g===main))return;")
# 2 hold layer
rep("function drawChar(c,o,t){if(o&&(o.lfk||o.lfe)&&lfDraw(c,o,t))return;const e={k:'body',c,o};emiPush(e);const rp=RIMON;RIMON=GFX>0&&!NORIM?1:0;try{","""/* v0.9.964 hold layer: a character the frame cache (pcDraw) cannot serve is drawn into its own canvas and that picture is reused for HLT ms;
   the place, lean and flip come from the live transform, so movement stays smooth. Glow parts queued for the dark pass (emiPush) are kept
   relative to the body and queued again on every reuse. window.__nohold=1 draws every frame (tests only). */
const HLD=new Map(),HBX=-75,HBY=-142,HBW=150,HBH=184;let HLB=2,HLN=0;
const mMul=(A,B)=>({a:A.a*B.a+A.c*B.b,b:A.b*B.a+A.d*B.b,c:A.a*B.c+A.c*B.d,d:A.b*B.c+A.d*B.d,e:A.a*B.e+A.c*B.f+A.e,f:A.b*B.e+A.d*B.f+A.f});
function holdDraw(e,c,o,t){if(!(GFX>0)||g!==main||EMIN||o.dead||window.__nohold)return false;const id=o.name||o.id;if(!id||id===PCK)return false;
 const mine=!!me&&(id===me.n||id===me.name),atk=o.atkA&&t-o.atkA<460&&t>=o.atkA,busy=atk||o.castP!=null||(o.chT&&t-o.chT<1050)||(o.emo&&o.et&&t-o.et<3000),wq=o.mv?Math.floor((((+o.wk||0)%6.2832)+6.2832)%6.2832/6.2832*(mine?14:8)):-1,S=DPR*Z,
  sig=pcLook(c,o)+'|'+S.toFixed(2)+'|'+wq+'|'+(atk?o.atkA:0)+'|'+(o.castP!=null?1:0)+(o.sit?1:0)+(o.__w?1:0)+NOSH+WFLY+NOGLW+'|'+(o.chT||0)+(LK>0?'k':'')+(o.emo||''),
  ttl=busy?(mine?30:50):o.mv?(mine?70:110):(mine?60:130);
 let H=HLD.get(id);const age=H?t-H.t:1e9,ok=H&&age>=0&&H.S===S;
 if(!(ok&&H.sig===sig&&age<ttl)){if(ok&&!mine&&HLB<=0&&age<260&&H.look===c+(o.skn||''))HLN++;else{if(!mine)HLB--;
   if(!H){if(HLD.size>=24)for(const[k,v]of HLD){if(t-v.u>3000||HLD.size>=24){HLD.delete(k);if(HLD.size<20)break}}H={cv:document.createElement('canvas')};HLD.set(id,H)}
   const w=Math.ceil(HBW*S),h=Math.ceil(HBH*S),q=H.cv.getContext('2d');if(H.cv.width!==w||H.cv.height!==h){H.cv.width=w;H.cv.height=h}else{q.setTransform(1,0,0,1,0,0);q.globalAlpha=1;q.globalCompositeOperation='source-over';q.clearRect(0,0,w,h)}
   q.setTransform(S,0,0,S,-HBX*S,-HBY*S);const og=g,oe=EMLG,ex=EMX,ey=EMY,n0=EMQ.length,f0=o.f;g=q;EMLG=q;EMX=0;EMY=0;let bad=null;o.f=1;try{q.save();drawChar0(c,o,t)}catch(x){bad=x}finally{q.restore();o.f=f0;g=og;EMLG=oe;EMX=ex;EMY=ey}
   if(bad){HLD.delete(id);EMQ.length=n0;throw bad}
   const I={a:1/S,b:0,c:0,d:1/S,e:HBX,f:HBY};H.em=EMQ.splice(n0).map(a=>{const r=Object.assign({},a);r.M=mMul(I,a.M);return r});H.S=S;H.sig=sig;H.look=c+(o.skn||'');H.t=t}}
 H.u=t;g.save();if((o.f||1)<0)g.scale(-1,1);g.drawImage(H.cv,HBX,HBY,HBW,HBH);
 if(LK>0){const M=g.getTransform();if(e.M)e.hd={cv:H.cv,M};for(const a of H.em){if(EMQ.length>=400)break;const r=Object.assign({},a);r.M=mMul(M,a.M);r.A=g.globalAlpha;EMQ.push(r)}}
 g.restore();return true}
function drawChar(c,o,t){if(o&&(o.lfk||o.lfe)&&lfDraw(c,o,t))return;const e={k:'body',c,o};emiPush(e);const rp=RIMON,gm=GLM;if(g===main)GLM=1;RIMON=GFX>0&&!NORIM?1:0;try{if(pcDraw(c,o,t))return;if(holdDraw(e,c,o,t))return;""")
rep("return}}if(pcDraw(c,o,t))return;drawChar0(c,o,t)}finally{RIMON=rp}}","return}}drawChar0(c,o,t)}finally{RIMON=rp;GLM=gm}}")
rep("if(e.ly){const Y=e.ly;g.save();g.setTransform(1,0,0,1,0,0);g.drawImage(Y.cv,0,0,Y.w,Y.h,Y.x0,Y.y0,Y.w,Y.h);g.restore()}else{const ns=NOSH","if(e.hd){g.save();g.setTransform(e.hd.M);g.drawImage(e.hd.cv,HBX,HBY,HBW,HBH);g.restore()}else if(e.ly){const Y=e.ly;g.save();g.setTransform(1,0,0,1,0,0);g.drawImage(Y.cv,0,0,Y.w,Y.h,Y.x0,Y.y0,Y.w,Y.h);g.restore()}else{const ns=NOSH")
rep("const ns=NOSH,wf=WFLY;g=r;NOSH=1;WFLY=1;try{drawChar(b.c,b.o,t)}catch(err){}finally{g=og;NOSH=ns;WFLY=wf}","if(b.hd){const m=b.hd.M;r.setTransform(m.a*RS,m.b*RS,m.c*RS,m.d*RS,(m.e-x0)*RS,(m.f-y0)*RS);r.drawImage(b.hd.cv,HBX,HBY,HBW,HBH)}else{const ns=NOSH,wf=WFLY;g=r;NOSH=1;WFLY=1;try{drawChar(b.c,b.o,t)}catch(err){}finally{g=og;NOSH=ns;WFLY=wf}}")
rep("EMQ.length=0;EBI=0;EMH=0;","EMQ.length=0;EBI=0;HLB=2;EMH=0;")
done()
