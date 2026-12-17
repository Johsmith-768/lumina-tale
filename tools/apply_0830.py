P='/home/claude/work/proj/'
s=open(P+'index.html').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:100],s.count(a));s=s.replace(a,b)
rep("#dlg .tt{position:sticky;top:0;z-index:1}","#dlg .tt{position:sticky;top:0;z-index:5}")
rep(".ico .eld{position:absolute;",".ico{isolation:isolate}.isheet,.kdet,.selbar,.rfk .rfbar,.skw .skbar,.stw .stbar,.jcf .jft,#selBox.sxFoot{z-index:4}\n.ico .eld{position:absolute;")
rep("const VER='0.8.29',NEWSD='4 ธ.ค.',NEWSN=1;","const VER='0.8.30',NEWSD='4 ธ.ค.',NEWSN=1;")
NEWS=["🛠️ แก้สัญลักษณ์ธาตุบนไอคอนอาวุธ/การ์ดลอยทับหัวหน้าต่างตอนเลื่อนกระเป๋า"]
i=s.index("NEWS=[");j=s.index("'];",i)
s=s[:j]+"','"+"','".join(NEWS)+s[j:]
open(P+'index.html','w').write(s);print('ok')
