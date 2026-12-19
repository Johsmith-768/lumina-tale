# v0.9.85 Garden ↔ Lumina murals: the Butterfly Garden is where Lumina knelt in mural 4.
# - Stone arch: "🔍 สังเกตซุ้มหิน" button when close (bfgArchBtn). After the chapter-3 mural it shows mural 4 + the reveal;
#   the first time, the gold butterfly gives "กลีบดอกแรก" (fpetal, non-trade, once, me.cn.fpetal) and new mural m6 "ดอกแรก".
# - Lumi (rest point) in the garden says garden lines (BFGL) once mural 4 was seen.
import os,sys,json
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
sys.path.insert(0,R+'/tools')
from srcpatch import rep,done
rep("function npcSay(n,t){const L=NPCL[n.k];","function npcSay(n,t){const L=(n.k==='kout'&&MAP&&MAP.garden&&typeof bfgSeen4==='function'&&bfgSeen4())?BFGL:NPCL[n.k];")
rep("function bfgHud(t){const on=","function bfgHud(t){bfgArchBtn(t);const on=")
rep("const VER='0.9.84',NEWSD='19 ธ.ค.',NEWSN=68;","const VER='0.9.85',NEWSD='19 ธ.ค.',NEWSN=69;")
rep("วาร์ปไปป่านิลวันจะโผล่ในสวนเลย'];","วาร์ปไปป่านิลวันจะโผล่ในสวนเลย','สวนผีเสื้อมีความลับ: ใครดูภาพบนผนังวิหารครบแล้ว ลองไปสังเกตซุ้มหินในสวนดูนะ'];")
done()
# direct edits after done() (srcpatch caches what it loaded)
g=open(R+'/src/js/22c_garden.js').read()
if 'bfgSeen4' not in g.split('function bfgHud')[0] and 'function bfgSeen4' not in g:open(R+'/src/js/22c_garden.js','w').write(g.rstrip('\n')+'\n'+open('/tmp/g85.js').read())
s=open(R+'/src/js/34b_murals.js').read()
if 'm6(c,w,h)' not in s:
    i=s.index('\n};\n\nreturn MURAL2})();');s=s[:i]+open('/tmp/m6.js').read().rstrip('\n')+s[i:];open(R+'/src/js/34b_murals.js','w').write(s)
p=R+'/src/data/items.json';t=open(p).read()
if '"fpetal"' not in t:
    it={'n':'กลีบดอกแรก','k':'etc','ic':'gem','c':'#ffd86a','w':0,'s':0,'nt':1,'d':'กลีบดอกไม้ทองจากสวนผีเสื้อ ที่ที่ลูมินาแตะพื้นเป็นครั้งแรก · ได้ครั้งเดียว · ดูภาพที่ 6 ได้ที่ซุ้มหิน'}
    b=t.rstrip();b=b[:b.rfind('}')].rstrip();open(p,'w').write(b+',\n "garden":{\n  "fpetal":'+json.dumps(it,ensure_ascii=False,separators=(',',':'))+'}\n}\n')
os.system(f'cd {R} && python3 tools/build.py >/dev/null')
