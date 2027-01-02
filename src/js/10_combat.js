/* ---------- combat ---------- */
function nearestMob(r){let b=null,bd=r;for(const m of mobs.values()){const d=dist(m.rx,m.ry,me.x,me.y);if(d<bd){bd=d;b=m}}return b}
const provK=m=>(m.provU>now()?1+m.provP/100:1)*(m.brkU>now()?1.2:1)*limEye(m);
const hitCh=(D,T)=>cl(78+D.hit-T.lv*1.6,8,98),skCh=(D,T)=>cl(98+D.hit-T.lv*1.6,60,100),HWN={};
function hitWarn(m,D,T){const p=Math.round(hitCh(D,T));if(p>=60)return;const t=now();if(HWN[m.t]>t)return;HWN[m.t]=t+120000;toast(`🎯 HIT ไม่พอกับ ${eName(m)} · ตีปกติโดน ~${p}% · สกิลกายภาพ ~${Math.round(skCh(D,T))}% · อัป DEX หรือใส่ของเพิ่ม HIT`)}
function pd(m,pct,el){if(m.pv)return pvPd(m,pct,el);const D=der(me),T=MT[m.t];if(R()*100>=skCh(D,T)){const t=now();if(!(m.msT>t-150))num(m.rx,m.ry-(T.h||40)*(T.sc||1)-4,'MISS','#d8dee8',.85);m.msT=t;hitWarn(m,D,T);return 0}lastEK={k:elemK(el||D.el,T.el),mg:0,t:now()};const k=elemK(el||D.el,T.el)*(1+((el||D.el)==='h'?(D.eb.hlP||0):0)/100)*(WSZ[D.wt]||WSZ.none)[T.sz]*(1+(D.eb['sz'+T.sz]||0)/100)*(1+(D.eb['el'+T.el]||0)/100)*(1+(D.eb['r_'+T.rc]||0)/100)*(1+(D.eb['ae'+(el||D.el)]||0)/100);return Math.max(1,Math.round(D.atk*(.9+R()*.2)*pct/100*provK(m)*k*(T.rc==='undead'||T.rc==='demon'?1+L(me,'db')*.03:1)*GMX())-T.lv)}
function md(m,pct,el){if(m.pv)return pvMd(m,pct,el);const D=der(me),T=MT[m.t];lastEK={k:elemK(el||'n',T.el),mg:1,t:now()};return Math.max(1,Math.round(D.matk*.88*(.85+R()*.3)*pct/100*provK(m)*elemK(el||'n',T.el)*(1+(el==='h'?(D.eb.hlP||0):0)/100)*(1+(D.eb['el'+T.el]||0)/100)*(1+(D.eb['r_'+T.rc]||0)/100)*(1+(D.eb['ae'+(el||'n')]||0)/100)*GMX()))}
function mobWhite(S){if(S.wh)return S.wh;const c=document.createElement('canvas');c.width=S.c.width;c.height=S.c.height;const q=c.getContext('2d');q.drawImage(S.c,0,0);q.globalCompositeOperation='source-in';q.fillStyle='#fff';q.fillRect(0,0,c.width,c.height);return S.wh=c}
function hitFeel(m){const t=now(),cr=m.crT&&t-m.crT<60;m.kbT=t;m.kbA=me?Math.atan2(m.ry-me.y,m.rx-me.x):0;m.hsT=t;m.hsD=cr?95:45;if(cr){shake=Math.max(shake,4);const T=MT[m.t];if(T&&GFX>0)addFx('ring',m.rx,m.ry-T.r*(T.sc||1),0,0,260,{r:22,c:'#fff3b0'})}}
function dealt(m,dmg,prov,st,sd){if(!(dmg>0)&&!m.pv&&m.msT>now()-200)return;m.fl=now();try{hitFeel(m)}catch(e){}if(m.pv){pvHit(m,dmg);return}if(m.ah){ahHit(m,dmg);return}limHit(m);dmg=bHitMod(m,uHitMod(m,dmg));if(bigB(MT[m.t]))bMyT=now();if(isHost())hostHit(m.id,dmg,my6(),prov,st,sd);else{Q(hits,[++hs,m.id,dmg,prov?1:0,st|0,sd|0],30);m.hp=Math.max(1,m.hp-dmg);if(st&&!MT[m.t].boss)m.st=st}}
function aoe(x,y,r,fn,delay,stf,cap){let i=0;for(const m of[...mobs.values()]){if(dist(m.rx,m.ry,x,y)>r+MT[m.t].r)continue;if(i>=(cap||12))break;const d=fn(m);if(!(d>0))continue;i++;pushFx('n',0,0,m.rx,m.ry-MT[m.t].r,d,(delay||0)/10);{const st=stf&&stf(m);dealt(m,d,0,st?st[0]:0,st?st[1]:0);if(st&&!MT[m.t].boss)m.st=st[0]}}}
function blitzHit(m,l){const D=der(me),n=Math.min(5,l),per=(D.s.dex+D.s.int/2+me.lv/2)*2+40*l;pushFx('blitz',me.x,me.y-40,m.rx,m.ry,0);aoe(m.rx,m.ry,60,mm=>{const d=Math.round(per*n*(.9+R()*.2));return mm.pv?pvCap(mm,d*.6):d},380)}
function basic(m){if(me.wsD)return;me.atkA=now();me.hid=0;const D=der(me),T=MT[m.t],S3=h3Step(m,D),LB=limBlow(D,m.pv),K3=(S3<3?95:H3P[D.wt]||120)/100*LB[0],cr=R()*100<D.crit||(S3===3&&D.wt==='katar'),hit=cr||R()*100<(m.pv?cl(80+D.hit-m.flee,5,95):cl(78+D.hit-T.lv*1.6,8,98));
 lastEK={k:elemK(D.el,T.el),mg:0,t:now()};const dmg=!hit?-1:m.pv?pvPd(m,Math.round(K3*100),0,cr):(Math.max(1,Math.round(D.atk*(.9+R()*.2)*K3*(cr?(D.x9.luk?1.5:1.4):1)*provK(m)*elemK(D.el,T.el)*(WSZ[D.wt]||WSZ.none)[T.sz]*(1+(D.eb['sz'+T.sz]||0)/100)*(1+(D.eb['r_'+T.rc]||0)/100)*GMX())-T.lv));
 if(dmg<0&&!m.pv)hitWarn(m,D,T);const d2=dmg>0&&(LB[1]||D.wt==='dagger'&&R()*100<L(me,'dbl')*5)?dmg*2:dmg,dbl=d2!==dmg;if(dbl)setTimeout(()=>{if(me)me.atkA=now()},130);const stun=S3===3&&D.wt==='mace'&&dmg>0&&!m.pv&&!T.boss&&!T.wb&&R()<.25;if(S3===3)pushFx('h3',me.x,me.y-28,m.rx,m.ry-T.r,d2,(cr?1:0)|(dbl?2:0)|((H3I[D.wt]||0)<<2)|(stun?32:0));else pushFx(D.wt==='bow'?'ar':'sw',me.x,me.y-28,m.rx,m.ry-T.r,d2,(cr?1:0)|(dbl?2:0));if(dmg>0){if(!m.pv)limLanded(D);jyHit();if(D.x9.str&&!m.pv&&R()<.1&&!(m.brkU>now()))pushFx('brk',m.rx,m.ry-T.r,0,0,m.id);if(cr)m.crT=now();if(act(me,'epo'))dealt(m,d2,0,3,6000);else if(stun)dealt(m,d2,0,2,1500);else dealt(m,d2);if(S3===3&&!m.pv){if(D.wt==='sword')aoe(me.x,me.y,95,mm=>mm===m?0:Math.round(d2*.4));else if(D.wt==='staff')aoe(m.rx,m.ry,70,mm=>mm===m?0:Math.round(d2*.4));else if(D.wt==='dagger')h3Bleed(m,dmg)}if(L(me,'gank')&&R()*100<L(me,'gank')*1.5)steal(m,true);if(cr&&D.wt==='katar'&&(me.c==='as'||me.c==='gx')&&R()<.2){const sp=Math.round(d2*.5);aoe(m.rx,m.ry,90,mm=>mm===m?0:sp)}if(D.wt==='bow'&&L(me,'blitz')&&R()*100<D.s.luk/3)blitzHit(m,L(me,'blitz'));cardProc(m,d2)}}
