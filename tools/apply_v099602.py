"""v0.99602 every map: one new picture a frame at most, townspeople ready before they are seen, monsters of the neighbouring maps made in quiet moments, a lighter darkness layer."""
import json
def ed(p,S):
    s=open(p).read()
    for a,b in S:
        assert s.count(a)==1,(p,s.count(a),a[:100]);s=s.replace(a,b)
    open(p,'w').write(s)
ed('src/js/22_scenery.js',[
("let SPB=2;","let SPB=2;let MKN=0;/* v0.99602: a new picture (monster, townsperson, own pose) was made in this frame, the others wait for the next one */"),
("if(F)return F;if(E.fr[0]&&SPB<=0)return E.fr[0];SPB--;if(!E.fr[0])i=0;","if(F)return F;if(E.fr[0]&&(SPB<=0||MKN&&!ENT.on))return E.fr[0];SPB--;MKN=1;const mt0=performance.now();if(!E.fr[0])i=0;"),
("const tc=trimCv(c);return E.fr[i]={","const tc=trimCv(c);sprRest(performance.now()-mt0);return E.fr[i]={"),
# the light holes: one picture of the round light instead of a new gradient for each
("function darkness(){","let DKH=null;function dkHole(){if(!DKH){DKH=document.createElement('canvas');DKH.width=DKH.height=128;const q=DKH.getContext('2d'),r=q.createRadialGradient(64,64,0,64,64,64);r.addColorStop(0,'#000');r.addColorStop(.6,'rgba(0,0,0,.6)');r.addColorStop(1,'rgba(0,0,0,0)');q.fillStyle=r;q.fillRect(0,0,128,128)}return DKH}\nfunction darkness(){"),
("const gr=q.createRadialGradient(sx,sy,0,sx,sy,R);gr.addColorStop(0,`rgba(0,0,0,${a})`);gr.addColorStop(.6,`rgba(0,0,0,${a*.6})`);gr.addColorStop(1,'rgba(0,0,0,0)');q.fillStyle=gr;q.fillRect(sx-R,sy-R,R*2,R*2)};","q.globalAlpha=a;q.drawImage(dkHole(),sx-R,sy-R,R*2,R*2)};"),
("g.save();g.setTransform(1,0,0,1,0,0);g.imageSmoothingEnabled=true;g.drawImage(dk,0,0,cv.width,cv.height);","q.globalAlpha=1;g.save();g.setTransform(1,0,0,1,0,0);g.imageSmoothingEnabled=true;g.drawImage(dk,0,0,cv.width,cv.height);"),
])
ed('src/js/27_flight_frame.js',[("SPB=ENT.on||performance.now()>=MSPN?1:0;","SPB=ENT.on||performance.now()>=MSPN?1:0;MKN=0;")])
ed('src/js/16_hud_dialog_draw.js',[
("{HWR=t;if(HTN||","{HWR=t;if(MKN&&!ENT.on||HTN||"),
("function hRend0(cv,q,w,h,S,o,fn,B,keep){","function hRend0(cv,q,w,h,S,o,fn,B,keep){if(w>60)MKN=1;"),
])
ed('src/js/19_mob_art.js',[
(" if(SPB<=0)for(let k=1;k<MFR;k++)"," if(SPB<=0||MKN&&!ENT.on)for(let k=1;k<MFR;k++)"),
("SPB--;const mt0=performance.now();\n","SPB--;MKN=1;const mt0=performance.now();\n"),
("if(!cov&&SPB<=0)return;","if(!cov&&(SPB<=0||MKN))return;"),
("BWQ.push(...F1,...FR)/*","{const N=NPCS.map(n=>[Math.hypot(n.x-me.x,n.y-me.y),n]).filter(q=>q[0]<700).sort((a,b)=>a[0]-b[0]);for(const[,n]of N){F1.push(['n',n,0]);ENT.need++}for(const[d,n]of N)if(d<450)for(let i=1;i<=NPCF;i++)FR.push(['n',n,i])}BWQ.push(...F1,...FR)/*"),
("if(j[0]==='m'){const T=MT[j[1]];","if(j[0]==='n'){SPB=1;npcFrame(j[1],j[2])}else if(j[0]==='m'){const T=MT[j[1]];"),
(" if(!BWQ.length||document.hidden)return;"," /* standing about in a town: the monsters of the maps next door, one picture now and then */\n if(!BWQ.length&&TOWN&&!me.mv&&!me.at&&MSPR.size<230&&bWarmTick.n%60===30&&Math.hypot(me.x-TOWN.x,me.y-TOWN.y)<TOWN.r)for(const p of MAP.portals||[]){const M=MAPS[p.to];if(!M||M.tower||M.arena||BWS.has('M'+p.to))continue;BWS.add('M'+p.to);const S=new Set();for(const b of M.bands||[])for(const q of b.t||[])if(MT[q[0]])S.add(q[0]);for(let q=0;q<MFR;q++)for(const ti of S)BWQ.push(['m',ti,q]);break}\n if(!BWQ.length||document.hidden)return;"),
])
ed('src/js/38zz_prewarm.js',[
("],...mobs2);for(const id of","],...(MAPS[PW.map].npc?npcs:[]),...mobs2,...(MAPS[PW.map].npc?[]:npcs));for(const id of"),
("PW.q.push(['w',ivPort,","const npcs=[];for(let i=0;i<=NPCF;i++)for(const n of NPC)npcs.push(['n',n,i]);/* townspeople: seen by everybody sooner or later */\n PW.q.push(['w',ivPort,"),
("function pwOne(j){","function pwOne(j){if(j[0]==='n'){const b=SPB;SPB=9;MKN=0;try{npcFrame(j[1],j[2])}finally{SPB=b;MKN=0}return}"),
("try{mobSprite(MT[j[1]],j[1],j[2])}finally{SPB=b}","MKN=0;try{mobSprite(MT[j[1]],j[1],j[2])}finally{SPB=b;MKN=0}"),
])
s=open('src/js/12_net.js').read();assert s.count("PW.q.some(q=>q[0]!=='i')")==2;open('src/js/12_net.js','w').write(s.replace("PW.q.some(q=>q[0]!=='i')","PW.q.some(q=>q[0]!=='i'&&q[0]!=='n')"))
p='src/js/39_start_news.js';s=open(p).read();s=s.replace("VER='0.99601'","VER='0.99602'").replace("NEWSN=235","NEWSN=236")
a="กราฟิกระดับต่ำลื่นขึ้นตอนสู้ด้วย'";assert s.count(a)==1;n='เข้าแมปใหม่และเข้าเมืองลื่นขึ้นทุกแมป'
s=s.replace(a,a+",'🗺️ "+n+"'");open(p,'w').write(s)
p='i18n/en.json';d=json.load(open(p));e='Entering a new map or a town is smoother on every map';d[n]=e;d['🗺️ '+n]='🗺️ '+e
json.dump(d,open(p,'w'),ensure_ascii=False,indent=1)
# poses: one set for bright and dark, the standing loop ahead
S=[('src/js/16_hud_dialog_draw.js',[
# one set of poses for bright and dark places: the glowing points are always noted down with the picture
("q.setTransform(S,0,0,S,-B[0]*S,-B[1]*S);const og=g,oe=EMLG,ex=EMX,ey=EMY,n0=EMQ.length,f0=o.f;","q.setTransform(S,0,0,S,-B[0]*S,-B[1]*S);const og=g,oe=EMLG,ex=EMX,ey=EMY,n0=EMQ.length,f0=o.f,lk0=LK;/* v0.99602: glowing points are noted down also where it is bright, so dark maps and the night use the same pictures */LK=LK||1e-9;"),
("finally{q.restore();o.f=f0;g=og;EMLG=oe;EMX=ex;EMY=ey}","finally{q.restore();o.f=f0;g=og;EMLG=oe;EMX=ex;EMY=ey;LK=lk0}"),
("NOSH+NOGLW+(GFX>0?'':'L')+(LK>0?'k':'')+NORIM+HTN+jy","NOSH+NOGLW+(GFX>0?'':'L')+NORIM+HTN+jy"),
("const ak=o.ar+'|'+S.toFixed(3)+(LK>0?'k':'');","const ak=o.ar+'|'+S.toFixed(3);"),
("const key=pcLook(c,o)+'|'+S.toFixed(3)+(LK>0?'k':'')+(o.__w?1:0);","const key=pcLook(c,o)+'|'+S.toFixed(3)+(o.__w?1:0);"),
# own standing pose: 110 ms steps (the floating of a winged body is not in the picture and stays smooth); own glowing walk 32 pictures
("(mine?170:260):mine?75:C?260:130))","(mine?170:260):mine?110:C?260:130))"),
("nc=lv>=7?(mine?8:C>1?1:C?2:4)","nc=lv>=7?(mine?4:C>1?1:C?2:4)"),
]),
('src/js/38zz_prewarm.js',[
("const own=!me,m0=me,","if(j[0]==='P'&&me&&!ENT.on)return;const own=!me,m0=me,"),
("chT:0,emo:0,dead:false,f:1,bub:'',shout:null},j[1]);","chT:0,emo:0,dead:false,f:1,bub:'',shout:null},j[1]);if(j[0]==='P'){const L0=CLS[o.c]&&CLS[o.c].base||o.c,sg=!!(o.ws&&isSig(o.ws)&&wt0(o.c,o)!=='none'),tl=sg&&SIGLG[o.ws]?600:L0==='mg'?520:L0==='ac'?900:L0==='mc'?760:640,P=tl*6.283185307,n=Math.round(P/110);j[2]=Math.round(4e6/P)*P+(j[3]*n>>0)/n*P+P/n/2;HWT=j[2]}delete WST[o.name||'?'];/* wings: up at once when it moves, down when it stands */"),
("...mobs2);PW.n","...mobs2);PW.n") if False else ("PW.n=PW.q.length}","/* the whole loop of standing, and of flying for a winged character; every third picture first */\n const w=(m.eq&&m.eq.eye||m.eq&&m.eq.wing)?[false,true]:[false],X=[];for(let s=0;s<3;s++)for(let i=s;i<51;i+=3)for(const mv of w)X.push(['P',{mv},0,(i+.5)/51]);let at=PW.q.findIndex(q=>q[0]==='n'||q[0]==='i');if(at<0)at=PW.q.length;PW.q.splice(at,0,...X);PW.n=PW.q.length}"),
])]
s=open('src/js/12_net.js').read();a="q[0]!=='i'&&q[0]!=='n'";assert s.count(a)==2;open('src/js/12_net.js','w').write(s.replace(a,"!'inP'.includes(q[0])"))
for p,L in S:ed(p,L)

# order: a third of the standing loop first
p='src/js/38zz_prewarm.js';s=open(p).read();i=s.index("let at=PW.q.findIndex(q=>q[0]==='n'");open(p,'w').write(s)  # final text: see src
# taking off and landing: one picture for the middle
ed('src/js/16_hud_dialog_draw.js',[
("fk=!WFLY?'':sn?(fm<.5?'f0':'f1'):","fk=!WFLY?'':sn?(fm<.5?'f0':'f1'):mine?(fm<.3?'f0':fm>.7?'f1':'fh'):"),
("o.__flyM=fk==='f1'?1:0}","o.__flyM=fk==='f1'?1:fk==='fh'?.5:0}"),
(",i=Math.min(n-1,Math.floor((t%P)/P*n)),j=mv?",",i=fk==='fh'?0:Math.min(n-1,Math.floor((t%P)/P*n)),j=mv?"),
])
