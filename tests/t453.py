# v0.99660 everybody in their own voice: endings, who may say what, evening greetings, no old name of the village
import sys;sys.path.insert(0,'/tmp')
from h import *
ok=bad=0
def T(n,c,x=''):
    global ok,bad
    ok+=bool(c);bad+=not c;print('ok ' if c else 'BAD',n,'' if c else x)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[];ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=3,locale='th-TH');await ctx.add_init_script("window.__inM=2;window.__duskT=0")
    A=await page(ctx,e,'x',sv('คุณ','kn',95,'main',[],1000,50));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q);W=A.wait_for_timeout
    await E("(me.tut=9,me.god=1,setInterval(()=>mobs.clear(),30),me.jbs=['ราชินีหิมะ'],me.jdy={n:12,l:'x',g:{}},0)");await W(2500)
    M=lambda k:E("npcMem({k:'%s'})"%k)
    for k,en in(('stor','ค่ะ'),('innw','ค่ะ'),('bkg','ค่ะ'),('innm','ครับ'),('heal','จ้ะ')):
        r=await M(k);T('memory '+k,any(x.endswith('เก่งจริงๆ'+en) for x in r) and not any('§' in x for x in r),r)
    r=await M('refine');T('memory smith plain',any(x.endswith('เก่งจริงๆ') for x in r),r)
    T('statement and question',await E("[nvSay({k:'stor'},'ดีนะ§q'),nvSay({k:'innm'},'ดีจัง§s!'),nvSay({k:'arena'},'ดี§s')].join()")=='ดีนะคะ,ดีจังครับ!,ดี')
    # 4000 pair talks on the real tick: old-man lines only from those who may, no marker ever seen
    r=await E("""(()=>{const bad=new Set(),seen=new Set();const S=NPCS.filter(n=>!n.fk);for(let i=0;i<4000;i++){const a=S[R()*S.length|0];me.x=a.x;me.y=a.y+40;for(const n of NPCS)n._b='',n._bt=-1e9;NTK.nx=0;NTK.b=null;mapT0=-1e9;ntTick();const x=NPCS.find(n=>n._b&&!n.fk);if(!x||!NTK.b)continue;const y=NTK.b.n,s=NTK.b.s;seen.add(x._b);if(/§/.test(x._b+s))bad.add(x._b+s);if(/^สมัยข้า/.test(s)&&!['refine','eqshop','arena','bkd'].includes(y.k))bad.add(y.k+s);if(/เด็กสมัยนี้/.test(x._b)&&['stor','bkg','innw','shop'].includes(x.k))bad.add(x.k+x._b);if(['rim','wolf'].includes(x.k)||['rim','wolf'].includes(y.k))bad.add(x.k+y.k);if(y.k==='stor'&&!/(ค่ะ|คะ)!?$/.test(s))bad.add(s)}NTK.b=null;return[[...bad],seen.size]})()""")
    T('pair talk fits the speaker',not r[0] and r[1]>12,r)
    # villagers: day and evening
    G=lambda:E("(()=>{const o={};for(const f of FOKL){const s=new Set();for(let i=0;i<30;i++){NPCB=-1e9;npcSay(f,now()+1e5+i*5000);s.add(f._b)}o[f.k]=[...s];f._b=''}return o})()")
    d=await G();await A.evaluate("()=>{window.__inM=17}");n=await G();T('day greetings','ดอกไม้สดๆ จ้า' in d['fkG'] and 'อีกสามบ้านก็เสร็จแล้ว' in d['fkM'],d)
    T('evening greetings',all(not set(n[k])&set(d[k]) for k in n),n);await A.evaluate("()=>{window.__inM=2}");T('day again',(await G())['fkG'] and 'ดอกไม้สดๆ จ้า' in (await G())['fkG'])
    # windows
    await E("(me.npc=null,openNpc(NPC.find(n=>n.k==='heal')),0)");await W(500);t=await A.inner_text('#dB');T('nurse','หายแล้วจ้ะลูก' in t,t);await A.screenshot(path='/tmp/o/t453a.png')
    for q,w in(('d','เที่ยงคืนจะมีใบใหม่มาติด'),('c','งานนี้สำหรับคนฝีมือดี'),('w','วันจันทร์จะมีใบใหม่มาติด')):
        await E(f"(closeDlg(),qTab='{q}',questUI(),0)");await W(500);t=await A.inner_text('#dlg');T('quest '+q,w in t,t[:200])
        await A.screenshot(path=f'/tmp/o/t453{q}.png')
    await E("(closeDlg(),qTab='d',craftUI(),0)");await W(500);T('craftsman','เดี๋ยวฉันประกอบให้' in await A.inner_text('#dlg'));await A.screenshot(path='/tmp/o/t453e.png')
    T('no old name in the story',await E("!/ด่านพัก/.test(JSON.stringify([SQC,SQH,NMCH,IT.xsock||0]))"))
    T('no page errors',not e,e[:2]);print(f'{ok}/{ok+bad}');await ctx.close()
    ctx=await b.new_context(viewport={'width':360,'height':748},locale='en-US');A=await page(ctx,e,'x',sv('You','kn',95,'main',[],1000,50))
    r=await A.evaluate("()=>{__g['((me.jbs=[\"Snow Queen\"],0))'];return __g['([npcMem({k:\"stor\"}),ntTopics().map(c=>nvSay({k:\"stor\"},c[0])+\" / \"+nvSay({k:\"stor\"},c[1]))])']}");print(r);T('English has no Thai left',not any('\u0e00'<=c<='\u0e7f' for c in str(r)),r);print(f'{ok}/{ok+bad}');await b.close()
asyncio.run(main())
