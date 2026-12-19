# v0.9.86 Sun Oasis in the Desert (src/js/22d_oasis.js): rest zone, Lumi + flag + warp target, ruined mural wall
# (chapter-3 mural step moved here; pillars now point to the oasis), back-of-wall painting m35, copper key -> Lumi
# (+20 storage), caravan merchant Zahir (2 h of every 6 h, 5 rare items, 1 each per visit). Garden code made zone-generic.
import os,sys,shutil
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
o=open(R+'/src/order.txt').read()
if 'js/22d_oasis.js' not in o:open(R+'/src/order.txt','w').write(o.replace('js/22c_garden.js\n','js/22c_garden.js\njs/22d_oasis.js\n'))
shutil.copy('/tmp/22d_oasis.js',R+'/src/js/22d_oasis.js')
sys.path.insert(0,R+'/tools')
from srcpatch import rep,done
rep("||(M.garden&&Math.hypot(x-M.garden.x,(y-M.garden.y)/.82)<M.garden.r+30);","||(M.garden&&Math.hypot(x-M.garden.x,(y-M.garden.y)/.82)<M.garden.r+30)||(M.oasis&&Math.hypot(x-M.oasis.x,(y-M.oasis.y)/M.oasis.e)<M.oasis.r+40)||(M.owall&&x>M.owall.x-40&&x<M.owall.x+M.owall.w+40&&y>M.owall.y-30&&y<M.owall.y+M.owall.h+80);")
rep("if(MAP.id==='mushwood')mwProps(t);if(MAP.garden)bfgProps(t);","if(MAP.id==='mushwood')mwProps(t);if(MAP.garden)bfgProps(t);if(MAP.oasis)oasProps(t);")
rep("if(MAP&&MAP.garden)bfgPush(Ls,t,vis);","if(MAP&&MAP.garden)bfgPush(Ls,t,vis);if(MAP&&MAP.oasis)oasPush(Ls,t,vis);")
rep("if(MAP.garden)bfgOver(t);else if(BFG.was)bfgHud(t);","if(MAP.garden)bfgOver(t);else if(MAP.oasis)oasOver(t);else{if(BFG.was||BFG.an)bfgHud(t);if(typeof OAS!=='undefined'&&OAS.bk)oasBtn(t)}")
rep("KOUT[M.id]={n:'ลูมิ (จุดพัก)',k:'kout',x:G?G.x+90:side?A.x+60:A.x+95,y:G?G.y+62:side?A.y-95:A.y-15,","KOUT[M.id]={n:'ลูมิ (จุดพัก)',k:'kout',x:M.kpos?M.kpos.x:G?G.x+90:side?A.x+60:A.x+95,y:M.kpos?M.kpos.y:G?G.y+62:side?A.y-95:A.y-15,")
rep("function openNpc(n){if(n.k==='fq'){fqUI(n);return}","function openNpc(n){if(n.k==='cvan'){cvanUI(n);return}if((n.k==='stor'||n.k==='kout')&&oasKeyTalk(n))return;if(n.k==='fq'){fqUI(n);return}")
rep("{k:'mural',t:'อ่านภาพบนผนังกลางวิหาร',map:'desert',P:[[1100,330]],pics:","{k:'mural',t:'ตามแสงไปอ่านภาพบนซากกำแพงที่โอเอซิส',map:'desert',P:[[1407,1160]],ow:1,pics:")
rep("'เสาฝั่งเหนือสว่าง… ผนังกลางวิหารเปิดออก'","'เสาฝั่งเหนือสว่าง… แสงทั้งสี่พุ่งไปทางโอเอซิสกลางทะเลทราย'")
rep(" else{g.fillStyle='rgba(0,0,0,.25)';el(0,2,34,7);g.fillStyle='#b89c6c';rr(-34,-56,68,56,4);"," else if(!S.ow){g.fillStyle='rgba(0,0,0,.25)';el(0,2,34,7);g.fillStyle='#b89c6c';rr(-34,-56,68,56,4);")
rep("const VER='0.9.85',NEWSD='19 ธ.ค.',NEWSN=69;","const VER='0.9.86',NEWSD='19 ธ.ค.',NEWSN=70;")
rep("ลองไปสังเกตซุ้มหินในสวนดูนะ'];","ลองไปสังเกตซุ้มหินในสวนดูนะ','โอเอซิสสุริยา กลางทะเลทราย: จุดพักฟื้น HP/SP ×3 มีลูมิกับธง ซากกำแพงภาพปริศนาบท 3 ย้ายมาอยู่ที่นี่ และมีพ่อค้าคาราวานซาฮีร์แวะมาเป็นช่วง ๆ ขายของหายากราคาสูง'];")
done()
# --- direct edits after done() ---
p=R+'/src/js/22c_garden.js';s=open(p).read()
s=s.replace("const inGarden=(x,y)=>{const G=MAP&&MAP.garden;if(!G)return false;const dx=x-G.x,dy=(y-G.y)/BFGY;","const inGarden=(x,y)=>{const G=MAP&&(MAP.garden||MAP.oasis);if(!G)return false;const dx=x-G.x,dy=(y-G.y)/(G.e||BFGY);")
s=s.replace("function bfgPush2(m){const G=MAP&&MAP.garden;if(!G)return;let dx=m.x-G.x,dy=(m.y-G.y)/BFGY,","function bfgPush2(m){const G=MAP&&(MAP.garden||MAP.oasis);if(!G)return;const E=G.e||BFGY;let dx=m.x-G.x,dy=(m.y-G.y)/E,")
s=s.replace("m.x=G.x+dx*k;m.y=G.y+dy*k*BFGY}}","m.x=G.x+dx*k;m.y=G.y+dy*k*E}}")
s=s.replace("BFG.el.style.opacity=on?1:0;\n  if(on&&t-BFG.ban>600000){BFG.ban=t;bfgBanner()}}","if(on){const oa=!!(MAP&&MAP.oasis);BFG.el.textContent=oa?'💧 พักที่โอเอซิส · ฟื้น HP/SP ×3':'🌸 พักในสวน · ฟื้น HP/SP ×3';BFG.el.style.background=oa?'rgba(16,56,70,.88)':'rgba(20,60,40,.85)';BFG.el.style.borderColor=oa?'#7ae0f0':'#7dff9a';BFG.el.style.color=oa?'#d8f8ff':'#d8ffe0'}BFG.el.style.opacity=on?1:0;\n  const bk='ban'+(MAP&&MAP.id);if(on&&t-(BFG[bk]||-1e9)>600000){BFG[bk]=t;bfgBanner()}}")
s=s.replace("d.innerHTML='<div style=\"font:800 22px Mitr,sans-serif;letter-spacing:1px\">🦋 สวนผีเสื้อแสงจันทร์</div><div style=\"font:500 12px Mitr,sans-serif;opacity:.9;margin-top:2px\">ที่ที่ป่านิลวันเงียบที่สุด</div>';","const oa=!!(MAP&&MAP.oasis);d.innerHTML=oa?'<div style=\"font:800 22px Mitr,sans-serif;letter-spacing:1px\">🌴 โอเอซิสสุริยา</div><div style=\"font:500 12px Mitr,sans-serif;opacity:.9;margin-top:2px\">แหล่งน้ำสุดท้ายกลางทะเลทราย</div>':'<div style=\"font:800 22px Mitr,sans-serif;letter-spacing:1px\">🦋 สวนผีเสื้อแสงจันทร์</div><div style=\"font:500 12px Mitr,sans-serif;opacity:.9;margin-top:2px\">ที่ที่ป่านิลวันเงียบที่สุด</div>';")
for k in ["(MAP.garden||MAP.oasis)","BFG[bk]","const oa=!!(MAP&&MAP.oasis);d.innerHTML"]:assert k in s,k
open(p,'w').write(s)
p=R+'/src/js/34b_murals.js';s=open(p).read()
if 'm35(c,w,h)' not in s:
    i=s.index('\n};\n\nreturn MURAL2})();');s=s[:i]+open('/tmp/m35.js').read().rstrip('\n')+s[i:];open(p,'w').write(s)
p=R+'/src/data/items.json';t=open(p).read()
if '"ckey"' not in t:
    import json
    it={'n':'กุญแจทองแดงเก่า','k':'etc','ic':'gem','c':'#c07a3a','w':0,'s':0,'nt':1,'d':'กุญแจสลักลายใบไม้ เจอในกอกกที่โอเอซิสสุริยา · เข้าชุดกับพวงกุญแจของใครบางคน'}
    b=t.rstrip();b=b[:b.rfind('}')].rstrip();open(p,'w').write(b+',\n "oasis":{\n  "ckey":'+json.dumps(it,ensure_ascii=False,separators=(',',':'))+'}\n}\n')
os.system(f'cd {R} && python3 tools/build.py >/dev/null')
