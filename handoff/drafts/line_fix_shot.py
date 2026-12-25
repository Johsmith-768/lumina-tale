# what the art rule would do to players, NPCs, item icons and old wings: left as it is, right through fOut. Test page only
import asyncio,sys,base64
sys.path.insert(0,'/tmp')
import h
from h import page,sv
from playwright.async_api import async_playwright
s=open('/tmp/srv/dbg.html').read()
a="try{if(isSig(id)&&!WSP[id])";b="g.fillStyle=col;el(0,0,10,10)}}\n g.setTransform(S,0,0,S,0,0);g.lineCap='round';"
assert s.count(a)==1 and s.count(b)==1
s=s.replace(a,"const BD=()=>{g.save();const M0=g.getTransform();"+a).replace(b,"g.fillStyle=col;el(0,0,10,10)}}finally{g.setTransform(M0);g.restore()}};if(window.__soft)fOut(BD,0,.8);else BD();\n g.setTransform(S,0,0,S,0,0);g.lineCap='round';")
def rr(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a);s=s.replace(a,b)
# characters: one edge already, inner lines already in the part's own colour. By the rule: those get lighter, the edge black and thin like the monsters'
rr("vMix(vMix(c,'#000000',.52),'#4a1f4e',.3)","window.__soft?vMix(vMix(c,'#000000',.24),'#4a1f4e',.16):vMix(vMix(c,'#000000',.52),'#4a1f4e',.3)")
rr("this.strokeStyle='rgba(74,42,66,.85)'","this.strokeStyle=window.__soft?'rgba(74,42,66,.34)':'rgba(74,42,66,.85)'")
rr("b.fillStyle='#2e1830'","b.fillStyle=window.__soft?'#0a0c1a':'#2e1830'")
rr("const r=Math.max(.9,S<4?1.1*S:4.4+(S-4)*.55)","const r=window.__soft?Math.max(.9,.8*S):Math.max(.9,S<4?1.1*S:4.4+(S-4)*.55)")
JS=r"""()=>{const o={};const mk=(w,hh,fn)=>{const c=document.createElement('canvas');c.width=w;c.height=hh;const og=g;g=c.getContext('2d');try{fn(g)}catch(e){o.err=String(e.stack)}g=og;return c.toDataURL()};
const ch=(a,q)=>mk(600,600,x=>{x.setTransform(6.6,0,0,6.6,300,560);window.__soft=q;a();window.__soft=0});
const W=j=>{const w=Object.entries(IT).filter(([k,I])=>I.k==='eq'&&I.sl==='weapon'&&canJob(I,j)).sort((a,b)=>(b[1].lv||0)-(a[1].lv||0))[0];return w?w[1].wt:'none'};
for(const q of[0,1]){for(const j of['kn','rg','mg'])o['j_'+j+q]=ch(()=>{const r=RIMON;RIMON=1;drawChar0(j,{f:1,wk:0,mv:false,hair:HAIR[2],hs:1,wt:W(j),atkA:-1e9,x:0,ax:[]},1000);RIMON=r},q);
for(const k of['craft','shop','eqshop']){const n=NPC.find(n=>n.k===k);o['n_'+k+q]=ch(()=>{const r=RIMON;RIMON=1;drawChar0(n.c,{f:1,wk:0,mv:false,hair:n.hair,hs:n.hs|0,skn:n.skn,wt:n.wt,atkA:-1e9,x:0,hv:n.hv,mo:n.mo},1000);RIMON=r},q)}
window.__soft=q;for(const k of['armor','boots','chainm','smace','w4dag','bshield','core','gbox','tmace','fplate','sandal','cg_cape'])if(IT[k])o['i_'+k+q]=drawIcon(IT[k],k,6).toDataURL();window.__soft=0;
for(const k of['seraph','phoenix','prism','frost'])o['w_'+k+q]=mk(600,400,x=>{x.setTransform(3,0,0,3,300,270);const D=()=>{for(const sd of[-1,1]){g.save();g.scale(sd,1);WNG[k].draw(400,true);g.restore()}};q?fOut(D,0,.9):D()})}
return o}"""
k=s.rindex("sxFit();renderSlots();");open('/tmp/srv/au2.html','w').write(s[:k]+"window.__a2="+JS+";\n"+s[k:]);h.U='http://localhost:8765/au2.html'
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[];ctx=await b.new_context(viewport={'width':360,'height':760},device_scale_factor=2);await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,e,'A',sv('m','rk',110,'main',[],3000));await A.wait_for_timeout(1300);R=await A.evaluate("()=>__a2()")
    print(R.pop('err',''),e[:2],list(R)[:40])
    css=await A.evaluate("()=>[...document.querySelectorAll('style')].map(s=>s.textContent).filter(t=>t.includes('@font-face')).join('')")
    C=lambda u,hh:f"<div style='background:radial-gradient(circle at 50% 42%,#cbe5a4,#93bd6c);border-radius:16px;text-align:center;overflow:hidden'><img src='{u}' style='height:{hh}px;max-width:100%;object-fit:contain;display:block;margin:auto'></div>"
    sec=lambda t,d,ks,hh,n:f"<div style='font:600 36px Mitr;margin:26px 0 2px'>{t}</div><div style='font:400 26px Mitr;margin-bottom:10px'>{d}</div><div style='display:grid;grid-template-columns:repeat({n},1fr);gap:8px'>"+''.join(C(R[k+str(q)],hh) for k in ks if k+'0' in R for q in(0,1))+"</div>"
    H="<div style='width:1240px;background:#dfe6d2;padding:16px 28px 34px;box-sizing:border-box;font-family:Mitr;color:#1f1b46'><div style='font:600 44px Mitr;text-align:center'>แต่ละคู่: ซ้าย = ตอนนี้ · ขวา = ตามหลักการ</div>"+sec('1. ไอคอนไอเทม','เส้นดำข้างในเยอะที่สุด',['i_'+k for k in('chainm','boots','smace','w4dag','core','sandal','fplate','cg_cape')],180,4)+sec('2. NPC','เส้นข้างในเป็นสีของชิ้นนั้นอยู่แล้ว แต่ยังเข้มไป',['n_craft','n_shop','n_eqshop'],560,2)+sec('3. ตัวละครผู้เล่น','เหมือน NPC ปรับเส้นข้างในให้อ่อนลง ขอบนอกเป็นดำบาง',['j_kn','j_rg','j_mg'],560,2)+sec('4. ปีกรุ่นเก่า','ไม่มีขอบดำด้านนอก',['w_seraph','w_phoenix','w_prism','w_frost'],190,4)+"</div>"
    q=await ctx.new_page();await q.set_viewport_size({'width':1240,'height':900});await q.set_content('<style>'+css+'body{margin:0}</style>'+H);await q.wait_for_timeout(900);await (await q.query_selector('body>div')).screenshot(path='/tmp/o/au/fix.png');await b.close()
asyncio.run(m())
from PIL import Image
i=Image.open('/tmp/o/au/fix.png').convert('RGB');print(i.size);i.resize((1240,int(i.height*1240/i.width)),Image.LANCZOS).save('/tmp/o/au/fix.png')
