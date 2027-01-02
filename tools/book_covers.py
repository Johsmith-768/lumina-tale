# covers of the book shelf (38zzd7): cloth with an arched window on a picture of the tale. Thai and English, small (shelf) and big (one book).
# needs the fonts of @fontsource/trirong (npm pack, unpacked to FONT) -> src/map/book_NAME[-en]-1.webp, src/map/bookb_NAME[-en]-1.webp
import asyncio,sys,os,io
from PIL import Image
from playwright.async_api import async_playwright
P=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));FONT=sys.argv[1] if len(sys.argv)>1 else '/tmp/cv/f/trirong/files';M=P+'/src/map/'
F=''.join(f"@font-face{{font-family:Tri;font-weight:600;src:url(file://{FONT}/trirong-{s}-600-normal.woff2);unicode-range:{u}}}" for s,u in(('thai','U+E00-E7F,U+25CC'),('latin','U+0-2FF,U+2000-206F')))
# name: Thai (size), English (size), cloth, gold, letters, picture, width, x, y
B={'crane':('นิทาน\nนกกระเรียน',36,'The Tale\nof the Crane',34,'#2d4576','#d9c48a','#f6ecce','crane1',300,-66,-196),
'berk':('ดาบที่กลายเป็น\nที่ค้ำต้นถั่ว',30,'The Sword That\nHolds Up Beans',29,'#4f7350','#e6d09a','#fbf3d8','berk1',262,-14,-85),
'rope':('เชือกที่ยาวที่สุด\nในเมือง',31,'The Longest\nRope in Town',33,'#a65a44','#f0d2a0','#fff1dc','rope3',300,-58,-76),
'finn':('มหาสมบัติ\nแห่งภาพทั้งสิบสอง',27,'The Treasure of the\nTwelve Pictures',25,'#2f6a72','#e8cf94','#f8f0d6','finn2',300,-33,-172),
'soup':('ซุป\nสิบสองถ้วย',35,'Twelve\nBowls of Soup',33,'#c48d3a','#fff0c4','#fffaf0','soup3',290,-26,-164),
'wolf':('เจ้าป่า\nสามหัว',37,'The Three-\nHeaded Lord',34,'#56597c','#d8d2ea','#f7f3ff','wolf1',330,-62,-212),
'bread':('ขนมปัง\nในตำนาน',36,'The Legendary\nBread',33,'#a8642e','#f6d79a','#fff6e0','bread8',420,-13,-150),
'letter':('จดหมาย\nไม่มีชื่อผู้รับ',33,'The Letter\nWithout a Name',30,'#2f6c94','#ffe09a','#fff8e4','letter12',330,-44,-214)}
B['prl']=('บทนำ',44,'Prologue',42,'#2c2a5e','#e6cf8e','#fff4d2','/tmp/prl5.webp',300,-32,-120)
B['jr']=('บันทึก\nการเดินทาง',37,'My\nJournal',40,'#7a4630','#ecc98a','#fff0d2','/tmp/jr.svg',236,0,0)
import json,base64
open('/tmp/prl5.webp','wb').write(base64.b64decode(json.load(open(P+'/src/data/prologue.json'))[4]))
# behind the figure of the player (drawn by the game): morning hills and a road
open('/tmp/jr.svg','w').write('<svg xmlns="http://www.w3.org/2000/svg" width="236" height="262"><defs><linearGradient id="a" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8ec4ee"/><stop offset=".62" stop-color="#ffe9bf"/></linearGradient></defs><path fill="url(#a)" d="M0 0h236v262H0z"/><circle cx="170" cy="92" r="20" fill="#fffbe2"/><path fill="#a9cf9a" d="M0 158Q60 118 120 146T236 128V262H0z"/><path fill="#7db06f" d="M0 186Q70 158 138 178T236 168V262H0z"/><path fill="#5c9356" d="M0 216Q110 196 236 212V262H0z"/><path fill="#f0dcae" d="M128 178Q150 192 112 206T86 262H156Q160 224 150 206T134 178z"/></svg>')
if len(sys.argv)>2:B={k:B[k] for k in sys.argv[2].split(',')}
CSS=F+'''body{margin:0}.bk{width:300px;height:450px;position:relative;overflow:hidden;font-family:Tri}.bk>*{position:absolute}.bk:before{content:"";position:absolute;inset:0;filter:url(#cl);opacity:.2;background:#000}
.fr{inset:13px 12px 13px 20px;border:1.6px solid var(--g);border-radius:4px}.fr:after{content:"";position:absolute;inset:4px;border:.8px solid var(--g);opacity:.65;border-radius:2px}
.win{left:38px;top:150px;width:236px;height:262px;border-radius:118px 118px 8px 8px;overflow:hidden;box-shadow:0 0 0 2.5px var(--g),0 0 0 6px var(--c),0 0 0 7.2px var(--g)}.win img{position:absolute}
.ti{left:24px;right:16px;top:34px;height:100px;display:flex;align-items:center;justify-content:center;text-align:center;font-weight:600;line-height:1.3;white-space:pre-line}
.sp{inset:0;background:linear-gradient(90deg,rgba(0,0,0,.26) 0,rgba(255,255,255,.24) 2.4%,rgba(0,0,0,.02) 4%,rgba(0,0,0,.2) 5.4%,rgba(255,255,255,.14) 6.6%,rgba(255,255,255,0) 12%,rgba(255,255,255,0) 70%,rgba(255,255,255,.1) 88%,rgba(0,0,0,.08) 100%)}'''
SVG='<svg width="0" height="0" style="position:absolute"><filter id="cl"><feTurbulence type="fractalNoise" baseFrequency=".9 .5" numOctaves="2" seed="4"/><feColorMatrix values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  .5 0 0 0 -.1"/></filter></svg>'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();Q=await b.new_page(viewport={'width':300,'height':450},device_scale_factor=2.14)
        for k,(t,s,te,se,c,g,tc,im,w,x,y) in B.items():
            for lg,T,S in(('',t,s),('-en',te,se)):
                open('/tmp/bookcv.html','w').write(f'<!doctype html><meta charset=utf8><style>{CSS}</style>{SVG}<div class="bk" style="--c:{c};--g:{g};background:{c}"><div class="fr"></div><div class="ti" style="color:{tc};font-size:{S}px">{T}</div><div class="win"><img src="file://{im if im[0]=='/' else M+'tale_'+im+'-1.webp'}" style="width:{w}px;left:{x}px;top:{y}px"></div><div class="sp"></div></div>')
                await Q.goto('file:///tmp/bookcv.html');await Q.evaluate('document.fonts.ready');await Q.wait_for_timeout(200)
                I=Image.open(io.BytesIO(await Q.screenshot())).convert('RGB')
                for n,z,q in(('book_',(312,468),82),('bookb_',(640,960),80)):I.resize(z,Image.LANCZOS).save(f'{M}{n}{k}{lg}-1.webp',quality=q,method=6)
        await b.close()
asyncio.run(main())