function buffMe(k,v,d){me.buffs[k]={v,until:now()+d}}
function applySup(kind,v,d){if(!me)return;if(kind==='res'){if(me.dead){me.dead=false;$('#dead').hidden=true;me.hp=Math.max(1,Math.floor(der(me).mhp*cl(+v||10,1,100)/100));pushFx('resu',me.x,me.y,0,0,0);toast('ได้รับการชุบชีวิต!')}return}if(me.dead)return;
 if(kind==='kyrie'){const mh=der(me).mhp;me.buffs.kyrie={v:Math.floor(mh*cl(+v||0,0,40)/100),until:now()+120000};return}if(kind==='heal'){const D=der(me);const h=me.hp+Math.round(cl(+v||0,0,9999)*(1+(D.eb.hrcv||0)/100));me.hp=Math.min(D.mhp,h);limOver(D,h)}else if(BUFN[kind])buffMe(kind,cl(+v||0,0,30),cl(+d||0,0,300000))}
function party(kind,v,d,fx){fx=fx||(kind==='heal'?'heal':'b_'+kind);applySup(kind,v,d);pushFx(fx,me.x,me.y,0,0,kind==='heal'?v:0);
 for(const[k,o]of others){const p=o.p;if(p.dead||dist(+p.x,+p.y,me.x,me.y)>420||inArena(o.rx,o.ry))continue;Q(sups,[++ss,k.slice(0,6),kind,v,d],12);pushFx(fx,o.rx,o.ry,0,0,kind==='heal'?v:0)}}
