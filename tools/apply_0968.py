# v0.9.68: weapon shook while flying diagonally. Flight draws the character with o.mv=false (idle pose), and the idle
# poses used sin(t/640 + o.x) as their phase: flying, x changes every frame, so the phase (arm/weapon/bob) jumped.
# Every pose phase now comes from idPh(o): a fixed number per character name (fallback o.x for nameless).
import sys;sys.path.insert(0,'tools')
from srcpatch import rep,done
rep("function idleOf(c,o,t,P){const L=CLS[c]&&CLS[c].base||c,b=Math.sin(t/640+(o.x||0));",
    "const PHC=new Map();function idPh(o){const n=o.name||o.id;if(!n)return o.x||0;let h=PHC.get(n);if(h===undefined){h=0;for(let i=0;i<n.length;i++)h=(h*31+n.charCodeAt(i))|0;h=((h>>>0)%62832)/10000;PHC.set(n,h)}return h}\nfunction idleOf(c,o,t,P){const L=CLS[c]&&CLS[c].base||c,b=Math.sin(t/640+idPh(o));")
rep("if(L==='mg'){const f=Math.sin(t/520+(o.x||0));","if(L==='mg'){const f=Math.sin(t/520+idPh(o));")
rep("if(L==='ac'){const q=(Math.sin(t/900+(o.x||0))+1)/2;","if(L==='ac'){const q=(Math.sin(t/900+idPh(o))+1)/2;")
rep("if(L==='mc'){const k=Math.abs(Math.sin(t/380+(o.x||0)));","if(L==='mc'){const k=Math.abs(Math.sin(t/380+idPh(o)));")
rep("const bob=Math.sin(t/600+(o.x||0))*2.5;","const bob=Math.sin(t/600+idPh(o))*2.5;")
rep("if(o.sit)sigMark(o,t);const b=Math.sin(t/640+(o.x||0));","if(o.sit)sigMark(o,t);const b=Math.sin(t/640+idPh(o));")
rep("const p=(((t/640+(o.x||0))%6.2832)+6.2832)%6.2832;","const p=(((t/640+idPh(o))%6.2832)+6.2832)%6.2832;")
rep(" const hb=((o.x||0)*7.3)%4000,"," const hb=(idPh(o)*7300)%4000,")
rep("petFox(t,o.mv,(o.x||0)*3)","petFox(t,o.mv,idPh(o)*3)")
rep("petWolf(t,o.mv,(o.x||0)*3)","petWolf(t,o.mv,idPh(o)*3)")
rep("const VER='0.9.67',NEWSD='18 ธ.ค.',NEWSN=52;","const VER='0.9.68',NEWSD='19 ธ.ค.',NEWSN=53;")
rep("แล้วค่อยลดความคมของภาพ'];","แล้วค่อยลดความคมของภาพ','แก้อาวุธสั่นตอนบินเฉียง (ท่าทางตอนบินไม่ผูกกับตำแหน่งบนแผนที่แล้ว)'];")
done()
