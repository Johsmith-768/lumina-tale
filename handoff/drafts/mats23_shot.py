import asyncio,sys
sys.path.insert(0,'/tmp')
import h
from h import page,sv
from playwright.async_api import async_playwright
D='/home/claude/src/proj/handoff/drafts/';s=open('/tmp/srv/dbg.html').read();k=s.rindex("sxFit();renderSlots();");open('/tmp/srv/mats.html','w').write(s[:k]+open(D+'mats23_draft.js').read()+"\n"+s[k:]);h.U='http://localhost:8765/mats.html'
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[];ctx=await b.new_context(viewport={'width':360,'height':760},device_scale_factor=2,locale='th-TH');await ctx.add_init_script("localStorage.setItem('lumina-lang','th');localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,e,'A',sv('m','rk',110,'main',[],3000));await A.wait_for_timeout(1000);R=await A.evaluate("()=>__mats(5)");print(len(R),[r[4] for r in R if r[4]],e[:2])
    css=await A.evaluate("()=>[...document.querySelectorAll('style')].map(s=>s.textContent).filter(t=>t.includes('@font-face')).join('')")
    H="<div style='width:1240px;background:#e6e2ef;padding:26px 28px;box-sizing:border-box;font-family:Mitr;color:#1f1b46'><div style='font:400 28px Mitr;text-align:center;margin-bottom:16px'>รูปเล็กมุมซ้ายบน = ตอนนี้</div><div style='display:grid;grid-template-columns:repeat(4,1fr);gap:14px'>"+''.join(f"<div style='position:relative;background:linear-gradient(#ffffff,#f1edf8);border-radius:22px;text-align:center;padding:14px 6px 12px'><img src='{o}' style='position:absolute;left:6px;top:6px;width:58px;opacity:.85'><img src='{u}' style='width:216px;display:block;margin:auto'><div style='font:400 27px Mitr'>{n}</div></div>" for k,n,u,o,x in R)+"</div><div style='font:400 28px Mitr;margin:26px 0 10px;text-align:center'>ขนาดจริงในช่องเก็บของบนมือถือ</div><div style='display:flex;flex-wrap:wrap;gap:10px;justify-content:center'>"+''.join(f"<div style='width:92px;height:92px;background:#fff;border-radius:14px;border:2px solid #cfc6e4;display:flex;align-items:center;justify-content:center'><img src='{u}' style='width:84px'></div>" for k,n,u,o,x in R)+"</div></div>"
    q=await ctx.new_page();await q.set_viewport_size({'width':1240,'height':900});await q.set_content('<style>'+css+'body{margin:0}</style>'+H);await q.wait_for_timeout(900);await (await q.query_selector('body>div')).screenshot(path='/tmp/o/mats.png');await b.close()
asyncio.run(m())
from PIL import Image
i=Image.open('/tmp/o/mats.png').convert('RGB');i.resize((1240,int(i.height*1240/i.width)),Image.LANCZOS).save('/tmp/o/mats.png')