function exec(id,m,l){CPK=(me&&me.cp===id&&COPY3.includes(id)&&!(me.sk&&me.sk[id])?.7:1)*skmK(id);try{return exec0(id,m,l)}finally{CPK=1}}
function exec0(id,m,l){const t=now(),D=der(me),T=m?MT[m.t]:null,tx=m?m.rx:0,ty=m?m.ry-T.r:0;me.atkA=t;if(m)me.f=m.rx<me.x?-1:1;{const W=fkW(id);if(W){W.x(m,l);return}}
 switch(id){
  case'ctm':{const d=pd(m,Math.min(1200,150+45*l+Math.floor(weight(me)/1000)*100));pushFx('ctm',me.x,me.y-28,tx,ty,d);dealt(m,d);break}
 case'mam':{const c=100*l;if(me.z<c){toast('เงินไม่พอใช้ ทุบถุงทอง');break}me.z-=c;const d=pd(m,150+50*l);pushFx('mam',me.x,me.y-28,tx,ty,d);dealt(m,d);break}
  case'crv':pushFx('crv',m.rx,m.ry,0,0,0);aoe(m.rx,m.ry,95,mm=>pd(mm,150+15*l),380);break;
  case'adrn':buffMe('adrn',1,30000*l);pushFx('b_adrn',me.x,me.y,0,0,0);break;
  case'pwt':buffMe('pwt',5*l,20000*l);pushFx('b_pwt',me.x,me.y,0,0,0);break;
  case'hmf':pushFx('hmf',me.x,me.y,0,0,0);aoe(me.x,me.y,110,mm=>pd(mm,150+30*l),160,()=>[2,(1+l*.5)*1000]);break;
  case'acn':pushFx('acn',me.x,me.y-30,tx,ty,0);aoe(m.rx,m.ry,90,mm=>pd(mm,600+100*l),320);break;
  case'axt':pushFx('axt',me.x,me.y,0,0,0);aoe(me.x,me.y,130,mm=>pd(mm,400+60*l));break;
  case'fln':pushFx('fln',me.x,me.y-30,tx,ty,0);aoe(m.rx,m.ry,100,mm=>pd(mm,500+60*l,'f'),250);break;
  case'aid':me.hp=Math.min(D.mhp,me.hp+5);pushFx('aid',me.x,me.y,0,0,5);break;
  case'bash':{const d=pd(m,100+30*l);pushFx('bash',me.x,me.y-28,tx,ty,d);dealt(m,d);break}
  case'prov':m.provU=t+30000;m.provP=5+3*l;pushFx('prov',me.x,me.y,tx,ty,0);dealt(m,0,1);break;
  case'mag':pushFx('mb',me.x,me.y,0,0,0);aoe(me.x,me.y,115,mm=>pd(mm,100+20*l,'f'),160);break;
  case'end':buffMe('end',l*2,10000+3000*l);pushFx('b_end',me.x,me.y,0,0,0);break;
  case'fb':case'cb':case'lb':{const e2={fb:'f',cb:'w',lb:'a'}[id];let d=0;for(let i=0;i<l;i++)d+=md(m,100,e2);pushFx(id,me.x,me.y-30,tx,ty,d,l);dealt(m,d);break}
  case'nb':pushFx('nb',0,0,tx,ty,0);aoe(m.rx,m.ry,70,mm=>md(mm,70+10*l),300);break;
  case'fball':pushFx('fball',me.x,me.y-30,tx,ty,0);aoe(m.rx,m.ry,95,mm=>md(mm,100+15*l,'f'),320);break;
  case'ts':pushFx('ts',0,0,m.rx,m.ry,0,l);aoe(m.rx,m.ry,120,mm=>{let d=0;for(let i=0;i<l;i++)d+=md(mm,80,'a');return d},l*130);break;
  case'ds':{const d=pd(m,100+10*l)+pd(m,100+10*l);pushFx('ds',me.x,me.y-28,tx,ty,d);dealt(m,d);break}
  case'as':pushFx('as',0,0,m.rx,m.ry,0);aoe(m.rx,m.ry,85,mm=>pd(mm,80+5*l),300);break;
  case'ic':buffMe('ic',l+2,dur(l));pushFx('b_ic',me.x,me.y,0,0,0);break;
  case'heal':{const a=Math.round(Math.max(12,Math.floor((me.lv+D.s.int)/8)*(4+8*l))*(1+(D.eb.healP||0)/100));if(m&&T.el==='u'&&mobs.has(m.id)){const d=Math.max(1,Math.round(a*1.5*(1+(D.eb.r_undead||0)/100)*GMX()));lastEK={k:2,mg:1,t};pushFx('heu',me.x,me.y-30,tx,ty,d,1);dealt(m,d)}party('heal',a,0);aoe(me.x,me.y,170,mm=>mm===m?0:MT[mm.t].el==='u'?Math.floor(a/2):0);break}
  case'hl':{const d=md(m,50+15*l,'h');pushFx('hl',me.x,me.y-30,tx,ty,d,1);dealt(m,d);break}
  case'inca':party('agi',l+2,dur(l));break;
  case'bless':party('bless',l,dur(l));break;
  case'ang':party('ang',l*2,30000*l);break;
  case'thq':buffMe('thq',30,30000*l);pushFx('b_thq',me.x,me.y,0,0,0);if(D.wt!=='sword')toast('เร่งดาบ ใช้ได้เมื่อถือดาบ');break;
  case'pierce':{const n={s:1,m:2,l:3}[T.sz];let d=0;for(let i=0;i<n;i++)d+=pd(m,100+10*l);pushFx('pierce',me.x,me.y-28,tx,ty,d,n);dealt(m,d);break}
  case'bb':pushFx('bb',0,0,m.rx,m.ry,0);aoe(m.rx,m.ry,95,mm=>pd(mm,100+40*l)+pd(mm,100+40*l),130);break;
  case'sg':pushFx('sg',0,0,m.rx,m.ry,0);aoe(m.rx,m.ry,160,mm=>{let d=0;for(let i=0;i<3;i++)d+=md(mm,100+40*l,'w');return d},600,mm=>R()*100<30+3*l?[1,3000+300*l]:null);break;
  case'ms':{const n=Math.ceil(l/2)+1;pushFx('ms',0,0,m.rx,m.ry,0,n);aoe(m.rx,m.ry,130,mm=>{let d=0;for(let i=0;i<n;i++)if(R()<.75)d+=md(mm,150,'f');return d},700);break}
  case'lov':pushFx('lov',0,0,m.rx,m.ry,0);aoe(m.rx,m.ry,150,mm=>{let d=0;for(let i=0;i<4;i++)d+=md(mm,100+30*l,'a');return d},500);break;
  case'jt':{let d=0;for(let i=0;i<l+2;i++)d+=md(m,100,'a');pushFx('jt',me.x,me.y-30,tx,ty,d,l+2);dealt(m,d);break}
  case'blitz':blitzHit(m,l);break;
  case'snare':pushFx('snare',0,0,m.rx,m.ry,0);dealt(m,0,0,2,(4+l)*1000);m.st=MT[m.t].boss?0:2;break;
  case'clay':{const base=(D.s.dex*(3+l)+D.s.int*5)/2+75;pushFx('clay',0,0,m.rx,m.ry,0);aoe(m.rx,m.ry,90,mm=>{const d=Math.round(base*(.9+R()*.2)*elemK('f',MT[mm.t].el));return mm.pv?pvCap(mm,d*.6):d},160);break}
  case'kyrie':party('kyrie',10+2*l,0);break;
  case'impo':party('impo',5*l,60000);break;
  case'sanct':{const dur=(3+l)*1000,amt=60+40*l;zones.push({x:me.x,y:me.y,end:t+dur,next:t,amt});pushFx('sanct',me.x,me.y,0,0,Math.round(dur/100));break}
  case'magnus':pushFx('magnus',0,0,m.rx,m.ry,0);aoe(m.rx,m.ry,110,mm=>{let d=0;for(let i=0;i<3;i++)d+=md(mm,100+30*l,'h');return d},500);break;
  case'sms':case'hcr':case'dvo':case'kbl':case'gns':case'aeg':tpExec(id,m,l,T,tx,ty);break;
  case'jyb':case'jyd':case'jyp':jyExec(id,m,l,T,tx,ty);break;
  case'jmf':case'jmd':case'jmu':jmExec(id,m,l,T);break;
  case'ib':pushFx('ib',me.x,me.y,0,0,0);aoe(me.x,me.y,170,mm=>pd(mm,500+80*l,'f'),380);break;
  case'hsp':{let d=0;for(let i=0;i<3;i++)d+=pd(m,(900+120*l)/3);pushFx('hsp',me.x,me.y-28,tx,ty,d,3);dealt(m,d);break}
  case'crk':pushFx('crk',0,0,m.rx,m.ry,0,3);aoe(m.rx,m.ry,170,mm=>md(mm,300+50*l,'f'),700);break;
  case'sxp':pushFx('sxp',0,0,tx,ty,0);aoe(m.rx,m.ry,80,mm=>md(mm,260+34*l),200);break;
  case'aim':{const d=Math.round(pd(m,600+80*l)*(m.st===2?1.5:1));pushFx('aim',me.x,me.y-28,tx,ty,d);dealt(m,d);break}
  case'ars':pushFx('ars',0,0,m.rx,m.ry,0);aoe(m.rx,m.ry,150,mm=>pd(mm,300+50*l),300);break;
  case'adr':{const d=md(m,400+60*l,'h');pushFx('adr',me.x,me.y-30,tx,ty,d,4);dealt(m,d);break}
  case'hh':{const a=Math.floor(Math.max(12,Math.floor((me.lv+D.s.int)/8)*84)*(1.5+.3*l)*(1+(D.eb.healP||0)/100));party('heal',a,0,'hh');aoe(me.x,me.y,170,mm=>MT[mm.t].el==='u'?Math.floor(a/2):0);break}
  case'stl':steal(m,false);break;
  case'hide':if(me._wh){me.hid=0;toast('เลิกซ่อนตัว')}else{me.hid=t+(10+3*l)*1000;me.at=0;me.pend='';pushFx('hide',me.x,me.y,0,0,0);toast('ซ่อนตัวแล้ว มอนจะเลิกไล่')}break;
  case'env':{const d=pd(m,100+15*l);pushFx('env',me.x,me.y-28,tx,ty,d);dealt(m,d,0,3,(3+l)*1000);break}
  case'snb':{if(D.wt!=='katar'){toast('ฟันพริบตา ต้องใช้คาทาร์');break}let d=0;for(let i=0;i<8;i++)d+=pd(m,(500+70*l)/8);pushFx('snb',me.x,me.y-28,tx,ty,d);dealt(m,d);break}
  case'grm':if(D.wt!=='katar'){toast('เขี้ยวเงา ต้องใช้คาทาร์');break}pushFx('grm',0,0,tx,ty,0);aoe(m.rx,m.ry,80,mm=>pd(mm,150+30*l),80);if(me._wh){me.at=0;me.pend=''}break;
  case'epo':buffMe('epo',1,(30+10*l)*1000);pushFx('b_epo',me.x,me.y,0,0,0);break;
  case'bst':{const d=Math.round(pd(m,700+60*l)*(me._wh?1.3:1));pushFx('bst',me.x,me.y-28,tx,ty,d);dealt(m,d);break}
  case'raid':if(!me._wh){toast('จู่โจมเงา ต้องใช้ตอนซ่อนตัว');break}pushFx('raid',me.x,me.y,0,0,0);aoe(me.x,me.y,140,mm=>pd(mm,300+40*l),200);break;
  case'cxi':{let d=0;for(let i=0;i<7;i++)d+=pd(m,(900+120*l)/7);pushFx('cxi',me.x,me.y-28,tx,ty,d);dealt(m,d);break}
  case'rct':pushFx('rct',me.x,me.y,0,0,0);aoe(me.x,me.y,150,mm=>pd(mm,300+50*l));break;
  case'dil':{const a=Math.atan2(me.y-m.ry,me.x-m.rx),nx=cl(m.rx-Math.cos(a)*50,40,WS-40),ny=cl(m.ry-Math.sin(a)*30,40,WS-40);pushFx('dil',me.x,me.y,nx,ny,0);me.x=nx;me.y=ny;me.tx=nx;me.ty=ny;cam.x=nx;cam.y=ny-26;me.f=m.rx<me.x?-1:1;const d=pd(m,400+50*l);pushFx('n',0,0,m.rx,m.ry-T.r,d,30);dealt(m,d);break}
  case'tsh':{let d=0;for(let i=0;i<3;i++)d+=pd(m,(900+120*l)/3);pushFx('tsh',me.x,me.y-28,tx,ty,d);dealt(m,d);break}
  case'fmn':pushFx('fmn',0,0,m.rx,m.ry,0);aoe(m.rx,m.ry,120,mm=>pd(mm,350+50*l),320);break;
  case'resu':{let hit=0;for(const[k,o]of others){const p=o.p;if(!p.dead||dist(+p.x,+p.y,me.x,me.y)>320)continue;Q(sups,[++ss,k.slice(0,6),'res',[10,30,50,80][l-1],0],12);pushFx('resu',o.rx,o.ry,0,0,0);hit++}if(!hit)toast('ไม่มีเพื่อนที่หมดสติอยู่ใกล้ ๆ');break}}}
