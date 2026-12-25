import sys,re
sys.path.insert(0,'tools')
t=open('handoff/drafts/jobs7_draft.js').read();b=t[t.index("/*HELP*/")+8:].lstrip()
b=b[:b.index("window.HAIRX=HAIR")].rstrip();assert b.count("SKN['j7_'+k]=d}")==1;b=b.replace("SKN['j7_'+k]=d}","CLK[k]=d}}")
need=[n for n in('hi','paul','cape','tab','belt','arm','st4','robe','panel','top','mant','fea','orb','SL','sun','stF','quiver','tilt') if re.search(r'(?<![\w.])%s\('%n,b)]
q=open('src/js/25q_jobs5_look.js').read()
if 'SL,wing,baked,sun' not in q:q=q.replace('SL,wing,baked})','SL,wing,baked,sun,stF,quiver})');open('src/js/25q_jobs5_look.js','w').write(q)
r=open('src/js/25r_jobs6_look.js').read()
if 'OH.tilt=' not in r:
    a="CLK[c]=D6[c+'A']}";assert r.count(a)==1;r=r.replace(a,"CLK[c]=D6[c+'A'];OH.tilt=tilt}");open('src/js/25r_jobs6_look.js','w').write(r)
open('src/js/25s_first_jobs_look.js','w').write("""/* ===== v0.9.9913 clothes of มือใหม่ and the six first jobs (CLK only, no special outfits): simple on purpose, each hints at its second job (25p, 25q, 25r). Helpers come through OH.
   ext = keeps the job's companion from cExtra (the archer's fox) · cart() = the merchant's cart, part of his look. Motions: see 25r. ===== */
{const{%s}=OH;
"""%','.join(need)+b+"\n")
o=open('src/order.txt').read()
if '25s_' not in o:open('src/order.txt','w').write(o.replace('js/25r_jobs6_look.js\n','js/25r_jobs6_look.js\njs/25s_first_jobs_look.js\n'))
from srcpatch import rep,done
rep("mt:'#ff8a2a'};const CLK","mt:'#ff8a2a',nv:'#4a7ab0',sw:'#3a78d8',mg:'#8a5ae0',ar:'#3a9a5a',ac:'#d8902a',th:'#c04a7a',mc:'#a8682a'};const CLK")
rep("if(!o.dead&&!SK)cExtra(c,o,t);","if(!o.dead&&(!SK||SK.ext))cExtra(c,o,t);")
rep("VER='0.9.9912',NEWSD='25 ธ.ค.',NEWSN=169;","VER='0.9.9913',NEWSD='25 ธ.ค.',NEWSN=171;")
rep("นักฆ่าเปิดหน้าให้เห็นแล้ว'];","นักฆ่าเปิดหน้าให้เห็นแล้ว','🛒 รถเข็นพ่อค้าโฉมใหม่ มีหลังคาลายทางและล้อหมุนตอนเดิน','✨ ชุดใหม่ของมือใหม่และอาชีพขั้นแรกทั้ง 6 อาชีพ: นักดาบ นักเวท นักธนู พระ โจร พ่อค้า'];")
done()
