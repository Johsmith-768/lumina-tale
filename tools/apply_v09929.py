import sys
sys.path.insert(0,'tools')
from srcpatch import rep,done
# resolution controller: very slow frames count too, and a very slow phone goes straight to the lowest step
rep("const st=[1,1,.85,.72,.6];let k=0;","const st=[1,1,.85,.72,.6,.5];let k=0,sl=0,sls=0,em=0;/* v0.9.9929: frames of 250 ms and more count when there are at least three in a window (one alone is a hiccup) */")
rep("const d=t-fl;if(d<250){fs+=d;fn++}if(!t0)t0=t;if(t-t0>2000){const a=fn>20?fs/fn:0;\n   if(fpWarm(performance.now())){good=0;bad=0}else if(a>24){if(++bad>=2&&k<st.length-1){k++;",
"const d=t-fl;if(d<250){fs+=d;fn++}else if(d<2500){sls+=d;sl++}if(!t0)t0=t;if(t-t0>2000){const a=sl>=3?(fs+sls)/(fn+sl):fs>1100?fs/fn:0;sl=0;sls=0;\n   if(fpWarm(performance.now())){good=0;bad=0;em=0}else if(a>24){em=a>80&&k===st.length-1?em+1:0;if(em>=3){em=-1e9;slowSave()}if(++bad>=2&&k<st.length-1){k=a>60?st.length-1:k+1;")
rep("}}}else bad=0;\n   if(a&&a<18","}}}else{bad=0;if(a)em=Math.min(em,0)}\n   if(a&&a<18")
rep("/* auto quality: only while the player","/* still crawling at the lowest sharpness: the browser has most likely lost the graphics chip. Lowest graphics for this visit only (the player's own setting is not touched) */\nfunction slowSave(){if(GFX>0){GFX=0;DRSP=1;applyGfx();DCACHE={};MSPR.clear();dresK=0}toast('🐢 เครื่องวาดภาพช้ามาก เปิดโหมดประหยัดให้ชั่วคราว · ปิดแอปเบราว์เซอร์ให้สนิทแล้วเปิดใหม่ จะลื่นเหมือนเดิม')}\n/* auto quality: only while the player")
rep("const d=t-fl;if(d<250){fs+=d;fn++}if(!ft0)ft0=t;if(t-ft0>6000){if(fn>30&&fs/fn>30)","const d=t-fl;if(d<1500){fs+=d;fn++}if(!ft0)ft0=t;if(t-ft0>6000){if(fn>5&&fs/fn>30)")
# edge of the map: only the part outside the land gets the far view; the plain colour is skipped when nothing of it can be seen
rep("g.setTransform(DPR,0,0,DPR,0,0);g.fillStyle=MAP?MAP.bg:'#24461f';g.fillRect(0,0,W,H);if(!MAP)return;","if(!MAP){g.setTransform(DPR,0,0,DPR,0,0);g.fillStyle='#24461f';g.fillRect(0,0,W,H);return}")
rep(" g.setTransform(DPR*Z,0,0,DPR*Z,DPR*(W/2-cam.x*Z+shx),"," g.fillStyle=MAP.bg;if(!edgeFull()){g.setTransform(DPR,0,0,DPR,0,0);g.fillRect(0,0,W,H)}\n g.setTransform(DPR*Z,0,0,DPR*Z,DPR*(W/2-cam.x*Z+shx),")
rep("g.fillStyle=p;g.fillRect(v.x0,v.y0,v.x1-v.x0,v.y1-v.y0)}return false};",
"g.fillStyle=p;const m=60,X0=v.x0-m,X1=v.x1+m,Y0=v.y0-m,Y1=v.y1+m,o=3;/* four strips, 3 px under the land so no seam shows */if(v.y0<0)g.fillRect(X0,Y0,X1-X0,Math.min(Y1,o)-Y0);if(v.y1>WS)g.fillRect(X0,Math.max(Y0,WS-o),X1-X0,Y1-Math.max(Y0,WS-o));if(v.x0<0)g.fillRect(X0,Y0,Math.min(X1,o)-X0,Y1-Y0);if(v.x1>WS)g.fillRect(Math.max(X0,WS-o),Y0,X1-Math.max(X0,WS-o),Y1-Y0)}return false};\nedgeFull=()=>{const v=vw(),m=60;if(v.x0>=m&&v.y0>=m&&v.x1<=WS-m&&v.y1<=WS-m)return true;const c=cfg();return !!c&&(c.t==='rim'||c.t==='woods')&&v.x1>v.x0};")
rep("g.fillRect(v.x0,v.y0,v.x1-v.x0,v.y1-v.y0);return true}","g.fillRect(v.x0-60,v.y0-60,v.x1-v.x0+120,v.y1-v.y0+120);return true}")
rep("let edgeBack=null,","let edgeFull=()=>false,edgeBack=null,")
rep("VER='0.9.9928',NEWSD='25 ธ.ค.',NEWSN=195;","VER='0.9.9929',NEWSD='25 ธ.ค.',NEWSN=196;")
rep("ไม่ทยอยโผล่ทีละร้าน'];","ไม่ทยอยโผล่ทีละร้าน','🐢 เครื่องช้ามากๆ เกมจะลดความคมภาพให้เองทันที และริมขอบแมพวาดเบาลง'];")
done()