/* sanctuary zones placed by me: heal everyone of my party standing inside, burn undead */
const zones=[];
function zoneTick(t){for(let i=zones.length-1;i>=0;i--){const z=zones[i];if(t>z.end){zones.splice(i,1);continue}if(t<z.next)continue;z.next=t+1000;
 if(me&&!me.dead&&dist(me.x,me.y,z.x,z.y)<120){me.hp=Math.min(der(me).mhp,me.hp+z.amt);num(me.x,me.y-38,'+'+z.amt,'#6dff8a',.9,0,{hl:1})}
 for(const[k,o]of others){const p=o.p;if(!p.dead&&!inArena(o.rx,o.ry)&&dist(+p.x,+p.y,z.x,z.y)<120)Q(sups,[++ss,k.slice(0,6),'heal',z.amt,0],12)}
 aoe(z.x,z.y,120,mm=>MT[mm.t].el==='u'?Math.floor(z.amt/2):0)}}
const castK=D=>Math.max(0,1-D.s.dex/150)*(1-(D.eb&&D.eb.cst||0)/100)*(D.x9&&D.x9.dex?.9:1);
function skReq(id){if(id==='jyb'||id==='jyd'||id==='jyp'||id==='jmf'||id==='jmd'||id==='jmu')return jyReq(id);const D=der(me);if((id==='snb'||id==='grm')&&D.wt!=='katar'){toast(`${SKL[id].n} ต้องใช้คาทาร์`);return false}if(id==='raid'&&!(me.hid>now())){toast('จู่โจมเงา ต้องใช้ตอนซ่อนตัว');return false}if(id==='mam'&&me.z<100*L(me,'mam')){toast('เงินไม่พอใช้ ทุบถุงทอง');return false}return true}
const GAOE={fball:{r:95,c:'#ff9a4a'},ts:{r:120,c:'#ffe066'},sg:{r:160,c:'#9fe4ff',big:1},ms:{r:130,c:'#ff7a3a',big:1},lov:{r:150,c:'#ffe066',big:1},crk:{r:170,c:'#ff6a3a',big:1},sxp:{r:80,c:'#c58af0',big:1},magnus:{r:110,c:'#fff0a0'}};
const GZ=[];
function aoeSpot(id){const s=SKL[id],R=GAOE[id].r,rng=s.rng||330,tg=me.at?mobs.get(me.at):null;let best=null,bs=0;const ms=[...mobs.values()].filter(m=>!m.dying&&dist(m.rx,m.ry,me.x,me.y)<rng+R);
 for(const c of ms){if(dist(c.rx,c.ry,me.x,me.y)>rng)continue;let n=0;for(const m of ms)if(dist(m.rx,m.ry,c.rx,c.ry)<=R+MT[m.t].r*.5)n+=MT[m.t].boss?2:1;if(tg&&dist(tg.rx,tg.ry,c.rx,c.ry)<=R)n+=.5;if(n>bs){bs=n;best=c}}
 if(!best)return null;let sx=0,sy=0,k=0;for(const m of ms)if(dist(m.rx,m.ry,best.rx,best.ry)<=R){sx+=m.rx;sy+=m.ry;k++}let x=sx/k,y=sy/k;if(dist(x,y,me.x,me.y)>rng){x=best.rx;y=best.ry}let n=0;for(const m of ms)if(dist(m.rx,m.ry,x,y)<=R+MT[m.t].r*.5)n++;return{x,y,n}}
function begin(id,m,pt){const s=SKL[id],l=L(me,id),t=now();me.h3=null;me._wh=me.hid>t;if(id!=='grm'&&id!=='hide')me.hid=0;me.sp-=SV(s.sp,l);const LF=limFlow(id);me.acd=t+Math.round(fkAcd(id)*LF[1]*(1-.01*skmN(id)));if(GAOE[id]&&!pt&&m)pt={x:m.rx,y:m.ry};if(pt)me.f=pt.x<me.x?-1:1;const ct=Math.round(fkCast(id,l)*castK(der(me))*LF[0]);
 if(ct>0){me.cast={id,mid:m?m.id:0,t0:t,end:t+ct};if(pt&&GAOE[id]){me.cast.gx=pt.x;me.cast.gy=pt.y}sfx('cast')}else if(pt&&GAOE[id])execG(id,pt.x,pt.y,l);else exec(id,m,l)}
function castAt(id,x,y){if(!me||me.dead||!GAOE[id])return;const s=SKL[id],l=L(me,id),t=now();if(!l||me.cast||overW())return;if(stunned(t)){toast('ขยับไม่ได้!');return}if(me.sp<SV(s.sp,l)){toast('SP ไม่พอ — นั่งพักหรือกินยาฟ้า');return}if(!skReq(id))return;if(t<me.acd)return;
 const r=s.rng||330,d=dist(x,y,me.x,me.y);if(d>r){x=me.x+(x-me.x)*r/d;y=me.y+(y-me.y)*r/d}me.melee=0;me.pend='';me.sit=false;me.tx=me.x;me.ty=me.y;begin(id,null,{x,y})}
