# v0.9.57: dragon body (nDragonCore: fire drake, Fire Dragon King, Star Dragon, shadow) had dark outline lines across the body:
# the neck's closing edge and the front-leg tops were stroked on top of the body. Neck: filled, outline only on its outer edges.
# Front legs: drawn before the body so the body edge covers their tops.
import sys;sys.path.insert(0,'tools')
from srcpatch import rep,done
NECK="g.beginPath();g.moveTo(5,-29);g.quadraticCurveTo(9,-38,14,-44);g.lineTo(23,-38);g.quadraticCurveTo(16,-30,15,-18);g.closePath();cF(B,5,-44,23,-18);"
rep(" leg(-8,Math.PI,B);leg(12,0,B);\n "+NECK," ")
rep("g.beginPath();g.ellipse(-1,-20,18,10.6,-.08,0,7);cF(B,-19,-31,17,-9);","leg(-8,Math.PI,B);leg(12,0,B);g.beginPath();g.ellipse(-1,-20,18,10.6,-.08,0,7);cF(B,-19,-31,17,-9);")
# neck goes right after the back spikes (same place as before, minus the legs), with an open outline
rep("for(let i=0;i<5;i++){g.save();g.translate(-12+i*4.6,-29.4+Math.abs(i-2)*.6);g.beginPath();g.moveTo(-2,1);g.lineTo(0,-4);g.lineTo(2,1);g.closePath();cF('#f2c33a',-2,-4,2,1);g.restore()}\n ",
 "for(let i=0;i<5;i++){g.save();g.translate(-12+i*4.6,-29.4+Math.abs(i-2)*.6);g.beginPath();g.moveTo(-2,1);g.lineTo(0,-4);g.lineTo(2,1);g.closePath();cF('#f2c33a',-2,-4,2,1);g.restore()}\n {const nk=()=>{g.beginPath();g.moveTo(5,-29);g.quadraticCurveTo(9,-38,14,-44);g.lineTo(23,-38);g.quadraticCurveTo(16,-30,15,-18)};nk();g.closePath();if(SHM===1)cF(B,5,-44,23,-18);else{const sm=SHM;SHM=2;cF(B,5,-44,23,-18);SHM=sm;nk();g.lineWidth=1.1;g.strokeStyle=OL;g.stroke()}}")
rep("const VER='0.9.56',NEWSD='13 ธ.ค.',NEWSN=42;","const VER='0.9.57',NEWSD='13 ธ.ค.',NEWSN=43;")
rep("กาตาร์คริ · ไม้เท้าลูกแสง)'];","กาตาร์คริ · ไม้เท้าลูกแสง)','🐉 แก้เส้นดำพาดกลางตัวมังกร (มังกรเพลิงน้อย · ราชามังกรอัคนี · มังกรดาราอนันต์)'];")
done()
