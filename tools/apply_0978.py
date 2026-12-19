# v0.9.78: (1) perf check of signature weapons → no change needed (earlier 1.5–2 ms readings were GC pauses in the micro-benchmark;
# per-weapon art 0.02–0.05 ms, whole hero 0.15–0.35 ms, in-game frame p95 19 ms, no frame > 50 ms).
# (2) canyon EXP +15% (Lv56–64 was ~6 min/level in the sim, now 4.3–5.5, smooth into Lv66+).
# (3) plain staffs/katars drawn from their icon art in the hand (src/js/25h_plain_looks.js), plain bows take the item colour (WSP).
import sys,json;sys.path.insert(0,'tools')
from srcpatch import rep,done
p='src/data/mobs.json';s=open(p).read()
for a,b in [('"exp": 7000, "jx": 5600','"exp": 8000, "jx": 6400'),('"exp": 7600, "jx": 6000','"exp": 8800, "jx": 7000'),('"exp": 9300, "jx": 7400','"exp": 10800, "jx": 8600'),('"exp": 10400, "jx": 8300','"exp": 12000, "jx": 9600')]:
    assert s.count(a)==1,a;s=s.replace(a,b)
json.loads(s);open(p,'w').write(s)
rep("const isSig=id=>!!(WSX[id]||WSB[id])","const isSig=id=>!!(WSX[id]||WSB[id]||typeof WSP!=='undefined'&&WSP[id])")
rep("g.strokeStyle=rg?'#3a2a1a':c==='ht'?'#5a3a1b':'#8a5a2b';","g.strokeStyle=o.ws&&WSP[o.ws]?WSP[o.ws]:rg?'#3a2a1a':c==='ht'?'#5a3a1b':'#8a5a2b';")
rep("try{if(isSig(id)){iconSig(I,id);throw 0}","try{if(isSig(id)&&!WSP[id]){iconSig(I,id);throw 0}")
rep("const VER='0.9.77',NEWSD='19 ธ.ค.',NEWSN=61;","const VER='0.9.78',NEWSD='19 ธ.ค.',NEWSN=62;")
rep("ไม้เท้าตั้งตรง ชูขึ้นตอนร่าย'];","ไม้เท้าตั้งตรง ชูขึ้นตอนร่าย','หุบผาวายุ EXP +15% (Lv 56–64 อัปเร็วขึ้น) · ไม้เท้า ธนู และกาตาร์ธรรมดา ถือในมือหน้าตาเหมือนไอคอน'];")
done()
