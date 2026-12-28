/* ---------- v0.99612 sound of a place: town, forest and mountain top have a quiet background of their own, by day and in the evening ----------
   Files snd/NAME-1.mp3 (made by tools/amb_make.py, nothing recorded). The sound repeats exactly every 40 s and a file holds 41 s, so any 40 s cut out of its middle loops without a seam, whatever silence the mp3 adds in front.
   Loaded only when a place needs it; at most two are kept in memory (16 MB each). No file, no sound: the game never waits for it. */
/* maps with one background sound and one tune (tune_ID, see 38zzh) for the whole day */
const PSN1=new Set(['desert','mushwood','icecastle','canyon','volcano','abyss','dungeon','cathedral','starfall','mfactory','arena','tower','etower','tower2','tower3','tower4']),PSNA={etower:'tower',tower2:'icecastle',tower3:'volcano',tower4:'starfall'};
/* the smoothness log (27c) notes the sounds too: [starts, longest wait until heard, longest load, longest decode], failures, most memory */
const SNW={};function sndWait(k,n){const w=SNW[k];if(!w||w[0]!==n)SNW[k]=[n,now()]}
function sndLog(k,n,a,b){if(!SMOON||!SMOD)return;const S=SMOD.snd=SMOD.snd||{s:{},e:{},mb:0};if(k==='e'){S.e[n]=(S.e[n]||0)+1;return}const r=S.s[n]=S.s[n]||[0,0,0,0];if(k==='s'){r[0]++;r[1]=Math.max(r[1],Math.round(a));let m=0;for(const B of[PSN.buf,NGM.buf])for(const x of B.values())m+=x.length*x.numberOfChannels*4/1048576;S.mb=Math.max(S.mb,Math.round(m))}else{r[2]=Math.max(r[2],Math.round(a));r[3]=Math.max(r[3],Math.round(b))}}
const PSN={buf:new Map(),bad:{},cur:null,k:0,busy:'',gn:null,dir:'snd/'};
if(typeof AU.vol.amb!=='number')AU.vol.amb=.75;try{const a=JSON.parse(localStorage.getItem(AK)||'null');if(a&&typeof a.amb==='number')AU.vol.amb=cl(a.amb,0,1)}catch(e){}
auSave=function(){try{localStorage.setItem(AK,JSON.stringify({bgm:AU.vol.bgm,sfx:AU.vol.sfx,amb:AU.vol.amb,mute:AU.mute}))}catch(e){}};
{const V0=auVol;auVol=function(){V0();psnVol()}}
function psnVol(){if(PSN.gn&&AU.ctx)PSN.gn.gain.setTargetAtTime(AU.mute?0:AU.vol.amb*1.46*PSN.k,AU.ctx.currentTime,.35)}
/* what should be heard here: [name, loudness]; the town fades out on the way into the fields */
function psnWant(){if(!me||!MAP)return null;const id=MAP.id,off=NGT==='off';
 if(id==='field'){const d=dist(me.x,me.y,TOWN.x,TOWN.y),k=cl((1050-d)/600,0,1);return k>.02?['town_'+(duskK()>.4?'n':'d'),k]:null}
 if(id==='forest')return['forest_'+(!off&&spNight()?'n':'d'),1];
 if(id==='peak')return['peak_'+(pkNight()?'n':'d'),1];return PSN1.has(id)?[PSNA[id]||id,1]:null}
function psnStop(s){const c=PSN.cur;if(!c)return;PSN.cur=null;const t=AU.ctx.currentTime;try{c.g.gain.cancelScheduledValues(t);c.g.gain.setTargetAtTime(0,t,s||.8);c.s.stop(t+(s||.8)*6)}catch(e){}}
async function psnLoad(n){if(PSN.busy||(PSN.bad[n]|0)>2)return;PSN.busy=n;const t0=performance.now();try{const r=await fetch(PSN.dir+n+'-1.mp3');if(!r.ok)throw Error(r.status);const u=await r.arrayBuffer(),t1=performance.now(),b=await AU.ctx.decodeAudioData(u);sndLog('l',n,t1-t0,performance.now()-t1);if(!(b.duration>40.6))throw Error('short');PSN.buf.set(n,b);for(const k of[...PSN.buf.keys()])if(PSN.buf.size>2&&k!==n&&!(PSN.cur&&PSN.cur.n===k))PSN.buf.delete(k)}catch(e){PSN.bad[n]=(PSN.bad[n]|0)+1;sndLog('e',n)}PSN.busy=''}
function psnTick(){const c=AU.ctx;if(!c||c.state!=='running')return;const w=!AU.mute&&AU.vol.amb>0?psnWant():null;
 if(!w){if(PSN.cur)psnStop();if(PSN.buf.size&&!(MAP&&/^(field|forest|peak)$/.test(MAP.id)))PSN.buf.clear();return}
 sndWait('p',w[0]);if(!PSN.gn){PSN.gn=c.createGain();PSN.gn.gain.value=0;PSN.gn.connect(c.destination)}
 if(Math.abs(PSN.k-w[1])>.01){PSN.k=w[1];psnVol()}
 if(PSN.cur&&PSN.cur.n===w[0])return;const b=PSN.buf.get(w[0]);if(!b){if(now()-mapT0>1500)psnLoad(w[0]);if(PSN.cur&&PSN.cur.n.split('_')[0]!==w[0].split('_')[0])psnStop();return}
 psnStop(1.6);const s=c.createBufferSource(),g1=c.createGain(),t=c.currentTime;s.buffer=b;s.loop=true;s.loopStart=.4;s.loopEnd=40.4;g1.gain.setValueAtTime(0,t);g1.gain.setTargetAtTime(1,t,1.2);s.connect(g1);g1.connect(PSN.gn);s.start(t,.4+Math.random()*38);PSN.cur={n:w[0],s,g:g1};sndLog('s',w[0],now()-SNW.p[1]);psnVol()}
setInterval(()=>{try{psnTick()}catch(e){}},500);
$('#dB').addEventListener('input',e=>{if(e.target.id!=='va')return;const v=cl(+e.target.value/100,0,1);AU.vol.amb=v;$('#vaV').textContent=Math.round(v*100)+'%';auVol();auSave()});
