# Build index.html from src/ (file order in src/order.txt).
#   python3 tools/build.py          -> writes index.html
#   python3 tools/build.py --check  -> exit 1 if index.html differs from src/
import sys,os
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
O=[l.strip() for l in open(D+'/src/order.txt') if l.strip()]
s=''.join(open(D+'/src/'+f,newline='').read() for f in O)
if '--check' in sys.argv:
    ok=open(D+'/index.html',newline='').read()==s;print('same' if ok else 'DIFFERENT');sys.exit(0 if ok else 1)
open(D+'/index.html','w',newline='').write(s);print('built index.html',len(s.encode()),'bytes from',len(O),'files')