function gzAdd(id,x,y,waves,dur){GZ.push({id,x,y,r:GAOE[id].r,t0:now(),dur,k:CPK,w:waves.map(([at,fn])=>({at:now()+at,fn,done:0}))})}
function gzTick(t){for(let i=GZ.length-1;i>=0;i--){const z=GZ[i];for(const w of z.w)if(!w.done&&t>=w.at){w.done=1;const o=CPK;CPK=z.k||1;try{w.fn()}catch(e){}CPK=o}if(t>z.t0+z.dur&&z.w.every(w=>w.done))GZ.splice(i,1)}}
function execG(id,x,y,l){CPK=(me&&me.cp===id&&COPY3.includes(id)&&!(me.sk&&me.sk[id])?.7:1)*skmK(id);try{return execG0(id,x,y,l)}finally{CPK=1}}
function execG0(id,x,y,l){const t=now();me.atkA=t;me.f=x<me.x?-1:1;const cap=GAOE[id].big?20:12;
 switch(id){
  case'fball':pushFx('fball',me.x,me.y-30,x,y,0);aoe(x,y,95,mm=>md(mm,100+15*l,'f'),320);break;
  case'ts':pushFx('ts',0,0,x,y,0,l);gzAdd(id,x,y,Array.from({length:l},(_,i)=>[i*150,()=>aoe(x,y,120,mm=>md(mm,80,'a'),0)]),l*150+200);break;
  case'sg':{const P=(30+3*l)/100,pw=1-Math.pow(1-P,1/3);gzAdd(id,x,y,[0,700,1400].map(at=>[at,()=>{pushFx('sg',0,0,x,y,0);aoe(x,y,160,mm=>md(mm,100+40*l,'w'),300,mm=>R()<pw?[1,3000+300*l]:null,cap)}]),2000);break}
  case'ms':{const n=Math.ceil(l/2)+1;gzAdd(id,x,y,Array.from({length:n},(_,i)=>{const a=R()*6.283,rr=R()*70,px=x+Math.cos(a)*rr,py=y+Math.sin(a)*rr*.6;return[i*320,()=>{pushFx('ms',0,0,px,py,0,1);aoe(px,py,105,mm=>md(mm,150,'f'),650,0,cap)}]}),n*320+700);break}
  case'lov':pushFx('lov',0,0,x,y,0);gzAdd(id,x,y,[0,580,910,1240].map((at,i)=>[at,()=>aoe(x,y,150,mm=>md(mm,100+30*l,'a'),i?0:250,0,cap)]),1600);break;
  case'crk':pushFx('crk',0,0,x,y,0,3);aoe(x,y,170,mm=>md(mm,300+50*l,'f'),700,0,cap);break;
  case'sxp':pushFx('sxp',0,0,x,y,0);aoe(x,y,80,mm=>md(mm,260+34*l),200,0,cap);break;
  case'magnus':pushFx('magnus',0,0,x,y,0);gzAdd(id,x,y,[0,600,950].map(at=>[at,()=>aoe(x,y,110,mm=>md(mm,100+30*l,'h'),at?0:250)]),1300);break}
 try{if(!localStorage.getItem('lumina-aimtip')){localStorage.setItem('lumina-aimtip','1');setTimeout(()=>toast('เคล็ดลับ: กดปุ่มเวทวงกว้างค้างแล้วลากขึ้น เพื่อเล็งจุดเอง'),900)}}catch(e){}}
let AIM=null;
function gRing(x,y,r,col,fillA,dash,lw,t){g.save();g.translate(x,y);g.scale(1,.42);g.beginPath();g.arc(0,0,r,0,7);if(fillA){g.globalAlpha=fillA;g.fillStyle=col;g.fill();g.globalAlpha=1}if(dash){g.setLineDash(dash);g.lineDashOffset=-(t||0)/40}g.lineWidth=lw||2.5;g.strokeStyle=col;g.stroke();g.setLineDash([]);g.restore()}
function drawGround(t){
 scnTufts(t);
 if(me&&me.cast&&me.cast.gx!=null&&GAOE[me.cast.id]){const c=me.cast,A=GAOE[c.id],p=cl((t-c.t0)/(c.end-c.t0),0,1);gRing(c.gx,c.gy,A.r,A.c,.1+.18*p,[10,7],3,t);gRing(c.gx,c.gy,A.r*p,A.c,.12,null,1.5);label(`${SKL[c.id].n} · ${Math.max(0,(c.end-t)/1000).toFixed(1)} วิ`,c.gx,c.gy+A.r*.42+14,'#dff4ff',11)}
 for(const z of GZ){const A=GAOE[z.id],k=1-cl((t-z.t0)/z.dur,0,1);gRing(z.x,z.y,z.r,A.c,.1+.14*k,null,2.5);if(z.id==='sg'){g.save();g.translate(z.x,z.y-18);g.scale(1,.42);g.strokeStyle='rgba(200,240,255,.6)';g.lineWidth=4;for(let j=0;j<3;j++){g.beginPath();g.arc(0,0,z.r*(.8-j*.22),t/260+j*2,t/260+j*2+3.4);g.stroke()}g.restore()}}
 const vis=(x,y)=>Math.abs(x-cam.x)<W/Z/2+220&&Math.abs(y-cam.y)<H/Z/2+220;for(const o of others.values()){const p=o.p;if(Array.isArray(p.cg)&&GAOE[p.cg[0]]&&vis(p.cg[1],p.cg[2]))gRing(p.cg[1],p.cg[2],GAOE[p.cg[0]].r,GAOE[p.cg[0]].c,.12,[10,7],2.5,t);if(Array.isArray(p.gz))for(const z of p.gz)if(Array.isArray(z)&&GAOE[z[0]]&&vis(z[1],z[2]))gRing(z[1],z[2],GAOE[z[0]].r,GAOE[z[0]].c,.15,null,2.5)}
 if(AIM&&me){const s=SKL[AIM.id],A=GAOE[AIM.id];gRing(me.x,me.y,s.rng||330,'rgba(255,255,255,.8)',.05,[6,8],4,t);gRing(me.x,me.y,s.rng||330,'rgba(30,50,90,.55)',0,[6,8],1.6,t);if(AIM.x!=null){const col=AIM.cancel?'#ff6a6a':'#ffd27a';gRing(AIM.x,AIM.y,A.r,col,.16,null,3);g.strokeStyle=col;g.lineWidth=2;g.beginPath();g.moveTo(AIM.x-10,AIM.y);g.lineTo(AIM.x+10,AIM.y);g.moveTo(AIM.x,AIM.y-6);g.lineTo(AIM.x,AIM.y+6);g.stroke();label(AIM.cancel?'ปล่อยที่ปุ่ม = ยกเลิก':`ปล่อยนิ้ว = ร่าย ${s.n}`,AIM.x,AIM.y-A.r*.42-12,AIM.cancel?'#ffb0b0':'#ffe2a8',11)}}}
function aimMove(e){if(!AIM||!me)return;const bar=$('#bar').getBoundingClientRect();AIM.cancel=FAN.on?Math.hypot(e.clientX-AIM.ox,e.clientY-AIM.oy)<30:e.clientY>bar.top-6;const p=toWorld(e),r=SKL[AIM.id].rng||330,d=dist(p.x,p.y,me.x,me.y);AIM.x=d>r?me.x+(p.x-me.x)*r/d:p.x;AIM.y=d>r?me.y+(p.y-me.y)*r/d:p.y}
addEventListener('pointermove',e=>{if(AIM){e.preventDefault();aimMove(e)}},{capture:true,passive:false});
addEventListener('pointerup',e=>{if(!AIM)return;const a=AIM;AIM=null;barSup=now()+500;e.stopImmediatePropagation();if(!a.cancel&&a.x!=null)castAt(a.id,a.x,a.y)},true);
addEventListener('pointercancel',()=>{AIM=null},true);
function overW(){if(weight(me)<der(me).maxw*.9)return false;if(now()>me.wwarn){toast('น้ำหนักเกิน 90% — โจมตีและใช้สกิลไม่ได้');me.wwarn=now()+3000}return true}
const isCaster=()=>!!me&&baseOf(me.c)==='mg';
function mainSpell(){if(!isCaster())return '';if(me.ms&&L(me,me.ms)&&SKL[me.ms]&&SKL[me.ms].tg==='mob')return me.ms;const c=['crk','sxp','jt','lov','sg','ms','fb','cb','lb','nb','fball','ts'].filter(id=>L(me,id)).sort((a,b)=>L(me,b)-L(me,a))[0];return c||''}
function cycleTarget(){if(!me||me.dead)return;const c=[...mobs.values()].filter(m=>dist(m.rx,m.ry,me.x,me.y)<460).sort((a,b)=>dist(a.rx,a.ry,me.x,me.y)-dist(b.rx,b.ry,me.x,me.y));
 if(!c.length){toast('ไม่มีมอนสเตอร์ใกล้ ๆ');return}const i=c.findIndex(m=>m.id===me.at),n=c[(i+1)%c.length];const auto=me.at&&!me.lk&&!isCaster();me.at=n.id;me.pend='';me.lk=auto?0:1;me.f=n.rx<me.x?-1:1;hudT=0;
 addFx('ring',n.rx,n.ry,0,0,350,{r:MT[n.t].r+14,c:'#ff6a6a'});sfx('ui',.5)}
