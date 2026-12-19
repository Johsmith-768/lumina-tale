# v0.9.70 new-player path (src/js/35b_newbie.js): level-gated menu (MLK) + unlock toast and "ใหม่" chip on ☰,
# story arrow on by default under Lv 40 (sq.nd), multi-map routing (mapHop) + kill/boss targets for the arrow,
# boss timers hidden while far below the boss level, menu hint placed under the HUD/story line.
import sys;sys.path.insert(0,'tools')
from srcpatch import rep,done
rep("hudT=t+100;try{tgFrame()}catch(e){}","hudT=t+100;try{tgFrame()}catch(e){}try{mlkApply()}catch(e){}")
rep("logAdd(`<span class=\"l\">Base Level ${me.lv}!</span>`)}starTick();","logAdd(`<span class=\"l\">Base Level ${me.lv}!</span>`);try{mlkLv(me.lv)}catch(e){}}starTick();")
rep("function sqS(){if(!me)return null;const q=me.sq&&typeof me.sq==='object'?me.sq:(me.sq={c:1,s:0,n:0,g:0});return q}",
    "function sqS(){if(!me)return null;const q=me.sq&&typeof me.sq==='object'?me.sq:(me.sq={c:1,s:0,n:0,g:0});if(!q.nd)sqNavDefault(q);return q}")
rep("g:(q.g|0)&255,nv:q.nv?1:0}}","g:(q.g|0)&255,nv:q.nv?1:0,nd:q.nd?1:0}}")
rep(" if(S.map&&S.map!==MAP.id){const p=(MAP.portals||[]).find(p=>p.to===S.map);return p?{x:p.x,y:p.y}:null}",
    " if(S.map&&S.map!==MAP.id){const h=mapHop(MAP.id,S.map),p=(MAP.portals||[]).find(p=>p.to===(h||S.map));return p?{x:p.x,y:p.y}:null}\n if(S.k==='kill'||S.k==='boss'){let b=null,bd=1e9;for(const m of mobs.values()){const T=MT[m.t];if(!T||m.dying||(S.k==='boss'?!(T.boss||(S.mini&&T.mini)):(T.boss||T.minion)))continue;const d=dist(me.x,me.y,m.rx,m.ry);if(d<bd){bd=d;b=m}}return b?{x:b.rx,y:b.ry}:null}")
rep("#mhint{position:fixed;","#iMenu.mnew::before{content:'ใหม่';position:absolute;left:50%;bottom:-7px;transform:translateX(-50%);background:#2fbf6a;color:#fff;font:600 10px Mitr,sans-serif;padding:1px 7px;border-radius:9px;box-shadow:0 2px 6px rgba(0,0,0,.3);pointer-events:none;z-index:2}\n#mhint{position:fixed;")
rep("const VER='0.9.69',NEWSD='19 ธ.ค.',NEWSN=53;","const VER='0.9.70',NEWSD='19 ธ.ค.',NEWSN=54;")
rep("'แก้อาวุธสั่นตอนบินเฉียง (ท่าทางตอนบินไม่ผูกกับตำแหน่งบนแผนที่แล้ว)'];","'แก้อาวุธสั่นตอนบินเฉียง (ท่าทางตอนบินไม่ผูกกับตำแหน่งบนแผนที่แล้ว)','มือใหม่เล่นง่ายขึ้น: เมนูค่อยๆ เปิดตามเลเวล · ลูกศรนำทางเควสหลักเปิดให้อัตโนมัติ (ต่ำกว่า Lv 40) และชี้ทางข้ามหลายแมพ ชี้มอนหรือบอสที่ต้องล่า'];")
done()
