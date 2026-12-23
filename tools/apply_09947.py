# v0.9.947 friendship cards (src/js/38h_npc_cards.js): slot, six cards, personal requests, perks.
import os,sys
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');sys.path.insert(0,R+'/tools')
from srcpatch import rep,done
rep("const VER='0.9.946',NEWSD='23 ธ.ค.',NEWSN=101;","const VER='0.9.947',NEWSD='23 ธ.ค.',NEWSN=102;")
rep("ช่องการ์ด NPC เร็ว ๆ นี้'];","ช่องการ์ด NPC เร็ว ๆ นี้','💗 การ์ดมิตรภาพ 6 ใบแรก: คุยกับชาวเมืองแล้วกดแถบ 💗 บนหน้าต่าง ช่วยงานส่วนตัวครบ 3 ขั้นได้การ์ด · ใส่ที่ช่องการ์ด NPC ในหน้าไอเทม แต่ละใบมีน้ำใจพิเศษไม่เหมือนกัน'];")
rep("""c('xn','disabled','<span class="pe">💌</span>','การ์ด NPC','เร็ว ๆ นี้',1)""","""c('xn','data-nco="1"',me.nc&&me.nc.e&&NCD[me.nc.e]?`<img class="xi" src="${ncThumb(me.nc.e)}" alt="">`:'<span class="pe">💗</span>','การ์ด NPC',me.nc&&me.nc.e&&NCD[me.nc.e]?ncName(me.nc.e):'ว่าง',!(me.nc&&me.nc.e))""")
rep(" if(d.hlp){lnUI();return}"," if(d.hlp){lnUI();return}if(d.nco){ncUI();return}if(d.ncq||d.ncc)return;")
rep("hlp:me.hlp===''?'':'ln',","hlp:me.hlp===''?'':'ln',nc:ncSan(me.nc),")
rep("s.hlp=s.hlp===''?'':'ln';","s.hlp=s.hlp===''?'':'ln';s.nc=ncSan(s.nc);")
rep("if(p.sq&&p.sq.c>SQN)for(const k of","if(p.nc&&p.nc.e&&NCD[p.nc.e]&&p.nc.h&&p.nc.h[p.nc.e])for(const[kk,v]of Object.entries(NCD[p.nc.e].b))b[kk]=(b[kk]||0)+v;if(p.sq&&p.sq.c>SQN)for(const k of")
# perks
rep("me.hp=der(me).mhp/2|0;const A=MAPS.field.arrive","me.hp=ncOn('heal')?der(me).mhp:der(me).mhp/2|0;const A=MAPS.field.arrive")
rep("*(1-(me?L(me,'dsc')*.02:0))),sellP=","*(1-(me?L(me,'dsc')*.02+(dlgNpc&&dlgNpc.k==='shop'&&ncOn('shop')?.1:0):0))),sellP=")
rep("*(1+(me?L(me,'ovc')*.02:0)));","*(1+(me?L(me,'ovc')*.02+(ncOn('eqshop')?.05:0):0)));")
rep("*((x.r|0)+1)*(1-L(me,'brf')*.1))","*((x.r|0)+1)*(1-L(me,'brf')*.1)*(ncOn('refine')?.9:1))")
rep("function gainExp(v,jv){","function gainExp(v,jv){if(jv&&ncOn('job'))jv=Math.floor(jv*1.05);")
rep("let sqLN=null;function storUI(n,msg){","let sqLN=null;function storUI(n,msg){if(n&&n.rm&&kv!=='stor'){kv='hub';closeDlg();return}")
# hooks
rep("try{mwKill(t)}catch(e){}msDrop","try{mwKill(t)}catch(e){}try{ncKill(t)}catch(e){}msDrop")
rep("dlgNpc=n||null;dlgKind=kind||'';dlgFit()}","dlgNpc=n||null;dlgKind=kind||'';dlgFit();ncTab()}")
rep("function dlgFit(){const d=$('#dlg');","function dlgFit(){dlgFit0();try{ncTab()}catch(e){}}\nfunction dlgFit0(){const d=$('#dlg');")
rep("dlgReset();dlgNpc=null;dlgKind=''}","dlgReset();dlgNpc=null;dlgKind='';ncTab()}")
rep("drawNpcBub(n,t)}])}\n for(const m of mobs","ncMark(n,t);drawNpcBub(n,t)}])}\n for(const m of mobs")
rep("""<button data-gma="lnrs">ลบตะเกียง</button></div>`""","""<button data-gma="lnrs">ลบตะเกียง</button></div>`+H('💗 การ์ดมิตรภาพ')+`<div ${row}><button data-gma="ncall">รับครบ 6 ใบ</button><button data-gma="ncrs">ล้างการ์ดและงาน</button></div>`""")
rep("else if(a==='lnup'||a==='lnrs'){msg=lnGm(a)}","else if(a==='lnup'||a==='lnrs'){msg=lnGm(a)}else if(a==='ncall'||a==='ncrs'){msg=ncGm(a)}")
rep("\n.xsl{display:grid;","""
#ncTb{position:fixed;z-index:7;min-height:32px;padding:4px 14px 5px;border-radius:14px 14px 0 0;border:1.5px solid #e8708e;border-bottom:0;background:linear-gradient(#fff,#ffe3ea);color:#b8405f;font:600 13px Mitr,sans-serif;box-shadow:0 -3px 10px rgba(10,20,50,.18)}#ncTb.hot{background:linear-gradient(#ff9ab4,#e8587e);color:#fff}#ncTb[hidden]{display:none}
.ncw .nct{display:flex;align-items:center;gap:10px;margin-bottom:8px}.ncw .nct img{width:58px;height:58px;border-radius:12px;border:2px solid #f0b8c6;flex:none}.ncw .nct b{display:block;font-size:16px}.ncw .nct small{color:#7a86a3}.nch i{font-style:normal;font-size:19px;color:#dfe3ee;margin-right:2px}.nch i.on{color:#e8486e}
#dB .ncw .ncs2{background:#fff5f7;border-radius:12px;padding:10px 12px;margin:0 0 10px;font-size:14.5px;line-height:1.55;color:#4a3340}#dB .ncw .ncs2.ok{background:#eefaf0;color:#24563a}
#dB .ncw .ncb{width:100%;margin-top:8px;min-height:38px}#dB .ncw .big{margin-top:8px}.ncw .ncbig{display:block;width:min(270px,76%);margin:0 auto 10px}
#dB .ncr{display:flex;align-items:center;gap:9px;width:100%;text-align:left;padding:6px 8px;margin-bottom:6px;border-radius:13px;border:1.5px solid var(--nc);background:#fff;min-height:64px;opacity:1}.ncr img{width:52px;height:52px;border-radius:10px;flex:none}.ncr span{flex:1;min-width:0}.ncr b{display:block;font-size:14px;font-weight:600;color:#1e2a48}.ncr small{display:block;font-size:12px;line-height:1.3;color:#5a6785}.ncr small.p{color:var(--nc);font-weight:500}#dB .ncr.on{box-shadow:0 0 0 3px color-mix(in srgb,var(--nc) 32%,transparent)}#dB .ncr.no{border-color:#d5ddef;background:#f6f8fc}.ncr.no img{filter:grayscale(1) brightness(1.05);opacity:.45}.ncr.no small.p{color:#7a86a3}
.xsl .xn .xi{border-color:#eaa9bb;background:none}
.xsl{display:grid;""")
done()
