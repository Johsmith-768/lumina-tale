import sys,subprocess
P=sys.argv[1] if len(sys.argv)>1 else 'index.html'
exec(open('tools/apply_0937a.py').read().replace("P=sys.argv[1] if len(sys.argv)>1 else 'index.html'","").replace("open(P,'w').write(s);print('ok')",""))
rep("\nfunction drawChar0(c,o,t){SKO=o;","\n"+open('tools/v0937.js').read()+"\nfunction drawChar0(c,o,t){SKO=o;")
rep("const VER='0.9.36',NEWSD='11 ธ.ค.',NEWSN=23;","const VER='0.9.37',NEWSD='11 ธ.ค.',NEWSN=24;")
rep("ชายเสื้อ/เกราะกระโปรงใต้เข็มขัด และแสงเงาบนชุด'];","ชายเสื้อ/เกราะกระโปรงใต้เข็มขัด และแสงเงาบนชุด','👕 ชุดใหม่แบบละเอียด: มือใหม่ อัศวิน จอมอัศวิน วิซาร์ด ปราชญ์วิญญาณ ฮันเตอร์ พรานพายุ · 🐺 หมาป่าของพรานพายุมีเส้นขอบแค่ด้านนอก'];")
open(P,'w').write(s);print('ok')
