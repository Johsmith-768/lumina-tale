# v0.9.67 step 6: scratch layer only as big as the item (was the whole screen, and every drawImage from a freshly
# drawn canvas snapshots all of it). Scratch transform = screen transform shifted by (-x0,-y0); emissive lights add it back.
import sys;sys.path.insert(0,'tools')
from srcpatch import rep,done
rep("const GB={c:null,x:null,st:[]};","const GB={c:null,x:null,st:[],ox:0,oy:0};")
rep(" if(!GB.c){GB.c=document.createElement('canvas');GB.x=GB.c.getContext('2d')}if(GB.c.width!==cw||GB.c.height!==ch){GB.c.width=cw;GB.c.height=ch}\n","")
rep(" if(x1<=x0||y1<=y0){GB.st.push({skip:1,prev:g});g=GB.x;g.setTransform(T);return}\n const x=GB.x;x.setTransform(1,0,0,1,0,0);x.globalAlpha=1;x.globalCompositeOperation='source-over';x.shadowBlur=0;x.clearRect(x0,y0,x1-x0,y1-y0);x.setTransform(T);",
    " if(x1<=x0||y1<=y0){g.shadowColor=col;g.shadowBlur=bl;GB.st.push(null);return}\n const w=x1-x0,h=y1-y0;if(!GB.c){GB.c=document.createElement('canvas');GB.c.width=GB.c.height=64;GB.x=GB.c.getContext('2d')}\n if(GB.c.width<w||GB.c.height<h){GB.c.width=Math.max(GB.c.width,w+32);GB.c.height=Math.max(GB.c.height,h+32)}\n const x=GB.x;x.setTransform(1,0,0,1,0,0);x.globalAlpha=1;x.globalCompositeOperation='source-over';x.shadowBlur=0;x.clearRect(0,0,w,h);x.setTransform(T.a,T.b,T.c,T.d,T.e-x0,T.f-y0);GB.ox=x0;GB.oy=y0;")
rep(" GB.st.push({prev:g,col,bl,x0,y0,w:x1-x0,h:y1-y0});g=x}"," GB.st.push({prev:g,col,bl,x0,y0,w,h});g=x}")
rep("for(let i=0;i<=GBX;i++)g.drawImage(GB.c,s.x0,s.y0,s.w,s.h,s.x0,s.y0,s.w,s.h);g.restore()}","for(let i=0;i<=GBX;i++)g.drawImage(GB.c,0,0,s.w,s.h,s.x0,s.y0,s.w,s.h);g.restore()}")
rep("(g===main||g===EMLG||(GB.x&&g===GB.x))&&EMQ.length<400){a.M=g.getTransform();if(g===EMLG){a.M.e+=EMX;a.M.f+=EMY}",
    "(g===main||g===EMLG||(GB.x&&g===GB.x))&&EMQ.length<400){a.M=g.getTransform();if(g===EMLG){a.M.e+=EMX;a.M.f+=EMY}else if(g===GB.x){a.M.e+=GB.ox;a.M.f+=GB.oy}")
done()
