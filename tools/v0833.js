/* v0.8.33 emissive pass: refined gear and wings stay bright in the dark.
   LK = how dark it is (field dusk 0..1, dark maps 1). While characters draw, glowing parts queue themselves
   with their current transform; after the dusk/darkness overlays, emiPass() redraws them additively. */
let LK=0,EMQ=[],EMIN=0,EMH=false;
function lightK(){if(!MAP||GFX<1||window.__EMI===0)return 0;let k=duskK();if(MAP.dark||(typeof etHas==='function'&&etHas('dark')))k=Math.max(k,.55);return k}
function emiPush(a){if(LK>0&&!EMIN&&!EMH&&g===main&&EMQ.length<400){a.M=g.getTransform();a.A=g.globalAlpha;EMQ.push(a)}}
const EMG={};let EMGn=0;function emiSpr(rgb){const k=rgb.map(v=>Math.min(255,Math.round(v/24)*24)).join(',');if(!EMG[k]&&EMGn>160){for(const q in EMG)delete EMG[q];EMGn=0}if(!EMG[k])EMGn++;let c=EMG[k];if(!c){c=EMG[k]=document.createElement('canvas');c.width=c.height=64;const x=c.getContext('2d'),gr=x.createRadialGradient(32,32,0,32,32,32);gr.addColorStop(0,`rgba(${k},.9)`);gr.addColorStop(.35,`rgba(${k},.38)`);gr.addColorStop(1,`rgba(${k},0)`);x.fillStyle=gr;x.fillRect(0,0,64,64)}return c}
const WGC={seraph:[255,236,170],dragon:[255,110,60],luna:[150,190,255],astral:[180,140,255],phoenix:[255,150,50],prism:null};
function emiPass(t){if(!EMQ.length)return;const L=LK;g.save();EMIN=1;try{
 for(const e of EMQ){if(!(e.A>.98))continue;g.setTransform(e.M);g.globalCompositeOperation='lighter';g.shadowBlur=0;
  if(e.k==='wing'){const c=WGC[e.w]||hsl2((t/9)%360,1,.65);g.globalAlpha=.22*L;g.drawImage(emiSpr(c),-72,-122,144,134);g.globalAlpha=.28*L;drawWings(e.w,e.o,t,false)}
  else if(e.k==='rf'){const c=rfRGB(e.l,t),R=e.l>=10?18:e.l>=9?15:13;g.globalAlpha=(e.l>=10?.45:.32)*L*(.8+.2*Math.sin(t/380));g.drawImage(emiSpr(c),e.x-R,e.y-R,R*2,R*2)}
  else if(e.k==='halo'){g.globalAlpha=.6*L;hatHalo(e.l,t);hatSparks(e.l,t)}
  else if(e.k==='aura'){g.globalAlpha=.6*L;groundAura(e.l,t)}
  else if(e.k==='body'){const o=e.o;if(o.dead||o.sit&&o.vd)continue;const lv=Math.max(o.wr|0,o.ar|0,o.hrf|0,+String(o.sd||'').slice(1)||0);if(lv<7)continue;const k=lv>=10?1:lv>=9?.8:.6,c=lv>=10?hsl2((t/8)%360,1,.75):rfRGB(lv,t);
   g.globalAlpha=.42*L*k;g.drawImage(emiSpr([255,244,225]),-62,-98,124,124);g.globalAlpha=.28*L*k;g.drawImage(emiSpr(c),-70,-110,140,140);
   g.globalCompositeOperation='source-over';g.globalAlpha=.62*L*k;const ns=NOSH,wf=WFLY;NOSH=1;WFLY=1;try{drawChar(e.c,o,t)}finally{NOSH=ns;WFLY=wf}
   g.globalCompositeOperation='lighter';for(let i=0;i<(lv>=10?7:4);i++){const u=((t/900)+i/7)%1,x=Math.sin(i*2.3+t/700)*14,y=-14-i*7-u*10,s=(1-Math.abs(u-.5)*2)*2.4*k;g.globalAlpha=L;g.fillStyle=`rgb(${c[0]},${c[1]},${c[2]})`;g.fillRect(x-s,y-.4,s*2,.8);g.fillRect(x-.4,y-s,.8,s*2);g.fillStyle='#fff';g.fillRect(x-.5,y-.5,1,1)}}}
 }finally{EMIN=0;EMQ.length=0;g.restore()}}
