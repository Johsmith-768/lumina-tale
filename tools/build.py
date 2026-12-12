# Build index.html from src/ (file order in src/order.txt).
#   python3 tools/build.py          -> writes index.html
#   python3 tools/build.py --check  -> exit 1 if index.html differs from src/
import sys,os,re,json
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
O=[l.strip() for l in open(D+'/src/order.txt') if l.strip()]
s=''.join(open(D+'/src/'+f,newline='').read() for f in O)
# data tables: /*@json:data/x.json*/{} in the code is replaced by the table (compact, key order kept)
s=re.sub(r'/\*@json:([\w/.-]+)\*/\{\}',lambda m:json.dumps(json.load(open(D+'/src/'+m.group(1),encoding='utf-8')),ensure_ascii=False,separators=(',',':')),s)
if '--check' in sys.argv:
    ok=open(D+'/index.html',newline='').read()==s;print('same' if ok else 'DIFFERENT');sys.exit(0 if ok else 1)
open(D+'/index.html','w',newline='').write(s);print('built index.html',len(s.encode()),'bytes from',len(O),'files')
