/* ---------- state ---------- */
let me=null;const mobs=new Map();let miniAt=0,rarAt=0,nextId=1,bossAt=0,spawnT=[0,0,0];let filled=false;const kills=[],seenK=new Set();
const fxs=[],nums=[],deadPos=new Map(),amb=[];let shake=0;const Q=(a,e,max)=>{a.push({e,t:now()});if(a.length>max)a.shift()},liveQ=(a,ms)=>{const t=now();return a.filter(x=>t-x.t<ms).map(x=>x.e)};let hits=[],sups=[],fxq=[],hs=0,ss=0,fs=0,myChat=null,cs=0;
let rm=null,myPeer='solo',hostPeer='solo',online=false;const others=new Map();
const my6=()=>myPeer.slice(0,6),isHost=()=>hostPeer===myPeer;
const cam={x:1600,y:1600};const keys=new Set();
const roomP=(async()=>{try{return window.claude&&claude.use?await claude.use('room'):null}catch(e){return null}})();
let roomOK=null;roomP.then(n=>{roomOK=!!n;try{lbRender()}catch(e){}});
const ISPUB=/github\.io$/.test(location.hostname),PUBL='johsmith-768.github.io/lumina-tale';
const OFFH=`<div class="lbDh">🎮 โหมดเล่นคนเดียว<button data-sx="lclose">ปิด</button></div><div class="lbDb" style="line-height:1.6"><b>เล่นได้ครบทุกอย่างตามปกติ</b><br>เซฟเก็บไว้ในเครื่องนี้<br><span style="opacity:.75">กด "สำรอง/กู้เซฟ" เพื่อย้ายตัวละครไปเครื่องอื่น</span><details style="margin-top:10px"><summary style="cursor:pointer"><b>ทำไมเล่นออนไลน์ไม่ได้?</b></summary><div style="margin-top:6px">${ISPUB?'เชื่อมต่อเซิร์ฟเวอร์ไม่สำเร็จ ลองเช็กอินเทอร์เน็ต แล้วโหลดหน้านี้ใหม่':'ลิงก์นี้เปิดผ่าน Claude ซึ่งเล่นออนไลน์ได้เฉพาะเจ้าของลิงก์<br>อยากเล่นกับเพื่อน เปิดเกมที่ <b>'+PUBL+'</b>'}</div></details></div>`;
function spawnMob(t,x,y,b){const id=nextId++,m={id,t,b:b==null?bandAt(x,y):b,x,y,rx:x,ry:y,hp:MT[t].hp,sx:x,sy:y,dx:x,dy:y,wt:0,tg:'',f:1,ph:R()*6,fl:0,cd:0,atkA:0};mobs.set(id,m);return m}
/* elite variants: ~3% of normal field spawns — bigger, elemental aura, HP/EXP x3, card drops x2 + elite cards */
const ELCH=.03,ERGB={f:'255,90,60',w:'80,180,255',a:'80,230,170',e:'225,170,80',h:'255,215,100',u:'190,110,255',n:'255,190,60'},ELS={f:'พิโรธ',w:'เหมันต์',a:'พายุคลั่ง',e:'ศิลา',h:'รุ่งอรุณ',u:'ต้องสาป',n:'ราชา'};
const mxh=m=>m.pv?m.mhp||1:MT[m.t].hp*(m.ex?3:1),eName=m=>{if(m.pv)return m.nm||'ผู้เล่น';const T=MT[m.t];return m.ex?`★ ${T.n} ${ELS[T.el]||ELS.n}`:T.n};
function eliteRoll(m){const T=m&&MT[m.t];if(!T||T.boss||T.mini||T.minion||T.wb||(MAP&&MAP.tower)||R()>=ELCH)return m;m.ex=1;m.hp=T.hp*3;return m}
/* spawn zones: rings around town, each with its own quota so beginners always have targets */
/* ---------- maps: each map is its own room; portals link them ---------- */
const RESPAWN=3000,MAPS={
 field:{id:'field',n:'ทุ่งลูมินา',ws:3200,theme:'grass',seed:11,decoN:760,bg:'#24461f',mm:'#5f9e47',roads:1,town:{x:1600,y:1600,r:290},npc:1,arrive:{x:1600,y:1710},
  bands:[{a:400,b:760,q:16,t:[[0,.7],[1,1]]},{a:760,b:1180,q:12,t:[[1,.5],[2,1]]},{a:1180,b:2050,q:10,t:[[2,.45],[3,1]]}],
  boss:{t:4,x:2760,y:500,first:60000,re:180000},
  portals:[{x:1600,y:90,to:'forest',ax:1200,ay:2240,n:'ป่านิลวัน · Lv 14–20'},{x:3110,y:1600,to:'desert',ax:180,ay:1200,n:'ทะเลทรายสุริยา · Lv 19–25'}]},
 forest:{id:'forest',n:'ป่านิลวัน',ws:2400,theme:'forest',seed:23,decoN:1000,bg:'#163013',mm:'#2f6a2a',arrive:{x:1200,y:2240},
  bands:[{a:200,b:1700,q:13,t:[[5,.5],[6,1]]},{a:200,b:1700,q:6,t:[[7,1]]}],
  portals:[{x:1200,y:2320,to:'field',ax:1600,ay:210,n:'ทุ่งลูมินา'},{x:1200,y:80,to:'icecastle',ax:1200,ay:2240,n:'ปราสาทน้ำแข็ง · Lv 40–65'},{x:80,y:1200,to:'cathedral',ax:1300,ay:2440,n:'มหาวิหารต้องสาป · Lv 34–75'}]},
 desert:{id:'desert',n:'ทะเลทรายสุริยา',ws:2400,theme:'sand',seed:37,decoN:420,bg:'#b89b62',mm:'#d4b276',arrive:{x:180,y:1200},
  bands:[{a:200,b:1700,q:13,t:[[8,.55],[10,1]]},{a:200,b:1700,q:5,t:[[9,1]]}],
  portals:[{x:80,y:1200,to:'field',ax:2980,ay:1600,n:'ทุ่งลูมินา'},{x:1900,y:420,to:'dungeon',ax:1200,ay:2150,n:'สุสานใต้ทราย · Lv 25–31',cave:1}]},
 icecastle:{id:'icecastle',n:'ปราสาทน้ำแข็ง',ws:2400,theme:'ice',seed:67,decoN:480,bg:'#1d2f4a',mm:'#cfe3f0',arrive:{x:1200,y:2240},
  bands:[{a:200,b:1700,q:12,t:[[15,.55],[17,1]]},{a:200,b:1700,q:7,t:[[16,.5],[18,1]]}],
  boss:{t:19,x:1200,y:420,first:120000,re:420000},
  portals:[{x:1200,y:2320,to:'forest',ax:1200,ay:210,n:'ป่านิลวัน'},{x:2320,y:1500,to:'volcano',ax:200,ay:1300,n:'ภูเขาไฟอัคนี · Lv 70–115'}]},
 volcano:{id:'volcano',n:'ภูเขาไฟอัคนี',ws:2600,theme:'lava',seed:83,decoN:520,bg:'#24130f',mm:'#6a3a2a',arrive:{x:200,y:1300},
  bands:[{a:200,b:1850,q:14,t:[[VB,.55],[VB+1,1]]},{a:200,b:1850,q:8,t:[[VB+2,.5],[VB+3,1]]}],
  boss:{t:VB+4,x:1300,y:420,first:180000,re:600000},
  portals:[{x:80,y:1300,to:'icecastle',ax:2200,ay:1500,n:'ปราสาทน้ำแข็ง'},{x:2520,y:1300,to:'starfall',ax:200,ay:1300,n:'วิหารดาราร้าง · Lv 104–125'},{x:1300,y:2530,to:'abyss',ax:1300,ay:170,n:'ซากเมืองใต้สมุทร · Lv 80–100'}]},
 abyss:{id:'abyss',n:'ซากเมืองใต้สมุทร',ws:2600,theme:'sea',seed:211,decoN:460,bg:'#0a2630',mm:'#2c6c78',arrive:{x:1300,y:150},
  bands:[{a:880,b:1120,q:16,t:[[AB,.55],[AB+1,1]]},{a:220,b:860,q:12,t:[[AB+2,.5],[AB+3,1]]}],
  boss:{t:AB+4,x:1300,y:1300,first:200000,re:720000},
  portals:[{x:1300,y:60,to:'volcano',ax:1300,ay:2420,n:'ภูเขาไฟอัคนี'}]},
 starfall:{id:'starfall',n:'วิหารดาราร้าง',ws:2600,theme:'stone',tint:'#8a78e0',seed:97,decoN:420,bg:'#120c26',mm:'#3a2f6a',arrive:{x:200,y:1300},
  bands:[{a:200,b:1850,q:13,t:[[SB,.5],[SB+2,1]]},{a:200,b:1850,q:8,t:[[SB+1,.55],[SB+3,1]]}],
  boss:{t:SB+4,x:1300,y:420,first:240000,re:900000},
  portals:[{x:80,y:1300,to:'volcano',ax:2380,ay:1300,n:'ภูเขาไฟอัคนี'}]},
 cathedral:{id:'cathedral',n:'มหาวิหารต้องสาป',ws:2600,theme:'stone',tint:'#a3b0a6',seed:131,decoN:260,bg:'#151917',mm:'#56625b',arrive:{x:1300,y:2440},
  bands:[{a:780,b:1100,q:14,t:[[CB,.55],[CB+1,1]]},{a:440,b:760,q:12,t:[[CB+2,.55],[CB+3,1]]},{a:170,b:420,q:9,t:[[CB+4,.5],[CB+5,1]]}],
  boss:{t:CB+6,x:1300,y:1300,first:180000,re:480000},
  fonts:[{x:1160,y:2150},{x:860,y:1300},{x:1740,y:1300},{x:1300,y:860}],
  portals:[{x:1300,y:2540,to:'forest',ax:220,ay:1200,n:'ป่านิลวัน'}]},
 tower:{id:'tower',n:'หอคอยบททดสอบ',ws:1400,theme:'stone',seed:91,decoN:90,bg:'#17141f',mm:'#4a4558',arrive:{x:700,y:1180},tower:1,bands:[],
  portals:[{x:700,y:1320,to:'field',ax:1600,ay:1710,n:'กลับเมือง'}]},
 dungeon:{id:'dungeon',n:'สุสานใต้ทราย',ws:2400,theme:'stone',seed:51,decoN:420,bg:'#0d0e12',mm:'#3a3d45',dark:1,arrive:{x:1200,y:2150},
  bands:[{a:200,b:1700,q:12,t:[[11,.5],[12,1]]},{a:200,b:1700,q:6,t:[[13,1]]}],
  boss:{t:14,x:1200,y:420,first:90000,re:300000},
  portals:[{x:1200,y:2290,to:'desert',ax:1900,ay:570,n:'ทะเลทรายสุริยา'}]}};
