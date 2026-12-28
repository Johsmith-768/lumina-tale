/* ---------- v0.99613 night music, v0.99614 day music: the field, the forest and the mountain top have a day tune and a night tune with soft instruments ----------
   Files snd/day_NAME-1.mp3 and snd/night_NAME-1.mp3, made by tools/day_music.py and tools/night_music.py. A tune repeats exactly every NGMS[file] seconds and its file holds one second more, so it loops without a seam (see 38zzg).
   Decoded at 24 kHz to halve the memory (almost nothing in them is above 8 kHz). What plays now goes on until the next file is here. The tunes of 07_audio_ui.js, played live, are used when a file is missing and everywhere with AU.old ("classic" in the settings). */
const NGMS={day_town:32*8*30/106,day_forest:24*8*30/88,day_peak:24*8*30/72,night_town:24*8*30/69,night_forest:64,night_peak:16*8*30/54,tune_desert:60,tune_mushwood:72,tune_icecastle:40*6*30/112,tune_canyon:24*8*30/98,tune_volcano:32*8*30/112,tune_abyss:80,tune_dungeon:80,tune_cathedral:24*8*30/76,tune_starfall:40*6*30/112,tune_mfactory:32*8*30/110,tune_tower:32*8*30/104,tune_arena:32*8*30/122},NGM={buf:new Map(),bad:{},cur:null,busy:'',gn:null,ph:0,at:0,back:0,t0:0};
AU.old=0;try{const a=JSON.parse(localStorage.getItem(AK)||'null');if(a&&a.old)AU.old=1}catch(e){}
auSave=function(){try{localStorage.setItem(AK,JSON.stringify({bgm:AU.vol.bgm,sfx:AU.vol.sfx,amb:AU.vol.amb,old:AU.old,mute:AU.mute}))}catch(e){}};
function ngmWant(){if(AU.old)return null;if(!me)return'day_town';if(!MAP)return null;const id=MAP.id,off=NGT==='off';if(id==='field')return duskK()>.4?'night_town':'day_town';if(id==='forest')return!off&&spNight()?'night_forest':'day_forest';if(id==='peak')return pkNight()?'night_peak':'day_peak';return PSN1.has(id)?'tune_'+(/tower/.test(id)?'tower':id):null}
function ngmVol(){if(NGM.gn&&AU.ctx)NGM.gn.gain.setTargetAtTime(AU.mute?0:AU.vol.bgm,AU.ctx.currentTime,.15)}
{const V0=auVol;auVol=function(){V0();ngmVol()}}
async function ngmLoad(n){if(NGM.busy||(NGM.bad[n]|0)>2)return;NGM.busy=n;const t0=performance.now();try{const r=await fetch(PSN.dir+n+'-1.mp3');if(!r.ok)throw Error(r.status);const u=await r.arrayBuffer(),t1=performance.now(),C=window.OfflineAudioContext||window.webkitOfflineAudioContext,b=await new C(2,1,24000).decodeAudioData(u);sndLog('l',n,t1-t0,performance.now()-t1);if(!(b.duration>NGMS[n]+.6))throw Error('short');for(const k of[...NGM.buf.keys()])if(!(NGM.cur&&NGM.cur.n===k))NGM.buf.delete(k);NGM.buf.set(n,b)}catch(e){NGM.bad[n]=(NGM.bad[n]|0)+1;sndLog('e',n)}NGM.busy=''}
const ngmDay=(v,s)=>{const c=AU.ctx,p=AU.bgIn.gain,t=c.currentTime;p.cancelScheduledValues(t);p.setValueAtTime(p.value,t);p.linearRampToValueAtTime(v,t+s)};
function ngmStop(s){const c=NGM.cur;if(!c)return;NGM.cur=null;const t=AU.ctx.currentTime;try{c.g.gain.cancelScheduledValues(t);c.g.gain.setTargetAtTime(0,t,s);c.s.stop(t+s*6)}catch(e){}}
function ngmTick(){const c=AU.ctx;if(!c||c.state!=='running')return;const w=ngmWant(),t=now(),id=me&&MAP?MAP.id:'field';if(!NGM.t0)NGM.t0=t;const fresh=t-Math.max(me?mapT0:0,NGM.t0)<5000;
 if(!w){if(NGM.ph){NGM.ph=0;ngmDay(1,.8)}if(NGM.cur){ngmStop(fresh?.3:.8);NGM.back=t+(fresh?0:2600)}if(AU.want===''&&t>=NGM.back)AU.want=id;if(NGM.buf.size&&!NGM.cur)NGM.buf.clear();return}
 sndWait('m',w);if(NGM.cur&&NGM.cur.n===w){if(AU.want)AU.want='';return}
 const same=NGM.cur&&NGM.cur.n.split('_')[1]===w.split('_')[1],b=NGM.buf.get(w);
 if(!b){const go=!AU.mute&&AU.vol.bgm>0&&(NGM.bad[w]|0)<3;if(go)ngmLoad(w);if(same){if(AU.want)AU.want='';return}if(NGM.cur)ngmStop(.3);if(go&&fresh)AU.want='';else if(AU.want==='')AU.want=id;return}
 if(NGM.cur){ngmStop(same?.7:.3);NGM.at=t+(same?1800:500);return}
 if(AU.want&&AU.cur===AU.want&&!fresh&&!NGM.ph){NGM.ph=1;NGM.at=t+2600;ngmDay(0,2.5)}
 if(t<NGM.at)return;
 NGM.ph=0;AU.want='';if(!NGM.gn){NGM.gn=c.createGain();NGM.gn.gain.value=AU.mute?0:AU.vol.bgm;NGM.gn.connect(c.destination)}
 const s=c.createBufferSource(),q=c.createGain(),T=c.currentTime+.4;s.buffer=b;s.loop=true;s.loopStart=.4;s.loopEnd=.4+NGMS[w];q.gain.setValueAtTime(0,c.currentTime);q.gain.setTargetAtTime(1,T,w[0]==='d'?.12:.5);s.connect(q);q.connect(NGM.gn);s.start(T,.4);NGM.cur={n:w,s,g:q};sndLog('s',w,now()-SNW.m[1]+400);ngmVol();for(const k of[...NGM.buf.keys()])if(k!==w)NGM.buf.delete(k)}
setInterval(()=>{try{ngmTick()}catch(e){}},250);
$('#dB').addEventListener('click',e=>{const b=e.target.closest&&e.target.closest('[data-mus]');if(!b)return;AU.old=b.dataset.mus==='c'?1:0;auSave();soundUI()});
