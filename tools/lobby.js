window.LOBBY=function(which){
 document.querySelectorAll('#mk').forEach(e=>e.remove());
 const css=`#mk{position:fixed;inset:0;z-index:99999;font-family:Mitr,sans-serif;color:#fff;overflow:hidden}
 #mk .bg{position:absolute;inset:-20px;background:url(bg.png) center/cover;filter:blur(3px) saturate(1.1)}
 #mk .sh{position:absolute;inset:0;background:linear-gradient(180deg,rgba(14,20,44,.72),rgba(14,20,44,.55) 40%,rgba(10,14,30,.9))}
 .top{position:absolute;left:14px;right:14px;top:14px;display:flex;justify-content:space-between;align-items:center}
 .chip{background:rgba(14,22,48,.84);border:1px solid rgba(255,255,255,.2);border-radius:20px;padding:5px 12px;font-size:13px;display:flex;gap:6px;align-items:center}
 .chip b{color:#ffe38a;font-weight:500}.dot{width:8px;height:8px;border-radius:50%;background:#5dff8a;box-shadow:0 0 6px #5dff8a}
 .ttl{position:absolute;top:58px;left:16px;right:16px;display:flex;justify-content:space-between;align-items:baseline}
 .ttl b{font-size:23px;font-weight:600;text-shadow:0 2px 6px #000}.ttl span{font-size:12.5px;opacity:.8}
 .me{position:absolute;top:96px;left:14px;right:14px;display:flex;gap:10px;align-items:center;background:rgba(255,240,200,.12);border:1px solid rgba(255,220,120,.35);border-radius:14px;padding:4px 12px 4px 4px}
 .me canvas{width:54px;height:60px}.me .n{font-size:15px;font-weight:600}.me .j{font-size:12px;color:#ffb0ef}.me .sw{margin-left:auto;font-size:12px;background:rgba(14,22,48,.8);border-radius:10px;padding:5px 10px;border:1px solid rgba(255,255,255,.2)}
 .tabs{position:absolute;top:172px;left:14px;right:14px;display:flex;gap:6px}
 .tabs span{flex:1;text-align:center;font-size:13px;padding:6px 0;border-radius:10px;background:rgba(14,22,48,.7);border:1px solid rgba(255,255,255,.15)}.tabs span.on{background:#ffe48a;color:#4a2a05;border-color:#e0a020;font-weight:600}
 .list{position:absolute;top:212px;left:14px;right:14px;display:grid;gap:8px}
 .rm{display:flex;gap:10px;align-items:center;background:rgba(240,244,255,.95);color:#1e2a48;border-radius:14px;padding:8px 12px;border:2px solid #c9d4ee}
 .rm.full{opacity:.55}.rm.hl{border-color:#f2b52a;background:linear-gradient(135deg,#fff8e0,#ffefc4)}
 .rm .ic{width:40px;height:40px;border-radius:10px;display:grid;place-items:center;font-size:20px;flex:none}
 .rm .n{font-size:15.5px;font-weight:600}.rm .m{font-size:11.5px;color:#55607a;margin-top:1px}
 .rm .r{margin-left:auto;text-align:right;flex:none}.rm .p{font-size:15px;font-weight:600}.rm .lv{font-size:11px;color:#6a4a10}
 .bars{display:flex;gap:2px;margin-top:3px;justify-content:flex-end}.bars i{width:6px;height:9px;border-radius:2px;background:#d6dcea}.bars i.on{background:#5aa0ff}
 .chat{position:absolute;left:14px;right:14px;bottom:92px;height:110px;background:rgba(10,16,36,.86);border:1px solid rgba(255,255,255,.15);border-radius:14px;padding:8px 12px;font-size:12.5px;line-height:1.55}
 .chat b{color:#9fd8ff;font-weight:500}.chat .s{color:#ffe38a}.chat .in{position:absolute;left:8px;right:8px;bottom:8px;background:rgba(255,255,255,.1);border-radius:9px;padding:5px 10px;color:rgba(255,255,255,.5)}
 .btns{position:absolute;left:14px;right:14px;bottom:24px;display:flex;gap:8px}
 .bb{flex:1;height:54px;border-radius:14px;display:flex;align-items:center;justify-content:center;font-size:17px;font-weight:600}
 .bb.g{border:2px solid #a8681a;background:linear-gradient(#ffe48a,#f2b52a);color:#4a2a05;box-shadow:0 4px 0 #a8681a}
 .bb.s{background:rgba(14,22,48,.85);border:1px solid rgba(255,255,255,.25);color:#fff;flex:.6}
 .dlg{position:absolute;left:18px;right:18px;top:150px;background:#f6f8ff;color:#1e2a48;border-radius:18px;overflow:hidden;box-shadow:0 20px 50px rgba(0,0,0,.6)}
 .dh{background:linear-gradient(160deg,#6f9ae6,#3d5fae);color:#fff;padding:12px 16px;font-size:18px;font-weight:600;display:flex;justify-content:space-between}
 .db{padding:12px 16px 16px}.lb{font-size:12.5px;color:#55607a;margin:8px 0 4px}
 .inp{border:2px solid #c9d4ee;border-radius:11px;padding:8px 12px;font-size:16px;background:#fff}
 .seg{display:flex;gap:6px}.seg span{flex:1;text-align:center;border:2px solid #c9d4ee;border-radius:10px;padding:6px 0;font-size:13.5px;background:#fff}.seg span.on{border-color:#f2b52a;background:#fff3c8;font-weight:600}
 .tg{display:flex;align-items:center;justify-content:space-between;margin-top:8px;font-size:14px}.sw2{width:44px;height:24px;border-radius:12px;background:#f2b52a;position:relative}.sw2:after{content:'';position:absolute;right:3px;top:3px;width:18px;height:18px;border-radius:50%;background:#fff}
 .dim{position:absolute;inset:0;background:rgba(5,8,20,.55)}`;
 const W=document.createElement('div');W.id='mk';let h=`<style>${css}</style><div class="bg"></div><div class="sh"></div>`;
 const rooms=[
  ['🐉','ล่ามังกรบอสโลก','ดาบเทพ · ทุ่งลูมินา','6/8','Lv 70+','#ffe0a0',0,1],
  ['🔒','ปาร์ตี้แก๊งเพื่อนสนิท','หมอประจำทีม · ปราสาทน้ำแข็ง','3/6','Lv 40–65','#e0e6ff',0,0],
  ['🌱','มือใหม่เก็บเวล ช่วยกัน','น้องใหม่ · ทุ่งลูมินา','2/8','ทุกเลเวล','#d6f5dc',0,0],
  ['🗼','ไต่หอคอยรอบ 9 โมง','ลมคะนอง · หอคอย','4/4','Lv 30+','#efe0ff',1,0],
  ['🔥','ฟาร์มภูเขาไฟ','เงาราตรี · ภูเขาไฟอัคนี','1/4','Lv 80+','#ffd9cc',0,0]];
 const roomHTML=([ic,n,m,p,lv,bg,full,hl])=>{const[a,b]=p.split('/').map(Number);return`<div class="rm${full?' full':''}${hl?' hl':''}"><div class="ic" style="background:${bg}">${ic}</div><div><div class="n">${n}</div><div class="m">${m}</div></div><div class="r"><div class="p">${full?'เต็ม':p}</div><div class="lv">${lv}</div><div class="bars">${Array.from({length:b},(_,i)=>`<i class="${i<a?'on':''}"></i>`).join('')}</div></div></div>`};
 const base=`<div class="top"><div class="chip"><span class="dot"></span>ออนไลน์ <b>19</b> คน · <b>5</b> ห้อง</div><div class="chip">‹ เปลี่ยนตัว</div></div>
  <div class="ttl"><b>ล็อบบี้</b><span>แตะห้องเพื่อเข้าร่วม</span></div>
  <div class="me"><canvas data-ch="rk" width="108" height="120"></canvas><div><div class="n">ดาบเทพ</div><div class="j">รูนไนท์ · Lv 100</div></div><div class="sw">«นักล่าบอส»</div></div>
  <div class="tabs"><span class="on">ทั้งหมด 5</span><span>เลเวลฉันเข้าได้</span><span>ไม่ล็อก</span></div>
  <div class="list">${rooms.map(roomHTML).join('')}</div>
  <div class="chat"><div><b>น้องใหม่:</b> ใครว่างช่วยพาเก็บเวลหน่อยครับ 🙏</div><div><b>ลมคะนอง:</b> หอคอยขาดพระ 1 นะ</div><div class="s">★ เงาราตรี สร้างห้อง "ฟาร์มภูเขาไฟ"</div><div class="in">พิมพ์คุยในล็อบบี้…</div></div>
  <div class="btns"><div class="bb s">ใส่รหัสห้อง</div><div class="bb g">＋ สร้างห้อง</div></div>`;
 if(which===1)h+=base;
 else if(which===2)h+=base+`<div class="dim"></div><div class="dlg"><div class="dh">สร้างห้องใหม่<span style="font-size:14px;opacity:.85">ปิด</span></div><div class="db">
  <div class="lb">ชื่อห้อง</div><div class="inp">ล่ามังกรบอสโลก</div>
  <div class="lb">จำนวนคนสูงสุด</div><div class="seg"><span>2</span><span>4</span><span>6</span><span class="on">8</span></div>
  <div class="lb">เลเวลขั้นต่ำ</div><div class="seg"><span>ไม่จำกัด</span><span>30+</span><span>50+</span><span class="on">70+</span></div>
  <div class="tg"><span>🔒 ตั้งรหัสผ่าน</span><div class="sw2"></div></div><div class="inp" style="margin-top:6px;letter-spacing:4px">••••</div>
  <div class="lb">ไอคอนห้อง</div><div class="seg" style="font-size:18px"><span>⚔️</span><span class="on">🐉</span><span>🌱</span><span>🗼</span><span>🔥</span></div>
  <div class="bb g" style="margin-top:14px">สร้างและเข้าห้อง</div></div></div>`;
 else h+=base+`<div class="dim"></div><div class="dlg" style="top:230px"><div class="dh">🔒 ปาร์ตี้แก๊งเพื่อนสนิท<span style="font-size:14px;opacity:.85">ปิด</span></div><div class="db">
  <div style="font-size:13px;color:#55607a;margin-bottom:6px">ห้องของ หมอประจำทีม · 3/6 คน · Lv 40–65</div>
  <div style="display:flex;gap:6px;margin:4px 0 10px">${['pr','wz','ht'].map(c=>`<canvas data-ch="${c}" data-sm="1" width="96" height="110" style="width:48px;height:55px;background:#e8edf8;border-radius:10px"></canvas>`).join('')}</div>
  <div class="lb">ห้องนี้ล็อกไว้ ใส่รหัสผ่าน</div><div class="inp" style="letter-spacing:4px">••••</div>
  <div class="bb g" style="margin-top:14px">เข้าร่วม</div></div></div>`;
 W.innerHTML=h;document.body.appendChild(W);
 for(const cv of W.querySelectorAll('canvas[data-ch]')){const x=cv.getContext('2d');x.save();if(cv.dataset.sm){x.translate(48,100);x.scale(1.25,1.25)}else{x.translate(54,112);x.scale(1.35,1.35)}__dc(cv.dataset.ch,{f:1,mv:0,wk:0,hair:cv.dataset.ch==='rk'?'#e6c15a':'#c86b2a',wr:cv.dataset.ch==='rk'?10:0},1500,x);x.restore()}
};
