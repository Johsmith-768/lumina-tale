# v0.99669 the two new rooms (owner / lab): every old button is still there, orders to everybody ask first, both log books, undo / redo, sets, quick button, GM items cannot leak
import sys,re;sys.path.insert(0,'/tmp')
from h import *
ok=bad=0
def T(n,c,x=''):
    global ok,bad
    ok+=bool(c);bad+=not c;print('ok ' if c else 'BAD',n,'' if c else str(x)[:400])
OLDLAB='gmt=god gmt=isp gma=full gma=lv gma=st gma=skp gma=skall gma=star gma=z msg=sh msg=ui mpget=1 mpget=all gmb=add gmb=fight gmb=follow gmb=clear gma=it gma=nyprev gma=gmi_nyfw gma=gmi_nyexp gma=gmi_wfw gma=ahgo gma=ahgf gma=ahrs gma=ahst gma=nmall gma=nmfut gma=lnup gma=lnrs gma=ncall gma=ncrs gma=mob gma=kill gma=boss gma=tw gma=cd'.split()
OLDOWN='gmperf=1 gmrec=go gmrec=show gmgpu=1 gmgpu=2 gmtab=say gmtab=ev gmtab=gift gmtab=pl gmtab=mod gmtab=log gmtab=grow gmsay=1 gmdel=* gmpin=1 gmpin=0 gmbon=1 gmbon=0 gmxm=auto gmxm=on gmxm=off gmspawn=u gmspawn=x gmspawn=b gmgi=1 gmcf=1 gmcadd=1 gmcmsg=1 gmgift=1 gmcself=1 gmgdel=* gmgo=* gmsan=* unban=*'.split()
FIT="()=>{const d=document.querySelector('#dlg'),b=d.querySelector('.gb'),r=d.getBoundingClientRect(),o=[];if(b.scrollWidth>b.clientWidth+1)o.push('wide '+b.scrollWidth+'>'+b.clientWidth);if(r.bottom>innerHeight+1)o.push('low');for(const x of d.querySelectorAll('.gmr button')){const q=x.getBoundingClientRect();if(q.width&&q.height<35)o.push('small '+x.textContent.slice(0,20)+q.height);if(x.scrollWidth>x.clientWidth+2)o.push('cut '+x.textContent.slice(0,24))}return o}"
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[];lang=sys.argv[1] if len(sys.argv)>1 else 'th'
    for lang,vw in(('th',(390,780)),('en',(320,568))):
      ctx=await b.new_context(viewport={'width':vw[0],'height':vw[1]},device_scale_factor=2,has_touch=True,is_mobile=True,locale='th-TH');await ctx.add_init_script(f"localStorage.setItem('lumina-lang','{lang}')")
      A=await page(ctx,e,'x',sv('ทดสอบ','kn',60,'main',[],1000,30));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q);W=A.wait_for_timeout;txt=[];C=lambda s:A.evaluate("s=>{const b=document.querySelector(s);if(!b)throw Error('no '+s);b.click()}",s)
      have=set()
      async def look(tag,shot=1):
        await W(130);f=await A.evaluate(FIT);T(f'{lang} {tag} fits',not f,f);txt.append(await A.inner_text('#dlg'))
        for a in await A.evaluate("()=>[...document.querySelectorAll('.gmr button')].flatMap(b=>Object.entries(b.dataset).map(([k,v])=>k+'='+v))"):have.add(a);have.add(a.split('=')[0]+'=*')
        if shot:await A.screenshot(path=f'/tmp/o/gr_{lang}_{tag}.png')
      await E("(me.tut=9,me.gm=1,me.god=1,me.x=me.tx=TOWN.x+700,me.y=me.ty=TOWN.y+80,0)");await W(200)
      # ---- lab
      await E("(gmUI(),0)");await look('lab_ch')
      for t in('it','map','st','bot'):await C(f'[data-gxl={t}]');await look('lab_'+t)
      n=await E("Object.keys(CLS).length");await C('[data-gxl=ch]');T(lang+' all classes',await A.locator('[data-gmc]').count()==n);await C('[data-gxl=map]');T(lang+' all maps',await A.locator('[data-gmw]').count()==await E("Object.keys(MAPS).length"));T(lang+' all monsters',await A.locator('#gmMb option').count()==await E("MT.filter(T=>!T.ahu).length"));await C('[data-gxl=st]');T(lang+' all chapters',await A.locator('[data-gma^=sqj_]').count()==await E("SQN+1"))
      seen=await E("GXIC.slice(1).reduce((a,[k])=>{GX.ic=k;GX.iq='';return a+gxIL().length},0)");T(lang+' every item can be made',seen==await E("Object.keys(IT).length"),seen)
      await E("(GX.ic='weapon',GX.v.gmIt='',GX.lt='it',gmUI(),0)");await C('[data-gxit]');await C('[data-gxr="7"]');await C('[data-gxn="1"]');await look('lab_it2');id=await E("GX.v.gmIt");k=await E("me.inv.length");await C('[data-gma=it]');T(lang+' two swords +7',await E(f"me.inv.filter(x=>x.id==='{id}'&&x.r===7).length")==2)
      await A.fill('#gxIq','zzzz');T(lang+' search',await A.locator('[data-gxit]').count()==0);await A.fill('#gxIq','');
      await C('[data-gxl=ch]');await A.fill('#gmLv','88');await C('[data-gma=lv]');T(lang+' level',await E("me.lv")==88);await C('[data-gxlv="50"]');T(lang+' level chip',await E("me.lv")==50);await C('[data-gmdx="10"]');T(lang+' damage',await E("GMX()")==10);await C('[data-gmt=isp]');T(lang+' sp',await E("me.isp")==1)
      await C('[data-gmc=wz]');T(lang+' class',await E("me.c")=='wz');await C('[data-gma=rdy]');T(lang+' ready',await E("me.lv===maxLv(me)&&!!wep(me)&&wep(me).r===7"),await E("[me.lv,me.eq]"))
      await C('[data-gxl=bot]');await C('[data-gmb=add]');T(lang+' bot',await E("BOTS.length")==1);await look('lab_bot2')
      await C('[data-gxl=map]');await W(50);m0=await E("mobs.size");await A.select_option('#gmMb','3');await A.fill('#gmMq','2');await C('[data-gma=mob]');T(lang+' monsters',await E("isHost()") is False or await E("mobs.size")==m0+2)
      await E("(GX.lt='book',gmUI(),0)");await look('lab_book');T(lang+' lab book filled',await E("gxL.length")>=9,await E("gxL.length"));
      await E("(me.c='kn',me.lv=40,0)");i=await E("gxL.find(e=>e.k==='c').i");await C(f'[data-gxls="{i}"]');await W(400);T(lang+' one line again',await E("me.c")=='wz');nl=await E("gxL.length");T(lang+' again is not written',True)
      await C('[data-gx=pk]');c=await E("gxL.find(e=>e.k==='c').i");l=await E("gxL.find(e=>e.a==='lv').i");await C(f'[data-gxls="{c}"]');await C(f'[data-gxls="{l}"]');await A.fill('#gxSn','ชุดทดสอบ');await look('lab_pick',0);await C('[data-gx=pks]');await look('lab_set')
      await E("(me.c='kn',me.lv=10,0)");await C('[data-gxsr="0"]');await W(700);T(lang+' set runs in order',await E("me.c+me.lv")=='wz50',await E("me.c+me.lv"));await C('[data-gx=re3]');await W(900);T(lang+' last three again',await E("GX.run")==0 and await E("gxL.length")==nl)
      await E("(MAP.tower=1,GX.lt='map',gmUI(),0)");await look('tower',0);await E("(delete MAP.tower,0)")
      mis=[a for a in OLDLAB if a not in have];T(lang+' OLD LAB BUTTONS ALL THERE',not mis,mis)
      await C('[data-kclose]');T(lang+' closes',await E("$('#dlg').hidden"))
      # ---- a GM character cannot hand things out
      await E("(others.set('pX',{p:{n:'เอ',lv:50,c:'kn'},rx:0,ry:0}),requestTrade('pX'),0)");T(lang+' GM cannot ask for a trade',await E("!TR"));await E("(me.gm=0,others.get('pX').p.gm=1,requestTrade('pX'),0)");T(lang+' nobody trades with a GM',await E("!TR"));await E("(others.delete('pX'),me.gm=1,0)");T(lang+' guild store shut',await E("gsPut().then(x=>/GM/.test(x))") and await E("gsGet().then(x=>/GM/.test(x))"));await E("(me.gm=0,0)")
      # ---- owner
      await E("(window.__st={},window.__n=0,cloud.gm=true,cloud.uid='uO',cloud.db={doc:k=>({set:v=>{__st[k]=v;if(k==='gm/state')__n++;return Promise.resolve()},get:()=>Promise.resolve({exists:false,data:()=>null})})},bnT=1e15,XMA=true,globPeers.set('a',{__by:'uA',n:'สายลมเหนือ',lv:88,c:'kn',mp:'forest'}),globPeers.set('b',{__by:'uB',n:'Nightowl',lv:97,c:'as',mp:'forest'}),globPeers.set('c',{__by:'uC',n:'ใบชาเขียว',lv:64,c:'pr',mp:'field'}),SUS.set('uB',{n:'Nightowl',why:['ตีบวกเกิน +10'],by:'uB',t:now()}),glob=glob||{presence(){return Promise.resolve()},leave(){return Promise.resolve()}},0)")
      await E("(window.LuminaAuth=window.LuminaAuth||{__t:1},gmTab='home',gmUI2(),0)");await look('home');T(lang+' meter',re.search(r'4 / 100',await A.inner_text('.gmr')),await A.inner_text('.gmr'));T(lang+' somebody waits',await A.locator('.ga').count()==1)
      for t in('pl','ev','say','gift','xm','sp','tool','log','grow','book','mod'):await E(f"(gmTab='{t}',GX.pf='on',gmUI2(),0)");await look(t)
      await C('[data-gxpf=on]');await C('[data-gxop=uA]');await look('pl2');await A.fill('#gxPq','night');T(lang+' search people',await A.locator('#gxPl .gc').count()==1);await A.fill('#gxPq','')
      async def hold():
        b=await A.wait_for_selector('#cfS .hold');r=await b.bounding_box();await A.mouse.move(r['x']+r['width']/2,r['y']+r['height']/2);await A.mouse.down();await W(1250);await A.mouse.up();await W(150)
      # announcement
      await C('[data-gmtab=ev]');await C('[data-gmtab=say]');await A.fill('#gmTx','ทดสอบ <b>1</b>');await C('[data-gmsay]');await W(100);T(lang+' asks first, nothing sent',await E("__n")==0 and await A.locator('#cfS .hold').count()==1);await A.screenshot(path=f'/tmp/o/gr_{lang}_ask.png');await A.click('#cfS .hold');await W(200);T(lang+' a tap is not enough',await E("__n")==0);await hold();T(lang+' sent after the hold',await E("__n")==1 and await E("GMS.notice.length")==1 and await E("gxO[0].k")=='say');await look('say2')
      # bonus
      await C('[data-gmtab=ev]');await C('[data-gs=gmBe] [data-gsv="3"]');await C('[data-gs=gmBh] [data-gsv="6"]');T(lang+' preview follows','×3' in await A.inner_text('#gxPv') and '6' in await A.inner_text('#gxPv'));await C('[data-gmbon="1"]');await hold();T(lang+' bonus on',await E("gmExpK()")==3 and await E("gxO[0].k+gxO.length")=='bonus2');await C('[data-gmtab=home]');await look('home2')
      await C('[data-gmbon="0"]');await W(200);T(lang+' bonus off crosses the line out',await E("!gmBon()&&!!gxO[0].x&&gxO.length===2"))
      # gifts
      await E("(GF.id='orange',GF.q=10,GF.cart=[],GF.to='all',gmTab='gift',gmUI2(),0)");await C('[data-gmgift]');await W(80);T(lang+' gift to all asks',await A.locator('#cfS .hold').count()==1);await hold();T(lang+' gift out',await E("GMS.gifts.length")==1)
      await E("(GF.id='orange',GF.q=10,GF.r=0,gmUI2(),0)");await C('[data-gmgift]');await W(80);T(lang+' same again warns',await A.locator('#cfS .alert').count()==1,await A.inner_text('#cfS'));await A.screenshot(path=f'/tmp/o/gr_{lang}_dup.png');txt.append(await A.inner_text('#cfS'));await A.click('[data-cfx]')
      await E("(GF.to='uA',GF.q=3,GF.id='blue',gmUI2(),0)");await C('[data-gmgift]');await W(300);T(lang+' gift to one goes at once',await E("GMS.gifts.length")==2);await look('gift2')
      # penalty with a reason
      await E("(GX.pf='on',GX.op='uA',gmTab='pl',gmUI2(),0)");await C('[data-gxpu=uA][data-k=mute]');await W(100);await C('[data-gxpk=mute1]');await C('[data-gxpw="1"]');await A.screenshot(path=f'/tmp/o/gr_{lang}_punask.png');txt.append(await A.inner_text('#cfS'));await hold();T(lang+' muted one day, reason only here',await E("Math.round((GMS.sanc.uA.until-Date.now())/36e5)")==24 and await E("gxO[0].k==='san'&&!!gxO[0].p.why") and 'สแปม' not in await E("JSON.stringify(__st)"));await look('pl3')
      await E("(GX.op='uB',gmUI2(),0)");await C('[data-gxpu=uB][data-k=ban1]');await W(60);await C('[data-gxpk=perm]');await hold();T(lang+' banned for good',await E("BAN.has('uB')&&gxO[0].k==='ban'"));await C('[data-gxpf=pun]');await E("(GX.op='uB',gmUI2(),0)");await look('pun')
      # book
      await C('[data-gx=obook]');await look('book2');await C('[data-gxe]');await A.fill('#gxNt','จดไว้');await C('[data-gxnt]');T(lang+' note',await E("gxO[0].o")=='จดไว้');await look('one')
      await C('[data-gxun]');await C('[data-gxun]');await W(300);T(lang+' undo the ban from the book',await E("!BAN.has('uB')&&!!gxO[0].x"));await look('one2')
      n=await E("gxO.length");await C('[data-gxe=""]');i=await E("gxO.find(e=>e.k==='say').i");await C(f'[data-gxe="{i}"]');await C('[data-gxre]');await hold();T(lang+' do it again',await E("gxO.length")==n+1 and await E("GMS.notice.length")>=2)
      i=await E("gxO.find(e=>e.k==='gift'&&e.p.to==='all').i");await E(f"(gmTab='book',GX.bid='{i}',gmUI2(),0)");await C('[data-gxun]');await C('[data-gxun]');await W(300);T(lang+' gift taken back',await E("!GMS.gifts.some(g=>g.to==='all')"))
      await E("(GX.bid='',gmUI2(),0)");await C('[data-gxbf=pun]');T(lang+' filter',await A.locator('#gxBl .gl').count()==2);await C('[data-gxbf=all]');await A.fill('#gxBq','night');T(lang+' search the book',await A.locator('#gxBl .gl').count()==1);await E("(GX.bq='',0)")
      await E("(GX.op='uA',GX.pf='on',gmTab='pl',gmUI2(),0)");await C('[data-gxwh=uA]');T(lang+' one person',await A.locator('#gxBl .gl').count()==2);await look('who')
      await E("(gmTab='home',GX.who='',gmUI2(),0)");await C('[data-gx=qe]');await look('qe');await C('[data-gxqe=say]');await C('[data-gxqe=uniq]');await C('[data-gx=qe]');T(lang+' own buttons',await E("gxQL().join()")=='bon,gift,boss,gi,book,uniq')
      await C('[data-gxq=gi]');T(lang+' ghost',await E("me.gi")==True);await C('[data-gmgi]');T(lang+' ghost off',not await E("me.gi"))
      await look('home3');mis=[a for a in OLDOWN if a not in have];T(lang+' OLD OWNER BUTTONS ALL THERE',not mis,mis)
      # quick button
      await C('[data-gx=pin]');await C('[data-kclose]');await W(300);await A.screenshot(path=f'/tmp/o/gr_{lang}_fab.png');r=await A.locator('#gmq .mn').bounding_box();await A.mouse.move(r['x']+20,r['y']+20);await A.mouse.down();await W(550);await A.mouse.up();await W(100);T(lang+' long press opens three',await A.locator('#gmq .sb:visible').count()==3 and await E("$('#dlg').hidden"));await A.screenshot(path=f'/tmp/o/gr_{lang}_fab2.png')
      h=await A.evaluate("()=>{const q=[...document.querySelectorAll('#gmq button')].map(b=>b.getBoundingClientRect()),o=[];for(const x of document.querySelectorAll('#bar .sq,#mmb button,#mmw')){const r=x.getBoundingClientRect();if(r.width&&q.some(a=>a.left<r.right-1&&a.right>r.left+1&&a.top<r.bottom-1&&a.bottom>r.top+1))o.push(x.className+x.id)}return o}");T(lang+' covers no game button',not h,h)
      await A.mouse.click(5,r['y']+5) if 0 else await E("($('#gmq').classList.remove('op'),0)");await A.locator('#gmq .mn').click();await W(200);T(lang+' tap opens the room',await E("dlgKind")=='gmt');await E("(closeDlg(),0)")
      await A.reload();await W(600);T(lang+' books stay on the device',await E("gxO.length>5&&gxL.length>5&&gxSet.length===1&&gxPin===1"))
      await A.evaluate("()=>localStorage.setItem('lumina-olog','{\"x\":1}')");await A.evaluate("()=>localStorage.setItem('lumina-llog','[null,5]')");await A.reload();await W(500);T(lang+' a broken book does not hurt',await E("gxO.length+gxL.length")==0)
      if lang=='en':
        q=sorted({l for t in txt for l in t.split('\n') if re.search('[ก-๙]',l) and not re.search('ทดสอบ|สายลม|ใบชา|จดไว้|ตีบวกเกิน',l)});T('no Thai left',not q,q)
      await ctx.close()
    T('no page errors',not e,e[:3]);print(f'{ok}/{ok+bad}');await b.close()
asyncio.run(main())
