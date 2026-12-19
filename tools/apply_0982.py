# v0.9.82 painted story murals: the desert temple wall (chapter 3, four panels) and the undersea painting (chapter 7)
# are now real pictures drawn by code (src/js/34b_murals.js, MURW m1..m5), fading in one by one in the mural dialog.
# Each picture hides small symbols that foreshadow the secret story (claw shadows, the sinking key shard, the feather sun,
# Lumi's tent, the campfire statue, three crowns in the windows).
import os,shutil,sys
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
shutil.copy('/tmp/mural/34b_murals.js',R+'/src/js/34b_murals.js')
o=open(R+'/src/order.txt').read()
if 'js/34b_murals.js' not in o:open(R+'/src/order.txt','w').write(o.replace('js/34_story.js\n','js/34_story.js\njs/34b_murals.js\n'))
sys.path.insert(0,R+'/tools')
from srcpatch import rep,done
rep("{k:'mural',t:'อ่านภาพบนผนังกลางวิหาร',map:'desert',P:[[1100,330]],M:[","{k:'mural',t:'อ่านภาพบนผนังกลางวิหาร',map:'desert',P:[[1100,330]],pics:['m1','m2','m3','m4'],M:[")
rep("{k:'mural',h:'🖼️ ภาพวาดใต้สมุทร',map:'abyss',t:'ดูภาพวาดในห้องที่ลีไวอาธานเฝ้า',P:[[1300,1480]],M:[","{k:'mural',h:'🖼️ ภาพวาดใต้สมุทร',map:'abyss',t:'ดูภาพวาดในห้องที่ลีไวอาธานเฝ้า',P:[[1300,1480]],pics:['m5'],M:[")
rep("""${S.M.map((l,i)=>`<div style="background:rgba(255,248,225,.75);border-radius:9px;padding:8px 10px;margin:5px 0;color:#4a3410;font-size:14px;line-height:1.5${i===S.M.length-1?';font-style:italic;color:#7a2a2a':''}">${esc(l)}</div>`).join('')}</div><p class="note" style="margin-top:6px">ขนนกแสงชิ้นต่อไปรออยู่ที่ลูมิ…</p>`,null,'sqm')}""",
"""${S.M.map((l,i)=>`<div style="background:rgba(255,248,225,.75);border-radius:9px;padding:8px 10px;margin:5px 0;color:#4a3410;font-size:14px;line-height:1.5${i===S.M.length-1?';font-style:italic;color:#7a2a2a':''}">${S.pics&&S.pics[i]?`<canvas data-mur="${S.pics[i]}" style="display:block;width:100%;border-radius:6px;margin:0 0 6px;opacity:0;transition:opacity .9s;box-shadow:0 2px 6px rgba(60,30,10,.35)"></canvas>`:''}${esc(l)}</div>`).join('')}</div><p class="note" style="margin-top:6px">ขนนกแสงชิ้นต่อไปรออยู่ที่ลูมิ…</p>`,null,'sqm');if(S.pics)requestAnimationFrame(()=>murPaint($('#dB')))}""")
rep("const VER='0.9.81',NEWSD='19 ธ.ค.',NEWSN=65;","const VER='0.9.82',NEWSD='19 ธ.ค.',NEWSN=66;")
rep("ดูได้ที่หน้าแรกและ ☰ → ตั้งค่า → เกี่ยวกับเกม'];","ดูได้ที่หน้าแรกและ ☰ → ตั้งค่า → เกี่ยวกับเกม','ภาพปริศนาลูมินา: ภาพบนผนังวิหาร (บท 3) และภาพวาดใต้สมุทร (บท 7) เป็นภาพวาดจริงแล้ว ลองสังเกตรายละเอียดเล็ก ๆ ในภาพดูนะ'];")
done()
