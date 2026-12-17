"""v0.9.2: system mailbox (owner gifts + system mails). Run on v0.9.1 index.html."""
import sys,os
D=os.path.dirname(os.path.abspath(__file__))
P=sys.argv[1] if len(sys.argv)>1 else os.path.join(D,'..','index.html')
s=open(P).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:100],s.count(a));s=s.replace(a,b)
rep("function drawHeadNew(h,t){",open(os.path.join(D,'v092.js')).read()+"\nfunction drawHeadNew(h,t){")
rep("gc:Array.isArray(me.gc)?me.gc.slice(-200):[]","gc:Array.isArray(me.gc)?me.gc.slice(-200):[],ml:Array.isArray(me.ml)?me.ml.slice(-50):[]")
# owner gifts no longer go straight into the bag: they wait in the mailbox
a=s.index(" // gifts\n if(!me.gm&&cloud.uid){me.gc=");b=s.index("if(got){me.gc=me.gc.slice(-200);sfx('jlvl');renderBar();save(true)}}",a)+len("if(got){me.gc=me.gc.slice(-200);sfx('jlvl');renderBar();save(true)}}")
s=s[:a]+" // gifts wait in the mailbox (v0.9.2)\n me.gc=Array.isArray(me.gc)?me.gc:[];try{mailBar()}catch(e){}"+s[b:]
rep('<button data-act="friend">เพื่อน</button>','<button data-act="mail">📬 จดหมาย <b class="mlc" hidden style="background:#ff4a5a;color:#fff;border-radius:9px;padding:0 6px;font-size:12px"></b></button><button data-act="friend">เพื่อน</button>')
rep("else if(a==='friend')friendUI();","else if(a==='mail'){mlSel='';mailUI()}else if(a==='friend')friendUI();")
rep("else if(d.xmr!=null&&d.xmr!==''){santaDo(+d.xmr)}","else if(d.xmr!=null&&d.xmr!==''){santaDo(+d.xmr)}else if((d.mlo||d.mlc||d.mlb||d.mlall)&&mailClick(d)){}")
rep(" if(!b){const sk=e.target.closest('[data-sksel]');"," if(!b){const ml=e.target.closest('[data-mlo]');if(ml&&dlgKind==='mail'){mailClick({mlo:ml.dataset.mlo});return}const sk=e.target.closest('[data-sksel]');")
rep("H('แจกของ (เข้าเซฟผู้เล่นตอนออนไลน์ครั้งถัดไป)')","H('แจกของ (ส่งเข้ากล่องจดหมายของผู้เล่น · กดรับเองในเกม)')")
rep("const VER='0.9.1',NEWSD='4 ธ.ค.',NEWSN=1;","const VER='0.9.2',NEWSD='4 ธ.ค.',NEWSN=1;")
NEWS=["📬 กล่องจดหมาย: ของขวัญจากเจ้าของเกมและรางวัลอีเวนต์ส่งมาเป็นจดหมาย กดรับเองได้ (เมนู → จดหมาย หรือป้ายใต้แผนที่)"]
i=s.index("NEWS=[");j=s.index("'];",i)
s=s[:j]+"','"+"','".join(NEWS)+s[j:]
open(P,'w').write(s);print('ok')
