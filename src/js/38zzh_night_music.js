/* ---------- v0.99613 night music: in the evening the field, the forest and the mountain top play a slow, soft version of their own tune ----------
   Files snd/night_NAME-1.mp3, made by tools/night_music.py. A tune repeats exactly every NGMS[name] seconds and its file holds one second more, so it loops without a seam (see 38zzg).
   Decoded at 24 kHz to halve the memory (nothing in them is above 7 kHz). The day tune plays on until the file is here; then it fades out and the night tune comes in, and the other way round at dawn. */
const NGMS={town:24*8*30/69,forest:64,peak:16*8*30/54},NGM={buf:new Map(),bad:{},cur:null,busy:'',gn:null,ph:0,at:0,back:0};
function ngmWant(){if(!me||!MAP||NGT==='off')return null;const id=MAP.id;if(id==='field')return duskK()>.4?'town':null;if(id==='forest')return spNight()?'forest':null;if(id==='peak')return pkNight()?'peak':null;return null}
function ngmVol(){if(NGM.gn&&AU.ctx)NGM.gn.gain.setTargetAtTime(AU.mute?0:AU.vol.bgm,AU.ctx.currentTime,.15)}
{const V0=auVol;auVol=function(){V0();ngmVol()}}
async function ngmLoad(n){if(NGM.busy||(NGM.bad[n]|0)>2)return;NGM.busy=n;try{const r=await fetch(PSN.dir+'night_'+n+'-1.mp3');if(!r.ok)throw Error(r.status);const C=window.OfflineAudioContext||window.webkitOfflineAudioContext,b=await new C(2,1,24000).decodeAudioData(await r.arrayBuffer());if(!(b.duration>NGMS[n]+.6))throw Error('short');NGM.buf.clear();NGM.buf.set(n,b)}catch(e){NGM.bad[n]=(NGM.bad[n]|0)+1}NGM.busy=''}
const ngmDay=(v,s)=>{const c=AU.ctx,p=AU.bgIn.gain,t=c.currentTime;p.cancelScheduledValues(t);p.setValueAtTime(p.value,t);p.linearRampToValueAtTime(v,t+s)};
function ngmStop(s){const c=NGM.cur;if(!c)return;NGM.cur=null;const t=AU.ctx.currentTime;try{c.g.gain.cancelScheduledValues(t);c.g.gain.setTargetAtTime(0,t,s);c.s.stop(t+s*6)}catch(e){}}
function ngmTick(){const c=AU.ctx;if(!c||c.state!=='running'||!me||!MAP)return;const w=ngmWant(),t=now(),fresh=t-mapT0<5000;
 if(!w){if(NGM.ph){NGM.ph=0;ngmDay(1,.8)}if(NGM.cur){ngmStop(fresh?.3:.8);NGM.back=t+(fresh?0:2600)}if(AU.want===''&&t>=NGM.back)AU.want=MAP.id;if(NGM.buf.size&&!NGM.cur&&!/^(field|forest|peak)$/.test(MAP.id))NGM.buf.clear();return}
 if(NGM.cur&&NGM.cur.n===w){if(AU.want)AU.want='';return}
 if(NGM.cur)ngmStop(.3);const b=NGM.buf.get(w);
 if(!b){if(!AU.mute&&AU.vol.bgm>0)ngmLoad(w);const wait=fresh&&!AU.mute&&AU.vol.bgm>0&&(NGM.bad[w]|0)<3;if(wait)AU.want='';else if(AU.want==='')AU.want=MAP.id;return}
 if(AU.want&&AU.cur===AU.want&&!fresh){if(!NGM.ph){NGM.ph=1;NGM.at=t+2600;ngmDay(0,2.5);return}if(t<NGM.at)return}
 NGM.ph=0;AU.want='';if(!NGM.gn){NGM.gn=c.createGain();NGM.gn.gain.value=AU.mute?0:AU.vol.bgm;NGM.gn.connect(c.destination)}
 const s=c.createBufferSource(),q=c.createGain(),T=c.currentTime+.6;s.buffer=b;s.loop=true;s.loopStart=.4;s.loopEnd=.4+NGMS[w];q.gain.setValueAtTime(0,c.currentTime);q.gain.setTargetAtTime(1,T,.5);s.connect(q);q.connect(NGM.gn);s.start(T,.4);NGM.cur={n:w,s,g:q};ngmVol()}
setInterval(()=>{try{ngmTick()}catch(e){}},250);