MAPS.arena={id:'arena',n:'ลานประลอง',ws:2000,theme:'grass',seed:71,decoN:0,bg:'#24461f',mm:'#4f8f40',arrive:{x:250,y:1000},bands:[],arena:{x:1000,y:1000,rx:600,ry:450},
 portals:[{x:70,y:1000,to:'field',ax:230,ay:1600,n:'ทุ่งลูมินา'},{x:1930,y:1000,to:'field',ax:230,ay:1600,n:'ทุ่งลูมินา'}]};
MAPS.mfactory={id:'mfactory',n:'ซากโรงงานจักรกลโบราณ',ws:2600,theme:'stone',tint:'#b08850',seed:211,decoN:0,bg:'#18120c',mm:'#6a5236',arrive:{x:200,y:1300},
 bands:[{a:200,b:1850,q:13,t:[[RB0,.45],[RB0+1,1]]},{a:200,b:1850,q:9,t:[[RB0+2,.55],[RB0+3,1]]}],
 boss:{t:RB0+4,x:1300,y:420,first:240000,re:900000},
 portals:[{x:80,y:1300,to:'starfall',ax:2380,ay:1300,n:'วิหารดาราร้าง'}]};
MAPS.starfall.portals.push({x:2520,y:1300,to:'mfactory',ax:200,ay:1300,n:'⚙️ ซากโรงงานจักรกลโบราณ · Lv 115–135'});
MAPS.field.portals.push({x:90,y:1600,to:'arena',ax:250,ay:1000,n:'⚔ ลานประลอง PvP · Lv 30+'});
MAPS.etower=Object.assign({},MAPS.tower,{id:'etower',n:'หอคอยไร้ที่สิ้นสุด',seed:93,bg:'#120f1a',mm:'#3d3650',endless:1,portals:[{x:700,y:1320,to:'field',ax:1600,ay:1710,n:'กลับเมือง'}]});
const PAT={};for(const k in MAPS)if(MAPS[k].theme==='stone'||MAPS[k].theme==='sea')PAT[k]=mkPat(MAPS[k].theme,MAPS[k].tint);
const ctr=()=>TOWN||{x:WS/2,y:WS/2};
const bandAt=()=>0;
function livePos(){const a=[];if(me&&!me.dead)a.push([me.x,me.y]);for(const o of others.values())if(!o.p.dead)a.push([+o.p.x,+o.p.y]);return a}
function pickSpawn(b,avoid){const B=BANDS[b]||BANDS[0],C=ctr();let x=0,y=0;
 for(let i=0;i<80;i++){const ang=R()*6.283,r=Math.sqrt(B.a*B.a+R()*(B.b*B.b-B.a*B.a));x=C.x+Math.cos(ang)*r;y=C.y+Math.sin(ang)*r;
  if(x<120||y<120||x>WS-120||y>WS-120)continue;if(BOSS&&dist(x,y,BOSS.x,BOSS.y)<260)continue;if(MAP.portals.some(p=>dist(x,y,p.x,p.y)<280))continue;if(i<60&&avoid&&avoid.some(p=>dist(x,y,p[0],p[1])<380))continue;break}
 const r=R();return{x:cl(x,120,WS-120),y:cl(y,120,WS-120),t:B.t.find(e=>r<e[1])[0]}}
const kbMush=()=>{const L=(MAPS.mushwood&&MAPS.mushwood.bands||[]).flatMap(b=>b.t.flatMap(e=>(MT[e[0]].dr||[]).map(d=>d[0]))).filter(id=>IT[id]&&IT[id].k==='card');return L.length?L:['-']};
function adoptMob(m){const T=MT[m.t];if(T.minion||T.mini||T.rar||MAP.tower||m.sm){m.b=-2;m.sx=m.x;m.sy=m.y;m.dx=m.x;m.dy=m.y;return}if(T.boss&&BOSS){m.b=-1;m.sx=BOSS.x;m.sy=BOSS.y;m.dx=m.sx;m.dy=m.sy;return}
 const C=ctr(),d=dist(m.x,m.y,C.x,C.y),has=B=>B.t.some(e=>e[0]===m.t);let b=BANDS.findIndex(B=>has(B)&&d>=B.a&&d<=B.b);if(b<0)b=Math.max(0,BANDS.findIndex(has));m.b=b;const B=BANDS[b];
 if(d>=B.a&&d<=B.b){m.sx=m.x;m.sy=m.y}else{const a=Math.atan2(m.y-C.y,m.x-C.x),r=(B.a+B.b)/2;m.sx=cl(C.x+Math.cos(a)*r,120,WS-120);m.sy=cl(C.y+Math.sin(a)*r,120,WS-120)}m.dx=m.sx;m.dy=m.sy}
function setMap(id){mapT0=now();if(TR){TR=null;if(dlgKind==='trade')closeDlg(true)}MAP=MAPS[id]||MAPS.field;AU.want=MAP.id;{const a=document.getElementById('atmo');if(a)a.className='at-'+MAP.theme}amb.length=0;zones.length=0;lev.length=0;bev.length=0;seenEv.clear();bReset();WS=MAP.ws;TOWN=MAP.town||null;BOSS=MAP.boss||null;BANDS=MAP.bands;NPCS=MAP.npc?NPC:MAP.arena?ARN:kOut(MAP).concat(MAP.id==='cathedral'?[CPQN]:[]).concat(MAP.id==='mfactory'?[FQN]:[]).concat(MAP.id==='mushwood'?[MWN]:[]);grass=PAT[MAP.id];genWorld(MAP);tpGen();cpGen();FOUNT=MAP.id==='field'?34:62;
 mobs.clear();kills.length=0;seenK.clear();gi.length=0;nextId=1;bossAt=0;XBA=0;spawnT=BANDS.map(()=>0);filled=false;hits=[];sups=[];fxq=[];fxs.length=0;GZ.length=0;nums.length=0;hostPeer=myPeer;synced=false;miniAt=0;rarAt=0;TW={r:'',f:0,s:0,t:0};twEmpty=0;twLast='';if(me){me.map=MAP.id;if(['forest','desert','dungeon','mushwood','cathedral','icecastle','canyon','volcano','abyss','starfall','mfactory'].includes(MAP.id)){if(!Array.isArray(me.vis))me.vis=[];if(!me.vis.includes(MAP.id)){me.vis.push(MAP.id);toast('🏕️ ปลดล็อกวาร์ปลูมิ: '+MAP.n)}}}}

