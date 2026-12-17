import asyncio,json
from playwright.async_api import async_playwright
exec(open('/tmp/t16.py').read().split('async def main')[0])
T=open('/tmp/t80.py').read();exec(T[T.find('async def page2'):T.find('async def main():')])
JS=r"""()=>{const me=__g.me,MT=__g.MT,pick=(lo,hi,f)=>{let best=-1;MT.forEach((T,i)=>{if(best<0&&T.lv>=lo&&T.lv<=hi&&!T.boss&&!T.wb&&f(T))best=i});return best};
const a=pick(76,80,T=>!T.mini&&!T.elite),b=pick(84,88,T=>!T.mini&&!T.elite),c=(()=>{let r=-1;MT.forEach((T,i)=>{if(r<0&&T.mini&&T.lv>=70&&T.lv<=95)r=i});return r})();
const mapOf=i=>{for(const k in __g.MAPS){const M=__g.MAPS[k];if((M.bands||[]).some(B=>(B.t||[]).some(x=>x[0]===i))||(M.mini&&M.mini.t===i)||(M.boss&&M.boss.t===i))return M.n}return 'ภูเขาไฟอัคนี'};
const P=[[a,'ธรรมดา','#7a5a2a',41,60,'EXP 380,000 · 💰 25,000',''],[b,'ยาก','#a8401c',30,30,'EXP 720,000 · 💰 45,000','done'],[c,'หัวหน้า','#5a2a7a',1,2,'EXP 1,200,000 · 💰 80,000','']];
const card=([ti,lvT,col,have,need,rw,st],i)=>{const T=MT[ti]||{n:'?',lv:0},pct=Math.min(100,have/need*100),done=have>=need;return`<div style="position:relative;background:linear-gradient(#f6e7c4,#ead3a0);border:2px solid #b8935a;border-radius:6px;padding:8px 8px 9px;box-shadow:0 3px 0 #9a7642,inset 0 0 18px rgba(120,80,30,.25);transform:rotate(${[-1.2,.8,-.5][i]}deg)">
 <div style="position:absolute;top:-6px;left:50%;width:14px;height:14px;margin-left:-7px;border-radius:50%;background:radial-gradient(circle at 35% 35%,#ff8a7a,#b02a1a);box-shadow:0 2px 2px rgba(0,0,0,.35)"></div>
 <div style="text-align:center;font:900 14px serif;letter-spacing:0;white-space:nowrap;color:#5a3a14">ประกาศจับ</div>
 <div style="text-align:center;font-size:10.5px;font-weight:800;color:#fff;background:${col};border-radius:8px;padding:1px 0;margin:2px 10px 4px">หมาย${lvT}</div>
 <div style="height:96px;background:radial-gradient(#fff8e6,#e8cf9c);border:1.5px solid #b8935a;border-radius:4px;display:flex;align-items:center;justify-content:center;overflow:hidden"><img src="${__g.mobArt(ti,200)}" style="height:${Math.round(Math.min(230,Math.max(118,118*30/(T.r||30))))}px;margin-top:${Math.round(Math.min(230,Math.max(118,118*30/(T.r||30)))*.05)}px"></div>
 <div style="text-align:center;font-weight:800;font-size:13px;color:#4a2a08;margin-top:4px;line-height:1.15">${T.n}</div>
 <div style="text-align:center;font-size:10.5px;color:#7a5a30">Lv${T.lv} · ${mapOf(ti)}</div>
 <div style="margin:5px 0 2px;height:11px;border-radius:6px;background:#c9ab76;overflow:hidden;border:1px solid #9a7642"><div style="height:100%;width:${pct}%;background:linear-gradient(#ffd75a,#e09a18)"></div></div>
 <div style="text-align:center;font-size:11px;font-weight:800;color:#4a2a08">${have} / ${need} ${T.mini?'ครั้ง':'ตัว'}</div>
 <div style="text-align:center;font-size:9.5px;color:#6a4a20;margin-top:2px;line-height:1.2">${rw}</div>
 ${done?`<button class="big" style="margin-top:5px;width:100%;min-height:30px;font-size:12px">ส่งหมาย</button>`:`<button style="margin-top:5px;width:100%;min-height:26px;font-size:10.5px;opacity:.8">🔄 เปลี่ยน 5,000z</button>`}
 ${st==='done'?`<div style="position:absolute;top:96px;left:50%;transform:translate(-50%,-50%) rotate(-16deg);border:3px solid #c0281a;color:#c0281a;font:900 17px sans-serif;padding:1px 8px;border-radius:6px;background:rgba(255,240,230,.55);letter-spacing:1px">สำเร็จ!</div>`:''}
 </div>`};
const tab=(t,on)=>`<button class="big" style="flex:1;min-height:34px;font-size:12.5px;${on?'background:linear-gradient(#ffe48a,#e0a020);color:#4a2a05':'opacity:.65'}">${t}</button>`;
const h=`<div style="display:flex;gap:5px;margin:0 0 8px">${tab('ประจำวัน')}${tab('🔥 ท้าทาย')}${tab('ประจำสัปดาห์')}${tab('🎯 หมายล่า',1)}</div>
<p style="margin:0 0 8px;font-size:13px">"หมายใหม่ทุกวันจันทร์ · ปาร์ตี้ล่าด้วยกันนับให้ทุกคน" · รีเซ็ตใน <b>2 วัน 11 ชม.</b></p>
<div style="background:linear-gradient(#8a5a2e,#6e4320);border-radius:10px;padding:14px 8px 10px;box-shadow:inset 0 0 0 3px #a8784a,inset 0 0 20px rgba(0,0,0,.4)"><div style="display:grid;grid-template-columns:repeat(3,1fr);gap:8px">${P.map(card).join('')}</div></div>
<div style="display:flex;align-items:center;gap:10px;margin-top:10px;padding:8px 10px;border-radius:10px;background:#fff6dc;border:1.5px solid #e0c080">
 <div style="font-size:34px">🧰</div><div style="flex:1;font-size:12px;line-height:1.35"><b>หีบหมายล่า</b> (ส่งครบ 3 ใบ)<br>🪙 เหรียญนักผจญภัย 60 · การ์ดสุ่มจากแมพในหมาย<br><span style="color:#7a5a30">ส่งครบแล้ว 1/3 · ครบ 4 สัปดาห์ได้ฉายา <b>นักล่าค่าหัว</b> (2/4)</span></div></div>`;
document.getElementById('dB').innerHTML=h;const t=document.getElementById('dT');if(t)t.textContent='กิลด์นักผจญภัย';return [a,b,c].map(i=>MT[i]&&MT[i].n)}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,locale='th-TH');await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page2(ctx,errs,'A',sv('Hunter','kn',78,'room33',[],1000,jlv=50))
    await A.wait_for_timeout(1500);E=A.evaluate
    await E("()=>{__g.me.tut=0}");await E(npc('quest'));await A.wait_for_timeout(500)
    print(await E(JS));await A.wait_for_timeout(600)
    await A.screenshot(path='/tmp/hunt_mock.png');print(errs[:2]);await b.close()
asyncio.run(main())
