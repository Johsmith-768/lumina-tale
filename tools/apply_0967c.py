# v0.9.67 step 3: tight glow-batch bounds. The scratch square was 105*k around the origin (big blur area);
# now each item passes its own local box (weapon / hat / shield / wing) and only its screen AABB + blur margin is used.
import sys;sys.path.insert(0,'tools')
from srcpatch import rep,done
rep("function gbBegin(col,bl){","const GBW=[-26,-92,26,45],GBH=[-24,-82,24,-24],GBS=[-24,-32,24,32],GBF=[-46,-46,46,46];\nfunction gbBegin(col,bl,box){")
rep(" const T=g.getTransform(),k=Math.hypot(T.a,T.b)||1,R=Math.ceil(105*k+bl*2.5),cw=main.canvas.width,ch=main.canvas.height;",
    " const T=g.getTransform(),B=box||GBW,m=bl*2.2+2,cw=main.canvas.width,ch=main.canvas.height;let X0=1e9,Y0=1e9,X1=-1e9,Y1=-1e9;\n for(const lx of[B[0],B[2]])for(const ly of[B[1],B[3]]){const X=T.a*lx+T.c*ly+T.e,Y=T.b*lx+T.d*ly+T.f;if(X<X0)X0=X;if(X>X1)X1=X;if(Y<Y0)Y0=Y;if(Y>Y1)Y1=Y}")
rep(" const x0=Math.max(0,Math.floor(T.e-R)),y0=Math.max(0,Math.floor(T.f-R)),x1=Math.min(cw,Math.ceil(T.e+R)),y1=Math.min(ch,Math.ceil(T.f+R));",
    " const x0=Math.max(0,Math.floor(X0-m)),y0=Math.max(0,Math.floor(Y0-m)),x1=Math.min(cw,Math.ceil(X1+m)),y1=Math.min(ch,Math.ceil(Y1+m));")
rep("function glowOn(l,t,bl){","function glowOn(l,t,bl,box){")
rep("gbBegin(`rgba(${r},${g2},${b},${l>=10?1:(l>=9?.95:.8)*p})`,(bl||10)*(l>=10?1.75:l>=9?1.3:1)*k/2.4)}","gbBegin(`rgba(${r},${g2},${b},${l>=10?1:(l>=9?.95:.8)*p})`,(bl||10)*(l>=10?1.75:l>=9?1.3:1)*k/2.4,box)}")
rep("if(HZK){if(o.hrf>=7)glowOn(o.hrf|0,t);","if(HZK){if(o.hrf>=7)glowOn(o.hrf|0,t,10,GBH);")
rep("function hatGlowOn(l,t){if(l>=7&&l<10&&GFX>0)glowOn(l,t,8)}","function hatGlowOn(l,t){if(l>=7&&l<10&&GFX>0)glowOn(l,t,8,GBH)}")
rep("if(r>=7&&GFX>0)glowOn(r,t,15);","if(r>=7&&GFX>0)glowOn(r,t,15,GBS);")
rep("gbBegin('#ffe9a8',9);for(let r=0;r<2;r++)","gbBegin('#ffe9a8',9,GBF);for(let r=0;r<2;r++)")
done()
