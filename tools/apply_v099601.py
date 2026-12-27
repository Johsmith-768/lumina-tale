"""v0.99601 (after 0.9.9960; number given by the owner): poses are drawn by the processor at every size and graphics setting; the scene never goes below .72 for hiccups."""
import json,re
def ed(p,S):
    s=open(p).read()
    for a,b in S:
        assert s.count(a)==1,(p,s.count(a),a[:100]);s=s.replace(a,b)
    open(p,'w').write(s)
ed('src/js/16_hud_dialog_draw.js',[
("function hRend(cv,S,o,fn,B){B=B||HB0;const w=Math.ceil(B[2]*S),h=Math.ceil(B[3]*S),q=cv.getContext('2d');","/* v0.99601: where no edge is made (small scale, low graphics) the pose was still drawn by the graphics chip: 195 long frames a minute on the phone while making poses, by the processor 0. So: draw on a processor's sheet, hand over the finished picture */\nfunction hRend(cv,S,o,fn,B){B=B||HB0;const w=Math.ceil(B[2]*S),h=Math.ceil(B[3]*S),q=cv.getContext('2d');if(!EDO&&!isCpu(q)&&(S<.8||!(GFX>0))){const s=cv2C('cH',w,h),e=hRend0(s.c,s.x,w,h,S,o,fn,B,1);if(cv.width!==w||cv.height!==h){cv.width=w;cv.height=h}q.setTransform(1,0,0,1,0,0);q.globalAlpha=1;q.globalCompositeOperation='copy';q.drawImage(s.c,0,0,w,h,0,0,w,h);q.globalCompositeOperation='source-over';return e}return hRend0(cv,q,w,h,S,o,fn,B)}\nfunction hRend0(cv,q,w,h,S,o,fn,B,keep){"),
("if(cv.width!==w||cv.height!==h){cv.width=w;cv.height=h}else{q.setTransform(1,0,0,1,0,0);q.globalAlpha=1;","if(!keep&&(cv.width!==w||cv.height!==h)){cv.width=w;cv.height=h}else{q.setTransform(1,0,0,1,0,0);q.globalAlpha=1;"),
])
ed('src/js/33_gfx_salon_guide.js',[
("coarser (.72, then .5). After 6 s it is judged:","coarser (.72; before v0.99601 also .5). After 6 s it is judged:"),
("if(s>G.s0*.6){G.L=[];if(k<5)return 5;G.s0=0;","if(s>G.s0*.6){G.L=[];G.s0=0;"),
("\n if(G.on&&s>=5&&k<5&&t<G.hold){G.s0=s;G.L=[];return 5}",""),
("if(!G.on&&s>=5&&k<5&&t>=G.nst)","if(!G.on&&s>=5&&k<3&&t>=G.nst)"),
("G.L=[];return k<3?3:5}","G.L=[];return 3}"),
])
p='src/js/39_start_news.js';s=open(p).read();s=s.replace("VER='0.9.9960'","VER='0.99601'").replace("NEWSN=234","NEWSN=235")
a="โดยไม่ต้องลดความคมของภาพ'";assert s.count(a)==1;n='กราฟิกระดับต่ำลื่นขึ้นตอนสู้ด้วย'
s=s.replace(a,a+",'⚡ "+n+"'");open(p,'w').write(s)
p='i18n/en.json';d=json.load(open(p));e='Low graphics is smoother in fights too';d[n]=e;d['⚡ '+n]='⚡ '+e
json.dump(d,open(p,'w'),ensure_ascii=False,indent=1)
p='src/page/styles.html';s=open(p).read();i=s.rindex('</style>');open(p,'w').write(s[:i]+'/* v0.99601 sideways with large buttons: the world boss line stands beside the map, not under the fan */\n@media(max-height:430px){.uzb.fan #wbI{position:absolute!important;right:122px;top:112px;width:max-content}}\n'+s[i:])
