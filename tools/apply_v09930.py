import sys
sys.path.insert(0,'tools')
from srcpatch import rep,done
# (new file: src/js/38zt_light_objects.js, listed in order.txt after 38zs)
# list entries with [2]=1 leave the canvas as they found it: no save/restore round them
rep("for(const e of Ls){g.save();try{e[1]()}catch(err){drawErr(err,'obj')}finally{g.restore();g.globalAlpha=1;g.globalCompositeOperation='source-over';g.shadowBlur=0}}",
"{const TM=g.getTransform();for(const e of Ls){if(e[2]){try{e[1]()}catch(err){drawErr(err,'obj');g.setTransform(TM);g.globalAlpha=1;g.globalCompositeOperation='source-over';g.shadowBlur=0}continue}g.save();try{e[1]()}catch(err){drawErr(err,'obj')}finally{g.restore();g.globalAlpha=1;g.globalCompositeOperation='source-over';g.shadowBlur=0}}}")
rep("Ls.push([d.y,()=>drawDeco(d)]);","Ls.push([d.y,()=>drawDeco(d),1]);")
# standing props of the town: the entry is made once, and a prop is left out when its picture is outside the screen
rep("for(const p of TP)if(vis(p.x,p.y))Ls.push([p.y,()=>{tpDraw(p);","const vx0=cam.x-W/Z/2-14,vx1=cam.x+W/Z/2+14,vy0=cam.y-H/Z/2-14,vy1=cam.y+H/Z/2+14;for(const p of TP)if(vis(p.x,p.y)){if(!p.fl&&!p.fg&&p.k!=='gpost'){const S=p._s||(p._s=tpSprite(p)),k=1/1.3,X=p.x+S.x*k,Y=p.y+S.y*k;if(X>vx1||X+S.w*k<vx0||Y>vy1||Y+S.h*k<vy0)continue;Ls.push(p._e||(p._e=[p.y,()=>{const S=p._s,k=1/1.3;g.drawImage(S.c,p.x+S.x*k,p.y+S.y*k,S.w*k,S.h*k)},1]));continue}Ls.push([p.y,()=>{tpDraw(p);")
rep("g.lineWidth=1.4;g.stroke()}}]);\n if(TOWN&&XMA","g.lineWidth=1.4;g.stroke()}},1])}\n if(TOWN&&XMA")
rep("Ls.push([B.f?n.y-1:y,()=>D(0,!B.f)]);","Ls.push([B.f?n.y-1:y,()=>D(0,!B.f),1]);")
rep("ncMark(n,t);drawNpcBub(n,t);n.y=y0}])}","ncMark(n,t);drawNpcBub(n,t);n.y=y0},1])}")
rep("fillText(String(i+1),0,3)});if(e)tsImg(e,x,y)}])","fillText(String(i+1),0,3)});if(e)tsImg(e,x,y)},1])")
# people of the town
rep("if(!SF){ncMark(n,t);drawNpcBub(n,t)}}])}","if(!SF){ncMark(n,t);drawNpcBub(n,t)}},1])}")
rep(" g.save();g.translate(0,-hp*5);g.scale(fl*(1+hp*.04)"," if(fl>0&&!hp){g.drawImage(F.c,F.x,F.y,F.w,F.h);return}\n g.save();g.translate(0,-hp*5);g.scale(fl*(1+hp*.04)")
# name tags keep their picture when the sharpness steps down
rep("M=g.getTransform(),ks=Math.min(4,Math.ceil(Math.hypot(M.a,M.b)*2)/2||1);\n if(window.__lblOff","M=g.getTransform(),ks=Math.min(4,Math.ceil(Math.hypot(M.a,M.b)*(g===main?DPS/DPR:1)*2-.02)/2||1);\n if(window.__lblOff")
# statue
rep("sS(Math.cos(a)*47,-88+Math.sin(a)*47,q*1.7,'#fffbe2')","stStar(Math.cos(a)*47,-88+Math.sin(a)*47,q*1.7)")
rep("tsImg(b,x,y);live(8)}}","tsImg(b,x,y);stCandle(x,y,t,done,live)}}")
rep("VER='0.9.9929',NEWSD='25 ธ.ค.',NEWSN=196;","VER='0.9.9930',NEWSD='26 ธ.ค.',NEWSN=197;")
rep("และริมขอบแมพวาดเบาลง'];","และริมขอบแมพวาดเบาลง','🏘️ ในเมืองลื่นขึ้น: ร้านค้า รูปปั้น ป้าย และลูกโป่งคำพูดวาดเบาลงมาก หน้าตาเหมือนเดิม'];")
done()
