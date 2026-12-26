import sys
sys.path.insert(0,'tools')
from srcpatch import rep,done
# 1. the low graphics level uses ready pictures of characters too (it painted everybody anew in every frame, so it was slower than the high level)
rep("function holdDraw(e,c,o,t){if(!(GFX>0)||g!==main||EMIN","function holdDraw(e,c,o,t){if(g!==main||EMIN")
rep("(o.__w?1:0)+NOSH+WFLY+NOGLW+'|'+(o.chT||0)","(o.__w?1:0)+NOSH+WFLY+NOGLW+(GFX>0?'':'L')+'|'+(o.chT||0)")
rep("(o.__w?1:0)+NOSH+NOGLW+(LK>0?'k':'')+NORIM+HTN+jy","(o.__w?1:0)+NOSH+NOGLW+(GFX>0?'':'L')+(LK>0?'k':'')+NORIM+HTN+jy")
# 2. one place that changes the level and throws away what was painted for the other one
rep("function setGfx(v){GFX=v;try{localStorage.setItem('lumina-gfx',String(v))}catch(e){}DRSP=1;applyGfx();DCACHE={};MSPR.clear();dresK=0}",
"function gfxTo(v){GFX=v;DRSP=1;applyGfx();DCACHE={};MSPR.clear();dresK=0;for(const[k,F]of HFS)hDrop(HFS,k,F);for(const[k,F]of HFO)hDrop(HFO,k,F);HFB=HOB=0;HLD.clear();HMF=null}\nfunction setGfx(v){try{localStorage.setItem('lumina-gfx',String(v));localStorage.removeItem('lumina-gfxa')}catch(e){}gfxTo(v)}")
rep("function slowSave(){if(GFX>0){GFX=0;DRSP=1;applyGfx();DCACHE={};MSPR.clear();dresK=0}","function slowSave(){if(GFX>0)gfxTo(0);")
rep("if(GW.g0>0&&GFX===0){GFX=GW.g0;DRSP=1;applyGfx();DCACHE={};MSPR.clear();dresK=0}","if(GW.g0>0&&GFX===0)gfxTo(GW.g0);")
# 3. automatic level: remembered on this phone, one step higher tried again later; the time right after entering a map does not count
rep("let fs=0,fn=0,fl=0,ft0=0;\n const tick=t=>{if(fl&&me&&!document.hidden&&!gUser&&GFX>0){",
"""let fs=0,fn=0,fl=0,ft0=0;
 /* v0.9.9943: {g: level that ran well here, t: until when, n: how often it had to go down}. After t one level higher is tried again */
 let ga=null;if(!gUser){try{ga=JSON.parse(localStorage.getItem('lumina-gfxa'))}catch(e){}const v=ga&&[0,1].includes(ga.g)&&ga.t>0?Date.now()<ga.t?ga.g:ga.g+1:/Android|iPhone|Mobi/i.test(navigator.userAgent)&&((+navigator.deviceMemory||4)<=2||(+navigator.hardwareConcurrency||8)<=4)?1:GFX;if(v!==GFX){GFX=v;DRSP=1;applyGfx()}}
 const keep=()=>{const n=Math.min(4,(ga&&ga.n|0)+1);ga={g:GFX,t:Date.now()+[0,2,5,10,20][n]*864e5,n};try{localStorage.setItem('lumina-gfxa',JSON.stringify(ga))}catch(e){}};
 const tick=t=>{if(fl&&me&&fpWarm(performance.now())){fs=fn=0;ft0=t}else if(fl&&me&&!document.hidden&&!gUser&&GFX>0&&!(typeof GP!=='undefined'&&GP.on)){""")
rep("if(fn>5&&fs/fn>30){GFX--;DRSP=1;applyGfx();DCACHE={};MSPR.clear();dresK=0;toast(","if(fn>5&&fs/fn>30){gfxTo(GFX-1);keep();toast(")
# 4. fewer pixels did not help = the processor is the slow part: back to a sharp picture
rep("let k=0,sl=0,sls=0,em=0;","let k=0,sl=0,sls=0,em=0,b0=0,bn=0,nog=0;/* b0 = frame time before the picture was made coarser; at the last step, when that saved less than 15 %, the pixels are not what is slow: sharp again, next try after 3 min */")
rep("if(++bad>=2&&k<st.length-1){k=a>60?st.length-1:k+1;","if(k===st.length-1&&a<=60&&b0&&++bn>=2){if(a>b0*.85){k=1;DRS=1;DRSP=1;nog=t+180000;lockT=t+20000}b0=0;bn=0}else if(++bad>=2&&k<st.length-1&&(t>nog||a>60||k<1)){if(k<=1){b0=a;bn=0}k=a>60?st.length-1:k+1;")
rep("VER='0.9.9942',NEWSD='26 ธ.ค.',NEWSN=209;","VER='0.9.9943',NEWSD='26 ธ.ค.',NEWSN=210;")
rep("และเกมใช้หน่วยความจำน้อยลง'];","และเกมใช้หน่วยความจำน้อยลง','📱 มือถือที่ไม่แรงเล่นลื่นขึ้น โดยเฉพาะกราฟิกต่ำตอนมีคนเยอะ และเกมจำระดับกราฟิกที่เหมาะกับเครื่องให้'];")
done()
