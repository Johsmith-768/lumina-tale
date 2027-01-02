# v0.99664 no picture of a short story tells the joke or the end before its line (rope, Finn, soup); reads each tale to its end on the screen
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
    NO={'RPT':{'rope2':('สี่ร้อยสิบสอง','กลัวความสูงไม่ใช่'),'rope3':('มองเห็นแสงตะเกียง',)},'FNT':{'finn2':('มงกุฎเพชรแน่',)},'SUQT':{'soup3':('ยินดีต้อนรับสู่','การทดสอบ…'),'soup4':('ฝากของชิ้นหนึ่ง','จะฝากอะไร')}}
    YES={'RPT':{'rope2':'ผ้าคลุมไหล่จาก','rope3':'รุ่งเช้า'},'FNT':{'finn2':'ถุงเมล็ดพืช'},'SUQT':{'soup3':'หนึ่งชั่วโมง','soup4':'ความหิวของข้า'}}
    for n in NO:
        L=await J(n)
        for pic,ws in NO[n].items():
            for w in ws:T(f'{pic} waits: {w}',[a for a,l in L if w in l] and all(a!=pic for a,l in L if w in l),[x for x in L if w in x[1]])
            T(f'{pic} comes with its line',any(a==pic and YES[n][pic] in l for a,l in L))
        u=await E(f"{n}.I");T(n+' uses every picture',set(u)=={a for a,_ in L},u)
    T('no page errors',not e,e[:2]);print(f'{ok}/{ok+bad}');await b.close()
asyncio.run(main())
