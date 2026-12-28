"""v0.99617 tunes and background sounds of the last places (tools/map_music3.py, tools/amb_make.py); the smoothness log also notes the sounds."""
import json
def ed(p,L):
    s=open(p).read()
    for a,b in L:
        assert s.count(a)==1,(p,s.count(a),a[:70]);s=s.replace(a,b)
    open(p,'w').write(s)
ed('src/js/38zzg_place_sound.js',[
 ("'canyon','volcano','abyss']);","'canyon','volcano','abyss','dungeon','cathedral','starfall','mfactory','arena','tower','etower','tower2','tower3','tower4']),PSNA={etower:'tower',tower2:'icecastle',tower3:'volcano',tower4:'starfall'};\n/* the smoothness log (27c) notes the sounds too: [starts, longest wait until heard, longest load, longest decode], failures, most memory */\nconst SNW={};function sndWait(k,n){const w=SNW[k];if(!w||w[0]!==n)SNW[k]=[n,now()]}\nfunction sndLog(k,n,a,b){if(!SMOON||!SMOD)return;const S=SMOD.snd=SMOD.snd||{s:{},e:{},mb:0};if(k==='e'){S.e[n]=(S.e[n]||0)+1;return}const r=S.s[n]=S.s[n]||[0,0,0,0];if(k==='s'){r[0]++;r[1]=Math.max(r[1],Math.round(a));let m=0;for(const B of[PSN.buf,NGM.buf])for(const x of B.values())m+=x.length*x.numberOfChannels*4/1048576;S.mb=Math.max(S.mb,Math.round(m))}else{r[2]=Math.max(r[2],Math.round(a));r[3]=Math.max(r[3],Math.round(b))}}"),
 ("return PSN1.has(id)?[id,1]:null}","return PSN1.has(id)?[PSNA[id]||id,1]:null}"),
 ("PSN.busy=n;try{const r=await fetch(PSN.dir+n+'-1.mp3');if(!r.ok)throw Error(r.status);const b=await AU.ctx.decodeAudioData(await r.arrayBuffer());","PSN.busy=n;const t0=performance.now();try{const r=await fetch(PSN.dir+n+'-1.mp3');if(!r.ok)throw Error(r.status);const u=await r.arrayBuffer(),t1=performance.now(),b=await AU.ctx.decodeAudioData(u);sndLog('l',n,t1-t0,performance.now()-t1);"),
 ("catch(e){PSN.bad[n]=(PSN.bad[n]|0)+1}","catch(e){PSN.bad[n]=(PSN.bad[n]|0)+1;sndLog('e',n)}"),
 (" if(!PSN.gn){PSN.gn=c.createGain()"," sndWait('p',w[0]);if(!PSN.gn){PSN.gn=c.createGain()"),
 ("PSN.cur={n:w[0],s,g:g1};","PSN.cur={n:w[0],s,g:g1};sndLog('s',w[0],now()-SNW.p[1]);")])
ed('src/js/38zzh_night_music.js',[
 ("tune_abyss:80}","tune_abyss:80,tune_dungeon:80,tune_cathedral:24*8*30/76,tune_starfall:40*6*30/112,tune_mfactory:32*8*30/110,tune_tower:32*8*30/104,tune_arena:32*8*30/122}"),
 ("PSN1.has(id)?'tune_'+id:null}","PSN1.has(id)?'tune_'+(/tower/.test(id)?'tower':id):null}"),
 ("NGM.busy=n;try{const r=await fetch(PSN.dir+n+'-1.mp3');if(!r.ok)throw Error(r.status);const C=","NGM.busy=n;const t0=performance.now();try{const r=await fetch(PSN.dir+n+'-1.mp3');if(!r.ok)throw Error(r.status);const u=await r.arrayBuffer(),t1=performance.now(),C="),
 ("decodeAudioData(await r.arrayBuffer());if(!(b.duration>NGMS","decodeAudioData(u);sndLog('l',n,t1-t0,performance.now()-t1);if(!(b.duration>NGMS"),
 ("catch(e){NGM.bad[n]=(NGM.bad[n]|0)+1}","catch(e){NGM.bad[n]=(NGM.bad[n]|0)+1;sndLog('e',n)}"),
 (" if(NGM.cur&&NGM.cur.n===w){"," sndWait('m',w);if(NGM.cur&&NGM.cur.n===w){"),
 ("NGM.cur={n:w,s,g:q};","NGM.cur={n:w,s,g:q};sndLog('s',w,now()-SNW.m[1]+400);"),
 ("are used for all other maps, when a file is missing,","are used when a file is missing")])
ed('src/js/27c_perf_rec.js',[
 (" ${mn.length>1?`<div style=\"margin-top:6px\"><b"," ${D.snd?`<div style=\"margin-top:6px\"><b style=\"color:#ffe08a\">เสียง</b> ${esc(smoSnd(D.snd))}</div>`:''}\n ${mn.length>1?`<div style=\"margin-top:6px\"><b"),
 ("function smoText(D){","function smoSnd(S){const L=Object.entries(S.s).filter(x=>x[1][0]).sort((x,y)=>y[1][1]-x[1][1]),T=L.filter(x=>/_/.test(x[0])&&!/_[dn]$/.test(x[0])),E=Object.entries(S.e),w=x=>x?`${(x[1][1]/1000).toFixed(1)} วิ (${x[0]})`:'-';return`เพลงเล่นได้ ${T.length} · เริ่มช้าสุด ${w(T[0])} · บรรยากาศ ${L.length-T.length} · ช้าสุด ${w(L.find(x=>!T.includes(x)))} · โหลดพลาด ${E.reduce((a,x)=>a+x[1],0)}${E.length?' ('+E.map(x=>x[0]).join(' ')+')':''} · ใช้สูงสุด ${S.mb}MB`}\nfunction smoText(D){"),
 ("+'\\nmin '+D.m","+(D.snd?'\\nsnd '+JSON.stringify(D.snd):'')+'\\nmin '+D.m")])
ed('src/js/38zc_windows2.js',[('แมพที่ยังไม่มีเพลงแบบใหม่จะเล่นเพลงเดิม','ทุกแมพมีเพลงแบบใหม่และเสียงบรรยากาศแล้ว')])
p='src/js/39_start_news.js';s=open(p).read();s=s.replace("VER='0.99616'","VER='0.99617'").replace("NEWSN=260","NEWSN=261")
a="'🌊 หุบผาวายุ ภูเขาไฟอัคนี และซากเมืองใต้สมุทร มีเพลงแบบใหม่และเสียงบรรยากาศแล้ว'";assert s.count(a)==1
t='ครบทุกแมพแล้ว! สุสาน มหาวิหาร วิหารดาราร้าง โรงงาน หอคอย และลานประลอง มีเพลงแบบใหม่และเสียงบรรยากาศ';e='Every map is done: the tomb, the cathedral, the star temple, the factory, the towers and the arena have new tunes and background sounds'
open(p,'w').write(s.replace(a,a+",'🎼 "+t+"'"))
p='i18n/en.json';d=json.load(open(p));d[t]=e;d['🎼 '+t]='🎼 '+e;d['เพลงทุกเพลงแต่งขึ้นเพื่อเกมนี้ · ทุกแมพมีเพลงแบบใหม่และเสียงบรรยากาศแล้ว']='All music was composed for this game · Every map has a new tune and background sounds'
open(p,'w').write(json.dumps(d,ensure_ascii=False,indent=1))
