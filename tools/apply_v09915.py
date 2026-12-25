import sys
sys.path.insert(0,'tools')
o=open('src/order.txt').read()
if '26c_gm_return' not in o:open('src/order.txt','w').write(o.replace('js/26b_wings6.js\n','js/26b_wings6.js\njs/26c_gm_return.js\n'))
p='src/js/21_tower_daily_gm.js';t=open(p).read()
i=t.index(" else if(gmTab==='gift'){");j=t.index(" else if(gmTab==='pl'){",i);t=t[:i]+" else if(gmTab==='gift')h+=gfHtml(H,inp,sel);\n"+t[j:]
i=t.index(" if(d.gmgift){");j=t.index(" if(d.gmgdel){",i);t=t[:i]+" if(d.gmgift||d.gmcf||d.gmcadd||d.gmcdel!=null||d.gmcmsg||d.gmcself)return gfClick(d);\n"+t[j:]
open(p,'w').write(t)
import re
for f in('src/js/26_mail_newyear.js','src/js/38e_letters.js'):
    s=open(f).read();x="<img src=\"${iconURL(id)}\" alt=\"\">${esc(IT[id].n)}<br><b>x${q}</b></div>`";i=s.index(x);h=s.rindex("(([id,q])=>",0,i)
    s=s[:h]+"(([id,q,r])=>"+s[h+11:i]+x.replace("<b>x","<b>${r?'+'+r+' · ':''}x")+s[i+len(x):];open(f,'w').write(s)
from srcpatch import rep,done
rep(".slice(0,5).map(e=>[e[0],cl(+e[1]|0,1,9999)]),z:cl(+g.z|0,0,1e8)",".slice(0,5).map(gfIt),z:cl(+g.z|0,0,1e8)")
rep("'gmgift','gmgdel',","'gmgift','gmcf','gmcadd','gmcdel','gmcmsg','gmcself','gmgdel',")
rep("if(d.gmgdel){await gmPut","if(d.gmgdel){gfRead();await gmPut")
rep("const got=me.gc.includes(g.id);if(g.until","const got=me.gc.includes(g.id)||g.to!=='all'&&(STOR.gc||[]).includes(g.id);if(g.until")
rep("me.gc=me.gc.slice(-200)}else{const x=","me.gc=me.gc.slice(-200);const G=GMS.gifts.find(y=>y.id===m.gid);if(G&&G.to!=='all'){STOR.gc=(STOR.gc||[]).concat([m.gid]).slice(-200);storSave()}}else{const x=")
rep("for(const[id2,q]of m.it||[])addItem(id2,q);if(m.z)","gfGive(m.it||[]);if(m.z)")
rep("const L=(m.it||[]).map(([id2,q])=>`${IT[id2].n} x${q}`)","const L=(m.it||[]).map(gfN)")
rep("/* the storage itself is read at the very end (39)","const IT05=new Set(Object.keys(IT));/* items known this early; the others could be lost until v0.9.9914 (ITLATE, 26c) */\n/* the storage itself is read at the very end (39)")
rep("ts:+(o&&o.ts)||0,kp:Math","ts:+(o&&o.ts)||0,gc:(Array.isArray(o&&o.gc)?o.gc:[]).filter(x=>typeof x==='string').slice(-200),kp:Math")
rep("VER='0.9.9914',NEWSD='25 ธ.ค.',NEWSN=176;","VER='0.9.9915',NEWSD='25 ธ.ค.',NEWSN=177;")
rep("และถามก่อนตีเมื่อเสี่ยงแตก'];","และถามก่อนตีเมื่อเสี่ยงแตก','📬 ใครเคยมีของหายจากคลัง บอกเจ้าของเกมได้ เจ้าของเกมส่งคืนทางจดหมายได้แล้ว'];")
done()