/* ---------- save: 12 character slots (2 pages of 6), this browser + the owner's cloud ---------- */
const SK1='lumina-online-v1',SK2='lumina-online-v2';
const NSLOT=12;let slots=Array(12).fill(null),selSlot=0,SPG=0;
const capP=n=>(async()=>{try{return window.claude&&claude.use?await claude.use(n):null}catch(e){return null}})();
const dbP=capP('db'),userP=capP('user');
const cloud={db:null,uid:null,ready:false,ro:false,okT:0,busy:false,pend:false,last:'',lastT:0};
const valid=s=>!!(s&&!s.del&&CLS[s.c]&&s.st);
const GMK='lumina-gm';let gmSave=null;try{gmSave=JSON.parse(localStorage.getItem(GMK)||'null')}catch(e){}
let CPK=1;const SKM_MAX=5,skmOk=(s,id,sk)=>!!(SKL[id]&&!SKL[id].pas&&!SKL[id].free&&id!=='basic'&&((sk||{})[id]|0)>=SKL[id].max),skmN=id=>me&&me.skm?(me.skm[id]|0):0,skmK=id=>1+.02*skmN(id),skmSum=o=>Object.values(o||{}).reduce((a,v)=>a+(v|0),0);const GMX=()=>(me&&me.gm&&me.dmx>1?me.dmx:1)*CPK;
function readLocal(){let o=null;try{o=JSON.parse(localStorage.getItem(SK2)||'null')}catch(e){}
 if(!o||!Array.isArray(o.slots)){o={slots:Array(12).fill(null),sel:0};try{const v1=JSON.parse(localStorage.getItem(SK1)||'null');if(v1&&v1.st&&CLS[v1.c]){v1.ts=1;o.slots[0]=v1}}catch(e){}}return o}
function writeLocal(){try{localStorage.setItem(SK2,JSON.stringify({slots,sel:selSlot}))}catch(e){}}
function ser(){return{pvk:me.pvk|0,pvd:me.pvd|0,n:me.n,c:me.c,lv:me.lv,exp:me.exp,jlv:me.jlv,jexp:me.jexp,skp:me.skp,sk:me.sk,skm:me.skm||{},hot:me.hot,hpg:me.hpg|0,hr:me.hr,hs:me.hs|0,pet:me.pet||null,pens:Array.isArray(me.pens)?me.pens:[],pdex:me.pdex&&typeof me.pdex==='object'?me.pdex:{},jr:Array.isArray(me.jr)?me.jr.slice(-150):[],jdy:me.jdy||null,jf:me.jf||{},jmp:me.jmp||[],jbs:me.jbs||[],ah:me.ah&&typeof me.ah==='object'?{cd:+me.ah.cd||0,gd:String(me.ah.gd||'').slice(0,20),k:me.ah.k|0,e:me.ah.e|0,c:me.ah.c|0,h:me.ah.h|0}:{},jc:me.jc||'',jsq:me.jsq|0,jlm:me.jlm|0,fid:me.fid||'',fr:Array.isArray(me.fr)?me.fr:[],tut:me.tut|0,tutN:me.tutN|0,cn:me.cn||{},ach:me.ach||{},ttl:me.ttl||'',skr:me.skr|0,cdx:Array.isArray(me.cdx)?me.cdx:[],kbf:1,cq:me.cq||null,mwq:me.mwq||null,mwb:me.mwb||0,hairFree:me.hairFree|0,rnFree:me.rnFree|0,st:me.st,free:me.free,z:me.z,inv:me.inv,eq:me.eq,code:me.code,map:MAP?MAP.id:'field',qd:me.qd||null,qc:me.qc|0,twT:me.twT||0,ms:me.ms||'',ast:me.ast||null,cp:me.cp||'',cpl:me.cpl|0,gd:me.gd||null,gm:me.gm?1:0,god:me.god|0,isp:me.isp|0,dmx:me.dmx|0,vis:Array.isArray(me.vis)?me.vis:[],lw:me.lw||'',ws:me.ws||null,gc:Array.isArray(me.gc)?me.gc.slice(-200):[],ml:Array.isArray(me.ml)?mlTrim(me.ml):[],nml:nmSer(),ln:lnSan(me.ln),hlp:me.hlp===''?'':'ln',nc:ncSan(me.nc),jyu:me.jyu|0,jmh:me.jmh?1:0,nyc:me.nyc||null,xpbU:+me.xpbU||0,skh:me.skh?1:0,stp:me.stp|0,sta:me.sta||null,sq:me.sq||null,chd:me.chd||null,wkq:me.wkq||(me.wk&&typeof me.wk==='object'?me.wk:null),cm:me.cm||null,uk:Array.isArray(me.uk)?me.uk.filter(Number.isInteger).slice(0,300):[],lud:typeof me.lud==='string'?me.lud.slice(0,12):'',hotV:me.hotV|0,cmb:Array.isArray(me.cmb)?me.cmb:null,lfm:me.lfm&&typeof me.lfm==='object'?me.lfm:null,fq:me.fq||null,pike:me.pike|0,pkOn:me.pkOn|0,ts:tsNext(slots[me.slot]&&slots[me.slot].ts)}}
const SNK='lumina-snap';
function snapAll(){try{const a=JSON.parse(localStorage.getItem(SNK)||'[]');return Array.isArray(a)?a.filter(x=>x&&typeof x.code==='string'):[]}catch(e){return[]}}
const snapKey=d=>String(d.fid||'')+'|'+String(d.n||'');
function snapTake(d,force){if(!d||d.gm||!valid(d))return false;const t=Date.now(),k=snapKey(d);let a=snapAll();const mine=a.filter(x=>x.k===k),last=mine[mine.length-1];
 if(!force&&last&&t-last.t<600000)return false;if(last&&(d.lv|0)<(last.lv|0))return false;let code;try{code=bakEnc(d)}catch(e){return false}
 a.push({k,n:clip(String(d.n||'?'),16),lv:d.lv|0,z:d.z|0,c:d.c,t,code});const per={};a=a.reverse().filter(x=>((per[x.k]=(per[x.k]|0)+1)<=3)).reverse().slice(-12);
 for(let i=0;i<4;i++){try{localStorage.setItem(SNK,JSON.stringify(a));return true}catch(e){a.shift()}}return false}
function snapHtml(inGame){const a=snapAll();if(!a.length)return'';return`<section><h4>🕒 จุดสำรองอัตโนมัติ (ในเครื่องนี้)</h4><p>เกมเก็บเซฟไว้ให้เองทุก 10 นาทีที่เล่น ตัวละครละ 3 จุด ใช้กู้ตัวละครที่หายหรือเซฟเสีย</p>
 ${a.map((x,i)=>({x,i})).reverse().map(({x,i})=>`<div class="bb" style="align-items:center;margin:4px 0"><span style="flex:1">${esc(x.n)} · Lv ${x.lv} · ${(x.z|0).toLocaleString()} z · ${esc(ago(x.t))}</span>${inGame?'':`<button data-bk="snap" data-si="${i}">กู้จุดนี้</button>`}</div>`).join('')}${inGame?'<p>กู้ได้ที่หน้าเลือกตัวละคร (ออกจากห้องก่อน)</p>':''}<p id="bkMsg3"></p></section>`}
function save(force){if(!me||KICKED)return;const d=ser();if(me.gm){gmSave=d;try{localStorage.setItem(GMK,JSON.stringify(d))}catch(e){}}else{slots[me.slot]=d;writeLocal();try{snapTake(d)}catch(e){}}cloudSave(d,force===true)}
async function cloudSave(d,force){if(!cloud.db||cloud.ro||!me||KICKED)return;const j=JSON.stringify(Object.assign({},d,{ts:0}));if(j===cloud.last)return;const t=Date.now();
 if(!force&&t-cloud.lastT<15000)return;if(cloud.busy){cloud.pend=true;return}cloud.busy=true;cloud.lastT=t;
 try{await cloud.db.doc(`data/users/${cloud.uid}/${d.gm?'gm':'s'+me.slot}`).set(d);cloud.last=j;cloud.okT=Date.now()}
 catch(e){const c=e&&e.code;if(c==='invalid_argument'||c==='not_granted'||c==='revoked'||c==='capability_disabled')cloud.ro=true;else if(c==='quota_exceeded'){cloud.ro=true;toast('พื้นที่เซฟคลาวด์เต็ม — เซฟในเครื่องแทน')}}
 cloud.busy=false;if(cloud.pend&&me){cloud.pend=false;cloudSave(ser(),true)}}
async function cloudLoad(){const late=ms=>new Promise(r=>setTimeout(()=>r(null),ms));
 const pair=await Promise.race([Promise.all([dbP,userP]),late(8000)]);const db=pair&&pair[0],user=pair&&pair[1];
 if(db&&user){let id=null;try{id=await Promise.race([user.id(),late(5000)])}catch(e){}
  if(id){try{const w=await user.can('data.write');if(w===false)cloud.ro=true}catch(e){}try{cloud.gm=(await Promise.race([Promise.resolve(user.isOwner()),late(5000)]))===true}catch(e){}
   try{const snap=await Promise.race([db.collection('data/users/'+id).get(),late(8000)]);
    if(snap){cloud.db=db;cloud.uid=id;for(const d of snap.docs){if(d.id==='gm'){const v=d.data();if(v&&v.gm&&(+v.ts||0)>(gmSave?+gmSave.ts||0:0)){gmSave=v;try{localStorage.setItem(GMK,JSON.stringify(v))}catch(e){}}continue}if(d.id==='dead'){const v=d.data();if(v&&Array.isArray(v.l)){for(const f of v.l)if(typeof f==='string'&&!DEAD.includes(f))DEAD.push(f);try{localStorage.setItem(DEADK,JSON.stringify(DEAD.slice(-200)))}catch(e){}}continue}if(d.id==='stor'){const v=d.data();if(v&&(+v.ts||0)>STOR.ts){STOR=storClean(v);try{localStorage.setItem(STK,JSON.stringify(STOR))}catch(e){}}continue}const m=/^s(\d{1,2})$/.exec(d.id);if(!m||+m[1]>=NSLOT)continue;const v=d.data(),i=+m[1];if(v&&(+v.ts||0)>(slots[i]?+slots[i].ts||0:0))slots[i]=v}writeLocal()}}catch(e){}}}
 cloud.ready=true;banWatch();if(!valid(slots[selSlot])){const i=slots.findIndex(valid);if(i>=0)selSlot=i}renderSlots()}
