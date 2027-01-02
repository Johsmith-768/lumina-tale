import re,json,subprocess,sys
P='/home/claude/src/proj/';S=P+'src/js/'
def ed(f,L):
    t=open(S+f,encoding='utf8',newline='').read()
    for a,b in L:assert t.count(a)==1,(f,t.count(a),a[:90]);t=t.replace(a,b)
    open(S+f,'w',encoding='utf8',newline='').write(t)
# hunt board: the three beasts are painted in small steps, like the pictures of the other quest windows
ed('21b_hunt.js',[('<img src="${hbPic(x.t)}" alt="">','<img ${HBPIC[x.t]||window.__nojob?`src="${hbPic(x.t)}"`:`data-wmp="h_${x.t}" style="opacity:0"`} alt="">'),
("const sz=640,oc=rcv(sz,sz),sg=g;","const sz=640,oc=rcv(sz,sz),sg=g;"),
("}catch(e){}finally{g=sg}\n const d=oc.getContext('2d').getImageData","}catch(e){}finally{g=sg}\n return HBPIC[ti]=hbCut(oc)}\nfunction hbCut(oc){const sz=640,d=oc.getContext('2d').getImageData"),
("return HBPIC[ti]=o.toDataURL()}","return o.toDataURL()}")])
ed('38zzq_portraits.js',[("let u=WPIC[id];","const hb=id[0]==='h'?+id.slice(2):-1;let u=hb>=0?HBPIC[hb]:WPIC[id];"),
("const[t,k]=id.split('_');u=mobPicC(+t,+k)}","const[t,k]=id.split('_');u=hb>=0?hbPic(hb):mobPicC(+t,+k)}"),
("else if(WPJ.id!==id||!WPJ.J){","else if(hb>=0&&(WPJ.id!==id||!WPJ.J)){WPJ.id=id;WPJ.J=pahJob('wp'+id,1,0,0,640,640,()=>{g.translate(320,422.4);g.scale(2,2);drawMob({t:hb,rx:0,ry:0,fl:-1e9,atkA:-1e9,f:1,ph:0,hp:1,st:0},0,true)});setTimeout(winPics,8);return}\n  else if(WPJ.id!==id||!WPJ.J){"),
("try{u=WPIC[id]=wpPack(WPJ.J)}","try{u=hb>=0?HBPIC[hb]=hbCut(WPJ.J.c):WPIC[id]=wpPack(WPJ.J)}"),
("x.removeAttribute('data-wmp');if(u)x.src=u}setTimeout(winPics,16)};","x.removeAttribute('data-wmp');if(u){x.src=u;x.style.opacity=''}}setTimeout(winPics,16)};")])
# a long frame that the game filled with its own work says nothing about the number of pixels: it no longer blurs the scene
ed('27_flight_frame.js',[("icIdle();entTick()}catch(e){}if(SMOON)smoEnd();","icIdle();entTick()}catch(e){}OWN[1]=OWN[0];OWN[0]=performance.now()-n0;if(SMOON)smoEnd();"),
("let DMS=8;","const OWN=[0,0];/* all of my work in the last two frames, ms */let DMS=8;")])
ed('33_gfx_salon_guide.js',[("if(d>40&&d<250&&!winOpen())lg++;","if(d>40&&d<250&&!winOpen()&&Math.max(OWN[0],OWN[1])<d*.5/* v0.99673 pictures being made are not the fault of the pixels */)lg++;")])
ed('38zzt_gmrooms.js',[('const gxFace=c=>`<img class="gp" alt="" src="${gxPic(c)}">`;','/* v0.99673 one small picture a turn, after the window is there (25 at once held the game on the phone) */\nlet gxPT=0;function gxPLz(){gxPT=0;const e=document.querySelector(\'#dB img[data-gxp]\');if(!e)return;const c=e.dataset.gxp,u=gxPic(c);for(const x of document.querySelectorAll(`#dB img[data-gxp="${c}"]`)){x.removeAttribute(\'data-gxp\');x.src=u}gxPT=setTimeout(gxPLz,24)}\nconst gxFace=c=>{if(!CLS[c])c=\'nv\';if(GXP[c])return`<img class="gp" alt="" src="${GXP[c]}">`;if(!gxPT)gxPT=setTimeout(gxPLz,60);return`<img class="gp" alt="" data-gxp="${c}" src="data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==">`};')])
f='39_start_news.js';t=open(S+f,encoding='utf8').read();assert "VER='0.99672'" in t;t=t.replace("VER='0.99672'","VER='0.99673'");m=re.search(r'NEWSN=(\d+)',t);t=t.replace(m[0],f'NEWSN={int(m[1])+1}',1)
i=t.index('const NEWS=[');j=t.index('];',i);n='⚡ เปิดกระดานล่าลื่นขึ้น และภาพในเกมคมต่อเนื่อง ไม่ลดความคมเองโดยไม่จำเป็น'
open(S+f,'w',encoding='utf8').write(t[:j]+f",'{n}'"+t[j:])
p=P+'i18n/en.json';E=json.load(open(p,encoding='utf8'));E[n[1:].strip()]='The hunt board opens smoothly, and the picture stays sharp without needless blurring';json.dump(E,open(p,'w',encoding='utf8'),ensure_ascii=False,indent=1)
subprocess.run([sys.executable,P+'tools/build.py'],check=True)
