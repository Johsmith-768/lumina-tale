P='/home/claude/work/proj/'
s=open(P+'index.html').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:100],s.count(a));s=s.replace(a,b)
# 1) shield body shared by the character and the item icon
i=s.index('function cShield(sd,c,o,t){');j=s.index('\nfunction',i+5);seg=s[i:j]
a=" if(r>=7&&GFX>0)glowOn(r,t,15);\n if(SHY[ty])";k=seg.index(a)
e=seg.rindex(" glowOff();shSheen(r,t);shSparks(r,t)")
body=seg[k+len(" if(r>=7&&GFX>0)glowOn(r,t,15);\n"):e]
newc=seg[:k]+" if(r>=7&&GFX>0)glowOn(r,t,15);\n shBody(ty,t);\n"+seg[e:]
shb="function shBody(ty,t){const OL='#2a1d1a';g.lineJoin='round';\n"+body+"}\n"
s=s[:i]+shb+newc+s[j:]
# 2) icons: every shield with a look uses the real drawing; new helmets use their real drawing; legendary bow icon
rep(" case'shield':iconShield(I,V,col);break;"," case'shield':if(SHV[id]){g.scale(1.55,1.55);shBody(SHV[id],0)}else iconShield(I,V,col);break;")
rep(" case'ribbon':case'bandana':case'cap':case'crown':iconHead(I,Object.assign({v:I.ic==='crown'?'tiara':I.ic},V),col);break;"," case'ribbon':case'bandana':case'cap':case'crown':if(I.hv&&HY[I.hv]){g.scale(1.05,1.05);g.translate(-2,46);g.beginPath();g.arc(0,-42,11,0,7);g.fillStyle='#ffe2cc';g.fill();g.lineWidth=1.2;g.strokeStyle=OL;g.stroke();HY[I.hv](0)}else iconHead(I,Object.assign({v:I.ic==='crown'?'tiara':I.ic},V),col);break;")
rep("function iconSig(I,id){SGI=1;try{if(WSB[id]){","function iconSig(I,id){SGI=1;try{if(id==='lg_bow'){g.rotate(.5);g.translate(-8,0);g.scale(1.3,1.3);AST.bow(0,{})}else if(WSB[id]){")
# 3) equipment slots: show the whole name on two lines instead of cutting it
rep(".pc b{display:block;font-size:10.5px;font-weight:500;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;color:#1e2a48}",".pc b{display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;font-size:10.5px;font-weight:500;white-space:normal;overflow:hidden;word-break:break-word;line-height:1.15;color:#1e2a48}")
rep("const VER='0.8.31',NEWSD='4 ธ.ค.',NEWSN=3;","const VER='0.8.32',NEWSD='4 ธ.ค.',NEWSN=2;")
NEWS=["🛠️ ไอคอนโล่ทุกใบ หมวกชุดใหม่ และธนูตำนาน ตรงกับหน้าตาที่ใส่จริงแล้ว","🛠️ ช่องอุปกรณ์ในกระเป๋าแสดงชื่อไอเทมเต็ม (2 บรรทัด) ไม่ตัดกลางคำ"]
i=s.index("NEWS=[");j=s.index("'];",i)
s=s[:j]+"','"+"','".join(NEWS)+s[j:]
open(P+'index.html','w').write(s);print('ok')