const HOTDEF=['i:red','i:orange','i:blue'];
const ZMAX=2e9,QMAX=30000;let SANE=[];
function skCap(s){const c=s.c;if(c==='nv')return 9;const t=isThird(c)?3:isSecond(c)?2:1;return 49*(t-1)+Math.max(0,(s.jlv|0)-1)+2}
function saneSave(s){SANE=[];if(s.gm)return SANE;const tot=ptsFor(s.lv|0),sp=spentSt(s.st);
 if(sp>tot){for(const k of['str','agi','vit','int','dex','luk'])s.st[k]=1;s.free=tot;SANE.push('สเตตัสเกินแต้มที่มี — รีเซ็ตสเตตัสให้ฟรี')}else if(sp+s.free>tot){s.free=tot-sp;SANE.push('แต้มสเตตัสเกิน — ปรับให้ถูกต้อง')}
 {const M={};for(const[id,v]of Object.entries(s.skm&&typeof s.skm==='object'?s.skm:{})){const k=cl(Math.floor(+v)||0,0,SKM_MAX);if(k&&skmOk(SKL[id],id,s.sk))M[id]=k}s.skm=M}const cap=skCap(s);let n=skmSum(s.skm);for(const[id,l]of Object.entries(s.sk))if(!SKL[id].free&&(id!=='basic'||s.c==='nv'))n+=l|0;
 if(n>cap){s.skm={};for(const id of Object.keys(s.sk))if(!SKL[id].free&&id!=='basic')delete s.sk[id];if(s.c==='nv')s.sk.basic=0;s.skp=cap;SANE.push('สกิลเกินแต้มที่มี — รีเซ็ตสกิลให้ฟรี')}else if(n+s.skp>cap){s.skp=cap-n;SANE.push('แต้มสกิลเกิน — ปรับให้ถูกต้อง')}
 return SANE}
function uDedupe(L,keep){const seen=new Set(keep||[]);for(const x of L||[]){if(!x)continue;if(typeof x.u!=='string'||seen.has(x.u))x.u=uid();seen.add(x.u)}return L}
function migrate(s){s.pvk=Math.max(0,Math.floor(+s.pvk)||0);s.pvd=Math.max(0,Math.floor(+s.pvd)||0);s.n=clip(String(s.n||'?'),16);s.free=Math.max(0,Math.floor(+s.free)||0);s.z=cl(Math.floor(+s.z)||0,0,ZMAX);s.lv=cl(Math.floor(+s.lv)||1,1,maxLv(s));s.exp=Math.max(0,Math.floor(+s.exp)||0);
 {const S0=s.st&&typeof s.st==='object'?s.st:{};s.st={};for(const k of['str','agi','vit','int','dex','luk'])s.st[k]=cl(Math.floor(+S0[k])||1,1,99)}
 if(!s.sk||typeof s.sk!=='object'){s.sk={basic:9,aid:1};if(s.c!=='nv'){s.jlv=10;s.skp=9}}
 {const o={};for(const k of Object.keys(s.sk))if(SKL[k])o[k]=cl(Math.floor(+s.sk[k])||0,0,SKL[k].max||10);s.sk=o}
 s.jlv=cl(Math.floor(+s.jlv)||1,1,jmax(s.c));s.jexp=Math.max(0,Math.floor(+s.jexp)||0);s.skp=Math.max(0,Math.floor(+s.skp)||0);s.skr=Math.max(0,Math.floor(+s.skr)||0);{const C=new Set((Array.isArray(s.cdx)?s.cdx:[]).filter(id=>typeof id==='string'));for(const x of Array.isArray(s.inv)?s.inv:[])if(x&&IT[x.id]){if(IT[x.id].k==='card')C.add(x.id);for(const c of Array.isArray(x.c)?x.c:[])C.add(c)}if(!s.kbf){if(C.has('c_mbear'))C.add('c_kbear');else if(kbMush().every(id=>C.has(id)))C.add('c_mbear');s.kbf=1}s.cdx=[...C].filter(id=>IT[id]&&IT[id].k==='card')}{const U=new Set((s.inv||[]).map(x=>x.u)),f=o=>o&&typeof o==='object'?{w:U.has(o.w)?o.w:null,s:U.has(o.s)?o.s:null}:null;s.ws=s.ws&&typeof s.ws==='object'?{a:f(s.ws.a),b:f(s.ws.b)}:null}s.cq=s.cq&&typeof s.cq==='object'?{st:cl(Math.floor(+s.cq.st)||0,0,3),day:typeof s.cq.day==='string'?s.cq.day:'',k:Math.max(0,Math.floor(+s.cq.k)||0),cl:s.cq.cl?1:0}:null;s.mwq=s.mwq&&typeof s.mwq==='object'?{st:cl(Math.floor(+s.mwq.st)||0,0,3),day:typeof s.mwq.day==='string'?s.mwq.day.slice(0,12):'',k:cl(Math.floor(+s.mwq.k)||0,0,40),cl:s.mwq.cl?1:0,bk:s.mwq.bk?1:0}:null;s.mwb=Math.min(Math.max(0,+s.mwb||0),Date.now()+6e5);s.code=typeof s.code==='string'?s.code:'main';if(s.pet&&(typeof s.pet!=='object'||!PETS[s.pet.d]))s.pet=null;else if(s.pet){s.pet={d:s.pet.d,n:clip(String(s.pet.n||''),12)||'สัตว์เลี้ยง',cl:cl(+s.pet.cl||0,0,1000),hu:cl(+s.pet.hu||0,0,100),rb:s.pet.rb?1:0,rc:['g','s','l'].includes(s.pet.rc)?s.pet.rc:0}}s.pens=(Array.isArray(s.pens)?s.pens:[]).filter(p=>p&&typeof p==='object'&&PETS[p.d]).slice(0,6).map(p=>({d:p.d,n:clip(String(p.n||''),12)||'สัตว์เลี้ยง',cl:cl(+p.cl||0,0,1000),hu:cl(+p.hu||0,0,100),rb:p.rb?1:0,rc:['g','s','l'].includes(p.rc)?p.rc:0}));{const o={},q=s.pdex&&typeof s.pdex==='object'?s.pdex:{};for(const d in PETS){if(q[d])o[d]=1;if(q[d+'*'])o[d+'*']=1}if(s.pet){o[s.pet.d]=1;if(s.pet.rc)o[s.pet.d+'*']=1}for(const p of s.pens){o[p.d]=1;if(p.rc)o[p.d+'*']=1}s.pdex=o}
 s.jr=(Array.isArray(s.jr)?s.jr:[]).filter(e=>e&&typeof e==='object'&&typeof e.s==='string').slice(-150).map(e=>({t:+e.t||0,k:String(e.k||'f').slice(0,3),m:String(e.m||'').slice(0,24),s:e.s.slice(0,60),n:String(e.n||'').slice(0,80),b:e.b?1:0}));
 {const d=s.jdy;s.jdy=d&&typeof d==='object'?{n:Math.max(1,d.n|0),l:String(d.l||'').slice(0,12),g:d.g&&typeof d.g==='object'?d.g:{}}:null}s.jf=s.jf&&typeof s.jf==='object'?s.jf:{};s.jmp=Array.isArray(s.jmp)?s.jmp.filter(x=>typeof x==='string').slice(0,60):[];s.jbs=Array.isArray(s.jbs)?s.jbs.filter(x=>typeof x==='string').slice(-80):[];s.jc=typeof s.jc==='string'?s.jc:'';s.jsq=s.jsq|0;s.jlm=s.jlm|0;s.ln=lnSan(s.ln);s.hlp=s.hlp===''?'':'ln';s.nc=ncSan(s.nc);s.jyu=cl(s.jyu|0,0,9999);s.jmh=s.jmh?1:0;s.tut=s.tut|0;s.tutN=s.tutN|0;if(typeof s.fid!=='string'||!/^[A-Z0-9]{6}$/.test(s.fid))s.fid=uid().slice(0,6).toUpperCase();s.fr=Array.isArray(s.fr)?s.fr.filter(f=>f&&typeof f.id==='string').slice(0,50).map(f=>({id:f.id.slice(0,6),n:clip(String(f.n||'?'),14),c:CLS[f.c]?f.c:'nv',lv:f.lv|0})):[];if(!s.cn||typeof s.cn!=='object')s.cn={};if(!s.ach||typeof s.ach!=='object')s.ach={};s.ttl=typeof s.ttl==='string'?s.ttl:'';s.nyc=s.nyc&&typeof s.nyc==='object'?{y:s.nyc.y|0,n:cl(s.nyc.n|0,0,14),d:String(s.nyc.d||'').slice(0,10)}:null;s.xpbU=Math.min(+s.xpbU||0,Date.now()+864e5);s.skh=s.skh?1:0;stSane(s);sqSane(s);saneSave(s);fixPts(s);s.hr=cl(s.hr|0,0,HAIR.length-1);s.hs=cl(s.hs|0,0,19);s.qc|=0;s.twT=+s.twT||0;{const W=['forest','desert','dungeon','mushwood','cathedral','icecastle','canyon','volcano','abyss','starfall','mfactory'],L={abyss:80,forest:14,desert:19,dungeon:25,mushwood:34,cathedral:34,icecastle:40,canyon:56,volcano:70,starfall:104,mfactory:115};s.vis=Array.isArray(s.vis)?[...new Set(s.vis.filter(v=>W.includes(v)))]:W.filter(v=>s.lv>=L[v]||s.map===v);s.lw=W.includes(s.lw)?s.lw:''}s.gm=s.gm&&cloud.gm?1:0;if(s.gm){s.god=s.god?1:0;s.isp=s.isp?1:0;s.dmx=[1,10,100].includes(s.dmx|0)?s.dmx|0:1}else{s.god=0;s.isp=0;s.dmx=0}if(s.twT>Date.now()+3600000)s.twT=0;if(typeof s.ms!=='string'||!SKL[s.ms])s.ms='';s.ast=astFix(s.ast);if(typeof s.cp!=='string'||!SKL[s.cp]||SKL[s.cp].pas)s.cp='';s.cpl=s.cp?cl(s.cpl|0,1,COPY3.includes(s.cp)?5:10):0;if(s.gd&&typeof s.gd.id==='string'&&typeof s.gd.n==='string'&&s.gd.n.trim())s.gd={id:s.gd.id.slice(0,10),n:clip(s.gd.n,16),e:cl(s.gd.e|0,0,7)};else s.gd=null;if(!s.qd||typeof s.qd!=='object'||!Array.isArray(s.qd.list))s.qd=null;
 let hot=Array.isArray(s.hot)?s.hot.slice():['aid'];
 if(!Array.isArray(s.inv)){s.inv=[];s.eq={};const wid={nv:'dagger',sw:'sword',mg:'rod',ar:'bow',ac:'mace'}[s.c]||'dagger',w={u:uid(),id:wid,q:1,r:cl(s.w|0,0,10)},a={u:uid(),id:'cotton',q:1};
  s.inv.push(w,a);s.eq.weapon=w.u;s.eq.armor=a.u;const P=s.pots||{};if(P.r)s.inv.push({u:uid(),id:'red',q:P.r|0});if(P.o)s.inv.push({u:uid(),id:'orange',q:P.o|0});if(P.b)s.inv.push({u:uid(),id:'blue',q:P.b|0});
  for(const h of HOTDEF)if(!hot.includes(h)&&hot.length<9)hot.push(h)}
 delete s.pots;delete s.w;
 s.inv=s.inv.filter(x=>x&&IT[x.id]&&(x.q|0)>0).map(x=>Object.assign({},x,{u:x.u||uid(),q:stackable(x.id)?cl(x.q|0,1,QMAX):1,r:cl(x.r|0,0,10),pf:x.pf?cl(x.pf|0,0,4):undefined,c:Array.isArray(x.c)?x.c.filter(c=>IT[c]&&IT[c].k==='card').slice(0,(IT[x.id].cs||0)+(x.xs?1:0)):[]}));{const U=new Set();for(const x of s.inv){if(U.has(x.u))x.u=uid();U.add(x.u)}}
 {const E=s.eq&&typeof s.eq==='object'?s.eq:{};s.eq={};for(const k of SLOTS)s.eq[k]=typeof E[k]==='string'?E[k]:null}
 for(const k of SLOTS)if(s.eq[k]&&!s.inv.find(x=>x.u===s.eq[k]))s.eq[k]=null;
 {const w=s.eq.eye&&s.inv.find(x=>x.u===s.eq.eye);if(w&&IT[w.id].sl==='wing'){if(!s.eq.wing)s.eq.wing=w.u;s.eq.eye=null}}
 if(!MAPS[s.map]||MAPS[s.map].tower)s.map='field';
 {const cbOk=h=>/^c:[0-3]$/.test(h)&&Array.isArray(s.cmb)&&s.cmb[+h[2]]&&Array.isArray(s.cmb[+h[2]].s)&&s.cmb[+h[2]].s.length>0;s.hot=hotNorm(hot).map(h=>hotOk(h)||isBA(h)||cbOk(h)?h:'')}s.hpg=s.hpg?1:0;return s}

