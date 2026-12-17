P='/home/claude/work/proj/'
s=open(P+'index.html').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:100],s.count(a));s=s.replace(a,b)
# name plate drops below the refine ground ring (+7..+10) so the ring stays visible
rep("label(o.name,x,y+18+(o.__fy||0),","const NPY=(o.__fy||0)+(o.dead?0:npRing(o.ar));label(o.name,x,y+18+NPY,")
rep("if(o.ttl)label('«'+o.ttl+'»',x,y+39+(o.__fy||0),","if(o.ttl)label('«'+o.ttl+'»',x,y+39+NPY,")
rep("if(o.gd){const yy=y+(o.__fy||0)+(o.ttl?13:0);","if(o.gd){const yy=y+NPY+(o.ttl?13:0);")
rep("g.fillRect(x-19,y+22+(o.__fy||0),38,5);g.fillStyle=hp<.3?'#ff5a4a':'#5fe36a';g.fillRect(x-18,y+23+(o.__fy||0),36*hp,3);","g.fillRect(x-19,y+22+NPY,38,5);g.fillStyle=hp<.3?'#ff5a4a':'#5fe36a';g.fillRect(x-18,y+23+NPY,36*hp,3);")
rep("function drawPlayer(o,x,y,t,mine){","const npRing=ar=>ar>=10?15:ar>=9?12:ar>=8?11:ar>=7?10:0;\nfunction drawPlayer(o,x,y,t,mine){")
rep("const VER='0.8.21',NEWSD='4 ธ.ค.',NEWSN=1;","const VER='0.8.22',NEWSD='4 ธ.ค.',NEWSN=1;")
NEWS=["ป้ายชื่อเลื่อนลงหลบวงออร่าตีบวก +7 ขึ้นไป เห็นวงเต็มวงแล้ว"]
i=s.index("NEWS=[");j=s.index("'];",i)
s=s[:j]+"','"+"','".join(NEWS)+s[j:]
open(P+'index.html','w').write(s);print('applied')
