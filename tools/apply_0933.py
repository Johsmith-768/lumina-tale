import sys
P=sys.argv[1] if len(sys.argv)>1 else 'index.html'
s=open(P).read()
def rep(a,b,n=1):
    global s;c=s.count(a);assert c==n,(a[:70],c);s=s.replace(a,b)
# 12 character slots, shown as 2 pages of 6 on the select screen
rep("3 character slots","12 character slots (2 pages of 6)")
rep("const NSLOT=6;let slots=[null,null,null,null,null,null],selSlot=0;","const NSLOT=12;let slots=Array(12).fill(null),selSlot=0,SPG=0;")
rep("o={slots:[null,null,null,null,null,null],sel:0}","o={slots:Array(12).fill(null),sel:0}")
rep("/^s([0-5])$/.exec(d.id);if(!m)continue;const v=d.data(),i=+m[1];","/^s(\\d{1,2})$/.exec(d.id);if(!m||+m[1]>=NSLOT)continue;const v=d.data(),i=+m[1];")
rep("selSlot=cl(o.sel|0,0,NSLOT-1);if(!valid(slots[selSlot])){const i=slots.findIndex(valid);if(i>=0)selSlot=i}}","selSlot=cl(o.sel|0,0,NSLOT-1);if(!valid(slots[selSlot])){const i=slots.findIndex(valid);if(i>=0)selSlot=i}SPG=selSlot/6|0}")
rep("}).join('');\n const s=slots[selSlot],ok=valid(s);","}).filter((_,i)=>(i/6|0)===SPG).join('')+sxPager();\n const s=slots[selSlot],ok=valid(s);")
rep("</small></button>`).join('')}</div>`}","</small></button>`).filter((_,i)=>(i/6|0)===SPG).join('')}</div>${sxPager()}`}")
rep("function renderSlots(){","function sxPager(){const n=p=>slots.slice(p*6,p*6+6).filter(valid).length;return`<div class=\"sxPg\"><button data-spg=\"-1\" ${SPG?'':'disabled'} aria-label=\"หน้าก่อน\">‹</button><span>${[0,1].map(p=>`<i class=\"${p===SPG?'on':''}\"></i>`).join('')} หน้า ${SPG+1}/2 · ${n(SPG)}/6 ตัว</span><button data-spg=\"1\" ${SPG<1?'':'disabled'} aria-label=\"หน้าถัดไป\">›</button></div>`}\ndocument.addEventListener('click',e=>{const b=e.target.closest('[data-spg]');if(!b)return;SPG=cl(SPG+(+b.dataset.spg),0,1);try{sfx('ui',.6)}catch(_){}renderSlots()});\nfunction renderSlots(){")
rep(".row6{display:grid;",".sxPg{grid-column:1/-1;display:flex;align-items:center;justify-content:center;gap:12px;margin:4px 0 2px;color:#fff;font-family:'Mitr',sans-serif;font-size:13px}.sxPg button{width:38px;height:34px;min-height:0;padding:0;border-radius:12px;border:2px solid rgba(255,255,255,.5);background:rgba(20,30,60,.55);color:#fff;font-size:20px;line-height:1}.sxPg button:disabled{opacity:.3}.sxPg span{display:flex;align-items:center;gap:5px}.sxPg i{width:7px;height:7px;border-radius:50%;background:rgba(255,255,255,.35)}.sxPg i.on{background:#ffd54a}\n.row6{display:grid;")
rep("const VER='0.9.32',NEWSD='11 ธ.ค.',NEWSN=19;","const VER='0.9.33',NEWSD='11 ธ.ค.',NEWSN=20;")
rep("ภารกิจรายสัปดาห์ยังอยู่ครบ'];","ภารกิจรายสัปดาห์ยังอยู่ครบ','👥 ช่องตัวละครเพิ่มเป็น 12 ช่อง (2 หน้า หน้าละ 6) · กดลูกศรใต้รายชื่อเพื่อเปลี่ยนหน้า'];")
open(P,'w').write(s);print('ok')