/* ---------- Lumi storage: shared by all 3 characters of this player ---------- */
const STK='lumina-storage',STMAX=300,KWIDS=['forest','desert','dungeon','mushwood','cathedral','icecastle','canyon','volcano','abyss','starfall','mfactory'],KWMIN={abyss:80,cathedral:34,mushwood:34,forest:14,desert:19,dungeon:25,icecastle:40,volcano:70,starfall:104,mfactory:115},KW=[['arena',800],['forest',600],['desert',600],['dungeon',1200],['mushwood',1400],['cathedral',1600],['icecastle',2000],['volcano',4000],['abyss',4500],['starfall',6000],['mfactory',7000]];let STOR={inv:[],z:0,ts:0,kp:0,kr:0,cap:300},stTab='put';const stMax=()=>STOR.cap||STMAX;
function storClean(o){const r=storClean0(o);uDedupe(r.inv);return r}
function storClean0(o){return{inv:(Array.isArray(o&&o.inv)?o.inv:[]).filter(x=>x&&IT[x.id]&&(x.q|0)>0).map(x=>({u:typeof x.u==='string'?x.u:uid(),id:x.id,q:stackable(x.id)?cl(x.q|0,1,QMAX):1,r:cl(x.r|0,0,10),pf:x.pf?cl(x.pf|0,0,4):undefined,xs:x.xs&&!stackable(x.id)?1:undefined,o:typeof x.o==='string'&&x.o?x.o.slice(0,40):undefined,on:typeof x.o==='string'&&x.o&&typeof x.on==='string'?clip(x.on,14):undefined,c:Array.isArray(x.c)?x.c.filter(c=>IT[c]&&IT[c].k==='card').slice(0,4):[]})).slice(0,cl(Math.floor((+(o&&o.cap)||STMAX)/50)*50,STMAX,600)),z:cl(Math.floor(+(o&&o.z)||0),0,ZMAX),ts:+(o&&o.ts)||0,kp:Math.max(0,Math.floor(+(o&&o.kp)||0)),kr:cl(Math.floor(+(o&&o.kr)||0),0,99),cap:cl(Math.floor((+(o&&o.cap)||STMAX)/50)*50,STMAX,600)}}
try{STOR=storClean(JSON.parse(localStorage.getItem(STK)||'null'))}catch(e){}
let storBusy=0,storCT=0;async function storSync(){try{const v=storClean(JSON.parse(localStorage.getItem(STK)||'null'));if(v.ts>STOR.ts)STOR=v}catch(e){}
 if(cloud.db&&cloud.uid&&!cloud.ro&&now()-storCT>10000){storCT=now();try{const snap=await Promise.race([cloud.db.collection('data/users/'+cloud.uid).get(),new Promise(r=>setTimeout(()=>r(null),3000))]);if(snap)for(const d of snap.docs)if(d.id==='stor'){const v=d.data();if(v&&(+v.ts||0)>STOR.ts)STOR=storClean(v)}}catch(e){}}}
