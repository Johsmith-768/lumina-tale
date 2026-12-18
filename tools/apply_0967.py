# v0.9.67: glow batching. Refine glow (+7..+10 weapons, shields, hats) and the แสงอรุณ wings used one shadowBlur pass
# per drawn part (13-20 per character per frame); a phone's GPU spends most of the frame on those. Now parts between
# gbBegin/gbEnd draw to a scratch canvas with the SAME transform as the screen, and the screen gets ONE blurred drawImage
# of just the bounding square. Off the main canvas (sprite baking) nothing changes. GM probe: repeats "ปกติ" at the end
# (shows heating drift); opaque-canvas option removed (green screen on the owner's Android).
import sys;sys.path.insert(0,'tools')
from srcpatch import rep,done
GB=r"""/* v0.9.67 glow batching: one blur per glowing item instead of one per drawn part */
const GB={c:null,x:null,st:[]};
function gbBegin(col,bl){if(GB.st.length)gbEnd();if(g!==main||!GFX||GBOFF){g.shadowColor=col;g.shadowBlur=bl;g.shadowOffsetX=0;g.shadowOffsetY=0;GB.st.push(null);return}
 const T=g.getTransform(),k=Math.hypot(T.a,T.b)||1,R=Math.ceil(105*k+bl*2.5),cw=main.canvas.width,ch=main.canvas.height;
 if(!GB.c){GB.c=document.createElement('canvas');GB.x=GB.c.getContext('2d')}if(GB.c.width!==cw||GB.c.height!==ch){GB.c.width=cw;GB.c.height=ch}
 const x0=Math.max(0,Math.floor(T.e-R)),y0=Math.max(0,Math.floor(T.f-R)),x1=Math.min(cw,Math.ceil(T.e+R)),y1=Math.min(ch,Math.ceil(T.f+R));
 if(x1<=x0||y1<=y0){GB.st.push({skip:1,prev:g});g=GB.x;g.setTransform(T);return}
 const x=GB.x;x.setTransform(1,0,0,1,0,0);x.globalAlpha=1;x.globalCompositeOperation='source-over';x.shadowBlur=0;x.clearRect(x0,y0,x1-x0,y1-y0);x.setTransform(T);
 x.fillStyle=g.fillStyle;x.strokeStyle=g.strokeStyle;x.lineWidth=g.lineWidth;x.lineCap=g.lineCap;x.lineJoin=g.lineJoin;
 GB.st.push({prev:g,col,bl,x0,y0,w:x1-x0,h:y1-y0});g=x}
function gbEnd(){const s=GB.st.pop();if(!s){g.shadowBlur=0;g.shadowColor='transparent';return}
 g=s.prev;if(s.skip)return;g.save();g.setTransform(1,0,0,1,0,0);g.shadowColor=s.col;g.shadowBlur=s.bl;g.shadowOffsetX=0;g.shadowOffsetY=0;g.drawImage(GB.c,s.x0,s.y0,s.w,s.h,s.x0,s.y0,s.w,s.h);g.restore()}
let GBOFF=0;
function glowOn(l,t,bl){"""
rep("function glowOn(l,t,bl){",GB)
rep("g.shadowColor=`rgba(${r},${g2},${b},${l>=10?1:(l>=9?.95:.8)*p})`;const T=g.getTransform(),k=Math.hypot(T.a,T.b)||1;g.shadowBlur=(bl||10)*(l>=10?1.75:l>=9?1.3:1)*k/2.4;g.shadowOffsetX=0;g.shadowOffsetY=0}",
    "const T=g.getTransform(),k=Math.hypot(T.a,T.b)||1;gbBegin(`rgba(${r},${g2},${b},${l>=10?1:(l>=9?.95:.8)*p})`,(bl||10)*(l>=10?1.75:l>=9?1.3:1)*k/2.4)}")
rep("function glowOff(){g.shadowBlur=0;g.shadowColor='transparent'}","function glowOff(){gbEnd()}")
# emissive lights recorded while drawing into the scratch layer keep their screen transform
rep("(g===main||g===EMLG)&&EMQ.length<400","(g===main||g===EMLG||(GB.x&&g===GB.x))&&EMQ.length<400")
# แสงอรุณ wings: 9 feathers per side each blurred -> one blur per side
rep("g.fillStyle=gr;g.shadowColor='#ffe9a8';g.shadowBlur=9;g.fill();g.shadowBlur=0;g.strokeStyle='rgba(255,255,255,.9)'","g.fillStyle=gr;g.fill();g.strokeStyle='rgba(255,255,255,.9)'")
rep("  for(let r=0;r<2;r++)for(let i=0;i<(r?4:5);i++){const a=(side?-3.02+i*.24+r*.12:-1.5+i*.22+r*.11)",
    "  gbBegin('#ffe9a8',9);for(let r=0;r<2;r++)for(let i=0;i<(r?4:5);i++){const a=(side?-3.02+i*.24+r*.12:-1.5+i*.22+r*.11)")
# a thrown error mid-draw must never leave g on the scratch layer
rep("FTL=0;g=main;if(PERF){","FTL=0;GB.st.length=0;g=main;if(PERF){")
# probe: baseline again at the end; no opaque canvas
rep("const cv=$('#cv'),main=cv.getContext('2d',(()=>{try{if(localStorage.getItem('lumina-cvop')==='1')return{alpha:false}}catch(e){}})());let g=main;",
    "const cv=$('#cv'),main=cv.getContext('2d');let g=main;try{localStorage.removeItem('lumina-cvop')}catch(e){}")
rep("<button data-gmcvop=\"1\" style=\"width:100%;margin:0 0 8px\">ผืนผ้าใบทึบ (alpha:false): <b>${CVOP?'เปิด':'ปิด'}</b> · รีโหลดเอง</button>","")
rep("['ปิดทั้งหมด',{ns:1,nl:1,na:1,nh:1,lr:1}]","['ปิดทั้งหมด',{ns:1,nl:1,na:1,nh:1,lr:1}],['ปกติ (ซ้ำ)',{}]")
rep("(~35 วินาที)","(~40 วินาที)")
rep("🧪 ทดสอบการ์ดจอ (~35 วินาที, อยู่นิ่งๆ)","🧪 ทดสอบการ์ดจอ (~40 วินาที, อยู่นิ่งๆ)")
rep("<b>🧪 ทดสอบการ์ดจอ</b> · ผืนผ้าใบทึบ ${CVOP?'เปิด':'ปิด'} · กราฟิก","<b>🧪 ทดสอบการ์ดจอ</b> v${VER} · กราฟิก")
rep("const VER='0.9.66',NEWSD='18 ธ.ค.',NEWSN=51;","const VER='0.9.67',NEWSD='18 ธ.ค.',NEWSN=52;")
rep("ปิดได้ที่ ตั้งค่า → ฉากเคลื่อนไหว'];","ปิดได้ที่ ตั้งค่า → ฉากเคลื่อนไหว','ลื่นขึ้นบนมือถือ: แสงเรืองของอาวุธ/โล่/หมวกตีบวก +7 ขึ้นไป และปีกแสงอรุณ วาดเงาเรืองครั้งเดียวต่อชิ้น (เดิมทีละส่วน 13–20 ครั้ง)'];")
done()
