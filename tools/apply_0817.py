P='/home/claude/work/proj/';F=P+'mockups/fx/'
s=open(P+'index.html').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:90],s.count(a));s=s.replace(a,b)
js=open(F+'others.js').read()
js=js.replace("const MFX2={\n","Object.assign(MFX,{\n",1)
assert js.rstrip().endswith("};");js=js.rstrip()[:-2]+"});\n"
assert 'window.__' not in js and 'MFX2' not in js
js=js.replace('/* ===== VFX kit part 3: archer, priest, thief, merchant lines ===== */','/* ===== VFX kit (v0.8.17: archer, priest, thief, merchant skill effects) ===== */')
rep("function addFx(k,x,y,x2,y2,d,extra){",js+"\nfunction addFx(k,x,y,x2,y2,d,extra){")
rep("if(MFX[k]){vQual=GFX===0?0:Math.min((o||GFX<2||CROWD)?1:2,vPerf>40?0:vPerf>24?1:2);let r=null;try{r=MFX[k](x1,y1,x2,y2,c,t)}",
    "const _F=MFX[k0]||MFX[k];if(_F){vQual=GFX===0?0:Math.min((o||GFX<2||CROWD)?1:2,vPerf>40?0:vPerf>24?1:2);let r=null;try{r=_F(x1,y1,x2,y2,c,t,dmg)}")
rep("VLIT={boom:1,lbolt:1,pillar:1,glow:1,circle:1,trail:1};","VLIT={boom:1,lbolt:1,pillar:1,glow:1,circle:1,trail:1,ray:1,cone:1};")
rep("const VER='0.8.16',NEWSD='3 ธ.ค.',NEWSN=3;","const VER='0.8.17',NEWSD='3 ธ.ค.',NEWSN=4;")
NEWS=["🏹 เอฟเฟกต์สกิลใหม่สายธนู: ศรเล็งตายลำแสงมรกต · พายุศรห่าลูกธนู · เหยี่ยวพุ่งฟันขนนกปลิว · กับดักระเบิดลูกไฟ",
 "✝️ สายพระ: เสาแสงทองจากฟ้า · วงแหวนชำระบาปกางเขนหมุน · ชุบชีวิตขนนกเทวดา · บัฟแต่ละตัวมีลุคของตัวเอง",
 "🗡️ สายโจร/นักฆ่า: ผลึกเงาแทงจากพื้น · กากบาทพิฆาตพื้นแตก · มีดเงาหมุนบิน · ฟองพิษ",
 "⚒️ สายพ่อค้า/ช่าง: เหรียญกระจาย · รถเข็นทองหล่นกระแทก · ค้อนพื้นแตก · ปืนใหญ่ลูกเหล็ก · พายุขวาน · พ่นไฟลำจริง"]
i=s.index("NEWS=[");j=s.index("'];",i)
s=s[:j]+"','"+"','".join(NEWS)+s[j:]
open(P+'index.html','w').write(s);print('applied')
