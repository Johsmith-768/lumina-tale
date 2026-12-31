/* ---------- v0.99632 achievements for what came later: map, tales, townsfolk, pets, builds, tower levels, guild, market ---------- */
{const PL=['forest','desert','dungeon','mushwood','cathedral','icecastle','canyon','volcano','abyss','starfall','mfactory'],len=o=>o&&typeof o==='object'?Object.keys(o).length:0;
ACH.push(
 ['map11','นักสำรวจแผนที่','ไปถึงครบทั้ง 11 ดินแดน',p=>[PL.filter(k=>(p.vis||[]).includes(k)).length,11]],
 ['tale1','ผู้ฟังนิทาน','ฟังนิทานจากช่างทำผมจนจบเรื่อง',p=>[(p.tal|0)&1,1]],
 ['side8','ผู้ตามรอยดาว','จบเรื่องราวหลังบทที่ 8',p=>[Math.min(5,p.sx|0),5]],
 ['nc5','มิตรของชาวเมือง','ได้การ์ดมิตรภาพ 5 ใบ',p=>[len(p.nc&&p.nc.h),5]],
 ['nc15','คนที่ทุกบ้านรู้จัก','ได้การ์ดมิตรภาพ 15 ใบ',p=>[len(p.nc&&p.nc.h),15]],
 ['pdex','สมุดสัตว์เลี้ยงเต็มเล่ม','เคยเลี้ยงสัตว์ครบทุกชนิด',p=>[Object.keys(PETS).filter(d=>p.pdex&&p.pdex[d]).length,Object.keys(PETS).length]],
 ['fork1','ผู้เลือกเส้นทาง','เลือกทางแยกสกิลเป็นครั้งแรก',p=>[Math.min(1,len(p.fk)),1]],
 ['lim2','เหนือขีดสุด','เปิดพลังขีดสุดพร้อมกัน 2 อย่าง',p=>[(p.lim||[]).length,2]],
 ['tw4','ผู้ยืนบนบัลลังก์ดารา','พิชิตหอคอยบททดสอบ ขั้น 4',p=>[(p.cn.twc|0)>>3&1,1]],
 ['mini50','ผู้ปราบจ่าฝูง','ร่วมล้มมินิบอส 50 ตัว',p=>[p.cn.mini|0,50]],
 ['guild','ใต้ธงเดียวกัน','เป็นสมาชิกกิลด์',p=>[p.gd?1:0,1]],
 ['mkt5','ผู้ค้าแห่งตลาดกลาง','รับเงินจากของที่ขายในตลาด 5 ครั้ง',p=>[p.cn.mks|0,5]]);
for(const a of ACH)ACHM[a[0]]=a}
