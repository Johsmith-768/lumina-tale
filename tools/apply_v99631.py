# v0.99631: fight sounds: each weapon swings with its own sound, each kind of monster is hit and falls with its own, every element has its own; one small file made by tools/fight_make.py
import os,sys
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
def ed(f,L,root='src/'):
    p=D+root+f;s=open(p,encoding='utf8',newline='').read()
    for a,b,*n in L:
        assert s.count(a)==(n[0] if n else 1),(f,s.count(a),a[:90]);s=s.replace(a,b)
    open(p,'w',encoding='utf8',newline='').write(s)
IX=open('/tmp/fight.json').read()
open(D+'src/js/38zzi_fight_sound.js','w',encoding='utf8').write(r'''/* ---------- v0.99631 fight sounds ----------
   snd/fight-1.mp3 (tools/fight_make.py, nothing recorded) holds all clips, 1 to 3 of each kind; FS.ix = [start s after the mark, length s, loudest moment ms].
   Three layers make a blow: the swing of the weapon (sw_*), the body that is hit (soft body hard stone metal air) and what hits it (cut blunt stick). A clip never comes twice in a row and its pitch drifts a little.
   Loaded once when somebody plays; until then, without the file and with "classic" (AU.fo) the sounds of 07/09 play as before. */
const FS={buf:null,z:0,bad:0,busy:0,l:{},t:{},v:[],n:0,ix:@IX@};
AU.fo=0;try{const a=JSON.parse(localStorage.getItem(AK)||'null');if(a&&a.fo)AU.fo=1}catch(e){}
auSave=function(){try{localStorage.setItem(AK,JSON.stringify({bgm:AU.vol.bgm,sfx:AU.vol.sfx,amb:AU.vol.amb,old:AU.old,fo:AU.fo,mute:AU.mute}))}catch(e){}};
const fsOn=()=>!!FS.buf&&!AU.fo;
async function fsLoad(){if(FS.buf||FS.busy||FS.bad>2||AU.fo||AU.mute||!AU.vol.sfx||!me||!AU.ctx||AU.ctx.state!=='running'||now()-mapT0<1200)return;FS.busy=1;const t0=performance.now();
 try{const r=await fetch(PSN.dir+'fight-1.mp3');if(!r.ok)throw Error(r.status);const u=await r.arrayBuffer(),t1=performance.now(),C=window.OfflineAudioContext||window.webkitOfflineAudioContext,b=await new C(1,1,32000).decodeAudioData(u),x=b.getChannelData(0),n=Math.min(x.length,b.sampleRate*.35|0);let m=0;for(let i=0;i<n;i++)m=Math.max(m,Math.abs(x[i]));let i=0;while(i<n&&Math.abs(x[i])<m*.5)i++;if(m<.3||b.duration<30)throw Error('short');FS.z=i/b.sampleRate;FS.buf=b;sndLog('l','fight',t1-t0,performance.now()-t1)}catch(e){FS.bad++;sndLog('e','fight')}FS.busy=0}
setInterval(()=>{try{fsLoad()}catch(e){}},1500);
/* one clip: n name, v loudness, x where in the world (left/right), dl delay s, rt pitch, sk start this many ms before its loudest moment */
function fsPlay(n,v,x,dl,rt,sk){const c=AU.ctx,L=FS.ix[n];if(!fsOn()||!L||!c||AU.mute||!AU.vol.sfx||c.state!=='running'||!(v>.03))return false;const t=c.currentTime+.004+(dl||0);
 if(FS.t[n]!==undefined&&Math.abs(t-FS.t[n])<.034)return true;FS.v=FS.v.filter(e=>e>c.currentTime);if(FS.v.length>=(v>.8?16:10))return true;FS.t[n]=t;
 let i=L.length>1?Math.random()*(L.length-1)|0:0;if(L.length>1&&i>=(FS.l[n]===undefined?L.length-1:FS.l[n]))i++;if(i>=L.length)i=0;FS.l[n]=i;const[a,d,pk]=L[i],r=(rt||1)*(.96+Math.random()*.08),s0=sk!=null?Math.max(0,pk-sk)/1000:0;
 const s=c.createBufferSource(),q=c.createGain();s.buffer=FS.buf;s.playbackRate.value=r;if(s0>0){q.gain.setValueAtTime(0,t);q.gain.linearRampToValueAtTime(v,t+.008)}else q.gain.value=v;s.connect(q);let o=q;
 const p=me&&x!=null?cl((x-me.x)/560,-.6,.6):0;if(Math.abs(p)>.06&&c.createStereoPanner){o=c.createStereoPanner();o.pan.value=p;q.connect(o)}o.connect(AU.fx);s.start(t,FS.z+a+s0,d-s0+.01);FS.v.push(t+(d-s0)/r);FS.n++;return true}
/* what a monster is made of (by its picture); not listed = body */
const FSM={};for(const[k,s]of[['soft','slime shroom hopshr jelly gslug snowsp snowman worm smoth moth'],['hard','ent skel sking scorp crab bpile degg'],['stone','golem igolem lgolem cram adillo shard gcore'],['metal','fknight rdrone rsold rspider rgolem rboss'],['air','wisp ghost gsprite squeen']])for(const d of s.split(' '))FSM[d]=k;
const fsMat=T=>T&&FSM[T.d]||'body';
/* the monster under a blow; the last answer also serves the blow that made it fall */
let fsLM=['body',0,0];function fsAt(x,y){let b=null,bd=1e9;for(const m of mobs.values()){const T=MT[m.t],d=dist(x,y,m.rx,m.ry-T.r);if(d<bd&&d<T.r*(T.boss?2.2:1)+46){bd=d;b=T}}if(b)fsLM=[fsMat(b),now(),b.boss?1:0];else if(now()-fsLM[1]>900)fsLM=['body',0,0];return fsLM}
function fsWt(o){try{if(!o){const D=der(me),q=me.eq.weapon&&me.inv.find(z=>z.u===me.eq.weapon);return D.wt==='sword'&&q&&IT[q.id].two?'two':D.wt||'none'}const p=o.p||o,w=WTS.includes(p.wt)?p.wt:o.wt||DEFW[p.c]||'none';return w==='sword'&&STW.two.has(p.ws)?'two':w}catch(e){return'none'}}
const FSW={sword:'sw_sword',two:'sw_two',dagger:'sw_dag',katar:'sw_kat',mace:'sw_mace',staff:'sw_staff',none:'sw_none',bow:'bow'},FSL={sword:['cut',1],two:['cut',1.1],dagger:['cut',.8],katar:['cut',.85],mace:['blunt',1],staff:['blunt',.5],none:['blunt',.45],bow:['stick',1]};
function fsFx(k,x1,y1,x2,y2,dmg,c,o){const w=fsWt(o),D=o?dist(me.x,me.y,x2||x1,y2||y1):0;if(o&&(D>750||FS.v.length>7))return;const V=o?.5*(1-D/950):1,X=x2||x1,Y=y2||y1,cr=c&1;
 const P=(n,v,dl,rt,sk)=>fsPlay(n,v*V,X,dl,rt,sk),sw=(n,v,dl,rt)=>fsPlay(n,v*V,x1||X,dl,rt,42),
  hit=(v,dl,l,rt)=>{const M=fsAt(X,Y),L=FSL[l||w];P(M[0],v,dl,(rt||1)*(M[2]?.84:1));P(L[0],v*L[1],dl,rt)},big=(v,dl)=>P('crit',v,dl);
 switch(k){
 case'sw':sw(FSW[w]==='bow'?'sw_none':FSW[w],1);if(dmg<0){P('miss',.9,.04);break}hit(1,.04,w==='bow'?'none':w);if(cr)big(.8,.045);if(c&2){sw(FSW[w]==='bow'?'sw_none':FSW[w],.8,.13,1.07);hit(.9,.17,w==='bow'?'none':w,1.05)}break;
 case'ar':case'ds':sw('bow',1);if(k==='ds')sw('bow',.8,.055,1.07);if(dmg<0){P('miss',.9,.18);break}hit(.85,.18,'bow');if(k==='ds')hit(.8,.235,'bow',1.05);else if(c===1)big(.75,.185);break;
 case'h3':sw(FSW[w],1.1,0,w==='bow'?.86:.92);if(dmg<0){P('miss',.9,.06);break}{const d=w==='bow'?.19:.05;hit(1,d);if(w==='bow'){hit(.7,d+.05,w,1.06);hit(.6,d+.1,w,.95)}else if(w==='katar'||w==='dagger')P('cut',.9,d+.11,1.08);P('fin',w==='sword'||w==='two'||w==='mace'?.95:.55,d+.005,w==='dagger'||w==='katar'?1.2:1);if(cr)big(.7,d)}break;
 case'bash':sw('sw_two',1.1);hit(1.05,.04);P('fin',.8,.045);break;
 case'pierce':for(let i=0;i<3;i++){sw('sw_sword',.8,i*.09,1.08+i*.05);hit(.8-.1*i,.03+i*.09,'sword',1.05)}break;
 case'bb':case'crv':sw('sw_two',1.2);hit(1,.06);P('fin',1,.06,.94);break;
 case'mb':sw('sw_two',1);P('fire',.9,.03);P('fin',.6,.05);break;
 case'fb':case'cb':case'lb':{const n=Math.min(4,cl(c|0,1,6)),e=k==='fb'?'fire':k==='cb'?'ice':'zap';for(let i=0;i<n;i++)P(e,i?.5:.85,.06+i*.11,1+.05*i,k==='fb'?60:null);P(fsAt(X,Y)[0],.6,.1);break}
 case'fball':sw('fire',.55,0,1.25,60);P('fire',.9,.3,.95,60);P('earth',.5,.34);break;
 case'ts':for(let i=0;i<Math.min(5,cl(c|0,1,7));i++)P('zap',i?.6:.9,.02+i*.24,.94+Math.random()*.16);break;
 case'nb':P('dark',.95,0,1.1);P(fsAt(X,Y)[0],.6,.12);break;
 case'as':sw('bow',.9);for(let i=0;i<4;i++)P('stick',.7,.14+i*.1,.95+i*.03);P(fsAt(X,Y)[0],.7,.2);break;
 case'prov':sfx('buff',.6*V);break;
 case'sg':for(let i=0;i<4;i++)P('ice',i?.6:.9,.02+i*.32,1-.04*i);break;
 case'ms':for(let i=0;i<3;i++){P('earth',.9-.15*i,.1+i*.34,1+.05*i);P('fire',.6,.06+i*.34,.9,60)}break;
 case'lov':for(let i=0;i<3;i++)P('zap',1-.15*i,.02+i*.3,.85+.05*i);P('earth',.6,.05);break;
 case'jt':P('zap',.9);P('air',.6,.08);break;
 case'clay':P('earth',1);P('fire',.7,.03);break;
 case'blitz':sw('sw_dag',1);hit(.9,.38,'dagger');break;
 case'snare':P('hard',.9);break;
 case'sanct':case'magnus':P('holy',1);if(k==='magnus')P('fin',.5,.2);break;
 case'adr':P('holy',.8,0,1.12);P('fin',.6,.14,1.15);break;
 case'heal':case'aid':case'hcr':P('holy',.7,0,1.06);break;
 case'ib':P('fire',.95,0,.9,60);P('earth',.8,.04);P('fire',.6,.26,1.05,60);break;
 case'hsp':for(let i=0;i<4;i++){sw('sw_sword',.7,i*.11,1+i*.05);hit(.65,.03+i*.11,'sword',1+i*.04)}P('fin',.95,.48);big(.7,.48);break;
 case'crk':P('charge',.8,0,1.2);P('earth',1,.65,.92);P('fire',.9,.62,.85,60);break;
 case'sxp':P('dark',.6,0,1.25);P('dark',1,.56,.86,60);P('fin',.6,.6);break;
 case'aim':sw('bow',1.1,0,.84);hit(1,.25,'bow',.92);big(.9,.255);break;
 case'ars':for(let i=0;i<3;i++)sw('bow',.8-.1*i,i*.1,1+i*.04);for(let i=0;i<5;i++)P('stick',.65,.16+i*.11,.92+Math.random()*.16);P(fsAt(X,Y)[0],.8,.24);break;
 case'snb':case'raid':case'fmn':case'axt':for(let i=0;i<3;i++){sw(k==='snb'?'sw_kat':'sw_dag',.75,i*.11,1+i*.04);P('cut',.8,.03+i*.11,1+i*.05)}P(fsAt(X,Y)[0],.9,.3);if(k==='fmn')P('dark',.6,.1);big(.8,.36);break;
 case'cxi':sw('sw_kat',1);P('cut',1,.03,.95);P('cut',1,.16,1.08);P(fsAt(X,Y)[0],.9,.17);P('fin',.8,.3,1.1);break;
 case'rct':for(let i=0;i<4;i++){sw('sw_kat',.75-.08*i,i*.1,1+i*.05);P('cut',.6,.04+i*.1,1.05)}P(fsAt(X,Y)[0],.8,.1);break;
 case'grm':P('dark',.5,0,1.35);P('cut',.9,.06);P(fsAt(X,Y)[0],.8,.07);break;
 case'env':sw('sw_dag',1);hit(.9,.04,'dagger');P('poison',.9,.07);break;
 case'bst':sw('sw_dag',1);hit(1,.04,'dagger');big(.9,.045);break;
 case'dil':P('dark',.8,0,1.15);P('cut',.8,.2);break;
 case'tsh':for(let i=0;i<3;i++)sw('sw_dag',.8,i*.05,1+i*.06);hit(.85,.17,'bow');P('stick',.7,.23,1.1);break;
 case'hide':P('dark',.4,0,1.4);break;
 case'jyp':sw('sw_sword',.9);hit(.9,.04,'sword');break;case'jyg':P('block',.9);break;case'jyd':sw('sw_dag',.8);break;case'jmd':sw('sw_sword',1);P('cut',1,.04);break;case'jmx':case'jmfly':hit(.8,.02,'sword');break;
 case'jmu':P('charge',.6,0,1.5);P('fin',.9,.8);P('holy',.6,.8);break;case'lusw':P('holy',.8);P('fin',.7,.2);break;case'gns':P('earth',1,.4);break;case'msp':P('holy',.5,.2,1.2);P('fin',.4,.3);break;case'sms':sw('sw_mace',1);hit(1,.04,'mace');P('fin',.6,.045);break;case'psn':P('poison',.3);break;
 default:return false}return true}
{const F0=fxSound;fxSound=function(k,x1,y1,x2,y2,dmg,c,o){if(fsOn()&&me){let r=false;try{r=fsFx(k,x1,y1,x2,y2,dmg,c,o)}catch(e){}if(r!==false)return}F0(k,x1,y1,x2,y2,dmg,c,o)};
 for(const k of['jyp','jyg','jyd','jmd','jmx','jmfly','jmu','lusw','gns','msp','sms','psn','hcr'])SFXN[k]=1}
/* sounds asked for by name elsewhere: being hurt, a block, a miss, a spell being cast; what a boss does to the ground */
{const S0=sfx,A0=sfxAt;sfx=function(k,vol){if(fsOn()&&me){const v=vol==null?1:vol;switch(k){case'hurt':fsPlay('hurt',v);return;case'crit':fsPlay('hurt',v);fsPlay('fin',.8*v);return;case'block':fsPlay('block',Math.min(1,v*1.5));return;case'miss':fsPlay('miss',v);return;case'cast':fsPlay('charge',v);return}}S0(k,vol)};
 sfxAt=function(k,x,y,v){const n=fsOn()&&me?{hit:'earth',crit:'fin',fire:'fire',ice:'ice',zap:'zap',cast:'charge'}[k]:0;if(!n){A0(k,x,y,v);return}const d=dist(me.x,me.y,x,y);if(d<=750)fsPlay(n,(v||1)*(1-d/950),x)}}
/* a monster falls */
function fsDie(T,x,y){const v=T.boss?1:.7;if(!fsOn()||!me){sfxAt('die',x,y,v);return}const d=dist(me.x,me.y,x,y);if(d>750)return;const k=1-d/950,m=fsMat(T);if(T.boss&&!T.minion){fsPlay('d_boss',k,x);fsPlay('d_'+(m==='stone'?'hard':m),.8*k,x,.05,.8)}else fsPlay('d_'+(m==='stone'?'hard':m),.95*k,x,.05,m==='stone'?.8:1)}
document.addEventListener('click',e=>{const b=e.target.closest&&e.target.closest('[data-fsn]');if(!b)return;AU.fo=b.dataset.fsn==='c'?1:0;FS.bad=0;auSave();soundUI();if(me)setTimeout(()=>fxSound('sw',me.x,me.y,me.x+30,me.y,1,1,null),fsOn()||AU.fo?60:2600)});
'''.replace('@IX@',IX))
ed('order.txt',[('js/38zzh_night_music.js\n','js/38zzh_night_music.js\njs/38zzi_fight_sound.js\n')])
ed('js/07_audio_ui.js',[(" case'equip':"," case'block':case'equip':")])
ed('js/09_player_drops_fx.js',[("sfxAt('die',dp.x,dp.y,T.boss?1:.7)","fsDie(T,dp.x,dp.y)"),("if(SFXK[k]||k.startsWith('b_'))fxSound(","if(SFXK[k]||k.startsWith('b_')||SFXN[k]&&fsOn())fxSound("),("const SFXK={","/* v0.99631: SFXN = kinds that only the new fight sounds know (38zzi) */const SFXN={};\nconst SFXK={")])
s=open(D+'src/js/10_combat.js',encoding='utf8',newline='').read();i=s.index('function hurtMe(');j=s.index('\n',i);h=s[i:j];assert h.count("sfx('equip',.6)")==3 and h.count("?'equip':'miss'")==1;h=h.replace("sfx('equip',.6)","sfx('block',.6)").replace("?'equip':'miss'","?'block':'miss'");open(D+'src/js/10_combat.js','w',encoding='utf8',newline='').write(s[:i]+h+s[j:])
ed('js/10b_hit3.js',[("fxSound(w==='bow'?'ar':w==='mace'||w==='sword'?'bash':'sw',","fxSound(fsOn()?'h3':w==='bow'?'ar':w==='mace'||w==='sword'?'bash':'sw',")])
ed('js/38zc_windows2.js',[("'แบบคลาสสิก: เพลงเสียงเกมตลับแบบเดิม ทั้งกลางวันและกลางคืน')}","'แบบคลาสสิก: เพลงเสียงเกมตลับแบบเดิม ทั้งกลางวันและกลางคืน')}${wOp('fsn',[['n','แบบใหม่'],['c','แบบคลาสสิก']],AU.fo?'c':'n','เสียงต่อสู้','แบบใหม่: อาวุธ มอน และธาตุมีเสียงของตัวเอง')}")])
p=D+'src/js/39_start_news.js';s=open(p,encoding='utf8').read();i=s.find('const NEWS=[');j=s.find("'];",i)
s=s[:j]+"','⚔️ เสียงต่อสู้ใหม่ อาวุธแต่ละแบบ ตัวมอนแต่ละชนิด และสกิลแต่ละธาตุมีเสียงของตัวเอง"+s[j:]
s=s.replace("VER='0.99630'","VER='0.99631'").replace('NEWSN=285','NEWSN=286');open(p,'w',encoding='utf8').write(s)