function meleeOn(){if(!me||me.dead||!isCaster())return;if(me.melee){me.melee=0;hudT=0;return}let m=me.at?mobs.get(me.at):null;if(!m){m=nearestMob(320);if(!m){toast('ไม่มีมอนสเตอร์ใกล้ ๆ');return}me.at=m.id}me.pend='';me.npc=null;me.pick=0;me.melee=1;me.lk=0;hudT=0}
function useSk(id){if(!me||me.dead)return;if(me.lfk){toast('ขณะขับจักรกล ใช้ปุ่มสกิลจักรกลด้านล่าง');return}if(CMB&&!CMBin)cbStop('');if(me.wsD){toast('กำลังชักอาวุธ…');return}if(stunned(now())){toast('ขยับไม่ได้!');return}me.melee=0;const s=SKL[id],l=L(me,id);if(!s||!l||s.pas)return;const t=now();
 if(me.cast||overW())return;if(me.sp<SV(s.sp,l)){toast('SP ไม่พอ — นั่งพักหรือกินยาฟ้า');return}if(!skReq(id))return;
 if(id==='heal'){const m=me.at?mobs.get(me.at):null;if(m&&MT[m.t].el==='u'&&dist(me.x,me.y,m.rx,m.ry)<s.rng){if(t<me.acd)return;me.sit=false;begin(id,m);return}}
 if(GAOE[id]){if(t<me.acd)return;const p=aoeSpot(id);if(p){me.sit=false;me.pend='';me.melee=0;begin(id,null,p);return}}
 if(s.tg==='mob'){let m=me.at?mobs.get(me.at):null;if(!m){m=nearestMob(450);if(!m){toast('ไม่มีมอนสเตอร์ใกล้ ๆ');return}me.at=m.id}me.pend=id;me.npc=null;me.sit=false;return}
 if(t<me.acd)return;me.sit=false;begin(id,null)}
function teleport(x,y){const ox=me.x,oy=me.y;addFx('ring',ox,oy,0,0,500,{r:50,c:'#8fd3ff'});me.x=x;me.y=y;me.tx=x;me.ty=y;me.at=0;me.pend='';me.pick=0;me.npc=null;me.cast=null;cam.x=x;cam.y=y-26;pushFx('warp',x,y,0,0,0)}
function useItem(id){if(!me||me.dead||now()<me.potCd)return;if(me.lfk){toast('ใช้ไอเทมไม่ได้ขณะขับจักรกล');return}if(stunned(now())){toast('ขยับไม่ได้!');return}const I=IT[id];if(!I||I.k!=='use')return;const x=me.inv.find(y=>y.id===id);if(!x){toast(`${I.n}หมด — ซื้อได้ที่ร้านยาในเมือง · กดค้างแล้วลากออกนอกแถบเพื่อเอาออกจากช่องลัด`);return}
 const D=der(me);me.potCd=now()+350;if(I.mp){mpAsk(id);return}if(id==='uegg'){uEgg(x);return}if(id==='lcore'){const S=lfS();if(S.c>=LF_MAXC){toast('แกนจันทราเต็มแล้ว (สูงสุด 3)');return}S.c=Math.min(LF_MAXC,S.c+1);delItem(x,1);sfx('equip');toast('🌙 แกนจันทรา +1');save();return}if(id==='nyfw'||id==='nyexp'){nyUse(x,id);return}
 if(id!=='fly'&&id!=='bfly')sfx('potion');
 if(id==='green'){if(me.sts)me.sts.psn=0;num(me.x,me.y-60,'หายพิษ','#8dff6a')}else if(id==='red'||id==='orange'){const a=Math.round((id==='red'?60:180)*(1+D.s.vit*.02));me.hp=Math.min(D.mhp,me.hp+a);num(me.x,me.y-60,'+'+a,'#6dff8a')}
 else if(id==='blue'){me.sp=Math.min(D.msp,me.sp+60);num(me.x,me.y-60,'+60 SP','#8cc0ff')}
 else if(id==='hwater'){me.sp=Math.min(D.msp,me.sp+80);if(me.sts)me.sts.psn=0;num(me.x,me.y-60,'+80 SP','#bfe9ff')}
 else if(id==='fly'){if(!BANDS.length){toast('ใช้ขนนกวาร์ปที่นี่ไม่ได้');return}const s=pickSpawn(R()*3|0,null);teleport(s.x,s.y)}
 else if(id==='gbox')openGift();
 else if(id==='xcane'){const h=Math.round(D.mhp*.15),p=Math.round(D.msp*.15);me.hp=Math.min(D.mhp,me.hp+h);me.sp=Math.min(D.msp,me.sp+p);num(me.x,me.y-60,'+'+h,'#6dff8a')}
 else if(id==='xgift_r'||id==='xgift_b'||id==='xgift_g')xmOpen(id);
 else if(id==='lure'){if(!petLure())return}
 else if(id==='wbox')openWBox();
 else if(id==='mwbloom'){if(!mwUseBloom())return}
 else if(id==='pfood'){if(!petFeed())return}
 else if(id==='dbranch'||id==='bbranch'){if(!smnUse(id))return}
 else if(id==='bfly'){const A=MAPS.field.arrive;if(MAP.id!=='field')warp('field',A.x+R()*60-30,A.y);else teleport(A.x+R()*60-30,A.y)}
 delItem(x,1);save()}
function toggleSit(){if(!me||me.dead)return;if(me.c==='nv'&&L(me,'basic')<3){toast('ต้องมี ทักษะพื้นฐาน Lv3 ถึงจะนั่งได้');return}me.sit=!me.sit;me.at=0;me.pend='';me.tx=me.x;me.ty=me.y}
const STN={stun:'มึน',psn:'ติดพิษ',frz:'แช่แข็ง'};
const stunned=t=>!!me&&me.sts&&((me.sts.stun||0)>t||(me.sts.frz||0)>t);
function applySts(T){const a=T.sa;if(!a||!me||me.dead||(me.gm&&me.god))return;const D=der(me),res=a[0]==='frz'?D.s.int:D.s.vit,ch=a[1]*Math.max(.05,1-(res+D.s.luk/5)/120)*(1-Math.min(100,(D.eb['res_'+a[0]]||0)+(D.x9.vit&&a[0]!=='frz'?20:0))/100);if(R()*100>=ch)return;
 me.sts=me.sts||{};const t=now(),dur={stun:2000,psn:8000,frz:3000}[a[0]];if((me.sts[a[0]]||0)>t)return;me.sts[a[0]]=t+dur;if(a[0]!=='psn'){me.cast=null;me.pend='';me.sit=false}
 addFx('txt',me.x,me.y-95,0,0,1400,{s:STN[a[0]]+'!',c:a[0]==='psn'?'#8dff6a':a[0]==='frz'?'#a8ecff':'#ffe14a'});sfx(a[0]==='frz'?'ice':'hurt',.7)}
