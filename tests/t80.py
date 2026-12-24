import asyncio,json
from playwright.async_api import async_playwright
exec(open('/tmp/t16.py').read().split('async def main')[0])
async def page2(ctx,errs,tag,data,keepstor=False,slot=0):
    if slot:
        d=json.loads(data);d['slots']=[None]*3;d['slots'][slot]=json.loads(data)['slots'][0];d['sel']=slot;data=json.dumps(d)
    P=await ctx.new_page();P.on('pageerror',lambda e:errs.append(tag+' '+str(e)+' @@ '+(e.stack or '')[:200]))
    await P.add_init_script("if(!sessionStorage.getItem('__ld')){sessionStorage.setItem('__ld','1');localStorage.setItem('lumina-online-v2',"+json.dumps(data)+");"+("" if keepstor else "localStorage.removeItem('lumina-storage');")+"}")
    await P.goto(U);await P.wait_for_timeout(400);await P.click('#sxTitle');await P.click('#bEnter');await P.click('[data-sx=lcode]');await P.fill('#lbCode',[x for x in json.loads(data)['slots'] if x][0].get('code') or 'main');await P.click('[data-sx=lcodego]');await P.wait_for_timeout(600);return P
async def inv(P):return await P.evaluate("()=>[__g.me.z,Object.fromEntries(__g.me.inv.map(x=>[x.id,x.q]))]")
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':844});await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page2(ctx,errs,'A',sv('Alice','rk',100,'roomT',[{'u':'a1','id':'red','q':5,'r':0,'c':[]},{'u':'a2','id':'w4swd','q':1,'r':7,'c':['c_gloop']}],1000,jlv=50))
    B=await page2(ctx,errs,'B',sv('Bob','pr',60,'roomT',[{'u':'b1','id':'blue','q':4,'r':0,'c':[]}],1000,jlv=40),slot=1)
    await A.wait_for_timeout(2500)
    print('start A',await inv(A),'B',await inv(B))
    # ---- 1. trade happy path
    k=await A.evaluate("[...__g.others.keys()][0]");await A.evaluate("k=>__g.playerUI(k)",k);await A.click('[data-trreq]')
    await B.wait_for_timeout(4000);await B.click('[data-tracc]');await A.wait_for_timeout(1500)
    await A.click('[data-wtp="a1"]');await A.click('[data-tradd="a1"][data-q="1"]');await A.wait_for_timeout(100);await A.click('[data-wtp="a2"]');await A.click('[data-tradd="a2"]')
    await B.fill('#trz','300');await B.click('[data-wtp="b1"]');await B.click('[data-tradd="b1"][data-q="all"]')
    await A.click('[data-trlock]');await B.click('[data-trlock]');await A.wait_for_timeout(1500)
    await A.click('[data-trok]');await B.wait_for_timeout(800);await B.click('[data-trok]');await A.wait_for_timeout(3000)
    a,bb=await inv(A),await inv(B);print('after trade A',a,'B',bb)
    assert a[1].get('red')==4 and 'w4swd' not in a[1] and a[1].get('blue')==4 and a[0]==1300, a
    assert bb[1].get('red')==1 and bb[1].get('w4swd')==1 and 'blue' not in bb[1] and bb[0]==700, bb
    print('B sword',await B.evaluate("JSON.stringify(__g.me.inv.find(x=>x.id==='w4swd'))"))
    # ---- 2. vending: open shop with 3 red @100
    await B.wait_for_timeout(1000)
    await A.evaluate("()=>{__g.me.inv.find(x=>x.id==='red').q=4}")
    await A.evaluate("()=>{document.querySelector('[data-act=menu]').click();document.querySelector('[data-act=vend]').click()}");await A.wait_for_timeout(300)
    u=await A.evaluate("__g.me.inv.find(x=>x.id==='red').u")
    await A.click(f'[data-wvs="{u}"]');await A.fill('#wVq','3');await A.fill('#wVp','100');await A.click('[data-vstart]');await A.wait_for_timeout(2000)
    await B.evaluate("k=>__g.playerUI(k)",await B.evaluate("[...__g.others.keys()][0]"));await B.wait_for_timeout(300)
    await B.click('[data-vbuy][data-vn="1"]');await B.click('[data-cfok]');await B.wait_for_timeout(3000)
    a,bb=await inv(A),await inv(B);print('after vend A',a,'B',bb)
    assert bb[1].get('red')==2 and bb[0]==600 and a[0]==1400 and a[1].get('red')==3
    # ---- 3. buy while seller closes shop instantly (should refund buyer after ~20s, no item)
    await B.evaluate("k=>__g.playerUI(k)",await B.evaluate("[...__g.others.keys()][0]"));await B.wait_for_timeout(300)
    await B.click('[data-vbuy][data-vn="1"]')
    await A.evaluate("()=>{__g.me.vd=null}")
    await B.click('[data-cfok]')
    z1=(await inv(B))[0];print('B paid ->',z1)
    await B.wait_for_timeout(23000)
    a,bb=await inv(A),await inv(B);print('after closed-shop buy A',a,'B',bb)
    assert bb[0]==600 and bb[1].get('red')==2 and a[0]==1400
    print('ERR',errs);await b.close()
asyncio.run(main())
