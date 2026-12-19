# v0.9.69: (1) batched glow removed: measured slower on the owner's phone (49 vs 56 fps) as well as in software.
# glowOn/glowOff are the plain per-part shadow again, with NOGLW (auto glow-off) kept; แสงอรุณ wings back to per-feather
# glow (skipped when NOGLW). (2) GM probe rewritten as paired A/B (normal before every setup) with auto 30-fps lock,
# auto glow-off and DRS paused; resize() honours GP.lr. (3) DRS step-back: avg frame < 18 ms (was 12.5, impossible at
# 60 Hz) and never judged while frames are capped at 30. (4) Perf bar shows "ล็อก30" when frames are capped.
import sys;sys.path.insert(0,'tools')
from srcpatch import rep,done
OLD="/* v0.9.67 glow batching: one blur per glowing item instead of one per drawn part */\nconst GB={c:null,x:null,st:[],ox:0,oy:0};\nconst GBW=[-26,-92,26,45],GBH=[-24,-82,24,-24],GBS=[-24,-32,24,32],GBF=[-46,-46,46,46];\nfunction gbBegin(col,bl,box){if(GB.st.length)gbEnd();if(NOGLW&&g===main){GB.st.push(null);return}if(g!==main||!GFX||GBOFF||box===1){g.shadowColor=col;g.shadowBlur=bl;g.shadowOffsetX=0;g.shadowOffsetY=0;GB.st.push(null);return}\n const T=g.getTransform(),B=box||GBW,m=bl*2.2+2,cw=main.canvas.width,ch=main.canvas.height;let X0=1e9,Y0=1e9,X1=-1e9,Y1=-1e9;\n for(const lx of[B[0],B[2]])for(const ly of[B[1],B[3]]){const X=T.a*lx+T.c*ly+T.e,Y=T.b*lx+T.d*ly+T.f;if(X<X0)X0=X;if(X>X1)X1=X;if(Y<Y0)Y0=Y;if(Y>Y1)Y1=Y}\n const x0=Math.max(0,Math.floor(X0-m)),y0=Math.max(0,Math.floor(Y0-m)),x1=Math.min(cw,Math.ceil(X1+m)),y1=Math.min(ch,Math.ceil(Y1+m));\n if(x1<=x0||y1<=y0){g.shadowColor=col;g.shadowBlur=bl;GB.st.push(null);return}\n const w=x1-x0,h=y1-y0;if(!GB.c){GB.c=document.createElement('canvas');GB.c.width=GB.c.height=64;GB.x=GB.c.getContext('2d')}\n if(GB.c.width<w||GB.c.height<h){GB.c.width=Math.max(GB.c.width,w+32);GB.c.height=Math.max(GB.c.height,h+32)}\n const x=GB.x;x.setTransform(1,0,0,1,0,0);x.globalAlpha=1;x.globalCompositeOperation='source-over';x.shadowBlur=0;x.clearRect(0,0,w,h);x.setTransform(T.a,T.b,T.c,T.d,T.e-x0,T.f-y0);GB.ox=x0;GB.oy=y0;\n x.fillStyle=g.fillStyle;x.strokeStyle=g.strokeStyle;x.lineWidth=g.lineWidth;x.lineCap=g.lineCap;x.lineJoin=g.lineJoin;\n GB.st.push({prev:g,col,bl,x0,y0,w,h});g=x}\nfunction gbEnd(){const s=GB.st.pop();if(!s){g.shadowBlur=0;g.shadowColor='transparent';return}\n g=s.prev;if(s.skip)return;g.save();g.setTransform(1,0,0,1,0,0);g.shadowColor=s.col;g.shadowBlur=s.bl;g.shadowOffsetY=0;\n g.shadowOffsetX=0;for(let i=0;i<=GBX;i++)g.drawImage(GB.c,0,0,s.w,s.h,s.x0,s.y0,s.w,s.h);g.restore()}\nlet GBOFF=1,GBX=2,NOGLW=0;\n"
NEW="""/* refine glow: plain shadow per drawn part; NOGLW (auto quality step 1) turns it off on the screen canvas */
let NOGLW=0;
function gbBegin(col,bl){if(NOGLW&&g===main)return;if(GFX){g.shadowColor=col;g.shadowBlur=bl;g.shadowOffsetX=0;g.shadowOffsetY=0}}
function gbEnd(){g.shadowBlur=0;g.shadowColor='transparent'}
"""
rep(OLD,NEW)
rep("function glowOn(l,t,bl,box){","function glowOn(l,t,bl){")
rep(",(bl||10)*(l>=10?1.75:l>=9?1.3:1)*k/2.4,box)}",",(bl||10)*(l>=10?1.75:l>=9?1.3:1)*k/2.4)}")
rep("if(HZK){if(o.hrf>=7)glowOn(o.hrf|0,t,10,GBH);","if(HZK){if(o.hrf>=7)glowOn(o.hrf|0,t,10);")
rep("function hatGlowOn(l,t){if(l>=7&&l<10&&GFX>0)glowOn(l,t,8,GBH)}","function hatGlowOn(l,t){if(l>=7&&l<10&&GFX>0)glowOn(l,t,8)}")
rep("if(r>=7&&GFX>0)glowOn(r,t,15,GBS);","if(r>=7&&GFX>0)glowOn(r,t,15);")
rep("if(o.wr>=7&&GFX>0)glowOn(o.wr,t,11,1);g.stroke();glowOff()","if(o.wr>=7&&GFX>0)glowOn(o.wr,t,11);g.stroke();glowOff()")
rep("  gbBegin('#ffe9a8',9,GBF);for(let r=0;r<2;r++)","  for(let r=0;r<2;r++)")
rep("g.fillStyle=gr;g.fill();g.strokeStyle='rgba(255,255,255,.9)'","g.fillStyle=gr;if(!NOGLW){g.shadowColor='#ffe9a8';g.shadowBlur=9}g.fill();g.shadowBlur=0;g.strokeStyle='rgba(255,255,255,.9)'")
rep("g.lineWidth=.6;g.stroke();g.restore()}gbEnd();\n  g.restore()},","g.lineWidth=.6;g.stroke();g.restore()}\n  g.restore()},")
rep("(g===main||g===EMLG||(GB.x&&g===GB.x))&&EMQ.length<400){a.M=g.getTransform();if(g===EMLG){a.M.e+=EMX;a.M.f+=EMY}else if(g===GB.x){a.M.e+=GB.ox;a.M.f+=GB.oy}",
    "(g===main||g===EMLG)&&EMQ.length<400){a.M=g.getTransform();if(g===EMLG){a.M.e+=EMX;a.M.f+=EMY}")