async function storOp(f){if(storBusy||!dlgNpc)return;const n=dlgNpc;storBusy=1;try{await storSync()}catch(e){}storBusy=0;if(dlgNpc!==n||dlgKind!=='stor')return;storUI(n,f())}
function tsNext(p){return Math.max(Date.now(),(+p||0)+1)}
function storSave(){if(KICKED)return;STOR.ts=tsNext(STOR.ts);try{localStorage.setItem(STK,JSON.stringify(STOR))}catch(e){}if(cloud.db&&!cloud.ro)cloud.db.doc(`data/users/${cloud.uid}/stor`).set(STOR).catch(()=>{})}
let kv='hub',kSide='stor',kCat='all',kQ='',kSort='new',kSel='',kN=1,kPaid=null,kUseP=0;const KOUT={};
const KTH={sea:'🌊',forest:'🌲',sand:'🏜️',stone:'💀',ice:'❄️',lava:'🌋',grass:'🌿'};
function kOut(M){if(!KWIDS.includes(M.id))return[];if(!KOUT[M.id]){const A=M.arrive,side=A.x<400,G=M.garden;KOUT[M.id]={n:'ลูมิ (จุดพัก)',k:'kout',skn:'lumi',hs:11,wt:'none',x:M.kpos?M.kpos.x:G?G.x+90:side?A.x+60:A.x+95,y:M.kpos?M.kpos.y:G?G.y+62:side?A.y-95:A.y-15,c:'ac',hair:'#8e2f42'}}return[KOUT[M.id]]}
const kOpenMap=id=>!!me&&(!!me.gm||(Array.isArray(me.vis)&&me.vis.includes(id)));
function kLvl(id){for(const M of Object.values(MAPS))for(const p of (M.portals||[]))if(p.to===id&&/Lv/.test(p.n))return p.n.split('Lv')[1].trim();return''}
function kEarn(c){if(me.gm||c<=0)return;STOR.kr=(STOR.kr|0)+c;STOR.kp=(STOR.kp|0)+Math.floor(STOR.kr/100);STOR.kr%=100;storSave()}
function kPay(c){if(me.z<c)return false;me.z-=c;kEarn(c);save(true);return true}
function kPort(){const cv=$('#kPor');if(!cv)return;const c=cv.getContext('2d'),og=g;c.clearRect(0,0,cv.width,cv.height);g=c;c.save();c.translate(93,205);c.scale(3.6,3.6);try{drawChar('ac',{f:1,wk:0,mv:false,sit:false,dead:false,hair:'#8e2f42',hs:11,skn:'lumi',wt:'none',wr:0,hv:'',we:'',atkA:0},900)}catch(e){}c.restore();g=og}
const kMats=()=>me.inv.filter(x=>IT[x.id]&&IT[x.id].k==='etc'&&!isEq(x)&&!isValuable(x));
function kList(){let xs=kSide==='bag'?me.inv.filter(x=>!isEq(x)):STOR.inv.slice();if(kCat!=='all')xs=xs.filter(x=>IT[x.id]&&IT[x.id].k===kCat);
 const q=kQ.trim().toLowerCase();if(q)xs=xs.filter(x=>inm(x).toLowerCase().includes(q)||String(IT[x.id].n).toLowerCase().includes(q));
 if(kSort==='name')xs.sort((a,b)=>inm(a).localeCompare(inm(b)));else if(kSort==='qty')xs.sort((a,b)=>b.q-a.q);else xs.reverse();return xs}
function kGrid(){const xs=kList();let h=xs.map(x=>`<button class="kc${x.u===kSel?' sel':''}" data-ksel="${esc(x.u)}">${ico(x,'sm')}</button>`).join('');const n=Math.max(12,Math.ceil(xs.length/6)*6);for(let i=xs.length;i<n;i++)h+='<span class="kc emp"></span>';
 return(xs.length?'':`<p class="note" style="grid-column:1/-1;text-align:center;margin:4px 0">${kQ||kCat!=='all'?'ไม่พบไอเทมที่ค้นหา':kSide==='bag'?'ไม่มีของที่ฝากได้ (ของที่สวมอยู่ต้องถอดก่อน)':'คลังยังว่างอยู่'}</p>`)+h}
function kCur(){return kSel?(kSide==='bag'?me.inv.find(x=>x.u===kSel&&!isEq(x)):STOR.inv.find(x=>x.u===kSel)):null}
function kDet(){const x=kCur();if(!x)return`<p class="note" style="text-align:center;margin:2px 0">${kSide==='bag'?'แตะไอเทมเพื่อฝากเข้าคลัง':'แตะไอเทมเพื่อถอนออกมา'}</p>`;const I=IT[x.id];kN=cl(kN|0,1,x.q);
 const lk=kSide!=='bag'&&x.o&&x.o!==frId(),bn=I.nt?(kSide==='bag'?'<br>🔒 ผูกกับตัวละคร · ฝากได้ แต่ถอนได้เฉพาะตัวละครนี้':lk?`<br>🔒 ของ ${esc(x.on||'ตัวละครอื่น')} · ถอนได้เฉพาะตัวละครนั้น`:'<br>🔒 ผูกกับตัวละครนี้'):'';
 const info=(kSide==='bag'?`ในกระเป๋า ${x.q} · ในคลัง ${STOR.inv.filter(v=>v.id===x.id).reduce((n,v)=>n+v.q,0)}`:`ในคลัง ${x.q} · ในกระเป๋า ${invCount(x.id)}`)+bn;
 return`<div class="kip">${itemSheet(x,'kdx')}</div><div class="kinf">${info}</div>`+
 (x.q>1?`<div class="kstp"><button data-kn="-1">−</button><input id="kNum" type="number" inputmode="numeric" min="1" max="${x.q}" value="${kN}"><button data-kn="1">+</button><button data-kn="all" class="g">ทั้งหมด</button></div><input id="kRange" type="range" min="1" max="${x.q}" value="${kN}">`:'')+
 (lk?`<button class="kgo" disabled>🔒 ของ ${esc(x.on||'ตัวละครอื่น')}</button>`:`<button class="kgo" data-kmove="1" id="kMove">${kSide==='bag'?`ฝาก x${kN} → คลัง`:`ถอน x${kN} → กระเป๋า`}</button>`)}
