window.MOCK=function(which){
 document.querySelectorAll('#mk').forEach(e=>e.remove());
 const css=`#mk{position:fixed;inset:0;z-index:99999;font-family:Mitr,sans-serif;color:#fff;overflow:hidden}
 #mk .bg{position:absolute;inset:-20px;background:url(bg.png) center/cover;filter:blur(3px) saturate(1.1)}
 #mk .sh{position:absolute;inset:0;background:linear-gradient(180deg,rgba(14,20,44,.55),rgba(14,20,44,.25) 40%,rgba(10,14,30,.85))}
 #mk .top{position:absolute;left:14px;right:14px;top:14px;display:flex;justify-content:space-between;align-items:center}
 .chip{background:rgba(14,22,48,.82);border:1px solid rgba(255,255,255,.18);border-radius:20px;padding:5px 12px;font-size:13px;display:flex;gap:6px;align-items:center}
 .chip b{color:#ffe38a;font-weight:500}.dot{width:8px;height:8px;border-radius:50%;background:#5dff8a;box-shadow:0 0 6px #5dff8a}
 .logo{position:absolute;top:120px;left:0;right:0;text-align:center}
 .logo h1{margin:0;font-size:50px;line-height:1;font-weight:700;letter-spacing:1px;background:linear-gradient(180deg,#fff6d0,#ffd45a 55%,#e08a1a);-webkit-background-clip:text;color:transparent;filter:drop-shadow(0 3px 0 #5a2a08) drop-shadow(0 0 18px rgba(255,200,90,.55))}
 .logo h2{margin:6px 0 0;font-size:17px;letter-spacing:9px;font-weight:500;color:#cfe3ff;text-shadow:0 0 10px rgba(120,170,255,.8)}
 .logo p{margin:10px 0 0;font-size:13px;opacity:.85}
 .line{position:absolute;left:0;right:0;top:330px;height:200px}
 .tap{position:absolute;left:0;right:0;top:560px;text-align:center;font-size:20px;font-weight:500;text-shadow:0 2px 8px #000;animation:pl 1.6s infinite}
 @keyframes pl{50%{opacity:.35}}
 .news{position:absolute;left:16px;right:16px;bottom:30px;background:rgba(14,22,48,.86);border:1px solid rgba(255,220,120,.35);border-radius:14px;padding:10px 14px;font-size:13px;line-height:1.6}
 .news b{color:#ffe38a;font-weight:500;font-size:14px}.news i{font-style:normal;background:#ff5a5a;color:#fff;border-radius:6px;padding:0 6px;font-size:11px;margin-left:6px}
 .ttl{position:absolute;top:66px;left:18px;font-size:24px;font-weight:600;text-shadow:0 2px 6px #000}
 .cards{position:absolute;top:110px;left:14px;right:14px;display:grid;gap:10px}
 .card{display:flex;align-items:center;gap:12px;background:rgba(240,244,255,.95);color:#1e2a48;border-radius:16px;border:2px solid #c9d4ee;padding:6px 14px 6px 6px;height:132px;box-sizing:border-box}
 .card.sel{border:3px solid #f2b52a;background:linear-gradient(135deg,#fff8e0,#ffefc4);box-shadow:0 0 0 4px rgba(242,181,42,.25),0 8px 20px rgba(0,0,0,.35)}
 .card canvas{width:110px;height:120px;flex:none}
 .card .n{font-size:19px;font-weight:600}.card .j{font-size:14px;color:#6a4a10;font-weight:500}.card .j.t3{color:#b5179e}.card .m{font-size:12.5px;color:#55607a;margin-top:4px}
 .card .bar{height:6px;border-radius:4px;background:#dfe5f2;margin-top:6px;overflow:hidden;width:150px}.card .bar i{display:block;height:100%;background:linear-gradient(90deg,#5aa0ff,#9b6bff)}
 .card.empty{justify-content:center;background:rgba(240,244,255,.18);border:2px dashed rgba(255,255,255,.55);color:#fff;font-size:18px;height:90px}
 .bbtn{position:absolute;left:16px;right:16px;bottom:84px;height:62px;border-radius:16px;border:2px solid #a8681a;background:linear-gradient(#ffe48a,#f2b52a);color:#4a2a05;font-size:22px;font-weight:600;display:flex;align-items:center;justify-content:center;box-shadow:0 6px 0 #a8681a,0 10px 20px rgba(0,0,0,.4)}
 .links{position:absolute;bottom:26px;left:0;right:0;display:flex;justify-content:center;gap:10px}
 .links span{background:rgba(14,22,48,.8);border:1px solid rgba(255,255,255,.2);border-radius:12px;padding:7px 14px;font-size:14px}
 .pv{position:absolute;top:96px;left:0;right:0;height:250px}
 .ped{position:absolute;top:300px;left:50%;width:190px;height:44px;margin-left:-95px;border-radius:50%;background:radial-gradient(rgba(255,230,140,.55),rgba(255,230,140,0) 70%)}
 .panel{position:absolute;left:12px;right:12px;top:362px;background:rgba(246,248,255,.96);color:#1e2a48;border-radius:18px;padding:12px 14px}
 .panel label{font-size:13px;color:#55607a;display:block;margin:2px 0 5px}
 .inp{display:flex;gap:8px}.inp div{flex:1;border:2px solid #c9d4ee;border-radius:12px;padding:8px 12px;font-size:17px;background:#fff}.inp span{width:46px;border-radius:12px;background:#ffe9a8;border:2px solid #e0b040;display:flex;align-items:center;justify-content:center;font-size:20px}
 .sw{display:flex;gap:9px;margin-bottom:6px}.sw i{width:30px;height:30px;border-radius:50%;border:2px solid #fff;box-shadow:0 0 0 1px #c9d4ee}.sw i.on{box-shadow:0 0 0 3px #f2b52a}
 .st{display:flex;gap:6px;margin-bottom:6px}.st span{flex:1;text-align:center;border:2px solid #c9d4ee;border-radius:10px;padding:5px 0;font-size:13px;background:#fff}.st span.on{border-color:#f2b52a;background:#fff3c8}
 .fut{display:flex;justify-content:space-between}.fut canvas{width:58px;height:66px}
 .back{position:absolute;top:16px;left:14px}`;
 const W=document.createElement('div');W.id='mk';
 const hairs=['#3a2a20','#c86b2a','#e6c15a','#2c3a6e','#7a2e3a','#2e6b4a','#d9d9e8','#e88ab0'];
 let h=`<style>${css}</style><div class="bg"></div><div class="sh"></div>`;
 if(which===1){h+=`<div class="top"><div class="chip"><span class="dot"></span>เพื่อนออนไลน์ <b>2</b> คน</div><div class="chip">♪ เสียง</div></div>
  <div class="logo" style="top:96px"><img src="logo3.png" style="width:340px;filter:drop-shadow(0 6px 10px rgba(0,0,0,.6))"><p>ผจญภัยกับเพื่อนในโลกแบบ RO คลาสสิก</p></div>
  <canvas class="line" data-line="rk,wl,rg,ab,gx,sc" width="780" height="400"></canvas>
  <div class="tap">— แตะเพื่อเริ่ม —</div>
  <div class="news"><b>อัปเดตล่าสุด</b><i>ใหม่</i><br>✦ ตัวละครชุดใหม่ทุกอาชีพ<br>✦ อาวุธช่างฝีมือ 4 ช่องการ์ด + เจาะช่องเพิ่ม<br>✦ ตัวเลขดาเมจแบบ RO · ไอคอนไอเทมใหม่</div>`}
 else if(which===2){h+=`<div class="top"><div class="chip">ห้อง: <b>main</b> ✎</div><div class="chip">📋 ส่งรหัสให้เพื่อน</div></div>
  <div class="ttl">เลือกตัวละคร</div>
  <div class="cards">
   <div class="card sel"><canvas data-ch="rk" data-hair="#e6c15a" width="220" height="240"></canvas><div><div class="n">ดาบเทพ</div><div class="j t3">รูนไนท์ · Lv 100 / Job 50</div><div class="m">📍 ภูเขาไฟอัคนี · เล่นล่าสุด 2 ชม.ก่อน</div><div class="bar"><i style="width:64%"></i></div></div></div>
   <div class="card"><canvas data-ch="pr" data-hair="#e88ab0" width="220" height="240"></canvas><div><div class="n">หมอประจำทีม</div><div class="j">พรีสต์ · Lv 62 / Job 38</div><div class="m">📍 ปราสาทน้ำแข็ง · เมื่อวาน</div><div class="bar"><i style="width:30%"></i></div></div></div>
   <div class="card empty">＋ สร้างตัวละครใหม่</div></div>
  <div class="bbtn">เข้าเกม ▶</div>
  <div class="links"><span>📖 วิธีเล่น</span><span>⚙ ตั้งค่า</span><span>🗑 ลบตัวละคร</span></div>`}
 else{h+=`<div class="top"><div class="chip">‹ กลับ</div><div class="chip">ห้อง: <b>main</b></div></div>
  <div class="ttl" style="top:58px">สร้างตัวละคร</div>
  <div class="ped"></div><canvas class="pv" data-ch="nv" data-hair="#c86b2a" data-big="1" width="780" height="500"></canvas>
  <div class="panel"><label>ชื่อตัวละคร</label><div class="inp"><div>เมฆาสีส้ม</div><span>🎲</span></div>
   <label style="margin-top:10px">สีผม</label><div class="sw">${hairs.map((c,i)=>`<i class="${i===1?'on':''}" style="background:${c}"></i>`).join('')}</div>
   <label>ทรงผม</label><div class="st"><span class="on">สั้น</span><span>ยาว</span><span>หางม้า</span><span>ชี้ฟู</span><span>มวย</span></div>
   <label>อาชีพที่จะเปลี่ยนได้ที่ Job 10</label><div class="fut">${['sw','mg','ar','ac','th'].map(c=>`<canvas data-ch="${c}" data-hair="#c86b2a" data-sm="1" width="116" height="132"></canvas>`).join('')}</div></div>
  <div class="bbtn" style="bottom:22px">เริ่มผจญภัย ✦</div>`}
 W.innerHTML=h;document.body.appendChild(W);
 for(const cv of W.querySelectorAll('canvas[data-ch]')){const x=cv.getContext('2d');x.save();if(cv.dataset.big){x.translate(390,420);x.scale(4.6,4.6)}else if(cv.dataset.sm){x.translate(58,120);x.scale(1.35,1.35)}else{x.translate(110,214);x.scale(2.2,2.2)}__dc(cv.dataset.ch,{f:1,mv:0,wk:0,hair:cv.dataset.hair},1234,x);x.restore()}
 for(const cv of W.querySelectorAll('canvas[data-line]')){const x=cv.getContext('2d'),cs=cv.dataset.line.split(',');cs.forEach((c,i)=>{x.save();const px=70+i*128,py=330+(i%2?-18:18);x.translate(px,py);x.scale(2.2,2.2);__dc(c,{f:i<3?1:-1,mv:0,wk:0,hair:hairs[(i*3)%8]},1234+i*300,x);x.restore()})}
};
