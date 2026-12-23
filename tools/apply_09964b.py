# v0.9.964 part 2: hold works for the own character (name in n), wing glow is baked once per wing frame instead of blurred every frame. (after apply_09964.py)
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from srcpatch import rep,done
rep("const id=o.name||o.id;if(!id||id===PCK)return false;","const id=o.name||o.n||o.id;if(!id||id===PCK)return false;")
p=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../src/js/20_dragon_wings_rainbow.js');s=open(p,encoding='utf-8').read()
a=s.index("  if(GFX>0&&hi){const ci=side>0?1:0,");b=s.index("  else{g.save();g.translate(side*3,-30);g.scale(side*sx,sy);g.rotate(rot);const sc=wingFrame(k,W,t,far,sfcKs());",a);c=s.index("\n",b)
rep(s[a:c],"""  const sc=wingFrame(k,W,t,far,sfcKs());g.save();g.translate(side*3,-30);g.scale(side*sx,sy);g.rotate(rot);
  /* glow: one blurred low-resolution picture per wing frame (wG…), pulsed with alpha; no blur on the screen (v0.9.964) */
  if(GFX>0&&hi&&!NOGLW&&sc){const fr=W.st?0:Math.floor((((t%WPER)+WPER)%WPER)/WPER*WNF),gl=sfcGet(`wG${k}${far?1:0}${fr}`,1.25,182,222,-50,-128,()=>{g.shadowColor=`rgb(${W.au})`;g.shadowBlur=9.5;g.drawImage(sc,-34,-112,150,190)});if(gl){const ga=g.globalAlpha;g.globalAlpha=ga*(.72+.28*pu);g.drawImage(gl,-50,-128,182,222);g.globalAlpha=ga}}
  if(sc)g.drawImage(sc,-34,-112,150,190);else W.draw(t,far);g.restore()}}""")
done()
