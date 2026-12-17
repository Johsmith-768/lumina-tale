import sys
P=sys.argv[1] if len(sys.argv)>1 else 'index.html'
s=open(P).read()
def rep(a,b,n=1):
    global s;c=s.count(a);assert c==n,(a[:70],c);s=s.replace(a,b)
rep("function drawMobRaw(",open('tools/v0924.js').read()+"\nfunction drawMobRaw(")
rep("boss:1,raid:1,wb:1,mini:0,cr:8,","boss:1,raid:1,wb:1,mini:0,cr:8,dv:'ancient',")
rep("function mobSprite(T,ti,q){","function mobSprite(T,ti,q,kx){kx=kx|0;")
rep("const key=ti*16+q;","const key=ti*16+q+kx*1e6;")
rep("MSPR.get(ti*16+(q+k)%MFR)","MSPR.get(ti*16+(q+k)%MFR+kx*1e6)")
rep("try{drawMobRaw({t:ti,rx:0,ry:0,f:1,ph:q/MFR*6.2832,fl:-1e9,atkA:-1e9,hp:T.hp,st:0,id:-2},0,true)}catch(e){}MOB_NOSH=false;","ANCRG=kx;try{drawMobRaw({t:ti,rx:0,ry:0,f:1,ph:q/MFR*6.2832,fl:-1e9,atkA:-1e9,hp:T.hp,st:0,id:-2},0,true)}catch(e){}ANCRG=0;MOB_NOSH=false;")
rep("S=mobSprite(T,m.t,q)","S=mobSprite(T,m.t,q,T.dv==='ancient'&&ancRage(m)?1:0)")
rep("if(T.bk||T.core)bDecor(m,T,t);","if(T.bk||T.core)bDecor(m,T,t);if(T.dv==='ancient')ancFx(m,T,t);")
rep("if(hq>0){g.globalAlpha*=.8*hq;","if(hq>0){g.globalAlpha*=(boss?.32:.8)*hq;")
rep("const VER='0.9.23',NEWSD='10 ธ.ค.',NEWSN=11;","const VER='0.9.24',NEWSD='10 ธ.ค.',NEWSN=12;")
rep("เก็บขนนกแสงให้ครบ 8 ชิ้น'];","เก็บขนนกแสงให้ครบ 8 ชิ้น','🐉 บอสโลกมังกรโบราณโฉมใหม่: เกล็ดออบซิเดียนรอยแตกลาวา ปีกขาดวิ่น มงกุฎเขา พ่นไฟ · HP ต่ำกว่า 30% เข้าร่างคลั่ง รอยแตกเป็นทองร้อน ตาแดง พ่นไฟถี่'];")
open(P,'w').write(s);print('ok')
