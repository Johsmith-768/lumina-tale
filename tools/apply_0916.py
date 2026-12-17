"""v0.9.16: title screen uses the owner's key art (assets/title_art.webp) — full-screen on phones, contained with a blurred fill on wide screens;
the old logo / character line are hidden on the title. Game renamed to "Lumina Tale". EXP from monsters far below your level is reduced:
≤10 levels below 100%, 11–15 → 70%, 16–20 → 40%, more → 10%."""
import sys,os,re,base64
D=os.path.dirname(os.path.abspath(__file__))
P=sys.argv[1] if len(sys.argv)>1 else os.path.join(D,'..','index.html')
s=open(P).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:100],s.count(a));s=s.replace(a,b)
art=base64.b64encode(open(os.path.join(D,'..','assets','title_art.webp'),'rb').read()).decode()
# --- rename
rep('<title>Lumina Fields Online</title>','<title>Lumina Tale</title>')
rep('sys(`ยินดีต้อนรับสู่ Lumina Fields, ${me.n}!`)','sys(`ยินดีต้อนรับสู่ Lumina Tale, ${me.n}!`)')
rep('Lumina Fields Online v${VER} Alpha','Lumina Tale v${VER} Alpha')
rep('มาเล่น Lumina Fields Online กัน! ใส่รหัสห้อง','มาเล่น Lumina Tale กัน! ใส่รหัสห้อง')
# --- title art
m=re.search(r'<div class="sxLogo"><img src="data:image/webp;base64,[A-Za-z0-9+/=]+" alt="Lumina Fields Online">',s);assert m
s=s[:m.start()]+'<div class="sxLogo">'+s[m.end():]
rep('<div id="sxBg"></div>','<div id="sxBg"></div><div id="sxArt" style="--art:url(data:image/webp;base64,'+art+')"></div>')
css="""<style>#sxArt{position:absolute;inset:0;display:none;background:#070b1c;overflow:hidden}#start:not(.noart) #sxArt{display:block}
#sxArt::before{content:'';position:absolute;inset:-40px;background:var(--art) center/cover;filter:blur(18px) brightness(.5)}
#sxArt::after{content:'';position:absolute;inset:0;background:var(--art) center top/cover no-repeat}
@media (min-aspect-ratio:9/16){#sxArt::after{background-size:contain}}
#start:not(.noart) #sxTitle .sxLogo{height:calc(24vh - 30px);margin-top:0}#start:not(.noart) #sxTitle .sxLogo p{display:none}#start:not(.noart) #sxLine{display:none}
#start:not(.noart) .sxTap{margin:0 0 10px;font-size:18px}#start:not(.noart) .sxNews{margin-top:0;margin-bottom:auto;background:rgba(10,16,38,.7);max-height:30vh;overflow:auto;backdrop-filter:blur(2px)}</style>
</head>"""
rep('</head>',css)
rep("function sxShow(k){sxScr=k;","function sxShow(k){sxScr=k;$('#start').classList.toggle('noart',k!=='title');")
rep("if(sxScr==='title'){const cv=$('#sxLine')","if(sxScr==='title'&&$('#start').classList.contains('noart')){const cv=$('#sxLine')")
# --- EXP penalty for low-level monsters
rep("k=(1+.25*(n-1))/n*jb*gBonus()*lp*(ex?3:1)*(1+(der(me).eb.expP||0)/100);","k=(1+.25*(n-1))/n*jb*gBonus()*lp*(ex?3:1)*(1+(der(me).eb.expP||0)/100)*xpLvK(T);")
rep("function gainExp(v,jv){","""let xpLvT=0;function xpLvK(T){const d=(me.lv|0)-(T.lv|0),k=d<=10?1:d<=15?.7:d<=20?.4:.1;if(k<1&&now()-xpLvT>600000){xpLvT=now();sys(`มอนเลเวลต่ำกว่าคุณ ${d} เลเวล ได้ EXP ${Math.round(k*100)}% — ไปแผนที่ที่เลเวลใกล้ตัวจะได้ EXP เต็ม`)}return k}
function gainExp(v,jv){""")
rep("const VER='0.9.15',NEWSD='10 ธ.ค.',NEWSN=4;","const VER='0.9.16',NEWSD='10 ธ.ค.',NEWSN=5;")
i=s.find("const NEWS=[");j=s.find("];",i)
s=s[:j]+",'เปลี่ยนชื่อเกมเป็น Lumina Tale พร้อมหน้าแรกใหม่ · ตีมอนเลเวลต่ำกว่าตัวเองเกิน 10 เลเวล ได้ EXP ลดลง (70% / 40% / 10%)'"+s[j:]
open(P,'w').write(s)
print('ok v0.9.16',len(s))
