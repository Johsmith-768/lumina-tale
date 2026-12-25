import sys
sys.path.insert(0,'tools')
from srcpatch import rep,done
# the shops: a picture that is missing is made at once, never left out; all of them are made one a frame from the moment the map opens, and they stay when the player leaves
rep("function tsSpr(k,p){const S=Math.min(3,Math.round(DPS*Z*10)/10),key=k+p,e=TSP.get(key);if(e&&e.S===S)return e;if(TSN<=0)return e||null;TSN--;",
"/* v0.9.9928 stalls have a store of their own (TSS): kept when the map changes; no stall is ever left out of a frame because its picture is not ready. tsWarm makes them ahead, one a frame, from anywhere on the field */\nconst TSS=new Map();let TSWQ=null,TSWS=0;function tsWarm(){if(!me||!MAP||MAP.id!=='field')return;const S=Math.min(3,Math.round(DPS*Z*10)/10);if(TSWS!==S||!TSWQ){TSWS=S;TSWQ=[['anvil',1]];for(const k in TSB){TSWQ.push([k,0]);if(TSB[k].f)TSWQ.push([k,1])}}while(TSWQ.length){const[k,p]=TSWQ.pop(),e=TSS.get(k+p);if(e&&e.S===S)continue;const n=TSN;TSN=1;tsSpr(k,p);TSN=n;return}}\nfunction tsSpr(k,p){const S=Math.min(3,Math.round(DPS*Z*10)/10),key=k+p,e=TSS.get(key);if(e&&(e.S===S||TSN<=0))return e;if(e)TSN--;")
rep("w:tc.w/S,h:tc.h/S};TSP.set(key,o);return o}\nconst tsPut","w:tc.w/S,h:tc.h/S};TSS.set(key,o);return o}\nconst tsPut")
rep("SFCB=2;PCB=2;TSN=1;logic();","SFCB=2;PCB=2;TSN=1;tsWarm();logic();")
# the graphics test at 1x no longer throws the prepared pictures away
rep("DPS=GPLR?1:DPR;","DPS=DPR;")
rep("VER='0.9.9927',NEWSD='25 ธ.ค.',NEWSN=194;","VER='0.9.9928',NEWSD='25 ธ.ค.',NEWSN=195;")
rep("ลื่นขึ้นตอนเกมปรับความคมภาพเองระหว่างเล่น'];","ลื่นขึ้นตอนเกมปรับความคมภาพเองระหว่างเล่น','🏪 ร้านค้าในเมืองขึ้นครบทันทีที่มาถึง ไม่ทยอยโผล่ทีละร้าน'];")
done()
