import sys
P=sys.argv[1] if len(sys.argv)>1 else 'index.html'
s=open(P).read()
def rep(a,b,n=1):
    global s;c=s.count(a);assert c==n,(a[:70],c);s=s.replace(a,b)
rep("let bHudT=0,bHudEl=null,bBanEl=null,bBanT=0;","let bHudT=0,bHudEl=null,bBanEl=null,bBanT=0,BHI=null;")
rep("function bHud(t){if(!me||!MAP){if(bHudEl)bHudEl.style.display='none';return}","function bHud(t){BHI=null;if(!me||!MAP){if(bHudEl)bHudEl.style.display='none';return}")
rep("if(S&&S.arm>t)tags.push('🛡 เกราะหิน · ดาเมจ -80% · ตีแกนหินเรือง');","if(S&&S.arm>t)tags.push(T.bk==='astra'?'🛡 หุ้มเกราะ · ดาเมจ -80% · ตีแกนปฏิกรณ์':'🛡 เกราะหิน · ดาเมจ -80% · ตีแกนหินเรือง');")
rep(" bHudEl.style.display=$('#dlg').hidden?'block':'none';bHudEl.innerHTML=`"," bHudEl.style.display='none';BHI={id:b.id,tags,ph};if(0)bHudEl.innerHTML=`")
rep("function tgFrame(){let f=document.getElementById('tgF');const m=me&&me.at?mobs.get(me.at):null,T=m&&MT[m.t];",
    "function tgFrame(){let f=document.getElementById('tgF');let m=me&&me.at?mobs.get(me.at):null;if((!m||!(MT[m.t].boss||MT[m.t].mini||m.ex||m.pv||MT[m.t].un))&&BHI&&mobs.has(BHI.id))m=mobs.get(BHI.id);const T=m&&MT[m.t];")
rep("f.onclick=()=>{const q=me&&me.at?mobs.get(me.at):null;","f.onclick=()=>{const q=mobs.get(+f.dataset.mid)||(me&&me.at?mobs.get(me.at):null);")
rep("f.hidden=false;\n const I=tgInfo(T),pc=cl(m.hp/mxh(m),0,1)*100;","f.hidden=false;f.dataset.mid=m.id;\n const I=tgInfo(T),pc=cl(m.hp/mxh(m),0,1)*100,BI=BHI&&BHI.id===m.id?BHI:null;")
rep("<div class=\"hb\"><i style=\"width:${pc.toFixed(1)}%\"></i></div>","<div class=\"hb${BI&&BI.ph>=3?' en':''}\"><i style=\"width:${pc.toFixed(1)}%\"></i>${T.boss&&T.bk?'<b class=\"pm\" style=\"left:60%\"></b><b class=\"pm\" style=\"left:30%\"></b>':''}</div>")
rep("<em>ℹ️</em></div>`)}","<em>ℹ️</em></div>${BI&&BI.tags.length?`<div class=\"tgw\">${esc(BI.tags.join('  '))}</div>`:''}`)}")
rep("</head><body>","<style>#tgF .hb{position:relative}#tgF .hb .pm{position:absolute;top:0;bottom:0;width:2px;margin-left:-1px;background:rgba(255,255,255,.9);box-shadow:0 0 2px rgba(0,0,0,.6)}#tgF .hb.en i{background:linear-gradient(90deg,#ff3a2a,#ff9a3a)!important;animation:tgEn .5s infinite alternate}@keyframes tgEn{to{filter:brightness(1.35)}}#tgF .tgw{font:700 11.5px Mitr,sans-serif;color:#ffd27a;margin-top:4px;line-height:1.35;white-space:normal}</style>\n</head><body>")
rep("const VER='0.9.45',NEWSD='11 ธ.ค.',NEWSN=32;","const VER='0.9.46',NEWSD='12 ธ.ค.',NEWSN=33;")
rep("ใช้ในลานประลองไม่ได้)'];","ใช้ในลานประลองไม่ได้)','👑 เอาหลอด HP บอสเส้นใหญ่ด้านล่างออก: HP บอส ขีดเฟส และคำเตือน (เช่น ตีแกน) ย้ายไปอยู่แผงด้านบน ซึ่งขึ้นเองเมื่ออยู่ใกล้บอส'];")
open(P,'w').write(s);print('ok')
