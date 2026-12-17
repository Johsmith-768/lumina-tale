import sys
P=sys.argv[1] if len(sys.argv)>1 else 'index.html'
s=open(P).read()
def rep(a,b,n=1):
    global s;c=s.count(a);assert c==n,(a[:70],c);s=s.replace(a,b)
# Storm Ranger's wolf: outline only on the outer edge (silhouette pass, then fill pass without strokes)
rep("function shade(col,x0,y0,x1,y1,lw){","let SHM=0;function shade(col,x0,y0,x1,y1,lw){if(SHM===1){g.fillStyle=OL;g.fill();g.lineWidth=2.6;g.strokeStyle=OL;g.stroke();return}if(SHM===2)lw=0;")
rep(" const wg=Math.sin(t/(mv?120:230)+k)*.45;g.save();g.translate(-7,-8);"," for(const pass of[1,2]){SHM=pass;const wg=Math.sin(t/(mv?120:230)+k)*.45;g.save();g.translate(-7,-8);")
rep(" g.strokeStyle='rgba(110,230,255,.9)';g.lineWidth=.55;g.beginPath();g.moveTo(-1.6,-2.4);g.lineTo(.2,-1.4);g.stroke();g.restore();\n if(GFX>0)for(let i=0;i<3;i++)"," g.strokeStyle='rgba(110,230,255,.9)';g.lineWidth=.55;g.beginPath();g.moveTo(-1.6,-2.4);g.lineTo(.2,-1.4);g.stroke();g.restore();}SHM=0;\n if(GFX>0)for(let i=0;i<3;i++)")
open(P,'w').write(s);print('ok')
