# Build index.html from src/ (file order in src/order.txt).
#   python3 tools/build.py          -> writes index.html
#   python3 tools/build.py --check  -> exit 1 if index.html differs from src/
import sys,os,re,json
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
O=[l.strip() for l in open(D+'/src/order.txt') if l.strip()]
s=''.join(open(D+'/src/'+f,newline='').read() for f in O)
# data tables: /*@json:data/x.json*/{} in the code is replaced by the table (compact, key order kept)
s=re.sub(r'/\*@json:([\w/.-]+)\*/\{\}',lambda m:json.dumps(json.load(open(D+'/src/'+m.group(1),encoding='utf-8')),ensure_ascii=False,separators=(',',':')),s)
# @ICH@ = a number for the item pictures: changes only when a file that draws them (or an item table) changes, so phones keep the pictures over releases
import hashlib
ICF=['js/13_draw_chars.js','js/23_item_icons.js','js/25h_plain_looks.js','js/25i_credit.js','js/25t_gear_art.js','js/27_flight_frame.js','js/31b_smith.js','js/38zp_mats.js']
# v0.99644: of the frame file only its first part draws gear; items need no place here, every kept picture carries a number of its item (icSig)
def icPart(f):
    b=open(D+'/src/'+f,'rb').read()
    if '27_flight' in f:
        k=b.index(b'const RAR=');b=b[:k]
    if '13_draw' in f:
        b=re.sub(rb'if\(me&&\(o\.name.{0,80}GFX>0\)return null;/\*.*?\*/',b'',b)# v0.99646: two hooks for the robot suits do not change any item picture
        b=b.replace("let CSK='#ffdcbf',RBK='';/* both change only while a robot suit is drawn (25v) */".encode(),b"const CSK='#ffdcbf';").replace(b"if(!RBK){g.save();g.beginPath();g.arc(6,-19,3,0,7);cF(CSK,3,-22,9,-16);g.restore()}",b"g.save();g.beginPath();g.arc(6,-19,3,0,7);cF(CSK,3,-22,9,-16);g.restore();")
    return b
s=s.replace('@ICH@',hashlib.md5(b''.join(icPart(f) for f in ICF)).hexdigest()[:10])
if '--check' in sys.argv:
    ok=open(D+'/index.html',newline='').read()==s;print('same' if ok else 'DIFFERENT');sys.exit(0 if ok else 1)
open(D+'/index.html','w',newline='').write(s);print('built index.html',len(s.encode()),'bytes from',len(O),'files')
