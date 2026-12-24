# rebuild src/page/loading.html (needs the debug page on :8765): silhouettes from the game + tools/loading_tpl.html
import asyncio,os,io,base64
from PIL import Image
def small(u):
    i=Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGBA');a=i.getchannel('A').point(lambda v:min(255,round(v/36.4)*36+(3 if v>250 else 0)));i.putalpha(a)
    B=[]
    for k in({'quality':45,'alpha_quality':40},{'quality':45,'alpha_quality':100}):
        f=io.BytesIO();i.save(f,'WEBP',method=6,**k);B.append(f.getvalue())
    return'data:image/webp;base64,'+base64.b64encode(min(B,key=len)).decode()
from playwright.async_api import async_playwright
D=os.path.dirname(os.path.abspath(__file__))
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();A=await b.new_page();await A.goto('http://localhost:8765/dbg.html');await A.wait_for_timeout(2500)
    r=await A.evaluate("s=>__g[s]",open(D+'/mk_loading.js').read());await b.close()
    t=open(D+'/loading_tpl.html').read()
    for k,v in r.items():v=small(v);t=t.replace('{{%s}}'%k,v);print(k,round(len(v)*.75/1024,1),'kB')
    open(D+'/../src/page/loading.html','w').write(t);print(len(t))
asyncio.run(m())