function stsTick(t,dt){if(!me||!me.sts||me.dead)return;if((me.sts.psn||0)>t){me.psA=(me.psA||0)+dt;if(me.psA>=1){me.psA-=1;const D=der(me),d=Math.max(1,Math.round(D.mhp*.015));if(me.hp>1){me.hp=Math.max(1,me.hp-d);num(me.x,me.y-50,d,'#8dff6a',.85)}}}}
function mobHitP(T,D){let n=0;for(const mm of mobs.values())if(mm.tg===my6()&&dist(mm.rx,mm.ry,me.x,me.y)<MT[mm.t].r+70)n++;const fl=D.flee*Math.max(.3,1-.1*Math.max(0,n-2));return cl(80+T.lv*1.5+(T.boss?25:0)-fl,T.boss?30:10,95)}
function mobHitMe(m,T){const D=der(me);m.atkA=now();try{rtHit(m)}catch(e){}if(T.mg){addFx('fire',m.rx,m.ry-(T.h||36)*.6,me.x,me.y-30,260,{c:T.mg.c});sfxAt('cast',m.rx,m.ry,.5);setTimeout(()=>{if(!me||me.dead)return;const D2=der(me);hurtMe(Math.max(1,Math.round(T.atk*T.mg.m*(.9+R()*.2))-D2.mdef),T,m);if(me.hp>0)applySts(T)},260);return}if(R()*100<D.pdg){limDodge();num(me.x,me.y-50,'Lucky!','#ffe14a',.95);sfx('miss',.6);return}if(!T.mg&&T.cr&&R()*100<T.cr-D.s.luk/5){hurtMe(Math.max(1,Math.round(T.atk*1.5*(.9+R()*.2))),T,m,1);if(me.hp>0)applySts(T);return}if(R()*100>mobHitP(T,D)){limDodge();num(me.x,me.y-50,'Miss','#8fd3ff',.85);sfx('miss',.6);return}
 hurtMe(Math.max(1,Math.round(T.atk*(m&&m.ex?1.35:1)*(.85+R()*.3))-D.def),T,m);if(me.hp>0)applySts(T)}
function hurtMe(d,T,m,cr){if(s3Safe())return;const D=der(me);if(me.gm&&me.god){num(me.x,me.y-50,'0','#ffb0b0',.8);return}if(me.lfk){lfHurt(d);return}if(me.lfInv>now()){num(me.x,me.y-50,'อมตะ','#cfe0ff',.9);return}{const jg=jyGuard(T,m);if(jg){num(me.x,me.y-50,jg,'#9fe6ff',.95);sfx(jg==='ปัด!'?'block':'miss',.6);return}}{const z=tpHurt(d);if(z<0){num(me.x,me.y-50,z===-2?'อมตะ':'Block',z===-2?'#cfe0ff':'#ffe08a',.9);sfx('block',.6);return}d=z}me.huT=now();try{rtHit(m)}catch(e){}{const rd=Math.min(80,(D.eb['dr_'+T.rc]||0)+(D.eb['de_'+T.el]||0)+(D.eb.ludr||0)+ncGuard());if(rd)d=Math.max(1,Math.round(d*(1-rd/100)))}d=limGuard(D,d);if(!d){num(me.x,me.y-50,'Block','#ffc2dc',.9);sfx('block',.6);return}{const k=me.buffs.kyrie;if(k&&k.until>now()&&k.v>0){const ab=Math.min(k.v,d);k.v-=ab;d-=ab;if(k.v<=0)delete me.buffs.kyrie;if(!d){num(me.x,me.y-50,'Block','#bfe8ff',.9);sfx('block',.6);return}}}me.hp-=d;me.sit=false;if(T&&T.spd)spDrain(T,m);msGuard(D);if(me.hp>0&&D.eb.lubl&&me.hp<D.mhp*.25&&!(me.luT>now()))luBless(D);if(me.hp>0&&D.eb.ucl&&me.hp<D.mhp*.25&&!(me.uclT>now())){me.uclT=now()+90000;me.hid=now()+3000;addFx('txt',me.x,me.y-95,0,0,1400,{s:'ผ้าคลุมรุ้ง!',c:'#ff9ad8'});sfx('buff')}if(cr){num(me.x,me.y-58,'คริ! '+d,'#ff9a2a',1.35);shake=Math.max(shake,6)}else num(me.x,me.y-50,d,'#ff5d5d',1.05);sfx(cr?'crit':'hurt');if(T.boss||d>D.mhp*.12){shake=Math.max(shake,T.boss?9:5);feelBuzz(30)}if(me.hp<=0&&!lnSave(D))die();else cardHurt()}
/* boss telegraphs: host decides where, everyone sees the warning circle and takes their own damage */
const bev=[],lev=[],seenEv=new Set();let bevSeq=0;
function bossEvent(k,x,y,r,delay,bt,a,L,mid,tg){const e=[++bevSeq,k,x|0,y|0,r|0,delay|0,bt,Math.round((a||0)*1000),L|0,mid|0,String(tg||'').slice(0,6)];bev.push({e,t:now()});if(bev.length>8)bev.shift();addEv(myPeer,e)}
function addEv(src,e){const key=src+':'+e[0];if(seenEv.has(key)||!MT[e[6]])return;seenEv.add(key);if(bCtl(e))return;const t=now();lev.push({k:String(e[1]),x:+e[2],y:+e[3],r:cl(+e[4],20,400),start:t,at:t+cl(+e[5],0,4000),bt:e[6],done:0,a:(+e[7]||0)/1000,L:cl(+e[8]||0,0,900),mid:+e[9]||0});if(BZK[e[1]])bWarnStart(lev[lev.length-1])}
function evTick(t){for(let i=lev.length-1;i>=0;i--){const v=lev[i];if(!v.done&&t>=v.at&&BZK[v.k]){v.done=1;bFire(v,t)}else if(!v.done&&t>=v.at){v.done=1;const fi=MT[v.bt]&&MT[v.bt].el==='f';addFx('ring',v.x,v.y,0,0,600,{r:v.r,c:fi?'#ffb070':'#dff6ff'});for(let j=0;j<(v.k==='nova'?16:7);j++)addFx('bolt',v.x+(R()-.5)*v.r*1.6,v.y+(R()-.5)*v.r*.7,0,0,260,{t0:t+j*25,c:fi?'#ffd27a':'#e8fbff'});sfxAt(fi?'fire':'ice',v.x,v.y,1);
  if(me&&!me.dead&&dist(me.x,me.y,v.x,v.y)<v.r){const T=MT[v.bt],D=der(me);shake=Math.max(shake,8);hurtMe(Math.max(1,Math.round(T.atk*(v.k==='nova'?2.1:1.55)*(.9+R()*.2))-D.mdef),T,null);if(me.hp>0&&v.k==='nova')applySts(T)}}
  if(t>v.at+700)lev.splice(i,1)}}

