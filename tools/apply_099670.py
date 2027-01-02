import re,json,subprocess,sys
P='/home/claude/src/proj/';S=P+'src/js/'
def ed(f,L,d=S):
    t=open(d+f,encoding='utf8',newline='').read()
    for a,b in L:assert t.count(a)==1,(f,t.count(a),a[:90]);t=t.replace(a,b)
    open(d+f,'w',encoding='utf8',newline='').write(t)
# ---- rules: three new places, nothing else changes
p=P+'online/database.rules.json';J=json.load(open(p,encoding='utf8'));R=J['rules'];assert 'rep' not in R
OW="auth!=null&&auth.uid===root.child('config/owner').val()";NB="(!root.child('ban').child(auth.uid).exists()||root.child('ban').child(auth.uid).val()<now)"
st=lambda a,b:{'.validate':f"newData.isString()&&newData.val().length>={a}&&newData.val().length<={b}"}
def box(has,f,ban):return{'.read':OW,'$u':{'.read':'auth!=null&&auth.uid===$u','.write':'auth!=null&&auth.uid===$u&&!newData.exists()','$i':{'.write':f"({OW}&&!newData.exists())||(auth!=null&&auth.uid===$u&&newData.exists()&&(!data.exists()||data.child('t').val()<now-86400000)"+('&&'+NB if ban else '')+")",'.validate':'$i.matches(/^[0-7]$/)&&newData.hasChildren('+json.dumps(has).replace('"',"'")+')',**f,'t':{'.validate':'newData.val()===now'},'$other':{'.validate':False}}}}
R['rep']=box(['b','n','m','w','t'],{'b':{'.validate':"newData.isString()&&newData.val().length>=1&&newData.val().length<=128&&newData.val()!==auth.uid"},'n':st(1,16),'m':st(1,16),'w':{'.validate':'newData.isNumber()&&newData.val()>=0&&newData.val()<=6&&newData.val()%1===0'},'x':st(1,100),'c':st(1,300),'mp':st(0,20)},1)
R['err']=box(['v','m','s','d','t'],{'v':st(1,12),'m':st(1,200),'s':st(1,500),'d':st(1,80),'mp':st(0,20)},0)
R['olog']={'.read':OW,'.write':OW,'.indexOn':['t'],'$i':{'.validate':"newData.hasChildren(['t','v'])",'t':{'.validate':'newData.isNumber()'},'v':st(2,3000),'$other':{'.validate':False}}}
open(p,'w',encoding='utf8').write(json.dumps(J,indent=2,ensure_ascii=False))
ed('fbshim.js',[("glog|gtake)(\\/|$)/,gp","glog|gtake|rep|err|olog)(\\/|$)/,gp")],P+'online/')
ed('fakefb.js',[("async v=>write(p,v),update:async o=>{if(!p)return navigator.locks.request('fakefb',async()=>{","async v=>write(p,v),update:async o=>{if(!p)return navigator.locks.request('fakefb',async()=>{if(window.__fb69&&/^(rep|err|olog)/m.test(Object.keys(o).join('\\n')))throw{code:'PERMISSION_DENIED'};"),("once:async ev=>{","once:async ev=>{if(window.__fb69&&/^(rep|err|olog)/.test(p))throw{code:'PERMISSION_DENIED'};")],P+'online/')
# ---- gm/state knows the new fields
ed('21_tower_daily_gm.js',[("if(v.xm==='on'||v.xm==='off')o.xm=v.xm;","if(v.xm==='on'||v.xm==='off')o.xm=v.xm;\n if(v.mt&&+v.mt.from>0&&+v.mt.until>+v.mt.from&&+v.mt.until-+v.mt.from<864e5)o.mt={from:+v.mt.from,until:+v.mt.until,msg:clip(String(v.mt.msg||''),80)};if(typeof v.mv==='string'&&/^\\d+(\\.\\d+){1,3}$/.test(v.mv))o.mv=v.mv;if(Array.isArray(v.off))o.off=v.off.filter(k=>['tr','mk','vd','gs','ch'].includes(k));")])
ed('38zn_market.js',[("me.gm?'ตัว GM ใช้ตลาดไม่ได้':'';","me.gm?'ตัว GM ใช้ตลาดไม่ได้':gmOff('mk');")])
ed('31_dialogs_quests_trade.js',[("w=o?trGm(o)||tlWhy(0,0)","w=o?trGm(o)||gmOff('tr')||tlWhy(0,0)")])
ed('38zi_delacc.js',[("await Promise.race([mkWipe(),late(20000,'net')]);","await Promise.race([mkWipe(),late(20000,'net')]);await Promise.race([rpWipe(),late(15000,'net')]);")])
# a skin put on is always seen
ed('04_inventory.js',[("me.eq[sl]=x.u;sfx('equip');","me.eq[sl]=x.u;if(sl==='skin'&&me.skh){me.skh=0;toast('เปิดแสดงสกินให้แล้ว')}sfx('equip');")])
ed('06_gm_bots.js',[("else if(a==='it'){","else if(a==='it'||a==='itw'){"),("gfGive([e]);renderBar();msg=`เสก ${gfN(e)} แล้ว`","const had=new Set(me.inv.map(x=>x.u));gfGive([e]);renderBar();msg=`เสก ${gfN(e)} เข้ากระเป๋าแล้ว`;if(a==='itw'){const y=me.inv.find(x=>x.id===id&&!had.has(x.u));if(y&&equip(y))msg=`เสก ${gfN(e)} และใส่ให้แล้ว`}")])
ed('38zzt_gmrooms.js',[
# lab: make and wear, and who can wear it
("${gxBtn('data-gma=\"it\"','เสก','gy')}</div></div>`}","${gxBtn('data-gma=\"it\"','เสก','gy')}</div>${IT[id].k==='eq'?canJob(IT[id],me.c)?gxBtn('data-gma=\"itw\"',`👕 เสกแล้วใส่เลย`,'gw1'):`<p class=\"gno\">⚠️ ${esc(CLS[me.c].n)}ใส่ไม่ได้ · ใส่ได้: ${esc(gxJobs(IT[id]))}</p>`:''}</div>`}"),
("const gxIBar=()=>{","const gxJobs=I=>[...new Set(I.jobs.split(' ').map(c=>CLS[c]?CLS[c].n:c))].slice(0,4).join(', ');\nconst gxIBar=()=>{"),
(".gmr .gg{display:flex",".gmr .gw1{background:#fff;color:#4a2a86;font-weight:600}.gmr .gno{margin:0;color:#ffe2a8;font-size:12.5px}.gmr .gg{display:flex"),
("if(a==='it')return['🗡️',`เสก","if(a==='it'||a==='itw')return['🗡️',`${a==='itw'?'เสกแล้วใส่ ':'เสก '}"),
("IT[v.gmIt]?esc(gfN(gfIt([v.gmIt,v.gmQ,v.gmR]))):'?'}`,'','it']","IT[v.gmIt]?esc(gfN(gfIt([v.gmIt,v.gmQ,v.gmR]))):'?'}`,'','it']"),
("e.a==='it'?(e.v||{}).gmIt","e.a==='it'||e.a==='itw'?(e.v||{}).gmIt"),
# owner: pages, buttons, the book
("gmTab==='tool'?gxTool():","gmTab==='tool'?gxTool():gmTab==='stop'?gxStop():gmTab==='err'?erPage():gmTab==='rep'?gxPeople():"),
("n=['pl','mod'].includes(t)","n=['pl','mod','rep'].includes(t)"),
("t==='grow'?'📈 การโต'","t==='grow'?'📈 การโต':t==='stop'?'⛔ หยุดฉุกเฉิน':t==='err'?'🐞 ปัญหาจากเครื่องผู้เล่น'"),
("if(gmTab==='mod'){if(GX.pf!=='pun')GX.pf='sus'}else if(gmTab!=='pl')GX.op='';","if(gmTab==='mod'){if(GX.pf!=='pun')GX.pf='sus'}else if(gmTab==='rep')GX.pf='rep';else if(gmTab!=='pl')GX.op='';else if(GX.pf==='rep')GX.pf='on';if(gmTab==='rep'||gmTab==='err')rpLoad();"),
("gmTab=d.gxpf==='sus'?'mod':'pl'","gmTab=d.gxpf==='sus'?'mod':d.gxpf==='rep'?'rep':'pl'"),
("['sus',`รอตรวจ ${sus.length}`],","['rep',`แจ้งเข้ามา ${rpCases().length}`],['sus',`รอตรวจ ${sus.length}`],"),
("`<div id=\"gxPl\">${L.slice","`<div id=\"gxPl\">${f==='rep'?rpPage():L.slice"),
("grow:['📈','การโต',()=>gxGo('grow')]}","grow:['📈','การโต',()=>gxGo('grow')],stop:['⛔','หยุดฉุกเฉิน',()=>gxGo('stop'),()=>(GMS.off||[]).length||mtNow()],rep:['🚩','แจ้งเข้ามา',()=>gxGo('rep')]}"),
("['say','bon','gift','boss','gi','book']","['say','bon','gift','boss','gi','stop']"),
("if(me.gi)A.push(","if(GMS.mt&&GMS.mt.until>t)A.unshift(gxRow('🔧',t<GMS.mt.from?`จะปิดปรับปรุง ${gxHM(GMS.mt.from)}`:'กำลังปิดปรับปรุง',`เปิดเอง ${gxHM(GMS.mt.until)}`,gxBtn('data-gmtab=\"stop\"','ดู','gz d')));if((GMS.off||[]).length)A.unshift(gxRow('⛔',`ปิดอยู่: ${GMS.off.map(k=>GR2F[k][1]).join(', ')}`,'ผู้เล่นใช้ไม่ได้',gxBtn('data-gmtab=\"stop\"','เปิดคืน','gz d')));if(GMS.mv)A.push(gxRow('🔒',`บังคับรุ่น ${esc(GMS.mv)} ขึ้นไป`,'',gxBtn('data-gmtab=\"stop\"','ดู','gz')));if(me.gi)A.push("),
("return(S.length?`<div class=\"ga\">","const RC=rpCases();return(RC.length?`<div class=\"ga\"><u>🚩</u><div><b>มีคนถูกแจ้ง ${RC.length} คน</b><small>${esc(String(RC[0].n))} · ${rpWT(RC[0].L[0])}</small></div>${gxBtn('data-gmtab=\"rep\"','ดูเลย','gd')}</div>`:'')+(S.length?`<div class=\"ga\">"),
("gxT('สมุดของเกม')+`<div class=\"gw\">","gxT('ดูแลเกม')+`<div class=\"gw\">${gxRow('⛔','หยุดฉุกเฉิน','ปิดเฉพาะจุด ปิดปรับปรุง บังคับรุ่น',op('stop'))}${gxRow('🐞','ปัญหาจากเครื่องผู้เล่น',rpOn()?RP.E?`${RP.E.length} รายงาน`:'กำลังโหลด…':'รอวางกฎ Firebase',op('err'))}</div>`+gxT('สมุดของเกม')+`<div class=\"gw\">"),
("n=[...SUS.values()].filter(e=>!BAN.has(e.by)).length;","n=[...SUS.values()].filter(e=>!BAN.has(e.by)).length+rpCases().length;"),
(" case'gi':return"," case'mt':return['🔧',`ปิดปรับปรุง ${gxMin((p.until-p.from)/6e4)}`,`${gxDay(p.from)} ${gxHM(p.from)} ถึง ${gxHM(p.until)}`];\n case'off':return['⛔',`ปิด${GR2F[p.k]?GR2F[p.k][1]:'?'}`,''];\n case'mv':return['🔒',`บังคับรุ่น ${esc(p.v)} ขึ้นไป`,''];\n case'gi':return"),
(" if(has('notice')&&!has('bonus')&&!has('xm'))"," if(has('mt')){if(p.mt){const e=gxO.find(e=>e.k==='mt'&&!e.x&&e.p.from===p.mt.from);if(e){e.p.until=p.mt.until;gxTch(e)}else gxOlog('mt',{...p.mt})}else gxOut(e=>e.k==='mt')}\n if(has('off')){const O=o.off||[];for(const k of p.off)if(!O.includes(k))gxOlog('off',{k});for(const k of O)if(!p.off.includes(k))gxOut(e=>e.k==='off'&&e.p.k===k)}\n if(has('mv')){gxOut(e=>e.k==='mv');if(p.mv)gxOlog('mv',{v:p.mv})}\n if(has('notice')&&!has('bonus')&&!has('xm')&&!has('mt'))"),
# every change of a line has its time, for the other devices
("if(e){e.x=Date.now();gxS(GXK.o,gxO)}return e}","if(e){e.x=Date.now();gxTch(e)}return e}\nconst gxTch=e=>{e.m=Date.now();gxS(GXK.o,gxO)};"),
("if(r&&!e.x){e.x=Date.now();gxS(GXK.o,gxO)}","if(r&&!e.x){e.x=Date.now();gxTch(e)}"),
("q.o=clip(($('#gxNt').value||'').trim(),200);gxS(GXK.o,gxO);","q.o=clip(($('#gxNt').value||'').trim(),200);gxTch(q);"),
("'เก็บ 90 วันในเครื่องนี้'" if 0 else "<p class=\"note c\">เก็บ 90 วันในเครื่องนี้</p>","<p class=\"note c\">${RP.ol===1?'เก็บ 90 วัน เห็นทุกเครื่องของคุณ':'เก็บ 90 วันในเครื่องนี้'}</p>"),
])
o=open(P+'src/order.txt').read();open(P+'src/order.txt','w').write(o.replace('js/38zzt_gmrooms.js\n','js/38zzt_gmrooms.js\njs/38zzu_gmround2.js\n'))
f='39_start_news.js';t=open(S+f,encoding='utf8').read();assert "VER='0.99669'" in t;t=t.replace("VER='0.99669'","VER='0.99670'");m=re.search(r'NEWSN=(\d+)',t);t=t.replace(m[0],f'NEWSN={int(m[1])+1}',1)
i=t.index('const NEWS=[');j=t.index('];',i);N=['🐞 ถ้าเกมขัดข้อง เครื่องจะส่งรายงานให้ทีมงานแก้ มีแค่รุ่นเกม รุ่นเครื่อง และจุดที่พัง · ใส่สกินใหม่แล้วเห็นทันทีเสมอ']
open(S+f,'w',encoding='utf8').write(t[:j]+''.join(f",'{n}'" for n in N)+t[j:])
subprocess.run([sys.executable,P+'tools/build.py'],check=True)
