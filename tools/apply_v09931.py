import sys
sys.path.insert(0,'tools')
from srcpatch import rep,done
# --- the store of finished pictures of a character also serves: being hit, the second after a swing (signature weapons), overlapping swings
rep("HFMAX=36*1024*1024","HFMAX=((+navigator.deviceMemory||4)>=6?48:36)*1024*1024")
rep("function hStore(c,o,t,S,atk,busy,wq,mine,id){const fm","/* v0.9.9931: HTN = the picture is a hit flash (white, then red), HWM = made ahead of time (no ring, no marks) */\nlet HTN=0,HWM=0;\nfunction hStore(c,o,t,S,atk,busy,wq,mine,id){const hu=o.huT?t-o.huT:1e9,hh=hu>=0&&hu<380,fm")
rep("(o.huT&&t-o.huT<420)||(o.emo","(hh&&(o.mv||o.sit||o.castP!=null))||(o.emo")
rep("h3=o.h3P,hd=h3&&atk?h3.t-o.atkA:0;let st,tb,tl,wk=0,at=-1e9,h2=null;","NH=wt0(c,o)==='katar'||jyJob(c),h3=NH?o.h3P:null,hd=h3&&atk?h3.t-o.atkA:0;/* only these two look at the three-hit pose while the body is drawn; for the rest it is a tilt outside the picture */let st,tb,tl,wk=0,at=-1e9,h2=null,ht=0,sA=1e4;")
rep("if(sg&&(atk||o.mv||o.sit))sigMark(o,t);\n if(atk){","if(sg&&!HWM&&(atk||o.mv||o.sit))sigMark(o,t);\n if(hh){const sp=mine?30:50,i=Math.floor(hu/sp);tb=4e6+(i+.5)*sp;ht=4e6;tl=0;st='h'+i+(HTN?hu<(mine?90:100)?'w':'r':'')}\n else if(atk){")
rep("n=lv>=10&&mine?3:1,k=n>1?Math.floor((o.atkA%3240)/1080):0","n=lv>=10&&mine?2:1,k=n>1?Math.floor((o.atkA%3240)/1620):0")
rep("2*Math.round((k*1080+540)/194)","2*Math.round((k*1620+810)/194)")
rep("else{if(sg&&!o.sit){const k=sigKey(o);if(SIGT.has(k)&&t-SIGT.get(k)<1000)return null}","else{let ga=1e9;if(sg&&!o.sit){const k=sigKey(o);if(SIGT.has(k))ga=t-SIGT.get(k);if(ga<0)ga=1e9}")
rep("const P=tl*6.283185307,n=Math.round(P/(mine?HST:cr>3?260:130)),i=Math.min(n-1,Math.floor((t%P)/P*n));tb=Math.round(4e6/P)*P+(i+.5)/n*P;st=(o.sit?'s':'i')+i+'/'+n}",
"const P=tl*6.283185307,mv=ga>=600&&ga<950,n=mv?3:Math.round(P/(ga<600?(mine?170:260):mine?75:cr>3?260:130)),i=Math.min(n-1,Math.floor((t%P)/P*n)),j=mv?Math.floor((ga-600)/70):0;tb=Math.round(4e6/P)*P+(i+.5)/n*P;if(ga<600)sA=0;else if(mv)sA=600+(j+.5)*70;st=(o.sit?'s':ga<600?'b':mv?'t'+j+'.':'i')+i+'/'+n}")
rep("+(LK>0?'k':'')+NORIM+jy+'|'+fk+st;","+(LK>0?'k':'')+NORIM+HTN+jy+'|'+fk+st;")
rep("o.wk=wk;o.huT=0;if(fk)","o.wk=wk;o.huT=ht;if(fk)")
rep("if(sg)SIGT.set(k,atk||o.mv?tb:tb-1e4);HTL","if(sg)SIGT.set(k,atk||hh||o.mv?tb:tb-sA);HTL")
rep("  F.S=S;F.b=F.cv.width*F.cv.height*4;HFN++;","  if(HTN&&hh){const q=F.cv.getContext('2d');q.save();q.setTransform(1,0,0,1,0,0);q.globalAlpha=1;q.globalCompositeOperation='source-atop';q.fillStyle=st.endsWith('w')?'rgba(255,255,255,.7)':'rgba(255,60,50,.28)';q.fillRect(0,0,F.cv.width,F.cv.height);q.restore()}\n  F.S=S;F.b=F.cv.width*F.cv.height*4;HFN++;")
rep(" if(!mine)HLD.set(id,{F,S,cv:F.cv,look"," if(HWM)return F;\n if(!mine)HLD.set(id,{F,S,cv:F.cv,look")
rep('S=P0&&Math.abs(P0.S/hs-1)<(Math.abs(M0.a)===hs?.002:.05)?P0.S:hs,','lv0=!M0.b&&!M0.c&&Math.abs(Math.abs(M0.a)-Math.abs(M0.d))<1e-6,S=mine&&!lv0&&HMS&&Math.abs(HMS/hs-1)<.3?HMS:P0&&Math.abs(P0.S/hs-1)<(Math.abs(M0.a)===hs?.002:.05)?P0.S:hs,')
rep(' const F=hStore(c,o,t,S,atk,busy,wq,mine,id);',' if(mine&&lv0)HMS=S;const F=hStore(c,o,t,S,atk,busy,wq,mine,id);')
rep("ttl=busy?(mine?30:50)","ttl=busy?(mine?45:50)")
rep("H.u=t;if(F&&F.au){hPut(F.au,o,S,M0)}","H.u=t;if(F&&F.au){hPut(F.au,o,S,M0)}if(mine&&F&&!busy&&!o.mv&&!o.sit)hWarm(c,o,t,S,id);")
rep("function holdDraw(e,c,o,t){","""/* pictures of the swing and of being hit are made while you stand near monsters, one now and then, so the first blows of a fight do not stutter */
let HWK='',HWI=0,HWT=0,HMS=0;/* HMS = scale of my last upright picture: a leaning or squashed body (three-hit pose) uses the same pictures */
function hWarm(c,o,t,S,id){if(HTN||t-HWT<90&&t>=HWT||o.huT&&t-o.huT<1500||o.atkA&&t-o.atkA<1200||wt0(c,o)==='katar'||jyJob(c))return;const key=pcLook(c,o)+'|'+S.toFixed(3)+(LK>0?'k':'')+(o.__w?1:0);if(key!==HWK){HWK=key;HWI=0}
 const na=chLv(o)>=10?2:1,sg=!!(o.ws&&isSig(o.ws)&&wt0(c,o)!=='none'),A1=20+16*na,N=A1+(sg?15:0);if(HWI>=N)return;if(!HWI&&(!mobs.size||TOWN&&Math.hypot(me.x-TOWN.x,me.y-TOWN.y)<420)){HWT=t+400;return}
 const pn=NOSH,ph=HTN;HWT=t;HWM=1;try{for(let z=0;z<4&&HWI<N;z++){const i=HWI++,n0=HFN,o2=Object.assign({},o,{atkA:-1e9,huT:0,chT:0,emo:0,castP:null,h3P:null,mv:false});let t2;
  if(i<20){const f=i<7,k=f?i:i-7;if(!f&&k<6)continue;NOSH=f?1:pn;HTN=f?1:0;o2.huT=5e6;t2=5e6+(k+.5)*30;hStore(c,o2,t2,S,false,true,-1,true,id)}
  else if(i>=A1){const q=i-A1,k=sigKey(o),s0=SIGT.get(k),P=(o.ws&&SIGLG[o.ws]?600:({mg:520,ac:900,mc:760})[CLS[c]&&CLS[c].base||c]||640)*6.283185307;NOSH=pn;HTN=0;t2=Math.round(6e6/P)*P+(q%3+.5)/3*P;SIGT.set(k,t2-600-((q/3|0)+.5)*70);try{hStore(c,o2,t2,S,false,false,-1,true,id)}finally{if(s0===undefined)SIGT.delete(k);else SIGT.set(k,s0)}}
  else{const q=i-20;NOSH=pn;HTN=0;o2.atkA=3240*1500+(q>>4)*1620+800;t2=o2.atkA+((q&15)+.5)*30;hStore(c,o2,t2,S,true,true,-1,true,id)}
  if(HFN>n0)break}}finally{HWM=0;NOSH=pn;HTN=ph}}
/* the flash of a hit from the store; false = this moment cannot come from the store */
function hurtPic(o,t,hu){if(g!==main||EMIN||window.__nohold||window.__nostore||o.mv||o.sit||o.castP!=null||(o.chT&&t-o.chT<1100)||(o.emo&&o.et&&t-o.et<3000)||(o.jyA&&t-o.jyA.t<1200))return false;const fm=WFLY?+o.__flyM||0:0;if(fm>=.06&&fm<=.92)return false;const id=o.name||o.n||o.id;if(!id)return false;const mine=!!me&&(id===me.n||id===me.name||id==='[GM] '+me.n);if(!mine&&(jyJob(o.c)||HOC>=HOMAX))return false;
 if(!NOSH){g.fillStyle='rgba(0,0,0,.22)';el(0,0,14,5)}const pn=NOSH;NOSH=1;HTN=1;try{drawChar(o.c,o,t)}finally{NOSH=pn;HTN=0}return true}
function holdDraw(e,c,o,t){""")
rep("!o.dead&&GFX>0&&!o.lfk){emiPush({k:'body',c:o.c,o});drawCharFlash(o,t,hu)}","!o.dead&&GFX>0&&!o.lfk){if(!hurtPic(o,t,hu)){emiPush({k:'body',c:o.c,o});drawCharFlash(o,t,hu)}}")
# the flash that is still drawn live (hit while walking): a new picture every 50 ms, not every frame
rep("if(c.width!==w||c.height!==h){c.width=w;c.height=h}\n const q=c.getContext('2d');q.setTransform(1,0,0,1,0,0);","const fs=(o.name||o.n||o.id||'')+'|'+w+'|'+(hu<90?1:0)+o.f+LK;if(fs[0]!=='|'&&g===main&&FLC.sg===fs&&t-FLC.t<50&&t>=FLC.t){if(!NOSH){g.fillStyle='rgba(0,0,0,.22)';el(0,0,14,5)}g.drawImage(c,-W/2,-150,W,H);return}FLC.sg=fs;FLC.t=t;if(c.width!==w||c.height!==h){c.width=w;c.height=h}\n const q=c.getContext('2d');q.setTransform(1,0,0,1,0,0);")
rep("VER='0.9.9930',NEWSD='26 ธ.ค.',NEWSN=197;","VER='0.9.9931',NEWSD='26 ธ.ค.',NEWSN=198;")
rep("ลูกโป่งคำพูดวาดเบาลงมาก หน้าตาเหมือนเดิม'];","ลูกโป่งคำพูดวาดเบาลงมาก หน้าตาเหมือนเดิม','⚔️ ต่อสู้ลื่นขึ้น: ลดอาการกระตุกตอนฟันและตอนโดนตี'];")
done()
