# v0.9.949 monster cards redrawn (src/js/38i_mob_cards.js), album + item window use them, flip on a new card.
import os,sys,re
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');sys.path.insert(0,R+'/tools')
from srcpatch import rep,done,F,CH
rep("const VER='0.9.948',NEWSD='23 ธ.ค.',NEWSN=103;","const VER='0.9.949',NEWSD='23 ธ.ค.',NEWSN=104;")
rep("รับกล่องของขวัญแดงวันละ 1 กล่องตลอดปี'];","รับกล่องของขวัญแดงวันละ 1 กล่องตลอดปี','🃏 การ์ดมอนสเตอร์ทุกใบวาดใหม่ทั้งหมด! มีฉากบ้านเกิดของมอน กรอบแยก 6 ระดับ และคุณสมบัติบนการ์ด · ได้การ์ดใบใหม่ครั้งแรกจะพลิกเปิดให้ดู · ดูใบใหญ่ได้ที่กระเป๋าและสมุดสะสมการ์ด'];")
f='js/03_data_extra.js';t=F[f];i=t.index("const CART={};function cardArt(id){");j=t.index("const uid=()=>",i);F[f]=t[:i]+"const CART={};/* card pictures: 38i_mob_cards.js */\n"+t[j:];CH.add(f)
rep("""`<img class="cdart" src="${cardArt(x.id)}" alt="">`""","mcImg(x.id)")
rep("dlgFit();ncTab()}","dlgFit();ncTab();mcLazy()}")
rep("me.cdx.push(id);for(const mid of","me.cdx.push(id);mcReveal(id);for(const mid of")
rep("""(sel?`<div class="alDet">${S.has(sel[0])?`<img src="${iconURL(sel[0])}" alt="">`:'<i>?</i>'}""","""(sel?`${S.has(sel[0])?mcImg(sel[0],'cdart al'):''}<div class="alDet">${S.has(sel[0])?`<img src="${iconURL(sel[0])}" alt="">`:'<i>?</i>'}""")
rep("""data-alc="${id}"><img src="${iconURL(id)}" alt=""><span>""","""data-alc="${id}">${mcImg(id,'alMc')}<span>""")
rep(".cdart{display:block;width:150px;max-width:70%;margin:6px auto 4px;border-radius:10px;box-shadow:0 2px 8px rgba(0,0,0,.25)}",""".cdart{display:block;width:auto!important;height:min(330px,42vh)!important;margin:6px auto 6px;border-radius:15px;box-shadow:0 4px 14px rgba(20,20,60,.32);background:none!important}
#dB .alCd .alMc{width:100%!important;max-width:84px;height:auto!important;border-radius:7px;background:none!important}
#mcRv{position:fixed;left:50%;top:max(76px,12vh);width:148px;margin-left:-74px;z-index:60;pointer-events:none;perspective:900px;text-align:center;animation:mcIn .38s cubic-bezier(.2,1.5,.4,1)}#mcRv .c{position:relative;width:148px;height:225px;transform-style:preserve-3d;transition:transform .62s cubic-bezier(.3,.8,.3,1)}#mcRv.flip .c{transform:rotateY(180deg)}#mcRv img{position:absolute;inset:0;width:148px;height:225px;backface-visibility:hidden;-webkit-backface-visibility:hidden;border-radius:11px;filter:drop-shadow(0 5px 12px rgba(10,10,40,.5))}#mcRv .f{transform:rotateY(180deg)}
#mcRv .g{position:absolute;left:50%;top:112px;width:330px;height:330px;margin:-165px 0 0 -165px;border-radius:50%;background:radial-gradient(circle,var(--mc),transparent 66%);opacity:0;transition:opacity .5s}#mcRv.flip .g{opacity:.75}#mcRv b{display:inline-block;position:relative;margin:8px -60px 0;padding:4px 13px;border-radius:14px;background:rgba(24,28,66,.9);color:#fff;font:600 13px Mitr,sans-serif;white-space:nowrap}#mcRv.out{opacity:0;transform:translateY(60px) scale(.4);transition:all .42s ease-in}#mcRv.still .c,#mcRv.still{transition:none;animation:none}
@keyframes mcIn{from{transform:translateY(-40px) scale(.5);opacity:0}to{transform:none;opacity:1}}""")
done()
