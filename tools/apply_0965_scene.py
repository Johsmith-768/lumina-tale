# v0.9.965: new map scenery (src/js/38w_scene_art.js) hooked in
import sys;sys.path.insert(0,'tools')
from srcpatch import rep,done
rep("function drawDeco0(d){","function drawDeco0(d){if(propHas(propKind(d.k))){propPut(d);return}")
rep("g.fillStyle=xmSnowOn()?xmPatX():grass;","g.fillStyle=GNT[MAP.id]?grdPat(GNT[MAP.id]):grass;")
rep("for(const f of flw)if(vis(f.x,f.y)){if(f.c==='snow'){","for(const f of flw)if(vis(f.x,f.y)){if(flwPut(f))continue;if(f.c==='snow'){")
rep("try{bWarmTick()}catch(e){}requestAnimationFrame(draw)}","try{bWarmTick();propWarm()}catch(e){}requestAnimationFrame(draw)}")
rep("function xmGround(t){if(!xmSnowOn())return;const","function xmGround(t){if(xmSnowOn())xmDrifts()}\nfunction xmGroundOld(t){const")
rep("const VER='0.9.964',NEWSD='23 ธ.ค.',NEWSN=119;","const VER='0.9.965',NEWSD='23 ธ.ค.',NEWSN=120;")
done()
