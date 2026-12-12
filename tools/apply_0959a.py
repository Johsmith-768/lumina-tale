# v0.9.59 (part 1): monsters keep only the outer outline. Sprites are drawn with SHM=2 (cF/shade fill without part strokes);
# the baked outer ring (dark silhouette offset 8 ways) is the outline. Small detail strokes (eyes, mouths, claws) stay.
import sys;sys.path.insert(0,'tools')
from srcpatch import rep,done
rep("ANCRG=kx;try{drawMobRaw({t:ti,rx:0,ry:0,f:1,ph:q/MFR*6.2832,fl:-1e9,atkA:-1e9,hp:T.hp,st:0,id:-2},0,true)}catch(e){}ANCRG=0;","ANCRG=kx;const shm0=SHM;SHM=2;try{drawMobRaw({t:ti,rx:0,ry:0,f:1,ph:q/MFR*6.2832,fl:-1e9,atkA:-1e9,hp:T.hp,st:0,id:-2},0,true)}catch(e){}SHM=shm0;ANCRG=0;")
rep(" ring('rgba(30,18,34,.95)',1.25);ox.drawImage(a,0,0);"," ring('rgba(30,18,34,.95)',1.4);ox.drawImage(a,0,0);")
done()
