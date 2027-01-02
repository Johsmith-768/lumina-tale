# v0.99659 the bread shop sells: case, tray, one payment, the free one of the day; eating only in peace; numbers against resting and potions
import sys;sys.path.insert(0,'/tmp')
from h import *
ok=bad=0
def T(n,c,x=''):
    global ok,bad
    ok+=bool(c);bad+=not c;print('ok ' if c else 'BAD',n,'' if c else x)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[];ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=3,locale='th-TH');await ctx.add_init_script("window.__inM=8;window.__duskT=0")
    A=await page(ctx,e,'x',sv('คุณ','kn',60,'main',[],1500,50));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q);W=A.wait_for_timeout
    await E("(me.tut=9,me.tal=16,window.__mc=setInterval(()=>mobs.clear(),30),me.x=me.tx=1925,me.y=me.ty=1835,me.z=1500,0)");await W(1500)
    q=await A.evaluate("()=>{const a=__g['((()=>[(BKG.x-cam.x)*Z+W/2,(BKG.y-26-cam.y)*Z+H/2])())'];return[a[0]*innerWidth/__g['W'],a[1]*innerHeight/__g['H']]}");await A.mouse.click(*q);await W(3500);T('a tap on her opens the menu',await E("BMU.on")==1)
    T('every picture is there',await A.evaluate("()=>[...document.querySelectorAll('#brd canvas[data-c]')].every(c=>c.classList.contains('ok')&&c.width>20)"));T('four things in the case',await A.locator('.bz-i').count()==4);await A.screenshot(path='/tmp/o/t452a.png')
    r=await A.evaluate("()=>{const t=[...document.querySelectorAll('.bz-i .bz-tg')].map(x=>x.getBoundingClientRect()),c=document.querySelector('.bz-gl').getBoundingClientRect();return t.every(r=>r.left>=c.left-1&&r.right<=c.right+1)}");T('price tags inside the case',r)
    # tray: 2 honey + 1 pretzel
    await A.click('.bz-i[data-k=brd_honey]');await W(700);await A.click('[data-bz="+"]');T('price of two','600' in await A.inner_text('#bzA'));await A.screenshot(path='/tmp/o/t452b.png');await A.click('#bzA');await W(200);await A.click('.bz-i[data-k=brd_pretzel]');await W(200);await A.click('#bzA');await W(200)
    T('sum on the button','1,100' in await A.inner_text('.bz-py'));await A.click('.bz-i[data-k=brd_pretzel]');await W(200);await A.click('[data-bz="+"]');await A.click('#bzA');await W(200);await A.click('.bz-py');await W(200)
    T('too little money: nothing bought, she says how much',await E("me.z")==1500 and await E("invCount('brd_honey')")==0 and '100 z' in await A.inner_text('.bz-bb'),await A.inner_text('.bz-bb'))
    await A.click('.bz-ti[data-k=brd_pretzel]');await W(200);await A.click('[data-bz="-"]');await A.click('#bzA');await W(200);await A.click('.bz-py');await W(300)
    T('paid once',await E("me.z")==400,await E("me.z"));T('in the bag',await E("[invCount('brd_honey'),invCount('brd_pretzel')].join()")=='2,1');T('tray is empty',await E("Object.keys(BMU.tray).length")==0);await A.click('.bz-py',force=True);await W(100);T('no second payment',await E("me.z")==400)
    d=await E("brdToday()");await A.click('.bz-d');await W(300);T('free one',await E(f"invCount('{d}')")==1);await A.click('.bz-d');await W(200);T('only one a day',await E(f"invCount('{d}')")==1);T('the day is saved',await E("ser().bkf===dayKey()"))
    await E("(me.bkf='2000-1-1',0)");T('new day, new one',await E("brdFree()"))
    await A.keyboard.press('Escape');await W(200);T('closes',await E("BMU.on")==0);T('seven kinds, all with a picture and a name',await E("new Set(BRDW.map(k=>IT[k].n)).size")==7)
    # eating
    await E("(me.hp=100,me.sp=5,me.huT=-1e9,me.atkA=-1e9,me.z=1e6,addItem('brd_loaf',9),addItem('brd_honey',9),0)");D=await E("[der(me).mhp,der(me).msp]")
    async def rest(f,ms=10400):
        await E(f"(me.hp=100,me.sp=5,me.sit=false,me.potCd=0,{f},0)");a=await E("[me.hp,me.sp,performance.now()]");await W(ms);c=await E("[me.hp,me.sp,performance.now()]");return[(c[0]-a[0])/D[0]*100,(c[1]-a[1])/D[1]*100]
    s=await rest("me.sit=true");l=await rest("useItem('brd_loaf')");T('he sits while eating, done after 10 s',await E("me.sit&&!BRDA"));h_=await rest("useItem('brd_honey')")
    print('   10 s of sitting: HP %.0f%% SP %.0f%% · with a loaf %.0f%% %.0f%% · honey %.0f%% %.0f%%'%(*s,*l,*h_));T('a loaf adds 30 % HP, no SP',abs(l[0]-s[0]-30)<2.5 and abs(l[1]-s[1])<2.5,[s,l]);T('honey adds 30 % of both',abs(h_[0]-s[0]-30)<2.5 and abs(h_[1]-s[1]-30)<2.5,[s,h_])
    await E("(me.hp=100,me.sit=false,me.potCd=0,useItem('brd_loaf'),0)");await W(1500);await A.screenshot(path='/tmp/o/t452c.png');n=await E("invCount('brd_loaf')");await E("(me.potCd=0,useItem('brd_loaf'),0)");T('not two at once',await E("invCount('brd_loaf')")==n)
    await E("(me.huT=now(),0)");await W(200);T('a blow ends it',await E("!BRDA&&!me.buffs.brdE"));await E("(me.potCd=0,useItem('brd_loaf'),0)");T('not in a fight',await E("invCount('brd_loaf')")==n)
    await E("(me.huT=-1e9,me.hp=100,me.potCd=0,useItem('brd_loaf'),0)");await W(300);await E("(me.tx=me.x+80,0)");await W(500);T('walking ends it',await E("!BRDA"))
    await E("(me.hp=der(me).mhp,me.sp=der(me).msp,me.potCd=0,0)");n=await E("invCount('brd_honey')");await E("(useItem('brd_honey'),0)");T('not when full',await E("invCount('brd_honey')")==n)
    # pretzel
    await E("(me.potCd=0,useItem('brd_pretzel'),0)");T('walks 5 % faster',await E("brdWalk(now())")==5);await E("(me.atkA=now(),0)");T('not while fighting',await E("brdWalk(now())")==0);await E("(me.atkA=-1e9,MAP.tower=1,0)");T('not in the tower',await E("brdWalk(now())")==0);await E("(me.hp=100,me.potCd=0,useItem('brd_honey'),0)");T('no eating in the tower',await E("!BRDA"));await E("(delete MAP.tower,0)")
    T('a sign in the status row',await A.locator('[data-bf=brdW]').count()==1)
    # pet
    await E("(me.pet={d:'slime',n:'ปุย',hu:50,cl:100},addItem('brd_pet',2),me.potCd=0,useItem('brd_pet'),0)");T('pet: closer and fuller',await E("me.pet.cl===108&&me.pet.hu===65"),await E("JSON.stringify(me.pet)"));await E("(me.pet.hu=95,me.potCd=0,useItem('brd_pet'),0)");T('kept when the pet is full',await E("invCount('brd_pet')")==1)
    # other screens, recommendation, bag
    await E("(me.hp=100,me.sp=der(me).msp,brdOpen(),0)");T('tired: the loaf',await E("BMU.rec")=='brd_loaf')
    for w,hh in((320,568),(412,915),(844,390),(1280,720)):
        await A.set_viewport_size({'width':w,'height':hh});await W(400);r=await A.evaluate("()=>{const q=s=>document.querySelector(s).getBoundingClientRect(),a=q('.bz-x'),b=q('.bz-t'),s=q('.bz-sg'),g=q('.bz-cs');return a.top>=0&&a.right<=innerWidth+.5&&Math.abs(b.bottom-innerHeight)<1.5&&s.top>=0&&g.left>=0}");T(f'fits {w}x{hh}',r);await A.screenshot(path=f'/tmp/o/t452_{w}.png')
    await A.set_viewport_size({'width':360,'height':748});await E("(brdClose(),bgTab='bag',invUI(),0)");await W(900);await A.screenshot(path='/tmp/o/t452d.png');await E("(closeDlg(),0)")
    await E("(brdOpen(),setMap('forest'),0)");await W(300);T('closes on another map',await E("BMU.on")==0)
    T('draw errors none',await E("ERRL.length")==0,await E("JSON.stringify(ERRL).slice(0,500)"));T('no page errors',not e,e[:2]);print(f'{ok}/{ok+bad}');await b.close()
asyncio.run(main())
