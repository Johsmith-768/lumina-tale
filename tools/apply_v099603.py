"""v0.99603 bosses and mini bosses: their pictures (45-250 ms each at quarter speed) are made in five small steps, ahead of time."""
import json
def ed(p,S):
    s=open(p).read()
    for a,b in S:
        assert s.count(a)==1,(p,s.count(a),a[:100]);s=s.replace(a,b)
    open(p,'w').write(s)
F='src/js/19_mob_art.js'
ed(F,[
("function mobSprite(T,ti,q,kx){kx=kx|0;","""/* v0.99603 a big one (boss, mini boss) is made step by step: BGJ = the picture in work. bigAsk puts all its pictures in the queue once */
let BGJ=null;const mobBig=T=>!!(T.mini||T.boss&&!T.minion),bigAsk=(ti,kx)=>{const k='b'+ti+'.'+(kx|0);if(BWS.has(k)||!MT[ti])return;BWS.add(k);for(let q=0;q<MFR;q++)BWQ.push(['b',ti,q,kx|0])};
/* one step; true = this picture is finished (or was there already) */
function bigStep(j){const key=j[1]*16+j[2]+j[3]*1e6;if(MSPR.has(key)){if(BGJ&&BGJ.k===key)BGJ=null;return true}if(!BGJ||BGJ.k!==key)BGJ={k:key,g:mobMake(MT[j[1]],j[1],j[2],j[3],key,1)};const r=BGJ.g.next();MKN=1;if(r.done)BGJ=null;return r.done}
/* the big ones that can turn up on this map: its boss, its mini boss, the world boss, the snow giant */
function bigHere(){if(MAP.boss)bigAsk(MAP.boss.t);if(MINI[MAP.id])bigAsk(MINI[MAP.id].t);if(MAP.id==='field'){if(WBT>=0)bigAsk(WBT);if(XMA)bigAsk(XBT)}}
function mobSprite(T,ti,q,kx){kx=kx|0;"""),
(" if(SPB<=0||MKN&&!ENT.on)for(let k=1;k<MFR;k++)"," if(SPB<9&&(SPB<=0||MKN&&!ENT.on||mobBig(T)))/* 9 = this very picture, now */for(let k=1;k<MFR;k++)"),
("if(f)return f}SPB--;MKN=1;const mt0=performance.now();\n","if(f){if(mobBig(T))bigAsk(ti,kx);return f}}SPB--;MKN=1;const mt0=performance.now(),it=mobMake(T,ti,q,kx,key);let r;do r=it.next();while(!r.done);sprRest(performance.now()-mt0);return r.value}\nfunction*mobMake(T,ti,q,kx,key,st){\n"),
("ax.fillStyle=gr;ax.fillRect(0,0,w,h)}ax.globalCompositeOperation='source-over';\n","ax.fillStyle=gr;ax.fillRect(0,0,w,h)}ax.globalCompositeOperation='source-over';const fl=c=>c.getImageData(0,0,1,1);/* the browser paints now, not at the next step */\n if(st){fl(ax);yield}\n"),
("al=GH&&(boss||mini)?solidCv(a,w,h):a;\n","al=GH&&(boss||mini)?solidCv(a,w,h):a;if(st)yield;\n"),
("if(boss)ring('rgba(200,60,255,.7)',3.2);else if(mini){ring('rgba(255,170,40,.6)',4);ring('rgba(255,210,90,.9)',2.4)}","if(boss)ring('rgba(200,60,255,.7)',3.2);else if(mini){ring('rgba(255,170,40,.6)',4);if(st){fl(ox);yield}ring('rgba(255,210,90,.9)',2.4)}if(st){fl(ox);yield}"),
("MSPR.set(key,S);sprRest(performance.now()-mt0);return S}","MSPR.set(key,S);return S}"),
("while(BWQ.length&&(cov?performance.now()-t0<26:n<1)){const j=BWQ.shift();n++;if(cov)ENT.need--;","while(BWQ.length&&(cov?performance.now()-t0<26:n<1)){const j=BWQ[0];n++;if(j[0]==='b'){if(cov&&ENT.need<=0&&n>1)break;let d=true;try{SPB=1;d=bigStep(j)}catch(e){BGJ=null}if(d)BWQ.shift();continue}BWQ.shift();if(cov)ENT.need--;"),
("BWQ.push(...F1,...FR)/*","BWQ.push(...F1,...FR);bigHere()/*"),
(" if(!BWQ.length&&(bWarmTick.n=(bWarmTick.n|0)+1)%30===0){"," if(!BWQ.length&&(bWarmTick.n=(bWarmTick.n|0)+1)%30===0){bigHere();"),
])
p='src/js/39_start_news.js';s=open(p).read();s=s.replace("VER='0.99602'","VER='0.99603'").replace("NEWSN=236","NEWSN=237")
a="'🗺️ เข้าแมปใหม่และเข้าเมืองลื่นขึ้นทุกแมป'";assert s.count(a)==1;n='บอสและมินิบอสโผล่มาแล้วเกมไม่สะดุด'
s=s.replace(a,a+",'👑 "+n+"'");open(p,'w').write(s)
p='i18n/en.json';d=json.load(open(p));e='No more stutter when a boss or mini boss appears';d[n]=e;d['👑 '+n]='👑 '+e
json.dump(d,open(p,'w'),ensure_ascii=False,indent=1)
# the outline maker in steps too (its own mask while in work)
ed('src/js/38i_mob_cards.js',[
("let fMC=null;","let fMC=null,fMB=null;"),
(" fOut=(f,t,w)=>{const G=g,m=G.getTransform(),sc=Math.hypot(m.a,m.b);if(!fMC)fMC=[rcv(1,1)];const[A]=fMC;"," fOut=(f,t,w)=>{const i=fOutG(f,t,w);while(!i.next().done);},\n /* st: stops after the mask, half the ring, the ring, the plain pass; whoever goes on has to set g to the same canvas again */\n fOutG=function*(f,t,w,st){const G=g,m=G.getTransform(),sc=Math.hypot(m.a,m.b);if(!fMC){fMC=[rcv(1,1)];fMB=[rcv(1,1)]}const[A]=st?fMB:fMC,fl1=c=>c.getImageData(0,0,1,1);"),
("x.fillStyle='#0a0c1a';x.fillRect(0,0,A.width,A.height);\n","x.fillStyle='#0a0c1a';x.fillRect(0,0,A.width,A.height);if(st){fl1(x);yield}\n"),
("if(bx)for(let i=0;i<n;i++){const a=i/n*6.2832;","if(bx)for(let i=0;i<n;i++){if(st&&i&&i%8===0){fl1(G);yield}const a=i/n*6.2832;"),
("bx[2],bx[3])}G.restore();","bx[2],bx[3])}G.restore();if(st){fl1(G);yield}"),
("finally{delete G.fill;delete G.fillRect;delete G.drawImage}let fl=0;","finally{delete G.fill;delete G.fillRect;delete G.drawImage}if(st){fl1(G);yield}let fl=0;"),
])
ed(F,[("try{if(GH)fOut(DR,0,.9);else DR()}catch(e){}","try{if(GH&&st){const it=fOutG(DR,0,.9,1);while(!it.next().done){SHM=shm0;ANCRG=0;MOB_NOSH=false;g=sg;yield;g=ax;MOB_NOSH=true;ANCRG=kx;SHM=2}}else if(GH)fOut(DR,0,.9);else DR()}catch(e){}")])
# ordinary monsters always go before the big ones
ed(F,[
("{bigHere();for(const m of mobs.values())","{for(const m of mobs.values())"),
(" if(!BWQ.length&&(bWarmTick.n="," if(!BWQ.some(j=>j[0]!=='b')&&(bWarmTick.n="),
("for(const far of[0,1])BWQ.push(['w',k,f,far])}}","for(const far of[0,1])BWQ.push(['w',k,f,far])}bigHere()}"),
("{const j=BWQ[0];n++;if(j[0]==='b'){","{const ix=Math.max(0,BWQ.findIndex(j=>j[0]!=='b')),j=BWQ[ix];n++;if(j[0]==='b'){"),
("if(d)BWQ.shift();continue}BWQ.shift();","if(d)BWQ.shift();continue}BWQ.splice(ix,1);"),
])
