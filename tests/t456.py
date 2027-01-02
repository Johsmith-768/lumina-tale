# v0.99665 every tale is a picture book; no picture of a short story tells the joke or the end before its line (rope, Finn, soup); reads each tale to its end on the screen
import sys;sys.path.insert(0,'/tmp')
from h import *
ok=bad=0
def T(n,c,x=''):
    global ok,bad
    ok+=bool(c);bad+=not c;print('ok ' if c else 'BAD',n,'' if c else x)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[];ctx=await b.new_context(viewport={'width':360,'height':748},locale='th-TH');A=await page(ctx,e,'x',sv('t','kn',60,'main',[],1000,50));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q)
    J=lambda n:E("((()=>{const T="+n+",o=[];const go=(q,p)=>{for(const b of q){if(b.p!=null){p=b.p;continue}if(b.c){for(const c of b.c)if(typeof c[1]==='string')o.push([T.I[p],c[1]]);else go(c[1],p);continue}o.push([T.I[p],b[1]])}return p};go(T.S,0);return o})())")
    SEQ={'BKT':'berk4 berk1 berk2 berk3 berk4 berk5','RPT':'rope4 rope5 rope1 rope6 rope7 rope8 rope2 rope3 rope9','FNT':'finn1 finn3 finn2 finn4 finn2 finn5','SUQT':'soup1 soup2 soup3 soup5 soup4 soup6 soup2 soup7','({n:TLN,I:TLI,S:TLS})':'crane1 crane6 crane7 crane2 crane3 crane4 crane5'}
    AT={'berk4':'เงาดาบ','berk1':'ผีเสื้อ','berk3':'หลักให้เกาะ','berk5':'ซุปถั่ว','rope4':'สานตะกร้า','rope5':'คืนที่แปด','rope1':'แขวนตะเกียง','rope6':'ข้ารีบ','rope7':'ร้องไห้','rope8':'สี่ร้อยสิบสอง','rope2':'ผ้าคลุมไหล่จาก','rope3':'รุ่งเช้า','rope9':'กลับบ้านกันเถอะ','finn3':'มงกุฎเพชรแน่','finn2':'ถุงเมล็ดพืช','finn4':'อยู่ไม่ถึงวันที่','finn5':'ฝากเอาเมล็ด','soup3':'หนึ่งชั่วโมง','soup5':'จะฝากอะไร','soup4':'ความหิวของข้า','soup6':'รับชิมอาหาร','soup7':'วิ่งหนี','crane6':'แต่งกลอน','crane7':'เคาะประตู','crane2':'ทอผ้าเก่ง'}
    for n,q in SEQ.items():
        L=await J(n);r=[]
        for a,_ in L:
            if not r or r[-1]!=a:r.append(a)
        T(n[:5]+' order',r==q.split(),r)
        for pic in set(q.split())&set(AT):T(f'{pic} with its line',[a for a,l in L if AT[pic] in l][:1]==[pic],[a for a,l in L if AT[pic] in l])
        u=await E(f"({n}).I");T(n[:5]+' uses every picture, listed in the order of the story',u==list(dict.fromkeys(q.split())),u)
        # on the screen: every picture is there when its page opens
        await E(f"(taleOpen(()=>{{}},{n}),0)");seen=[];bad2=[]
        for _ in range(80):
            if not await A.query_selector('#tal'):break
            await A.wait_for_timeout(240);s=await A.evaluate("()=>{const m=document.querySelector('#tal img.on');return m?[m.src.split('tale_')[1]||'',m.complete,m.naturalWidth]:0}")
            if s:
                if not s[1] or s[2]!=720:
                    await A.wait_for_timeout(500);s=await A.evaluate("()=>{const m=document.querySelector('#tal img.on');return[m.src.split('tale_')[1],m.complete,m.naturalWidth]}")
                    if s[2]!=720:bad2.append(s)
                k=s[0].split('-')[0]
                if not seen or seen[-1]!=k:seen.append(k);await A.wait_for_timeout(700);await A.screenshot(path=f'/tmp/o/v_{n[:3].strip("({")}{len(seen)}.png')
            c=await A.query_selector('#tal .b button');
            if c:await c.click()
        T(n[:5]+' read to the end on the screen',seen==q.split() and not bad2 and not await A.query_selector('#tal'),[seen,bad2])
    T('no page errors',not e,e[:2]);print(f'{ok}/{ok+bad}');await b.close()
asyncio.run(main())
