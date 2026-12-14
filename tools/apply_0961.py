# v0.9.61: Gale Canyon music + thicker arrows on the bow's 3rd rhythm hit
import sys;sys.path.insert(0,'tools')
from srcpatch import rep,done
# canyon was silent (AU.want=MAP.id and SONGS had no canyon entry). Original tune: D mixolydian, open and windy, hand-drum groove + wind swells
rep(" dungeon:{bpm:70,lead:'triangle',"," canyon:{bpm:100,lead:'triangle',lv:.08,mel:'D5 - A4 - D5 E5 F#5 -|E5 - D5 - C5 - A4 -|G4 - A4 - C5 - D5 E5|D5 - - - - - . .|A5 - G5 - F#5 - E5 D5|C5 - D5 - E5 - G5 -|F#5 - E5 - D5 - C5 A4|D5 - - - - - . .',ch:'D C G D D C Am D',drum:'canyon',arp:1},\n dungeon:{bpm:70,lead:'triangle',")
rep("  else if(S.drum==='dungeon'){","  else if(S.drum==='canyon'){if(bt===0||bt===5)tone(95,T,.22,{to:60,v:.2,dest:D});if(bt===3||bt===7)tone(170,T,.12,{to:120,v:.12,dest:D});if(bt%2)noise(T,.03,{ft:'highpass',f:6500,v:.022,dest:D});if(i%16===8)noise(T,.45,{f:600,fto:1600,q:.7,v:.03,dest:D})}\n  else if(S.drum==='dungeon'){")
# thicker arrows for the bow's hit 3
rep("for(let i=-1;i<=1;i++)addFx('arrow',x1+12,y1-2,x2,y2+i*22,190+Math.abs(i)*40);","for(let i=-1;i<=1;i++)addFx('arrow',x1+12,y1-2,x2,y2+i*22,190+Math.abs(i)*40,{big:1});")
rep("g.save();g.translate(x,y);g.rotate(a);g.fillStyle='#7a5230';g.fillRect(-14,-1,16,2);g.fillStyle='#ddd';g.beginPath();g.moveTo(4,0);g.lineTo(-1,-3);g.lineTo(-1,3);g.fill();g.restore()}",
 "g.save();g.translate(x,y);g.rotate(a);if(e.big){g.scale(1.7,1.7);g.globalAlpha=.45*(1-p*.6);g.fillStyle='#ffe08a';g.fillRect(-38,-1.3,24,2.6);g.globalAlpha=1;g.fillStyle='#2a1a12';g.fillRect(-15,-1.9,17.5,3.8);g.beginPath();g.moveTo(5.6,0);g.lineTo(-2,-4.3);g.lineTo(-2,4.3);g.fill();g.fillStyle='#e84a3a';g.beginPath();g.moveTo(-10,0);g.lineTo(-16,-3.6);g.lineTo(-13,0);g.lineTo(-16,3.6);g.closePath();g.fill()}g.fillStyle='#7a5230';g.fillRect(-14,-1,16,2);g.fillStyle=e.big?'#ffd24a':'#ddd';g.beginPath();g.moveTo(4,0);g.lineTo(-1,-3);g.lineTo(-1,3);g.fill();g.restore()}")
rep("const VER='0.9.60',NEWSD='13 ธ.ค.',NEWSN=46;","const VER='0.9.61',NEWSD='14 ธ.ค.',NEWSN=47;")
rep("'🔧 คอมโบและปุ่มพื้นฐานบนแถบสกิลไม่หายหลังปิดเกมแล้ว'];","'🔧 คอมโบและปุ่มพื้นฐานบนแถบสกิลไม่หายหลังปิดเกมแล้ว','🎵 หุบผาวายุมีเพลงประจำแมพแล้ว','🏹 ตีจังหวะ 3 ของธนู ลูกธนูใหญ่ขึ้น หัวทอง มีหางแสง'];")
done()