function kSync(){const m=$('#kMove');if(m)m.textContent=kSide==='bag'?`ฝาก x${kN} → คลัง`:`ถอน x${kN} → กระเป๋า`;const a=$('#kNum'),r=$('#kRange');if(a&&document.activeElement!==a)a.value=kN;if(r)r.value=kN}
let sqLN=null;function storUI(n,msg){if(n&&n.rm&&kv!=='stor'){kv='hub';closeDlg();return}sqLN=n;const out=n.k==='kout',gm=!!me.gm;if(gm&&kv!=='warp')kv='hub';if(out&&kv==='warp')kv='hub';if(out&&(kv==='stor'||kv==='bank')&&kPaid!==n)kv='hub';if(!out&&kv==='ret')kv='hub';
 const bub=kv==='hub'?(sqSt()&&sqSt().k!=='talk'&&R()<.5?SQH[Math.min(sqS().c,SQH.length-1)]:out?'เดินทางเหนื่อยไหมคะ? ให้ลูมิช่วยอะไรดี':'ยินดีต้อนรับสู่บริการลูมิค่ะ วันนี้ให้ช่วยอะไรดีคะ?'):kv==='warp'?'จะไปที่ไหนดีคะ? ส่งถึงทางเข้าแมพเลยค่ะ':'';
 const ttl={stor:'📦 คลังสินค้า',warp:'🌀 วาร์ป',bank:'💰 ธนาคาร',pts:'⭐ แต้มลูมิ'}[kv]||'';
 let h=`<div class="kh${kv==='hub'?'':' sm'}">${kv!=='hub'?'<button class="kbk" data-kv="hub" aria-label="กลับ">‹</button>':''}<canvas id="kPor" width="186" height="186"></canvas><div class="kt"><div class="knm">${kv==='hub'?'ลูมิ':ttl}<small>${kv==='hub'?(out?'จุดพัก · '+esc(MAP.n):'บริการลูมิ · สาขาลูมินา'):'ลูมิ'}</small></div>${bub?`<div class="kbub">${bub}</div>`:''}</div><button class="kx" data-kclose="1" aria-label="ปิด">✕</button></div>`;
 if(msg)h+=`<div class="kmsg">${esc(msg)}</div>`;
 const kp=STOR.kp|0;let b='';
 if(kv==='hub'){b+=sqLumiBox();const mats=kMats(),mw=mats.reduce((a,x)=>a+IT[x.id].w*x.q,0),W=weight(me)||1,pd=kPaid===n||!out;
  if(out)b+=`<div class="ktl"><button class="tl t2" data-kret="1"><span class="e">🏠</span><b>กลับเมือง</b><small>300 z · ส่งถึงลูมินา</small></button><button class="tl t1" data-kopen="stor"><span class="e">📦</span><b>คลังสินค้า</b><small>${pd?`เปิดแล้ว · ${STOR.inv.length}/${stMax()}`:'ค่าเปิด 50 z'}</small></button><button class="tl t3" data-kopen="bank"><span class="e">💰</span><b>ธนาคาร</b><small>${pd?`ในคลัง ${STOR.z.toLocaleString()} z`:'รวมในค่าเปิดคลัง'}</small></button><button class="tl t4" data-kv="pts"><span class="e">⭐</span><b>แต้มลูมิ</b><small>${kp} แต้ม · แลกของ</small></button></div>`;
  else b+=`<div class="ktl"><button class="tl t1" data-kv="stor" ${gm?'disabled':''}><span class="e">📦</span><b>คลังสินค้า</b><small>${STOR.inv.length} / ${stMax()} ช่อง</small><i class="mini"><i style="width:${Math.round(STOR.inv.length/stMax()*100)}%"></i></i></button><button class="tl t2" data-kv="warp"><span class="e">🌀</span><b>วาร์ป</b><small>${KW.length} จุดหมาย · จาก ${KW[0][1]} z</small></button><button class="tl t3" data-kv="bank" ${gm?'disabled':''}><span class="e">💰</span><b>ธนาคาร</b><small>ในคลัง ${STOR.z.toLocaleString()} z</small></button><button class="tl t4" data-kv="pts" ${gm?'disabled':''}><span class="e">⭐</span><b>แต้มลูมิ</b><small>${kp} แต้ม · แลกของ</small></button></div>`;
  if(!gm)b+=`<div class="kqa"><span class="e">⚡</span><div>ฝากของสะสมทั้งหมด<small>${mats.length?`วัตถุดิบ ${mats.length} ชนิด · ลดน้ำหนัก ${Math.round(mw/W*100)}%`:'ไม่มีของสะสมในกระเป๋า'}${out&&!pd?' · ค่าเปิดคลัง 50 z':''}</small></div><button data-kdep="1" ${mats.length?'':'disabled'}>ฝาก</button></div>`;
  if(!out&&me.lw&&KW.some(w=>w[0]===me.lw)&&kOpenMap(me.lw)){const w=KW.find(w=>w[0]===me.lw);b+=`<div class="kqa"><span class="e">🔁</span><div>วาร์ปซ้ำ · ${esc(MAPS[w[0]].n)}<small>ไปจุดหมายล่าสุดอีกครั้ง</small></div><button data-kw="${w[0]}" ${me.z>=w[1]||gm?'':'disabled'}>${w[1].toLocaleString()} z</button></div>`}
  b+=`<p class="kft">${gm?'ตัว GM ใช้ได้เฉพาะบริการวาร์ป':out?'จุดพักนอกเมือง · จ่ายค่าเปิดคลัง 50 z ต่อครั้งที่คุย · ทุก 100 z ได้ 1 แต้ม':'คลังใช้ร่วมกันทุกตัวละคร · ฝากถอนฟรี · จ่ายค่าบริการลูมิทุก 100 z ได้ 1 แต้ม'}</p>`}
 else if(kv==='stor'){const pct=Math.round(STOR.inv.length/stMax()*100),nb=me.inv.filter(x=>!isEq(x)).length;
  b=`<div class="kcap">คลัง<i class="tr"><i style="width:${pct}%"></i></i><b>${STOR.inv.length}/${stMax()}</b></div>
<div class="kseg"><button data-kside="bag" class="${kSide==='bag'?'on':''}">🎒 กระเป๋า (${nb})</button><button data-kside="stor" class="${kSide==='stor'?'on':''}">📦 คลัง (${STOR.inv.length})</button></div>
<div class="ksr"><input id="kSearch" type="search" placeholder="🔍 ค้นหาไอเทม…" value="${esc(kQ)}" autocomplete="off"><button data-ksort="1">เรียง: ${{new:'ใหม่สุด',name:'ชื่อ',qty:'จำนวน'}[kSort]} ▾</button></div>
<div class="kch">${[['all','ทั้งหมด'],['use','ยา'],['eq','อุปกรณ์'],['card','การ์ด'],['etc','ของสะสม']].map(([k,t])=>`<button data-kcat="${k}" class="${kCat===k?'on':''}">${t}</button>`).join('')}</div>
<div class="kgrid" id="kGrid">${kGrid()}</div><div class="kdet" id="kDet">${kDet()}</div>`}
 else if(kv==='bank'){b=`<div class="kbank"><div><small>ติดตัว</small><b>${me.z.toLocaleString()} z</b></div><div><small>ในคลัง (ใช้ร่วมทุกตัวละคร)</small><b>${STOR.z.toLocaleString()} z</b></div></div>
<input id="stZ" type="number" min="1" inputmode="numeric" placeholder="จำนวนเงิน" class="kin"><div class="kzq">${[1000,10000,100000].map(v=>`<button data-kzq="${v}">+${v.toLocaleString()}</button>`).join('')}<button data-kzq="0">ล้าง</button></div>
<div class="kz2"><button class="kgo" data-szput="1">ฝากเงิน</button><button class="kgo b" data-szget="1">ถอนเงิน</button></div><div class="kz2"><button data-kzall="put" class="g">ฝากทั้งหมด</button><button data-kzall="get" class="g">ถอนทั้งหมด</button></div>`}
 else if(kv==='warp'){b=`<div class="kcap" style="margin-bottom:2px">ติดตัว <b class="gold">${me.z.toLocaleString()} z</b><span style="margin-left:auto">⭐ ${kp} แต้ม</span></div>`+KW.map(([id,c])=>{const M=MAPS[id],ok=kOpenMap(id),can=ok&&(gm||(kUseP?kp>=100:me.z>=c));
   return`<div class="kwc${ok?'':' lk'}"><span class="sw" style="background:${M.mm}">${id==='mfactory'?'⚙️':id==='starfall'?'🌌':id==='cathedral'?'⛪':KTH[M.theme]||'🌀'}</span><div><b>${esc(M.n)}</b>${me.lw===id?'<span class="tg">ล่าสุด</span>':''}${M.boss?'<span class="tg v">บอสใหญ่</span>':''}<small>มอน Lv ${kLvl(id)}${ok?'':' · ต้องเดินไปถึงก่อน'}</small></div><button data-kw="${id}" ${can?'':'disabled'}>${ok?(kUseP&&!gm?'100 แต้ม':c.toLocaleString()+' z'):'🔒'}</button></div>`}).join('')+
  (gm?'':`<button class="kpt" data-kup="1"><span>⭐</span><div>ใช้ <b>100 แต้ม</b> แทนเงิน (วาร์ปฟรี 1 ครั้ง)</div><i class="tgl${kUseP?' on':''}"><i></i></i></button>`)+`<p class="kft">🏕️ ทุกแมพมีลูมิประจำทางเข้า — กลับเมือง 300 z · เปิดคลัง 50 z</p>`}
 else if(kv==='pts'){const fw=IT.fly,bw=IT.bfly;b=`<div class="kbank"><div><small>แต้มลูมิ (ใช้ร่วมทุกตัวละคร)</small><b>⭐ ${kp}</b></div></div><p class="note" style="margin:0">จ่ายค่าบริการลูมิ (วาร์ป · กลับเมือง · เปิดคลัง) ทุก 100 z ได้ 1 แต้ม</p>`+
  [['cap','📦','ขยายคลัง +50 ช่อง',`ตอนนี้ ${stMax()}/600`,300,stMax()<600],['fly','',(fw?fw.n:'')+' x10','',30,!!fw],['bfly','',(bw?bw.n:'')+' x3','',40,!!bw],['bbranch','',IT.bbranch.n+' x1','เรียกบอสสุ่ม 1 ตัว',500,true]].map(([k,e,t,sub,c,ok])=>`<div class="kwc"><span class="sw" style="background:#efe6ff">${e||ico({id:k},'sm')}</span><div><b>${esc(t)}</b><small>${sub||'ส่งเข้ากระเป๋าทันที'}</small></div><button data-kx="${k}" ${ok&&kp>=c?'':'disabled'}>${c} แต้ม</button></div>`).join('')}
 openDlg(n.n,`<div class="kaf">${h}<div class="kb">${b}</div></div>`,n,'stor');kPort()}
function kDep(n){const out=n.k==='kout';if(out&&kPaid!==n){if(!kPay(50))return'เงินไม่พอค่ะ (ค่าเปิดคลัง 50 z)';kPaid=n}let c=0,full='';for(const x of kMats()){const r=storPut(x.u,true);if(r==='คลังเต็มแล้วค่ะ'){full=r;break}if(r)c++}return c?`ฝากของสะสม ${c} ชนิดเรียบร้อยค่ะ${full?' (คลังเต็มแล้ว)':''}`:full||'ไม่มีของสะสมให้ฝากค่ะ'}
function kExch(k){const kp=STOR.kp|0;if(k==='cap'){if(stMax()>=600)return'คลังขยายเต็มที่แล้วค่ะ';if(kp<300)return'แต้มไม่พอค่ะ';STOR.kp-=300;STOR.cap=stMax()+50;storSave();return`ขยายคลังเป็น ${STOR.cap} ช่องแล้วค่ะ`}
 const q=k==='fly'?10:k==='bfly'?3:k==='bbranch'?1:0,c=k==='fly'?30:k==='bbranch'?500:40,I=IT[k];if(!q||!I)return'';if(kp<c)return'แต้มไม่พอค่ะ';if(weight(me)+I.w*q>der(me).maxw)return'ของจะหนักเกินไปค่ะ';STOR.kp-=c;storSave();addItem(k,q);save(true);renderBar();return`ได้รับ ${I.n} x${q} แล้วค่ะ`}
