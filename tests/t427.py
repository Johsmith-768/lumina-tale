# v0.99630 katar fights: swings kept as pictures, made ahead, nothing drawn anew in every frame; three swings still look different
import sys;sys.path.insert(0,'/tmp')
from h import *
ok=bad=0
def T(n,c,x=''):
    global ok,bad
    ok+=bool(c);bad+=not c;print('ok ' if c else 'BAD',n,'' if c else x)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[];ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=2,locale='th-TH')
    d=json.loads(sv('m','gx',120,'main',[{'u':'a','id':'skatar','q':1,'r':9},{'u':'c','id':'darmor','q':1,'r':8}],900000,50,{'basic':9}));d['slots'][0]['map']='canyon';d['slots'][0]['eq']={'weapon':'a','armor':'c'}
    A=await page(ctx,e,'x',json.dumps(d));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q);await E("(me.tut=9,me.god=1,hostTick=()=>{},0)")
    for _ in range(90):
        await A.wait_for_timeout(500)
        if await E("HWJ.length>0&&HWI>=HWJ.length"):break
    n=await E("[...HFS.keys()].filter(k=>/\\|a\\d/.test(k)).length");T('48 swings ready before the fight',n>=48,n)
    # ask for pictures the way a fight does: hit 1, 2, 3 quickly after each other, also while the feet still move
    r=await E("""(()=>{const c=me.c,S=[...HFS.values()][0].S,k0=[...HFS.keys()].filter(k=>/\\|a\\d/.test(k)),n0=HFS.size,out={n:0,live:0,kinds:{}};const base=Object.assign({},meO(now()),{huT:0,chT:0,emo:0,castP:null,sit:false,mv:false});for(const mv of[false,true])for(const[j,v]of[[0,0],[1,1],[2,0],[3,1]]){const at=97*(50000+v)+j*0+1,o=Object.assign({},base,{atkA:at,mv});o.h3P=j===2?{k:'katar',t:at}:j===3?{k:'katar',t:at-300}:null;for(let ms=5;ms<420;ms+=16){HMF=null;const F=hStore(c,o,at+ms,S,true,true,-1,true,'me');out.n++;if(!F)out.live++}}out.made=new Set([...HFS.keys()].map(k=>k.split('|').pop()).filter(k=>/^a\\d/.test(k))).size;return out})()""");T('hit 1, 2, 3 and 1 again, standing and walking: always a picture',r['live']==0,r);T('and only the 48 kinds',r['made']==48,r)
    u=await A.evaluate("""()=>{const g=__g,H=g['[...HFS.entries()]'],c=document.createElement('canvas');c.width=6*204;c.height=3*190;const q=c.getContext('2d');q.fillStyle='#5a7a5a';q.fillRect(0,0,c.width,c.height);const rows=[k=>/\\|a\\d+\\.30\\.00$/.test(k),k=>/\\|a\\d+\\.30\\.10$/.test(k),k=>/\\|a\\d+\\.30\\.00.+$/.test(k)];const n=[];rows.forEach((f,y)=>{const sn=new Set(),L=H.filter(([k])=>{const z=k.split('|').pop();if(!f(k)||sn.has(z))return false;sn.add(z);return true}).sort((a,b)=>parseInt(a[0].split('|a').pop())-parseInt(b[0].split('|a').pop()));n.push(L.length);[0,2,4,6,8,11].forEach((i,x)=>{if(L[i])q.drawImage(L[i][1].cv,x*204,y*190)})});return[n,c.toDataURL('image/png')]}""")
    import base64;open('/tmp/o/t427.png','wb').write(base64.b64decode(u[1].split(',')[1]));T('16 each for left, right and hit 3',u[0]==[16,16,16],u[0])
    t=await E("(GP.res=[['x',1,1,0,1,1,1,1,1,5]],GP.base=[1],GP.bst=[1],GP.bn=[3],gpText())");T('the log tells about the shelf',all(k in t for k in('shelf','new/min 3','new 5','katar','no wings')),t)
    T('no page errors',not e,e[:2]);print(f'{ok}/{ok+bad}');await b.close()
asyncio.run(main())
