# v0.99625: bonus line + sheet in the wear tab (src/js/31f_bonus.js, new, after 31e)
import os,glob,json
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
def ed(f,L):
    p=D+'src/'+f;s=open(p,encoding='utf8',newline='').read()
    for a,b in L:
        assert s.count(a)==1,(f,s.count(a),a);s=s.replace(a,b)
    open(p,'w',encoding='utf8',newline='').write(s)
o=open(D+'src/order.txt').read();assert '31f_' not in o;open(D+'src/order.txt','w').write(o.replace('js/31e_bag.js\n','js/31e_bag.js\njs/31f_bonus.js\n',1))
p=D+'src/js/31e_bag.js';s=open(p,encoding='utf8').read();i=s.index("${SETS.map(S=>{const n=setCnt(me,S);if(n<2)return''");j=s.index("}).join('')}`}",i);s=s[:i]+'`}'+s[j+len("}).join('')}`}"):];open(p,'w',encoding='utf8').write(s)
ed('js/31e_bag.js',[('🎒 ของ (${n.length})', "🎒 ${LANG==='en'?'Items':'ของ'} (${n.length})"), ('<span>⇄ สลับ<br>เร็ว</span>', "<span>⇄ ${LANG==='en'?'Quick<br>swap':'สลับ<br>เร็ว'}</span>"),
 ('<div class="pst">${[[\'ATK\',D.atk]','<div class="pst${bvLine()?\' bv0\':\'\'}">${[[\'ATK\',D.atk]'),
 ("<small>${k}</small></div>`).join('')}</div>\n","<small>${k}</small></div>`).join('')}</div>${bvLine()}\n"),
 ("blSel=-1;blEd=null}if(!BGK","blSel=-1;blEd=null;bvOn=false}if(!BGK"),
 ("s=blSel>=0?blSheet()","s=bvOn?bvSheet():blSel>=0?blSheet()"),
 (" if(d.bgt){"," if(bvClick(d))return true;if(d.bgt||d.isl||d.bln)bvOn=false;\n if(d.bgt){")])
CSS=""".bg2 .pst.bv0{border-radius:10px 10px 0 0;margin-bottom:0}.kaf .bv1{display:flex;align-items:center;gap:6px;width:100%;min-height:36px;padding:2px 11px;border-radius:0 0 13px 13px;border:1.5px solid #efd28a;border-top:0;background:#fffaf0;color:#1e2a48;text-align:left;margin:-14px 0 0}.bv1 em{font-style:normal;font-size:16px}.bv1 .l{flex:1;min-width:0;display:flex;flex-wrap:wrap;height:21px;overflow:hidden;gap:0 12px;font-size:13px;line-height:21px}.bv1 .l span{white-space:nowrap}.bv1 .l b{color:#1f7a30;font-weight:600}.bv1 i{font-style:normal;font-size:12px;color:#7a5a10;white-space:nowrap}
.bv2{font-size:16px;font-weight:600;padding-right:40px;line-height:1.3;margin-top:-30px}.bv2 small{display:block;font-size:12px;font-weight:400;color:#5f6b87}.bv3{font-size:12.5px;font-weight:600;color:#5f6b87;margin:2px 0 -3px}
.bv4{display:grid;grid-template-columns:1fr 1fr;gap:5px 7px}.kaf .bv4 button{display:flex;justify-content:space-between;align-items:center;gap:6px;min-width:0;min-height:38px;padding:3px 10px;border-radius:10px;border:1px solid #dfe5f3;background:#fff;color:#1e2a48;font-size:12.5px;text-align:left;line-height:1.2}.bv4 b{color:#1f7a30;font-size:13.5px;white-space:nowrap}.bv4 b.dn{color:#b3262c}
.bv7{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:5px}.kaf .bv7 button{min-width:0;min-height:46px;padding:2px;border-radius:10px;border:1px solid #dfe5f3;background:#fff;color:#1f7a30;font-size:14px;font-weight:600;line-height:1.2;text-align:center}.bv7 small{display:block;font-size:11.5px;font-weight:400;color:#5f6b87}.kaf .bv7 .z{color:#8a93ab}.kaf .bv4 .on,.kaf .bv7 .on{border:2px solid #d83a6a;background:#fff4f7}
.bv5{grid-column:1/-1;border:1px solid #f0c4d2;background:#fff8fa;border-radius:11px;padding:4px 10px}.bv5 div{display:flex;align-items:center;gap:8px;min-height:31px;font-size:12.5px;border-bottom:1px solid #f7e3ea;color:#1e2a48}.bv5 div:last-child{border:0}.bv5 .ico{width:25px;height:25px;flex:none;border-width:1.5px;border-radius:6px}.bv5 .ico img{width:19px!important;height:19px!important}.bg2>.kb{padding-bottom:4px}.bv5 span:not(.ico){flex:1;min-width:0;line-height:1.25}.bv5 b{color:#1f7a30}.bv5 em{font-style:normal;width:25px;text-align:center;font-size:16px}
.bv6{display:grid;gap:5px}.bv6 div{font-size:12.5px;line-height:1.4;border:1px solid #efd28a;background:#fff6dc;color:#5d430a;border-radius:11px;padding:5px 10px}.bv6 span{color:#7d6a3c}
"""
ed('page/styles.html',[(".nwck{display:grid;gap:5px;font-size:12.5px;",CSS+".nwck{display:grid;gap:5px;font-size:12.5px;")])
NEW=['✨ หน้าสวมใส่บอกโบนัสรวมแล้ว แตะแถบโบนัสเพื่อดูทั้งหมด และแตะแต่ละอย่างเพื่อดูว่ามาจากชิ้นไหน']
p=D+'src/js/39_start_news.js';s=open(p,encoding='utf8').read();i=s.find('const NEWS=[');j=s.find("'];",i);open(p,'w',encoding='utf8').write(s[:j]+''.join("','"+n for n in NEW)+s[j:])
v=c=0
for f in glob.glob(D+'src/**/*.*',recursive=True):
    if not f.endswith(('.js','.html','.json')):continue
    s=open(f,encoding='utf8',newline='').read();t=s.replace("VER='0.99624'","VER='0.99625'").replace('NEWSN=277','NEWSN=278')
    if t!=s:v+=s.count("VER='0.99624'");c+=s.count('NEWSN=277');open(f,'w',encoding='utf8',newline='').write(t)
print('ver',v,'news',c)
