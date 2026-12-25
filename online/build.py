# Build the public (Firebase) version of the game from the Claude build (../dist.html).
#   python3 build.py         -> index.html   (real Firebase SDK from gstatic)
#   python3 build.py test    -> test.html    (fakefb.js test double, for local tests)
import sys,re,json
import os;P=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')+'/'
s=open(sys.argv[2] if len(sys.argv)>2 else P+'dist.html').read()
cfg=open(P+'online/firebase-config.js').read()
cfg=cfg[cfg.index('{'):cfg.rindex('}')+1]
shim=open(P+'online/fbshim.js').read()
test=len(sys.argv)>1 and sys.argv[1]=='test'
V='10.14.1'
if test:
    sdk='<script>'+open(P+'online/fakefb.js').read()+'</script>'
else:
    sdk=''.join(f'<script src="https://www.gstatic.com/firebasejs/{V}/firebase-{m}-compat.js"></script>' for m in ('app','auth','database'))
inj=sdk+'<script>window.FBCFG='+cfg+';\n'+shim+'</script>\n'
# after the loading screen, so it shows while the Firebase files come in (v0.9.989)
M='<canvas id="cv">'
assert s.count(M)==1
s=s.replace(M,inj+M,1)
s=s.replace('<title>Lumina Fields Online</title>','<title>Lumina Tale</title>')
out=sys.argv[3] if len(sys.argv)>3 else P+'online/'+('test.html' if test else 'index.html')
open(out,'w').write(s);print('wrote',out,len(s))