rep("FTL=0;GB.st.length=0;g=main;if(PERF){","FTL=0;g=main;if(PERF){")
# probe: pause auto fps, resize honours the 1x test
rep("function fpsAuto(n){if(FPM!=='auto'||document.hidden||","function fpsAuto(n){if(FPM!=='auto'||document.hidden||(typeof GP!=='undefined'&&GP.on)||")
rep("function resize(){DPR=Math.min(GFX===2&&CROWD?1.5:[1,1.5,2][GFX],devicePixelRatio||1);DPR=Math.max(Math.min(1,DPR),DPR*DRS);",
    "function resize(){DPR=Math.min(GFX===2&&CROWD?1.5:[1,1.5,2][GFX],devicePixelRatio||1);DPR=Math.max(Math.min(1,DPR),DPR*DRS);if(typeof GP!=='undefined'&&GP.lr)DPR=1;")
# DRS step-back that can actually happen at 60 Hz; never judged while capped at 30
rep("if(a&&a<12.5&&k>0&&t>lockT){if(++good>=5){","if(a&&a<18&&!FPSC&&k>0&&t>lockT){if(++good>=5){")
rep("else if(!(a&&a<12.5))good=0;","else if(!(a&&a<18&&!FPSC))good=0;")
rep("${NOGLW?' · เงาเรืองปิด':''}","${NOGLW?' · เงาเรืองปิด':''}${FPSC?' · ล็อก30'+(FPM==='auto'?' อัตโนมัติ':''):''}")
rep("🧪 ทดสอบการ์ดจอ (~45 วินาที, อยู่นิ่งๆ)","🧪 ทดสอบการ์ดจอ (~50 วินาที, อยู่นิ่งๆ)")
rep("const VER='0.9.68',NEWSD='19 ธ.ค.',NEWSN=53;","const VER='0.9.69',NEWSD='19 ธ.ค.',NEWSN=53;")
done()
