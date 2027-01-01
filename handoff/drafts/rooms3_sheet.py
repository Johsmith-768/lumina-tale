import base64,asyncio
from playwright.async_api import async_playwright
T=lambda p:'data:image/png;base64,'+base64.b64encode(open(p,'rb').read()).decode()
M='/home/claude/src/proj/private/mock/'
D={1:(262,254,134),2:(322,268,136),3:(382,284,142),4:(412,312,164)}
R=[(1,'ห้องเล็กใต้บันได','ฟรีตลอดไป','#3a9a52',[(74,-4,'เตียงผ้าต่อ','นอนพัก ฟื้น HP SP เต็ม'),(-66,2,'หีบ','เปิดคลังเก็บของจากในห้อง'),(-14,-78,'ปฏิทิน','รับของรายวัน'),(-104,-20,'กระจก','สลับชุดและสกิน'),(-112,90,'ที่นอนสัตว์เลี้ยง','ให้อาหาร เล่นบอล')]),
(2,'ห้องริมสวน','เช่า 10,000 z / 7 วัน · ซื้อขาด 150,000 z','#c8506f',[(52,-22,'กระถางดอกไม้','รดน้ำวันละครั้ง บานแล้วตัดไปแต่งห้อง'),(-22,-46,'ประตูสวน','วิวเปลี่ยนตามเช้า ค่ำ และหิมะ'),(-110,-10,'ครัวเล็ก','อบขนม ชงชา ไว้วางบนโต๊ะ'),(108,-84,'ผนังรูปถ่าย','ใส่รูปจากบันทึกการเดินทาง'),(6,60,'โต๊ะน้ำชา','นั่งได้ 2 คน')]),
(3,'ห้องวิวลำธาร','เช่า 35,000 z / 7 วัน · ซื้อขาด 600,000 z','#3d62c9',[(-142,-26,'ตู้โชว์ชุด','ตั้งโชว์สกินที่มี'),(138,-26,'ตู้ของสะสม','วางของหายากที่ดรอปได้'),(160,28,'เครื่องเล่นแผ่นเสียง','เลือกเพลงในเกมมาเปิด'),(-58,30,'ตู้ปลา','สะสมปลาจากแมพต่างๆ'),(32,58,'เก้าอี้หน้าเตาผิง','นั่งคุยกับเพื่อน'),(-38,-78,'หน้าต่างน้ำตก','มีม้านั่งยาวริมหน้าต่าง')]),
(4,'ห้องใต้หลังคาดูดาว','เช่า 120,000 z / 7 วัน · ซื้อขาด 2,000,000 z','#7a52b8',[(-2,-96,'หน้าต่างดาว','ดาวตกคืนละครั้ง แตะทันได้ขอพร'),(10,20,'กล้องดูดาว','สะสมกลุ่มดาวทีละกลุ่ม'),(84,-22,'เปียโน','แตะเล่นโน้ตเองได้'),(-26,0,'ชั้นหนังสือ','เปิดอ่านเรื่องสั้นที่เก็บไว้'),(-54,-16,'โคมพระจันทร์','แตะเปลี่ยนแสงในห้อง'),(64,92,'มุมหมอนนุ่ม','นั่งล้อมวงกับเพื่อน')])]
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();Q=await b.new_page(viewport={'width':1080,'height':900},device_scale_factor=1.3)
    for k,n,pr,c,L in R:
      W,H,cy=D[k];dot=lambda i,q:f"<span style='display:inline-flex;align-items:center;justify-content:center;width:46px;height:46px;border-radius:50%;background:{c};color:#fff;border:4px solid #fff;box-sizing:border-box;font:600 25px Mitr;box-shadow:0 3px 10px rgba(30,15,20,.45);{q}'>{i}</span>"
      P=''.join(dot(i+1,f"position:absolute;left:{(W/2+x)/W*100}%;top:{(cy+y)/H*100}%;transform:translate(-50%,-50%)") for i,(x,y,_,_) in enumerate(L))
      B=''.join(f"<div style='display:flex;gap:14px;align-items:center;background:#fffaf0;border-radius:20px;padding:12px 16px'>{dot(i+1,'flex:0 0 46px')}<div><div style='font:600 28px/1.3 Mitr'>{a}</div><div style='font:400 24px/1.35 Mitr;color:#6a5f78'>{d}</div></div></div>" for i,(_,_,a,d) in enumerate(L))
      open('/tmp/o/c.html','w').write(f"<meta charset=utf8><body style='margin:0'><div style='width:1080px;background:#f6f1e4;color:#2f2a44;padding:24px 34px 34px;box-sizing:border-box'><div style='text-align:center;font:600 44px Mitr;color:{c}'>{n}</div><div style='text-align:center;font:500 28px Mitr;color:#7a5a20;padding:4px 0 16px'>{pr}</div><div style='position:relative'><img src='{T(f'/tmp/o/r3_{k}.png')}' style='width:1012px;display:block'>{P}</div><div style='display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:20px'>{B}</div></div>")
      await Q.goto('file:///tmp/o/c.html');await Q.wait_for_timeout(500);await Q.screenshot(path=M+f'room-new-{k}.png',full_page=True)
    await b.close()
asyncio.run(main())
