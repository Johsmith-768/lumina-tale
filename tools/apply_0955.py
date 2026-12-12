# v0.9.55: damage numbers no longer cover each other at high attack speed.
# Before: a new number's slot came from how many numbers were near (k); with 4+ hits/s k stays at 4-5, so every new number
# landed on the same 2 spots and drew over the previous ones (they looked like they vanished after ~0.25 s).
# Now: a new number starts at the hit point and pushes the live numbers around it upward (smooth), newest at the bottom.
import sys;sys.path.insert(0,'tools')
from srcpatch import rep,done
rep("numLn=(numLn+1)%2;const e={x:x+(k%2?16:k?-16:0),y:y-(k%4)*21,","numLn=(numLn+1)%2;if(!op.tot)for(const n of nums)if(!n.tot&&n.t0<=t0+60&&t0-n.t0<(n.life||1000)&&Math.abs(n.x-x)<64&&Math.abs(n.y-y)<110){n.offT=(n.offT||0)+(n.big>1.15?27:22);if(n.offT>90){n.offT=Math.min(n.offT,112);n.life=Math.min(n.life||1000,Math.max(0,t0-n.t0)+260)}}const e={x:x+(k?(numLn?9:-9):0),y,")
rep("const y=n.tot?n.y-p*14:n.y-p*40-Math.sin(Math.min(1,p*3)*Math.PI)*14,","if(n.offT)n.off=(n.off||0)+(n.offT-(n.off||0))*.35;const y=(n.tot?n.y-p*14:n.y-p*40-Math.sin(Math.min(1,p*3)*Math.PI)*14)-(n.off||0),")
rep("const VER='0.9.54',NEWSD='12 ธ.ค.',NEWSN=40;","const VER='0.9.55',NEWSD='12 ธ.ค.',NEWSN=41;")
rep("(นับเฉพาะของที่คุณได้เอง)'];","(นับเฉพาะของที่คุณได้เอง)','🔢 แก้ตัวเลขดาเมจหายเร็วตอนตีรัว (เช่นนักธนู) ตัวเลขใหม่จะดันตัวเก่าขึ้นแทนการทับกัน'];")
done()
