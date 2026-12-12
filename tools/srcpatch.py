# Patch helper for version scripts (v0.9.50+): edits the src/ part that holds the text, then rebuilds index.html.
#   from srcpatch import rep, add, done
#   rep(old, new, n=1)       exact replace; old must be found n times in exactly one src file
#   add(file, text, before)  insert text right before a unique marker in that file
#   done()                   writes changed parts + rebuilds index.html, prints which files changed
import os,glob,subprocess,sys
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','src')
O=[l.strip() for l in open(D+'/order.txt') if l.strip()]
F={f:open(D+'/'+f,newline='').read() for f in O}
CH=set()
def rep(a,b,n=1):
    hit=[f for f in O if a in F[f]]
    assert len(hit)==1,('found in %d files'%len(hit),hit,a[:80])
    f=hit[0];c=F[f].count(a);assert c==n,(f,c,a[:80])
    F[f]=F[f].replace(a,b);CH.add(f);return f
def add(f,text,before):
    assert F[f].count(before)==1,(f,before[:80]);F[f]=F[f].replace(before,text+before);CH.add(f)
def done():
    for f in CH:open(D+'/'+f,'w',newline='').write(F[f])
    print('changed:',', '.join(sorted(CH)) or 'nothing')
    subprocess.run([sys.executable,os.path.join(D,'..','tools','build.py')],check=True)
