import sys
P=sys.argv[1] if len(sys.argv)>1 else 'index.html'
s=open(P).read()
def rep(a,b,n=1):
    global s;c=s.count(a);assert c==n,(a[:70],c);s=s.replace(a,b)
# flying + moving: glide pose (no walking arm swing / weapon bob), smaller flap bob
rep("if(o.mv){sigMark(o,t);P.lean=.07;","if(o.mv){sigMark(o,t);if(WFLY&&t-(o.__flyT||-1e9)<250){P.lean=.1;P.arm=.18+Math.sin(t/520)*.05;P.wy=0;return P}P.lean=.07;")
rep("+(1+.4*fe)*wb,","+(1-.5*fe)*wb,")
# weapon idle stance waits 0.6 s so short stops (joystick taps) don't flip the weapon back and forth
rep("const q=cl((t-SIGT.get(k)-180)/320,0,1)","const q=cl((t-SIGT.get(k)-600)/350,0,1)")
rep("const VER='0.9.28',NEWSD='11 ธ.ค.',NEWSN=15;","const VER='0.9.29',NEWSD='11 ธ.ค.',NEWSN=16;")
rep("รอยแตกเป็นทองร้อน ตาแดง พ่นไฟถี่','⚔️","รอยแตกเป็นทองร้อน ตาแดง พ่นไฟถี่','⚔️")
rep("ตอนจบมีความลับรออยู่ที่ด่านพักลูมินา 🌸'];","ตอนจบมีความลับรออยู่ที่ด่านพักลูมินา 🌸','🪽 ใส่ปีกแล้วบินนิ่งขึ้น: ตอนบินไม่แกว่งแขน/อาวุธแบบเดิน และตัวไม่เด้งตามจังหวะกระพือปีก'];")
open(P,'w').write(s);print('ok')
