# v0.9.62: original music for the three silent maps (cathedral, starfall, mfactory)
import sys;sys.path.insert(0,'tools')
from srcpatch import rep,done
rep(" canyon:{bpm:100,"," cathedral:{bpm:76,lead:'triangle',lv:.08,mel:'A4 - C5 - E5 - - -|D5 - C5 - B4 - - -|C5 - D5 - E5 - A5 -|G#5 - - - - - . .|F5 - E5 - D5 - C5 -|B4 - C5 - D5 - - -|C5 - B4 - A4 - G#4 -|A4 - - - - - . .',ch:'Am G Am E F G E Am',drum:'dungeon',bell:1},\n"
 " starfall:{bpm:132,bl:6,lead:'triangle',lv:.08,mel:'B4 - E5 - G#5 -|F#5 - - - E5 -|C#5 - E5 - A5 -|G#5 - - - - -|A5 - G#5 - F#5 -|E5 - F#5 - G#5 -|F#5 - - - D#5 -|E5 - - - - -',ch:'E B A E A E B E',drum:'waltz',bell:1,arp:1},\n"
 " mfactory:{bpm:132,lead:'square',lv:.04,mel:'D5 D5 . D5 F5 - D5 .|C5 C5 . C5 E5 - C5 .|A#4 A#4 . A#4 D5 - F5 -|A5 - G5 - F5 - E5 -|D5 D5 . D5 F5 - A5 .|G5 G5 . F5 E5 - C5 .|D5 - F5 - A5 - C6 -|D6 - - - . . . .',ch:'Dm C Bb A Dm Gm Dm Dm',drum:'factory'},\n canyon:{bpm:100,")
rep("  else if(S.drum==='canyon'){","  else if(S.drum==='factory'){if(bt%2===0)tone(110,T,.12,{to:45,v:.18,dest:D});if(bt===2||bt===6){noise(T,.07,{ft:'highpass',f:3800,q:6,v:.05,dest:D});tone(1760,T,.05,{type:'square',v:.012,dest:D,lp:3000})}noise(T,.025,{ft:'highpass',f:8000,v:.016,dest:D})}\n  else if(S.drum==='canyon'){")
rep("const VER='0.9.61',NEWSD='14 ธ.ค.',NEWSN=47;","const VER='0.9.62',NEWSD='14 ธ.ค.',NEWSN=48;")
rep("'🎵 หุบผาวายุมีเพลงประจำแมพแล้ว',","'🎵 หุบผาวายุมีเพลงประจำแมพแล้ว','🎵 เพลงใหม่ 3 เพลง: วิหาร · ดาวตก · โรงงานจักรกล (เดิมเงียบ)',")
rep("SONGS.arena=SONGS.tower;","SONGS.arena=SONGS.etower=SONGS.tower;")
done()
