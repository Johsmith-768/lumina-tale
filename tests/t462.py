# v0.99672 the announcement band: kinds, place under the HUD and above a window, tap, queue, long and unsafe text, the owner's preview
import sys,re;sys.path.insert(0,'/tmp')
from h import *
ok=bad=0
def T(n,c,x=''):
    global ok,bad
    ok+=bool(c);bad+=not c;print('ok ' if c else 'BAD',n,'' if c else str(x)[:300])
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[]
    for lang,vw in(('th',(390,780)),('en',(320,568)),('th',(780,390)),('th',(1200,800))):
      tag=f'{lang}{vw[0]}';ctx=await b.new_context(viewport={'width':vw[0],'height':vw[1]},device_scale_factor=2,locale='th-TH');await ctx.add_init_script(f"localStorage.setItem('lumina-lang','{lang}')")
      A=await page(ctx,e,'x',sv('ทดสอบ','kn',60,'main',[],1000,30));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q);W=A.wait_for_timeout
      await E("(me.tut=9,me.god=1,GMS.bonus={exp:2,drop:1,from:Date.now(),to:Date.now()+108e5},0)");await W(800)
      R="()=>{const g=document.querySelector('#gmBan'),r=g.getBoundingClientRect(),o=[];for(const s of['#mmw','#iMenu','#stat','#bar .sq']){const q=document.querySelector(s);if(!q)continue;const a=q.getBoundingClientRect();if(a.width&&a.left<r.right&&a.right>r.left&&a.top<r.bottom&&a.bottom>r.top)o.push(s)}return{l:r.left,r:innerWidth-r.right,t:r.top,b:r.bottom,w:r.width,o,cut:[...g.querySelectorAll('p,small,em')].filter(x=>x.scrollWidth>x.clientWidth+2&&x.clientWidth).length,k:g.firstChild.className,tx:g.innerText}}"
      for k,s in(('say','คืนนี้ 2 ทุ่ม นัดล่าบอสโลกที่ทุ่งลูมินา <b>มาด้วยกันนะ</b>'),('bon','🎉 อีเวนต์ EXP ×2 เริ่มแล้ว! นาน 3 ชั่วโมง'),('fix','🔧 อีก 10 นาที เกมจะปิดปรับปรุงราว 1 ชม.')):
        await E(f"(gmBanner({json.dumps(s)},9000),0)");await W(500);r=await A.evaluate(R);T(f'{tag} {k}',k in r['k'] and r['cut']==0 and abs(r['l']-r['r'])<2 and r['l']>=10 and r['w']<=421,r)
        if vw[1]>500:T(f'{tag} {k} covers no bar, map or button',not r['o'],r)
        if k=='say':T(tag+' text is text','<b>' in r['tx'])
        if k=='bon':T(tag+' says it short, in the language of the player',('3 ชั่วโมง' in r['tx']) if lang=='th' else not re.search('[ก-๙]',r['tx']),r);T(tag+' until when',re.search(r'\d\d:\d\d',r['tx']),r)
        T(f'{tag} {k} no emoji left',not re.search('[🎉🔧]',r['tx']));await A.screenshot(path=f'/tmp/o/nb_{tag}_{k}.png');await A.click('#gmBan');await W(700);T(f'{tag} {k} tap closes',await A.locator('#gmBan').count()==0)
      await E("(gmBanner('ก'.repeat(120),9000),gmBanner('สอง',1200),0)");await W(400);r=await A.evaluate(R);T(tag+' 120 letters fit',r['cut']==0 and r['b']<vw[1]*.75 and await A.locator('#gmBan').count()==1,r);await A.click('#gmBan');await W(600);T(tag+' the next one waits for its turn','สอง' in await A.inner_text('#gmBan'));await W(1500);T(tag+' goes by itself',await A.locator('#gmBan').count()==0)
      await E("(statUI(),gmBanner('ประกาศ',9000),0)");await W(450);r=await A.evaluate(R);d=await A.evaluate("()=>document.querySelector('#dlg').getBoundingClientRect().top");T(tag+' at the top edge while a window is open',r['t']<14 and (vw[1]<500 or vw[0]>600 or r['b']<=d+1),[r,d]);await A.click('#gmBan');await E('(closeDlg(),0)');await W(300)
      if vw==(390,780):
        await E("(cloud.gm=true,cloud.uid='o',cloud.db={doc:()=>({set:()=>Promise.resolve()})},gmTab='ev',gmUI2(),0)");T('preview is the same band',await A.locator('#gxPv .gbn.bon').count()==1);await A.evaluate("()=>document.querySelector('[data-gs=gmBe] [data-gsv=\"3\"]').click()");T('preview follows','×3' in await A.inner_text('#gxPv'));await A.locator('#gxPv').scroll_into_view_if_needed();await A.screenshot(path='/tmp/o/nb_pv.png');await E("(gmTab='say',gmUI2(),0)");await A.fill('#gmTx','ลอง <i>');await A.evaluate("()=>document.querySelector('[data-gmsay]').click()");await W(200);T('seen before it is sent',await A.locator('#cfS .gbn').count()==1 and '<i>' in await A.inner_text('#cfS .gbn'));await A.screenshot(path='/tmp/o/nb_ask.png')
      await ctx.close()
    T('no page errors',not e,e[:2]);print(f'{ok}/{ok+bad}');await b.close()
asyncio.run(main())
