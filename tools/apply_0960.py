# v0.9.60: combo/basic-attack slots survive reload + skill mastery (spare skill points into maxed active skills)
import sys;sys.path.insert(0,'tools')
from srcpatch import rep,add,done
# 1) load sanitiser kept only skills/items on the hotbar -> combos (c:N) and basic buttons (a:x) were wiped every login
rep("s.hot=hotNorm(hot).map(h=>hotOk(h)?h:'');","{const cbOk=h=>/^c:[0-3]$/.test(h)&&Array.isArray(s.cmb)&&s.cmb[+h[2]]&&Array.isArray(s.cmb[+h[2]].s)&&s.cmb[+h[2]].s.length>0;s.hot=hotNorm(hot).map(h=>hotOk(h)||isBA(h)||cbOk(h)?h:'')}")
# 2) skill mastery: me.skm={id:0..5}; only for active, learnable skills already at max level
rep("let CPK=1;const GMX=","let CPK=1;const SKM_MAX=5,skmOk=(s,id,sk)=>!!(SKL[id]&&!SKL[id].pas&&!SKL[id].free&&id!=='basic'&&((sk||{})[id]|0)>=SKL[id].max),skmN=id=>me&&me.skm?(me.skm[id]|0):0,skmK=id=>1+.02*skmN(id),skmSum=o=>Object.values(o||{}).reduce((a,v)=>a+(v|0),0);const GMX=")
rep("skp:me.skp,sk:me.sk,","skp:me.skp,sk:me.sk,skm:me.skm||{},")
rep("const cap=skCap(s);let n=0;","{const M={};for(const[id,v]of Object.entries(s.skm&&typeof s.skm==='object'?s.skm:{})){const k=cl(Math.floor(+v)||0,0,SKM_MAX);if(k&&skmOk(SKL[id],id,s.sk))M[id]=k}s.skm=M}const cap=skCap(s);let n=skmSum(s.skm);")
rep("if(n>cap){for(const id of Object.keys(s.sk))","if(n>cap){s.skm={};for(const id of Object.keys(s.sk))")
rep("function exec(id,m,l){CPK=me&&me.cp===id&&COPY3.includes(id)&&!(me.sk&&me.sk[id])?.7:1;","function exec(id,m,l){CPK=(me&&me.cp===id&&COPY3.includes(id)&&!(me.sk&&me.sk[id])?.7:1)*skmK(id);")
rep("function execG(id,x,y,l){CPK=me&&me.cp===id&&COPY3.includes(id)&&!(me.sk&&me.sk[id])?.7:1;","function execG(id,x,y,l){CPK=(me&&me.cp===id&&COPY3.includes(id)&&!(me.sk&&me.sk[id])?.7:1)*skmK(id);")
# delayed ground waves keep the caster's multiplier
rep("GZ.push({id,x,y,r:GAOE[id].r,t0:now(),dur,","GZ.push({id,x,y,r:GAOE[id].r,t0:now(),dur,k:CPK,")
rep("if(!w.done&&t>=w.at){w.done=1;try{w.fn()}catch(e){}}","if(!w.done&&t>=w.at){w.done=1;const o=CPK;CPK=z.k||1;try{w.fn()}catch(e){}CPK=o}")
rep("me.acd=t+(s.acd||500);","me.acd=t+Math.round((s.acd||500)*(1-.02*skmN(id)));")
# reset refunds mastery
rep("const skSpent=()=>{let n=0;","const skSpent=()=>{let n=skmSum(me.skm);")
rep("me.skr=(me.skr|0)+1;for(const id of Object.keys(me.sk))","me.skr=(me.skr|0)+1;me.skm={};for(const id of Object.keys(me.sk))")
# UI
rep("${s.acd?`<span>คูลดาวน์ ${(s.acd/1000).toFixed(1)} วิ</span>`:''}","${s.acd?`<span>คูลดาวน์ ${(s.acd*(1-.02*skmN(id))/1000).toFixed(1)} วิ</span>`:''}")
rep("'<div class=\"nx\">เลเวลเต็มแล้ว</div>'}","(skmOk(s,id,me.sk)?`<div class=\"nx\"><b>★ ชำนาญ ${skmN(id)}/${SKM_MAX}:</b> ดาเมจ +${skmN(id)*2}% · คูลดาวน์ −${skmN(id)*2}%${skmN(id)<SKM_MAX?` · ใช้แต้มสกิลที่เหลืออัปเพิ่มได้ (+2% / −2% ต่อแต้ม)`:' · เต็มแล้ว'}</div>`:'<div class=\"nx\">เลเวลเต็มแล้ว</div>')}")
rep("<span>${l}/${s.max}${s.pas?' · ติดตัว':` · SP ${sp}`}</span>","<span>${l}/${s.max}${s.pas?' · ติดตัว':` · SP ${sp}`}${skmN(id)?` · <b class=\"skm\">★${skmN(id)}</b>`:''}</span>")
rep("${s.free?'':`<button class=\"skup\" data-up=\"${id}\" ${canUp(id)?'':'disabled'} aria-label=\"อัป ${esc(s.n)}\">+</button>`}","${s.free?'':skmOk(s,id,me.sk)?`<button class=\"skup mst\" data-mst=\"${id}\" ${me.skp>0&&skmN(id)<SKM_MAX?'':'disabled'} aria-label=\"ชำนาญ ${esc(s.n)}\">★</button>`:`<button class=\"skup\" data-up=\"${id}\" ${canUp(id)?'':'disabled'} aria-label=\"อัป ${esc(s.n)}\">+</button>`}")
rep(" else if(d.main){me.ms=d.main;"," else if(d.mst){const id=d.mst,s=SKL[id];if(me.skp>0&&skmOk(s,id,me.sk)&&skmN(id)<SKM_MAX){me.skm=me.skm||{};me.skm[id]=skmN(id)+1;me.skp--;sfx('buff',.6);toast(`★ ชำนาญ ${s.n} ${me.skm[id]}/${SKM_MAX}: ดาเมจ +${me.skm[id]*2}% · คูลดาวน์ −${me.skm[id]*2}%`);renderBar();save();skillUI()}}\n else if(d.main){me.ms=d.main;")
rep(".skup[disabled]{background:#dde3f0;color:#9aa3b8}",".skup[disabled]{background:#dde3f0;color:#9aa3b8}.skup.mst{background:linear-gradient(#ffcf4a,#f0a020);color:#fff;font-size:17px}.skup.mst[disabled]{background:#eee4c8;color:#c8b27a}.skm{color:#d99a10}")
rep("const VER='0.9.59',NEWSD='13 ธ.ค.',NEWSN=45;","const VER='0.9.60',NEWSD='13 ธ.ค.',NEWSN=46;")
rep("'🎨 มอนทุกตัวเหลือเส้นขอบดำแค่ขอบนอก ดูสะอาดตาขึ้น'];","'🎨 มอนทุกตัวเหลือเส้นขอบดำแค่ขอบนอก ดูสะอาดตาขึ้น','★ ชำนาญสกิล: สกิลกดใช้ที่เลเวลเต็มแล้ว ใช้แต้มสกิลที่เหลืออัปได้อีก 5 ขั้น ขั้นละ ดาเมจ +2% · คูลดาวน์ −2%','🔧 คอมโบและปุ่มพื้นฐานบนแถบสกิลไม่หายหลังปิดเกมแล้ว'];")
done()
