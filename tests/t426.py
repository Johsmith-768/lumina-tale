# v0.99629 no line at the start: play on, join the cloud by itself, two devices went on = the player chooses (fbt.html, fake Firebase)
import sys;sys.path.insert(0,'/tmp')
from h import *
import time
U2='http://localhost:8765/fbt.html';ok=bad=0
def T(n,c,x=''):
    global ok,bad
    ok+=bool(c);bad+=not c;print('ok ' if c else 'BAD',n,'' if c else x)
HOLD="""(()=>{let c;window.__off=%s;const up=async()=>{while(window.__off)await new Promise(r=>setTimeout(r,60))};
Object.defineProperty(window,'claude',{configurable:true,get:()=>c,set:v=>{const u=v.use;c=Object.assign({},v,{use:async n=>{const o=await u.call(v,n);if(n!=='db')return o;const D=p=>{const d=o.doc(p);return Object.assign({},d,{get:async()=>{await up();return d.get()},set:async x=>{await up();return d.set(x)}})};return Object.assign({},o,{doc:D,collection:k=>Object.assign({},o.collection(k),{get:async()=>{await up();return o.collection(k).get()}})})}})}});
const st=window.setTimeout;window.setTimeout=(f,ms,...a)=>st(f,window.__fast!==0&&ms>=4000&&ms<=30000?ms/8:ms,...a);window.__nokick=1})();"""
def ch(n,fid,lv,ts,z=1000):return{'n':n,'fid':fid,'c':'rk','lv':lv,'exp':0,'jlv':50,'jexp':0,'skp':0,'sk':{'basic':9},'hot':[],'hr':2,'st':{'str':60,'agi':40,'vit':40,'int':5,'dex':50,'luk':5},'free':0,'z':z,'inv':[],'eq':{},'code':'r','ts':ts,'tut':9}
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[];NOW=int(time.time()*1000);H=3600000
    async def start(uid,local=None,cloud={},off=True,stor=None,gate=0,play=True):
        ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=2,locale='th-TH');P=await ctx.new_page();P.on('pageerror',lambda x:e.append(uid+' '+str(x)))
        await P.add_init_script(f"window.__fakeUid={json.dumps(uid)};"+HOLD%('true' if off else 'false')+"if(!sessionStorage.__ld){sessionStorage.__ld=1;"+(f"localStorage.setItem('lumina-online-v2',{json.dumps(json.dumps({'slots':local,'sel':0}))});" if local else '')+(f"localStorage.setItem('lumina-storage',{json.dumps(json.dumps(stor))});" if stor else '')+''.join(f"localStorage.setItem('fakefb-r:data/users/{uid}/{k}',{json.dumps(json.dumps({'v':json.dumps(v),'t':1}))});" for k,v in cloud.items())+"}")
        await P.goto(U2);await P.wait_for_timeout(400+gate)
        if await P.evaluate("()=>{const g=document.getElementById('fbGate');return!!g&&!g.hidden}"):await P.click('#fbA')
        if play:
            await until(P,"cloud.ready");await P.click('#sxTitle');await P.wait_for_timeout(200);await P.click('#bEnter');await P.click('[data-sx=lcode]');await P.fill('#lbCode','r');await P.click('[data-sx=lcodego]');await until(P,"!!me")
        return P
    E=lambda P,q:P.evaluate("s=>__g['(('+s+'))']",q)
    async def until(P,q,s=14):
        for _ in range(int(s*8)):
            try:
                if await E(P,q):return True
            except Exception:pass
            await P.wait_for_timeout(125)
        return False
    doc=lambda P,u,k:P.evaluate("([u,k])=>{const d=((window.__fakefbLoad().data||{}).users||{})[u];return d&&d[k]?JSON.parse(d[k].v):null}",[u,k])
    # 1 only this device went on
    A=await start('u1',[ch('Ann','AAAAAA',50,NOW-H)],{'s0':ch('Ann','AAAAAA',50,NOW-H)});await A.wait_for_timeout(700)
    T('offline: he can play, a line in the corner says so',await E(A,"!cloud.db&&!document.querySelector('#sv').hidden&&document.querySelector('#sv').textContent.includes('รอเน็ต')"),await E(A,"[!!cloud.db,document.querySelector('#sv').textContent]"));await A.screenshot(path='/tmp/o/t426_off.png')
    await E(A,"(me.z=7777,save(true),0)");T('nothing reached the cloud',(await doc(A,'u1','s0'))['z']==1000);await A.evaluate("()=>{window.__off=false}")
    T('joins by itself',await until(A,"!!cloud.db"));await A.wait_for_timeout(700);d=await doc(A,'u1','s0');T('and the progress is up',d['z']==7777,d['z']);T('line gone, marker gone',await E(A,"document.querySelector('#sv').hidden&&!localStorage.getItem('lumina-b0')&&!cloud.cf"))
    await E(A,"(me.z=8888,save(true),0)");await A.wait_for_timeout(400);T('later saves go up as usual',(await doc(A,'u1','s0'))['z']==8888)
    # 2 both went on, same character: ask; this device
    S=lambda:start('u2',[ch('Bob','BBBBBB',50,NOW-9*H)],{'s0':ch('Bob','BBBBBB',61,NOW-H,5555),'s3':ch('Cat','CCCCCC',30,NOW-H)})
    A=await S();await E(A,"(me.z=2222,save(true),0)");await A.evaluate("()=>{window.__off=false}");T('both went on: he is asked',await until(A,"!!document.getElementById('cldUI')",20));await A.screenshot(path='/tmp/o/t426_ask.png')
    await E(A,"(me.z=2300,save(true),0)");await A.wait_for_timeout(500);T('nothing is written over before the answer',(await doc(A,'u2','s0'))['z']==5555);T('the other slot came in',await E(A,"valid(slots[3])&&slots[3].n==='Cat'"))
    await A.click('[data-cu=loc]');T('one tap is not enough',await E(A,"!!cloud.cf"));await A.click('[data-cu=loc]');await A.wait_for_timeout(700);T('this device: up in the cloud',(await doc(A,'u2','s0'))['z']==2300);T('the online one is a restore point',await E(A,"snapAll().some(x=>x.lv===61)"))
    # 3 the online one
    A=await S();await E(A,"(me.z=2222,save(true),0)");await A.evaluate("()=>{window.__off=false}");await until(A,"!!document.getElementById('cldUI')",20);await A.evaluate("()=>{document.querySelector('[data-cu=net]').click();document.querySelector('[data-cu=net]').click()}");await A.wait_for_timeout(2500);await A.click('#fbA');await until(A,"cloud.ready&&!me")
    T('online: started again with the online one',await E(A,"slots[0].lv===61&&slots[0].z===5555"),await E(A,"[slots[0]&&slots[0].lv,slots[0]&&slots[0].z]"));T('cloud untouched, this one is a restore point',(await doc(A,'u2','s0'))['z']==5555 and await E(A,"snapAll().some(x=>x.lv===50)"))
    # 4 later: closed without an answer, asked at the next visit
    A=await S();await E(A,"(me.z=2222,save(true),0)");await A.evaluate("()=>{window.__off=false}");await until(A,"!!document.getElementById('cldUI')",20);await A.click('[data-cu=later]');await A.reload();await A.wait_for_timeout(900);await A.click('#fbA');await until(A,"cloud.ready");T('no answer: nothing lost',(await doc(A,'u2','s0'))['z']==5555 and await E(A,"slots[0].z===2222"));await A.click('#sxTitle');
    if await E(A,"sxScr!=='sel'"):await E(A,"(sxShow('sel'),0)")
    await A.evaluate("()=>{window.__off=false}");T('asked again on the character screen',await until(A,"!!document.getElementById('cldUI')",20));await A.screenshot(path='/tmp/o/t426_ask2.png')
    # 5 a new character in a slot that is taken online
    A=await start('u5',[ch('New','NNNNNN',3,NOW-5000)],{'s0':ch('Old','OOOOOO',90,NOW-H,9999)});await E(A,"0")
    await A.evaluate("()=>{localStorage.setItem('lumina-b0',JSON.stringify({s:Array(12).fill(0),st:0}));window.__off=false}");await until(A,"!!cloud.db");await A.wait_for_timeout(800);await E(A,"(save(true),0)");await A.wait_for_timeout(500)
    a,c=await doc(A,'u5','s0'),await doc(A,'u5','s1');T('the old one stays, the new one moves on',a['n']=='Old' and a['z']==9999 and c and c['n']=='New' and await E(A,"me.slot===1"),[a and a['n'],c and c['n']])
    # 6 storage on both
    it=[{'u':'q1','id':'red','q':5}];A=await start('u6',[ch('Sam','SSSSSS',50,NOW-H)],{'s0':ch('Sam','SSSSSS',50,NOW-H),'stor':{'inv':it*1,'z':900,'ts':NOW-H}},stor={'inv':[{'u':'q2','id':'blue','q':1}],'z':5,'ts':NOW-3*H});await E(A,"(STOR.z=6,storSave(),0)");await A.evaluate("()=>{window.__off=false}");T('storage on both: asked',await until(A,"!!document.getElementById('cldUI')",20));await A.screenshot(path='/tmp/o/t426_stor.png')
    await A.evaluate("()=>{document.querySelector('[data-cu=net]').click();document.querySelector('[data-cu=net]').click()}");await A.wait_for_timeout(600);T('storage: online one, he plays on',await E(A,"STOR.z===900&&!!me&&!!cloud.db"));T('cloud storage kept',(await doc(A,'u6','stor'))['z']==900)
    # 7 slow at the sign-in window
    A=await start('u7',None,{'s2':ch('Dan','DDDDDD',70,NOW-H)},off=False,gate=11000,play=False);T('thinking long at the sign-in: characters are there',await until(A,"cloud.ready&&!!cloud.db&&valid(slots[2])",6))
    # 8 new device, slow line, on the new-character screen
    A=await start('u8',None,{'s2':ch('Eve','EEEEEE',70,NOW-H)},play=False);await until(A,"cloud.ready");await E(A,"(localStorage.setItem('lumina-prl','1'),sxShow('new'),0)");await A.evaluate("()=>{window.__off=false}");T('characters come in late: shown',await until(A,"sxScr==='sel'&&slots[selSlot]&&slots[selSlot].n==='Eve'",20));
    # 9 normal start
    A=await start('u9',[ch('Fay','FFFFFF',50,NOW-H)],{'s0':ch('Fay','FFFFFF',55,NOW-9)},off=False);T('a normal start: newest wins, no question, no marker',await E(A,"me.lv===55&&!localStorage.getItem('lumina-b0')&&!clOff()&&document.querySelector('#sv').hidden"))
    T('no page errors',not e,e[:3]);print(f'{ok}/{ok+bad}');await b.close()
asyncio.run(main())
