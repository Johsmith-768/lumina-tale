# v0.99619: real taps on the skill + buttons, ★ mastery, stat +; and no page-wide listener may use a button name another file also uses
import sys,asyncio,json,re,glob;sys.path.insert(0,'/tmp')
from h import *
ok=bad=0
def T(n,c,x=''):
    global ok,bad
    if c:ok+=1
    else:bad+=1
    print('ok ' if c else 'BAD',n,'' if c else x)
S={f:open(f,encoding='utf8').read() for f in glob.glob('/home/claude/src/proj/src/js/*.js')}
for f,s in S.items():
    for ln in s.split('\n'):
        if re.match(r"\s*(document\.|window\.)?addEventListener\('(click|pointerdown|pointerup)'",ln) and re.search(r',true\)+;?\s*$',ln):
            for full,d in re.findall(r"closest\('((?:#\w+ )?\[data-([\w-]+)\])'\)",ln):
                o=[g.split('/')[-1] for g,t in S.items() if g!=f and f'data-{d}="' in t]
                T(f'{f.split("/")[-1]} {full} is its own name',full.startswith('#') or not o,o)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();errs=[]
        ctx=await b.new_context(viewport={'width':360,'height':780},device_scale_factor=2,has_touch=True,is_mobile=True)
        P=await page(ctx,errs,'x',sv('ทดสอบ','bs',99,'main',[],1000000,1,{'basic':9,'aid':1,'mam':10,'crv':10,'enw':10,'dsc':10,'ovc':9}))
        async def tap(sel):
            await P.evaluate("s=>document.querySelector(s).scrollIntoView({block:'center'})",sel);await P.wait_for_timeout(250)
            r=await P.evaluate("s=>{const b=document.querySelector(s).getBoundingClientRect();return[b.x+b.width/2,b.y+b.height/2]}",sel);await P.touchscreen.tap(*r);await P.wait_for_timeout(350)
        await P.evaluate("()=>{__g.me.skp=10;__g.skillUI()}");n=10
        for u in ['adrn','hmf','wpr','wpr','brf','pwt','ovc']:
            l=await P.evaluate("u=>__g.me.sk[u]|0",u);await tap(f'#dlg [data-up={u}]');n-=1
            r=await P.evaluate("u=>[__g.me.sk[u]|0,__g.me.skp]",u);T(f'tap + {u}',r==[l+1,n],r)
        T('locked one opened after its need (รถเข็นถล่ม)',await P.evaluate("!document.querySelector('#dlg [data-up=ctm]').disabled"))
        T('saved',await P.evaluate("JSON.parse(localStorage.getItem('lumina-online-v2')).slots[0].sk.wpr")==2)
        m=await P.evaluate("(document.querySelector('#dlg [data-mst]')||{dataset:{}}).dataset.mst||''")
        if m:
            await tap(f'#dlg [data-mst={m}]');T('tap ★ '+m,await P.evaluate("u=>(__g.me.skm||{})[u]",m)==1)
        await P.evaluate("()=>{__g.me.skp=0;__g.skillUI()}");T('no points = all + are grey',await P.evaluate("[...document.querySelectorAll('#dlg [data-up]')].every(b=>b.disabled)"))
        await P.evaluate("()=>{__g.me.free=200;__g.statUI()}");await tap('#dlg [data-stp=luk]');T('stat + plans',await P.evaluate("!document.querySelector('#dlg [data-stok]').disabled"));z=await P.evaluate("__g.me.st.luk");await tap('#dlg [data-stok]');T('stat saved',await P.evaluate("__g.me.st.luk")==z+1)
        T('no page errors',not errs,errs);await b.close()
    print(f'{ok}/{ok+bad}')
asyncio.run(main())
