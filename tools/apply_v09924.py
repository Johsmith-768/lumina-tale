import sys,re
sys.path.insert(0,'tools')
# src/js/38zq_tomb_wall.js was written by hand before this step
o=open('src/order.txt').read()
if '38zq_tomb' not in o:open('src/order.txt','w').write(o.replace('js/38zp_mats.js\n','js/38zp_mats.js\njs/38zq_tomb_wall.js\n'))
from srcpatch import rep,done
rep("const strip=(id,side)=>{const key='e:'+id+side;","const strip=(id,side,sg)=>{/* sg: which 512 px piece of the wall; only the tomb's top wall differs from piece to piece */const key='e:'+id+side+(sg||0);")
rep("else if(id==='dungeon'){if(i%2){","else if(id==='dungeon'){const sl=(sg||0)*4+i;if(sl>=0&&sl<17&&sl%3!==2)WL12(sl-Math.floor((sl+1)/3),x,114,K);else if(sl<18){")
i="else{P([[x-34,150],[x-34,86],[x+34,86],[x+34,150]]);"
rep("const s=strip(id,side);g.drawImage(s.c,x,y,s.W0,s.H0)","const s=strip(id,side,id==='dungeon'&&side==='t'?x/512:0);g.drawImage(s.c,x,y,s.W0,s.H0)")
rep("for(const s of['t','l','r','b'])L.push(()=>strip(MAP.id,s));","for(const s of['t','l','r','b'])L.push(()=>strip(MAP.id,s));if(MAP.id==='dungeon')for(let k=1;k<5;k++)L.push(()=>strip(MAP.id,'t',k));")
from srcpatch import F
f='js/38z_edges.js';t=F[f];a=t.index(i);b=t.index("}\n",a);old=t[a:b];assert old.endswith("f('#e0a03a')}"),old[-40:]
rep(old,"")
rep("VER='0.9.9923',NEWSD='25 ธ.ค.',NEWSN=190;","VER='0.9.9924',NEWSD='25 ธ.ค.',NEWSN=191;")
rep("ขนนกพายุ เขี้ยวอสนี'];","ขนนกพายุ เขี้ยวอสนี','🏺 ผนังด้านบนของสุสานใต้ทรายมีภาพเขียนโบราณชุดใหม่ ไม่ซ้ำกันสักภาพ'];")
done()