function storPut(u,all){if(me.gm)return'ตัว GM ใช้คลังร่วมไม่ได้ (กันของทดสอบปนกับของจริง)';const x=invFind(u);if(!x||isEq(x))return'';const bo=IT[x.id]&&IT[x.id].nt?frId():'';if(IT[x.id]&&IT[x.id].nt&&!bo)return'ไอเทมผูกกับตัวละคร เก็บคลังร่วมไม่ได้';const bt=bo?{o:bo,on:clip(me.n,14)}:{};let q=typeof all==='number'?cl(Math.floor(all)||1,1,x.q):all?x.q:1,cut='';
 if(stackable(x.id)){const y=STOR.inv.find(v=>v.id===x.id&&(v.o||'')===bo),room=QMAX-(y?y.q:0);if(room<=0)return`${IT[x.id].n}ในคลังเต็มแล้ว (สูงสุด ${QMAX.toLocaleString()} ชิ้น)`;if(q>room){q=room;cut=` (คลังรับได้อีกแค่ ${room.toLocaleString()})`}if(y)y.q+=q;else{if(STOR.inv.length>=stMax())return'คลังเต็มแล้วค่ะ';STOR.inv.push(Object.assign({u:uid(),id:x.id,q,r:0,c:[]},bt))}}
 else{if(STOR.inv.length>=stMax())return'คลังเต็มแล้วค่ะ';STOR.inv.push(Object.assign({u:STOR.inv.some(v=>v.u===x.u)?uid():x.u,id:x.id,q:1,r:x.r|0,c:(x.c||[]).slice()},x.xs?{xs:1}:{},x.pf?{pf:x.pf|0}:{},bt))}
 delItem(x,q);storSave();save(true);renderBar();return`ฝาก${IT[x.id].n} x${q} แล้ว${cut}`}
function storGet(u,all){if(me.gm)return'ตัว GM ใช้คลังร่วมไม่ได้';const y=STOR.inv.find(v=>v.u===u);if(!y)return'';if(y.o&&y.o!==frId())return`${IT[y.id].n} ผูกกับตัวละคร ${y.on||'อื่น'} ถอนได้เฉพาะตัวละครนั้น`;let q=typeof all==='number'?cl(Math.floor(all)||1,1,y.q):all?y.q:1,cut='';const I=IT[y.id];if(stackable(y.id)){const room=QMAX-invCount(y.id);if(room<=0)return`${I.n}ในกระเป๋าเต็มแล้ว (สูงสุด ${QMAX.toLocaleString()} ชิ้น)`;if(q>room){q=room;cut=` (กระเป๋ารับได้อีกแค่ ${room.toLocaleString()})`}}if(weight(me)+I.w*q>der(me).maxw)return'ของจะหนักเกินไป ลองถอนทีละน้อย';
 y.q-=q;if(y.q<=0)STOR.inv.splice(STOR.inv.indexOf(y),1);if(stackable(y.id))addItem(y.id,q);else addItem(y.id,1,Object.assign({r:y.r|0,c:(y.c||[]).slice()},y.xs?{xs:1}:{},y.pf?{pf:y.pf|0}:{}));storSave();save(true);renderBar();return`ถอน${I.n} x${q} แล้ว${cut}`}
function storZ(put,amt){if(me.gm)return'ตัว GM ใช้คลังร่วมไม่ได้';const el=$('#stZ'),v=amt!=null?Math.floor(amt):Math.floor(+(el&&el.value)||0);if(v<=0)return'ใส่จำนวนเงินก่อนค่ะ';
 if(put){if(v>me.z)return'เงินติดตัวไม่พอ';if(STOR.z+v>ZMAX)return`คลังเก็บเงินได้สูงสุด ${ZMAX.toLocaleString()} z`;me.z-=v;STOR.z+=v}else{if(v>STOR.z)return'เงินในคลังไม่พอ';if(me.z+v>ZMAX)return`ติดตัวได้สูงสุด ${ZMAX.toLocaleString()} z`;STOR.z-=v;me.z+=v}storSave();save(true);return`${put?'ฝาก':'ถอน'}เงิน ${v.toLocaleString()} z แล้ว`}

/* ---------- guilds: founded at the registrar, joined by invitation ---------- */
const GEM=['#e5484d','#f08a24','#f6c744','#45c46a','#3d7bff','#8a5cf0','#e88ab0','#f1ece0'];let GI=null,GIP=null,gSel=0,gArm=0;const giSeen=new Set();
const gdOf=p=>Array.isArray(p&&p.gd)&&typeof p.gd[0]==='string'&&typeof p.gd[1]==='string'?{id:p.gd[0].slice(0,10),n:clip(p.gd[1],16),e:cl(p.gd[2]|0,0,GEM.length-1)}:null;
const gemI=(e,sz)=>`<i style="display:inline-block;width:${sz||12}px;height:${(sz||12)+2}px;background:${GEM[e]||GEM[0]};clip-path:polygon(0 0,100% 0,100% 62%,50% 100%,0 62%);vertical-align:-2px;margin-right:4px"></i>`;
function gBonus(){if(!me||!me.gd)return 1;for(const o of others.values()){const q=gdOf(o.p);if(q&&q.id===me.gd.id)return 1.1}return 1}
function guildUI(n,msg){gArm=0;const m=msg?`<p class="gold">${esc(msg)}</p>`:'';
 if(!me.gd){if(!n){openDlg('กิลด์',`${m}<p>ยังไม่มีกิลด์</p><p class="note">ไปหา "นายทะเบียนกิลด์" ทางขวาของเมืองเพื่อตั้งกิลด์ของตัวเอง หรือให้เพื่อนที่มีกิลด์แตะตัวคุณแล้วกด "ชวนเข้ากิลด์"</p>`,null,'guild');return}
  const a=me.lv>=15,b=me.z>=5000;
  openDlg(n.n,`<p>"อยากตั้งกิลด์ของตัวเองรึ? ตั้งชื่อและเลือกตราได้เลย"</p>${m}<div class="req"><div><span>Base Level 15 ขึ้นไป</span><span class="${a?'ok':'no'}">${a?'ผ่าน':`ตอนนี้ ${me.lv}`}</span></div><div><span>ค่าจดทะเบียน 5,000 z</span><span class="${b?'ok':'no'}">${b?'ผ่าน':`มี ${me.z.toLocaleString()}`}</span></div></div><input id="gName" maxlength="16" placeholder="ชื่อกิลด์ (2–16 ตัวอักษร)" style="width:100%;margin:8px 0"><div class="ia" style="flex-wrap:wrap;gap:6px">${GEM.map((c,i)=>`<button data-gem="${i}" class="${i===gSel?'sel':''}" aria-label="ตราสีที่ ${i+1}" style="min-width:40px">${gemI(i,16)}</button>`).join('')}</div><button class="big" data-gmk="1" ${a&&b?'':'disabled'} style="margin-top:10px">ก่อตั้งกิลด์</button>`,n,'guild');return}
 const mem=[{n:me.n,c:me.c,lv:me.lv,map:MAP.id,me:1}];for(const o of lobOthers.values())if(o.p.gd===me.gd.id)mem.push(o.p);
 openDlg('กิลด์',`${m}<p style="font-size:18px">${gemI(me.gd.e,16)}<b>${esc(me.gd.n)}</b></p><p class="note" style="margin:0 0 6px">สมาชิกที่ออนไลน์ ${mem.length} คน</p>`+mem.map(p=>`<div class="req"><div><span>${esc(clip(p.n,14))}${p.me?' (คุณ)':''} · ${esc((CLS[p.c]||CLS.nv).n)} Lv ${p.lv|0}</span><span>${esc(MAPS[p.map]?MAPS[p.map].n:'')}</span></div></div>`).join('')+
 `<p class="note" style="margin-top:8px">• แชทกิลด์: พิมพ์ <b>/g ข้อความ</b> (เห็นทุกแมพ)<br>• ชวนเพื่อน: แตะตัวผู้เล่นแล้วกด "ชวนเข้ากิลด์"<br>• โบนัส: มีเพื่อนกิลด์อยู่แมพเดียวกัน ได้ EXP +10%</p><button data-gleave="1" class="warn" style="width:100%">ออกจากกิลด์</button>`,n,'guild')}
function giTick(){if(dlgKind==='trade'||dlgKind==='treq'||dlgKind==='ginv')return;for(const[k,o]of others){const q=o.p.gi;if(!q||q.w!==my6()||!Array.isArray(q.g)||giSeen.has(q.k))continue;giSeen.add(q.k);const G=gdOf({gd:q.g});if(!G||!G.n.trim()||(me.gd&&me.gd.id===G.id))continue;
  GIP=G;openDlg('คำเชิญเข้ากิลด์',`<p><b>${esc(trName(k))}</b> ชวนคุณเข้ากิลด์</p><p style="font-size:18px">${gemI(G.e,16)}<b>${esc(G.n)}</b></p>${me.gd?`<p class="note">ถ้ารับ จะออกจากกิลด์ ${esc(me.gd.n)} เดิม</p>`:''}<div class="ia"><button class="big" data-gacc="1" style="margin:0;flex:1">เข้าร่วม</button><button data-gno="1" class="warn" style="flex:1">ไม่ล่ะ</button></div>`,null,'ginv');sfx('buff');return}}