function updMe(dt){if(me&&!me.dead){joyTick();if(etHas('half')&&me._lh!=null&&me.hp>me._lh)me.hp=me._lh+Math.ceil((me.hp-me._lh)/2);me._lh=me.hp}if(me.vd){if(!inTown(me.x,me.y)||me.dead)vendClose('ปิดร้านแล้ว');else{me.tx=me.x;me.ty=me.y;me.at=0;me.sit=true;me.pend='';me.pick=0}}const t=now(),D=der(me),rf=me.sit?3:1;astTick(t,D);if(me.gm){if(me.isp)me.sp=D.msp;if(me.god&&!me.dead)me.hp=D.mhp}
 stsTick(t,dt);const wr=weight(me)/D.maxw;if(!me.dead&&wr<.5){if(!(me.sts&&(me.sts.psn||0)>t))me.hp=Math.min(D.mhp,me.hp+(D.mhp*.004+D.s.vit*.05+L(me,'hpr')*.6)*rf*dt);me.sp=Math.min(D.msp,me.sp+(D.msp*.006+D.s.int*.04+L(me,'spr')*.35)*rf*dt*(D.x9.int?1.2:1))}
  if(MAP&&MAP.fonts&&!me.dead)for(const f of MAP.fonts)if(dist(me.x,me.y,f.x,f.y)<85){me.sp=Math.min(D.msp,me.sp+D.msp*.03*dt);me.hp=Math.min(D.mhp,me.hp+D.mhp*.01*dt);break}
  bfgRegen(D,dt);petSkTick(D);if(MAP.peak)pkClamp();else if(MAP.id==='forest')hcClamp();try{ahTick(dt)}catch(e){}try{jyTick(t)}catch(e){}
 if(me.dead)return;
 if(stunned(t)){me.tx=me.x;me.ty=me.y;me.mv=false;return}
 const kx=(keys.has('d')||keys.has('arrowright')?1:0)-(keys.has('a')||keys.has('arrowleft')?1:0),ky=(keys.has('s')||keys.has('arrowdown')?1:0)-(keys.has('w')||keys.has('arrowup')?1:0);
 if((kx||ky)&&!me.cast){me.tx=me.x+kx*40;me.ty=me.y+ky*40;if(me.at){me.lk=1;me.melee=0}me.pend='';me.npc=null;me.pick=0}
 let m=me.at?mobs.get(me.at):null;if(m&&dist(me.x,me.y,m.rx,m.ry)>720){m=null;if(me.lk||!me.pend)toast('เป้าอยู่ไกลเกินไป ปลดล็อกแล้ว')}if(me.at&&!m){me.at=0;me.pend='';me.melee=0;me.lk=0}if(!me.at){me.melee=0;me.lk=0}if(me.rt){rtUpd();if(me.at&&!m)m=mobs.get(me.at)||null}
 if(m&&!me.cast&&!(me.lk&&!me.pend)){const T=MT[m.t],ps=me.pend?SKL[me.pend]:null,rng=(ps&&ps.rng?ps.rng:D.rng)+T.r,d=dist(me.x,me.y,m.rx,m.ry);
  if(isCaster()&&!me.pend&&!me.melee&&me.ast&&me.ast.rc&&t>=me.acd){const ms=mainSpell();if(ms){if(me.sp>=SV(SKL[ms].sp,L(me,ms)))me.pend=ms;else if(t>(me.rcW||0)){me.rcW=t+8000;toast('SP ไม่พอร่ายต่อ — นั่งพักหรือกินยาฟ้า')}}}
  if(isCaster()&&!me.pend&&!me.melee){if(!me.mvCmd){me.tx=me.x;me.ty=me.y}me.f=m.rx<me.x?-1:1}
  else if(d>rng){if(!(JS&&JS.on)){me.tx=m.rx;me.ty=m.ry}}else{me.tx=me.x;me.ty=me.y;me.f=m.rx<me.x?-1:1;
   if(me.pend){if(t>=me.acd){const id=me.pend;me.pend='';if(me.sp>=SV(SKL[id].sp,L(me,id))){if(skReq(id))begin(id,m)}else toast('SP ไม่พอ')}}
   else if(t>=me.na&&t>=me.acd&&!overW()){basic(m);me.na=t+D.delay}}}
 if(me.pick){const it=gi.find(q=>q.k===me.pick);if(!it){me.pick=0;if(me.sweep)sweepNext()}else if(dist(me.x,me.y,it.x,it.y)<28){me.pick=0;me.tx=me.x;me.ty=me.y;if(!pickUp(it))(me.lsk||(me.lsk=new Set())).add(it.k);if(me.sweep)sweepNext()}else{me.tx=it.x;me.ty=it.y}}else if(me.sweep)me.sweep=0;
 if(me.npc){const n=me.npc;if(n===TPST?stNear():dist(me.x,me.y,n.x,n.y)<70){me.tx=me.x;me.ty=me.y;me.npc=null;DG.o=performance.now();openNpc(n)}else{me.tx=n.x;me.ty=n.y+20}}
 if(me.cast&&t>=me.cast.end){const c=me.cast,s=SKL[c.id],mm=c.mid?mobs.get(c.mid):null;me.cast=null;if(c.gx!=null)execG(c.id,c.gx,c.gy,L(me,c.id));else if(s.tg!=='mob'||mm)exec(c.id,mm,L(me,c.id))}
 gzTick(t);
 if(typeof me.wk!=='number'||!isFinite(me.wk)){if(me.wk&&typeof me.wk==='object'&&!me.wkq)me.wkq=me.wk;me.wk=0}const dx=me.tx-me.x,dy=me.ty-me.y,dd=Math.hypot(dx,dy);me.mv=dd>2&&!me.cast;
 if(me.mv){const s=Math.min(dd,165*dt*(1+(((me._eb||{}).mvs||0)+(me.st&&me.st.agi>=99?5:0)+brdWalk(t))/100)*(me.slowU>t?.55:1)*(me.ahSpd>t?me.ahSpk||1.4:1)*(me.ahShk>t?.8:1));me.x+=dx/dd*s;me.y+=dy/dd*s;if(Math.abs(dx)>1)me.f=dx<0?-1:1;me.sit=false;me.wk+=dt*13}else me.wk+=dt*3;
 me.x=cl(me.x,30,WS-30);me.y=cl(me.y,30,WS-30);
 stBlock(dt);if(TOWN&&MAP.id!=='field'&&dist(me.x,me.y,TOWN.x,TOWN.y)<FOUNT+12){const a=Math.atan2(me.y-TOWN.y,me.x-TOWN.x)||0;me.x=TOWN.x+Math.cos(a)*(FOUNT+12);me.y=TOWN.y+Math.sin(a)*(FOUNT+12)}
 if(!warping){let near=99999,hit=null;for(const p of MAP.portals){const d=dist(me.x,me.y,p.x,p.y);if(d<near){near=d;hit=p}}if(me.plock){if(near>90)me.plock=0}else if(hit&&near<38){if(hit.to==='arena'&&me.lv<PVLV){me.plock=1;toast(`ลานประลองต้อง Base Lv ${PVLV} ขึ้นไป`)}else{warp(hit.to,hit.ax,hit.ay);return}}}
 if(!$('#dlg').hidden&&dlgNpc&&dist(me.x,me.y,dlgNpc.x,dlgNpc.y)>160)closeDlg();
 if(!inTown(me.x,me.y))for(const mm of mobs.values()){if(mm.tg!==my6()||mm.st===1||bNoAtk(mm))continue;const T=MT[mm.t];if(dist(mm.rx,mm.ry,me.x,me.y)>(T.mg?T.mg.r:T.r+44)){mm.cd=Math.min(mm.cd,700);continue}
  mm.cd+=dt*1000;if(mm.cd>=(T.boss?1500:T.mg?1900:1300)){mm.cd=0;mobHitMe(mm,T);if(me.dead)break}}}

