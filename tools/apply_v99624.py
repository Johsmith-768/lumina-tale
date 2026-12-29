# v0.99624: bag in two tabs + locked items + build slots + several at once in the storage (src/js/31e_bag.js, new, after 31d)
import json,os,glob,re
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
def ed(f,L):
    p=D+'src/'+f;s=open(p,encoding='utf8',newline='').read()
    for a,b in L:
        assert s.count(a)==1,(f,s.count(a),a);s=s.replace(a,b)
    open(p,'w',encoding='utf8',newline='').write(s)
def cut(f,a,b):
    p=D+'src/'+f;s=open(p,encoding='utf8',newline='').read();assert s.count(a)==1,(f,a);i=s.index(a);j=s.index(b,i);open(p,'w',encoding='utf8',newline='').write(s[:i]+s[j:])
o=open(D+'src/order.txt').read();assert '31e_' not in o;open(D+'src/order.txt','w').write(o.replace('js/31d_limit.js\n','js/31d_limit.js\njs/31e_bag.js\n',1))
cut('js/31_dialogs_quests_trade.js','function invUI(msg){','const PORC=new Map();')
cut('js/04_inventory.js','function wsSec(){','function equip(x){')
ed('js/04_inventory.js',[("const x=me.inv.find(y=>y.id===id);if(x){x.q+=q;return x}}\n const x=Object.assign({u:uid(),id,q:stackable(id)?q:1},extra||{});me.inv.push(x);","const x=me.inv.find(y=>y.id===id);if(x){x.q+=q;return x}}\n const x=Object.assign({u:uid(),id,q:stackable(id)?q:1},extra||{});me.inv.push(x);BGN.add(x.u);")])
ed('js/31d_limit.js',[("const limTown=()=>!TOWN||inTown(me.x,me.y);","const limTown=()=>!!TOWN&&inTown(me.x,me.y);"),("switching one off only in town (or where the map has none).","switching one off only in town.")])
ed('js/31_dialogs_quests_trade.js',[
 ("invTab='use',","invTab='all',"),
 ("${c('xw'+(w&&invSel===w.u?' on':''),w?`data-isel=\"${w.u}\"`:'data-itab=\"eq\"',","${c('xw'+(bgSl==='wing'?' on':''),'data-isl=\"wing\"',"),
 (" if(d.hlp){lnUI();return}"," if(kManyTap(d)||bgClick(d))return;\n if(d.hlp){lnUI();return}"),
 (" if(b.classList.contains('eqs')&&!d.itab){invSel=invSel===d.isel?'':d.isel||'';dropArm='';invUI();return}\n",""),
 (" if(d.iclose){invSel='';dropArm='';invUI();return}\n",""),
 ("const row=e.target.closest('.ir[data-isel]');if(row){invSel=invSel===row.dataset.isel?'':row.dataset.isel;dropArm='';invUI()}return}","return}"),
 ("if(d.isort){invSort=d.isort;invUI();return}",""),
 ("else if(d.idrop){const u=d.idrop,x=invFind(u);if(!x||isEq(x))return;","else if(d.idrop){const u=d.idrop,x=invFind(u);if(!x||isEq(x)||x.lk)return;"),
 ("kind==='shop'||kind==='stor'||kind==='skill'||","kind==='shop'||kind==='stor'||kind==='skill'||kind==='inv'||"),
 ("const crPlain=x=>!(x.r|0)","const crPlain=x=>!x.lk&&!(x.r|0)"),
 ("if(x&&!isEq(x)&&!IT[x.id].nt){TR.offer.push","if(x&&!isEq(x)&&!x.lk&&!IT[x.id].nt){TR.offer.push"),
 ("else if(d.shpick){const x=invFind(d.shpick);if(!x)return;","else if(d.shpick){const x=invFind(d.shpick);if(!x)return;if(x.lk){toast('🔒 ชิ้นนี้ล็อกอยู่ ปลดล็อกได้ในกระเป๋า');return}"),
 ("for(const x of shSellable())if(!isValuable(x)&&","for(const x of shSellable())if(!x.lk&&!isValuable(x)&&"),
 ("const xs=shSellable().filter(x=>shPick.has(x.u)&&!isValuable(x));","const xs=shSellable().filter(x=>shPick.has(x.u)&&!x.lk&&!isValuable(x));"),
])
ed('js/27_flight_frame.js',[("${stackable(x.id)&&x.q>=1?`<i class=\"qn\">${fmtQ(x.q)}</i>`:''}</span>`}","${stackable(x.id)&&x.q>=1?`<i class=\"qn\">${fmtQ(x.q)}</i>`:''}${x.lk?'<i class=\"lkb\">🔒</i>':''}</span>`}")])
ed('js/05_state_maps_save.js',[
 ("lim:Array.isArray(me.lim)?me.lim:[],","lim:Array.isArray(me.lim)?me.lim:[],bld:Array.isArray(me.bld)?me.bld:[],"),
 ("fkSan(s);limFix(s);","fkSan(s);limFix(s);blSan(s);"),
 ("k==='etc'&&!isEq(x)&&!isValuable(x));\nfunction kList","k==='etc'&&!isEq(x)&&!x.lk&&!isValuable(x));\nfunction kList"),
 ("`<button class=\"kc${x.u===kSel?' sel':''}\" data-ksel=\"${esc(x.u)}\">${ico(x,'sm')}</button>`","`<button class=\"kc${x.u===kSel?' sel':''}${kMany?kMany.has(x.u)?' pick':kManyOk(x)?'':' lock':''}\" data-ksel=\"${esc(x.u)}\">${ico(x,'sm')}${kMany&&kManyOk(x)?'<i class=\"ck\">✓</i>':''}</button>`"),
 ("function kDet(){const x=kCur();if(!x)return`<p class=\"note\" style=\"text-align:center;margin:2px 0\">${kSide==='bag'?'แตะไอเทมเพื่อฝากเข้าคลัง':'แตะไอเทมเพื่อถอนออกมา'}</p>`;","function kDet(){const x=kMany?null:kCur();if(!x)return kManyBar();"),
 ("xs:x.xs&&!stackable(x.id)?1:undefined,sn:snX(x.sn).sn,o:","xs:x.xs&&!stackable(x.id)?1:undefined,lk:x.lk&&!stackable(x.id)?1:undefined,sn:snX(x.sn).sn,o:"),
 ("c:(x.c||[]).slice()},x.xs?{xs:1}:{},x.pf?{pf:x.pf|0}:{},snX(x.sn),bt))}","c:(x.c||[]).slice()},x.xs?{xs:1}:{},x.lk?{lk:1}:{},x.pf?{pf:x.pf|0}:{},snX(x.sn),bt))}"),
 ("c:(y.c||[]).slice()},y.xs?{xs:1}:{},y.pf?","c:(y.c||[]).slice()},y.xs?{xs:1}:{},y.lk?{lk:1}:{},y.pf?"),
])
ed('js/38_anticheat_shop.js',[
 ("function doSell(u,q){const x=invFind(u);if(!x||isEq(x)||","function doSell(u,q){const x=invFind(u);if(!x||x.lk||isEq(x)||"),
 ("function cfSell(u,all){const x=invFind(u);if(!x||isEq(x))return;","function cfSell(u,all){const x=invFind(u);if(!x||x.lk||isEq(x))return;"),
 ("k==='etc'&&!isEq(x)&&!isValuable(x)&&sellP","k==='etc'&&!isEq(x)&&!x.lk&&!isValuable(x)&&sellP"),
])
ed('js/38zb_windows.js',[("const vsL=()=>me.inv.filter(x=>!isEq(x)&&","const vsL=()=>me.inv.filter(x=>!isEq(x)&&!x.lk&&")])
ed('js/38zc_windows2.js',[("me.inv.filter(x=>!isEq(x)&&!(IT[x.id]&&IT[x.id].nt)&&!TR.offer","me.inv.filter(x=>!isEq(x)&&!x.lk&&!(IT[x.id]&&IT[x.id].nt)&&!TR.offer")])
ed('js/38zn_market.js',[("if(!x||isEq(x)||IT[x.id].nt)w=w||","if(!x||x.lk||isEq(x)||IT[x.id].nt)w=w||"),("L=me.inv.filter(x=>!isEq(x)&&IT[x.id]&&","L=me.inv.filter(x=>!isEq(x)&&!x.lk&&IT[x.id]&&")])
ed('js/38zo_guild2.js',[("const x=invFind(G2.pu);if(!x||isEq(x)||","const x=invFind(G2.pu);if(!x||x.lk||isEq(x)||"),("const M=me.inv.filter(x=>!isEq(x)&&IT[x.id]&&","const M=me.inv.filter(x=>!isEq(x)&&!x.lk&&IT[x.id]&&")])
CSS=""".ico .lkb{position:absolute;right:-6px;top:-7px;width:18px;height:18px;border-radius:50%;background:#1e2a48;font:10px/18px sans-serif;font-style:normal;text-align:center;box-shadow:0 0 0 1.5px #fff;z-index:3}
#dlg.kafd.fixh .bg2 .kdet{max-height:66vh}.uzz #dlg.kafd.fixh .bg2 .kdet{max-height:calc(66vh/var(--uz))}.bg2 .shh+.b2t,.bg2 .shh+.z4{margin-top:-32px}.bg2 .shh+.b2t{padding-right:40px}.bg2 .pdoll,.bg2 .xsl,.bg2 .pst{margin-bottom:0}
.b2w{display:flex;align-items:center;gap:8px;font-size:12px;color:#5f6b87}.b2w .tr{flex:1;height:7px;border-radius:5px;background:#e3e8f4;overflow:hidden}.b2w .tr i{display:block;height:100%}.b2w b{color:#1e2a48;font-weight:600}.b2w b.no{color:#b3262c}.b2w b.wn{color:#8a5a00}
.bg2 .kgrid{padding-top:4px}.bg2 .kc{position:relative}.bg2 .kc .up{position:absolute;left:-4px;top:-5px;width:19px;height:19px;border-radius:50%;background:#2fae4e;color:#fff;font:700 11px/19px Mitr,sans-serif;text-align:center;font-style:normal;z-index:3;box-shadow:0 0 0 2px #fff;pointer-events:none}.kc .nw{position:absolute;left:-3px;top:-6px;background:#d83a6a;color:#fff;font:600 10px/16px Mitr,sans-serif;border-radius:8px;padding:0 5px;font-style:normal;z-index:3;pointer-events:none;white-space:nowrap}.kc .nw.w{background:#2fae4e}.kaf .kc.eq0{border-color:#2fae4e}
.kaf .kch.bgk button{padding:3px 9px}.bgk u{text-decoration:none;opacity:.75;margin-left:3px;font-size:11px}
.b2a{display:flex;gap:8px}.kaf .b2a button{min-height:44px;border-radius:12px;font-weight:600;font-size:14px;border:1px solid #cfd7ea;background:#fff;color:#41507a}.kaf .b2a .m{flex:1;background:linear-gradient(#ff8fb0,#d83a6a);border-color:#9a1f45;color:#fff;font-size:15px}.kaf .b2a .m.w{background:linear-gradient(#fff,#dfe8fb);border-color:#6d8bc6;color:#41507a}.kaf .b2a .s{width:70px;padding:0;line-height:1.25}.kaf .b2a .s small{display:block;font-weight:400;font-size:11px}.kaf .b2a [disabled]{opacity:.5;filter:grayscale(.6)}
.bg2 .kdet .cdart.sm{width:116px!important;max-width:116px!important;height:auto!important}.b2t{font-size:12.5px;color:#5f6b87}.b2r{display:flex;gap:8px;overflow-x:auto;min-height:63px;padding:7px 4px 4px;scrollbar-width:none}.b2r::-webkit-scrollbar{display:none}.b2r .kc{flex:0 0 52px}.b2c{display:grid;gap:6px;max-height:168px;overflow:auto}.kaf .b2c button{display:flex;align-items:center;gap:9px;text-align:left;background:#fff;border:1px solid #dfe5f3;border-radius:11px;padding:4px 9px;min-height:44px;color:#1e2a48;font-size:13px}.b2c small{color:#1f7a30;margin-left:6px;font-size:11.5px}
.b2s{display:grid;grid-template-columns:auto 1fr 1fr;gap:7px;align-items:center;font-size:12px;color:#5f6b87;margin:-2px 0}.b2w1{display:flex;background:#fff;border:1px solid #dfe5f3;border-radius:12px;overflow:hidden;min-width:0}.b2w1.on{border-color:#e9a91c;background:#fffaf0}.kaf .b2w1 button{flex:1;min-width:0;min-height:44px;background:none;border:0;color:#1e2a48;display:flex;align-items:center;gap:6px;padding:4px 7px;text-align:left;font-size:12.5px;line-height:1.25}.kaf .b2w1 .sv{flex:0 0 32px;padding:0;justify-content:center;border-left:1px solid #edf0f7}.b2w1 small{display:block;font-size:11.5px;color:#5f6b87;white-space:nowrap}.b2w1 .em{width:32px;height:32px;border:1.5px dashed #c9d1e3;border-radius:9px;display:grid;place-items:center;font-style:normal;color:#8a93ab}
.kaf .pc.pk{border:2px solid #d83a6a!important;box-shadow:0 0 0 3px rgba(216,58,106,.18)}
.z3h{display:flex;justify-content:space-between;align-items:baseline;font-size:12.5px;color:#5f6b87;margin-bottom:-4px}.z3h b{color:#1e2a48;font-weight:600;font-size:13.5px}.z3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:7px}.kaf .z3 button{min-width:0;min-height:48px;border-radius:13px;border:1.5px solid #dfe5f3;background:#fff;color:#1e2a48;padding:4px 5px;line-height:1.3;text-align:center}.z3 em{font-style:normal;font-size:15px;margin-right:3px}.z3 b{display:block;font-size:12.5px;font-weight:600;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.z3 small{display:block;font-size:11.5px;color:#5f6b87;font-weight:400}.kaf .z3 .on{border:2px solid #2fae4e;background:#f0fbf2}.z3 .on small{color:#1f7a30}.kaf .z3 .e{border-style:dashed;border-color:#b9c4de;background:none;color:#5f6b87}.kaf .z3 .pk{border:2px solid #d83a6a;box-shadow:0 0 0 3px rgba(216,58,106,.18)}
.z4{display:flex;align-items:center;gap:10px;padding-right:38px}.z4>em{font-style:normal;font-size:27px;width:44px;height:44px;border-radius:13px;background:#fdf0f4;display:grid;place-items:center}.z4 div{flex:1;line-height:1.35;min-width:0}.z4 b{font-size:16px}.z4 small{display:block;font-size:12px;color:#5f6b87}.kaf .z4 button{min-height:36px;padding:0 11px;border-radius:11px;background:#fff;border:1px solid #cfd7ea;color:#41507a;font-size:12.5px}
.z5{display:grid;border:1px solid #dfe5f3;border-radius:13px;overflow:hidden}.z5>div{display:grid;grid-template-columns:66px minmax(0,1fr);gap:8px;padding:6px 10px;border-bottom:1px solid #edf0f7;align-items:center;font-size:12.5px;line-height:1.4;color:#1e2a48}.z5>div:last-child{border:0}.z5 .k{color:#5f6b87}.z5 .sv{display:flex;flex-wrap:wrap;gap:2px 12px}.z5 s{text-decoration:none;color:#5f6b87}.z5 .up{color:#1f7a30}.z5 .dn{color:#b3262c}.z5 .g{display:flex;gap:7px;flex-wrap:wrap;padding-top:4px}.z5 .g .ico{width:30px;height:30px}.z5 .g .x{opacity:.45;filter:grayscale(1)}
.z6{font-size:12px;color:#8a5a00;background:#fff6dc;border:1px solid #f0d58a;border-radius:11px;padding:7px 10px;line-height:1.4}.z7{display:flex;gap:6px;flex-wrap:wrap}.kaf .z7 button{width:41px;height:41px;min-height:0;padding:0;border-radius:12px;border:1.5px solid #dfe5f3;background:#fff;font-size:20px}.kaf .z7 .on{border-color:#d83a6a;background:#fff4f7}
.b2m{display:flex;align-items:center;justify-content:space-between;gap:8px;font-size:12.5px;color:#5f6b87}.kaf .b2m button{min-height:38px;border-radius:11px;padding:0 12px;background:#fff;border:1px solid #cfd7ea;color:#41507a;font-size:13px;font-weight:500}
"""
p=D+'src/page/styles.html';s=open(p,encoding='utf8',newline='').read();a=".nwck{display:grid;gap:5px;font-size:12.5px;";assert s.count(a)==1;s=s.replace(a,CSS+a);L=s.split('\n');n0=len(L);L=[l for l in L if not l.startswith(('.wse{','.isort{'))];assert n0-len(L)==2,n0-len(L);open(p,'w',encoding='utf8',newline='').write('\n'.join(L))
NEW=[('🎒 กระเป๋าใหม่ 2 แท็บ: เปิดมาเห็นของทันที ค้นหาได้ และแตะช่องบนตัวละครเพื่อเลือกของที่ใส่ได้เลย','🎒 New bag with 2 tabs: your items at once, a search box, and a tap on any gear slot shows what fits there'),
 ('🔒 ล็อกของรักได้แล้ว ชิ้นที่ล็อกจะขาย แลก หรือทำลายไม่ได้','🔒 Lock the things you love: locked items cannot be sold, traded or destroyed'),
 ('🎯 ช่องเก็บบิ้ว 3 ช่อง จำสเตตัส พลังขีดสุด ทางแยก และของที่ใส่ สลับฟรีในเมือง','🎯 3 build slots keep your stats, Limit Powers, skill paths and gear. Switch for free in town'),
 ('📦 คลัง: เลือกหลายชิ้นเพื่อฝากหรือถอนทีเดียวได้แล้ว','📦 Storage: choose several items and store or take them in one go')]
p=D+'src/js/39_start_news.js';s=open(p,encoding='utf8').read();i=s.find('const NEWS=[');j=s.find("'];",i);open(p,'w',encoding='utf8').write(s[:j]+''.join("','"+n for n,_ in NEW)+s[j:])
v=c=0
for f in glob.glob(D+'src/**/*.*',recursive=True):
    if not f.endswith(('.js','.html','.json')):continue
    s=open(f,encoding='utf8',newline='').read();t=s.replace("VER='0.99623'","VER='0.99624'").replace('NEWSN=273','NEWSN=277')
    if t!=s:v+=s.count("VER='0.99623'");c+=s.count('NEWSN=273');open(f,'w',encoding='utf8',newline='').write(t)
print('ver',v,'news',c)
json.dump(NEW,open('/tmp/news24.json','w'),ensure_ascii=False)
