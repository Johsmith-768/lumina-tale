import sys;sys.path.insert(0,'/tmp')
from h import *
from PIL import Image
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();errs=[];ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=2,has_touch=True,is_mobile=True,locale='th-TH')
        P=await page(ctx,errs,'x',sv('ฉันคือเรด','rg',120,'main',[],1000000,50,{'basic':9},{'str':99,'agi':90,'vit':60,'int':1,'dex':60,'luk':1}));ev=P.evaluate
        print(await ev("""()=>{const G=__g,m=G.me;m.tut=9;m.god=1;let n=0;for(const id of['xh_astro','xs_astro','w4dag','darmor'].filter(i=>G.IT[i]))m.inv.push({u:'e'+n++,id,q:1,r:9});for(const k in G.IT)if(G.IT[k].k==='eq'&&G.IT[k].ev==='wr'){m.inv.push({u:'w',id:k,q:1,r:0});break}for(const x of [...m.inv])try{G.equip(x)}catch(e){}m._eb=null;m.hot=[];return [G.WEV,Object.entries(m.eq).filter(q=>q[1]),m.x,m.y]}"""))
        await ev("()=>{const G=__g,m=G.me;G.mobs.clear();m.x=m.tx=1600;m.y=m.ty=2300;G.hostTick=()=>{};G.mobs.clear();const p={n:'สลัดโจ้',c:'rg',lv:120,hr:3,hs:2,wr:9,ar:0,wt:'dagger',ey:'wr',hp:90,mhp:100,tl:'',x:1600,y:2300};G.others.set('zz1abcdef',{p,by:null,lu:G.now()+1e9,rx:1600,ry:2300,s:{},f:-1,wk:0,bub:'',bt:0,atkA:0,shout:null,emo:'',et:0});m.gd0=0}")
        ims=[]
        for dx,dy in((-75,-8),(-45,-8),(-20,-8),(0,-25),(-20,12),(-45,30)):
            await ev("([a,b])=>{const G=__g,m=G.me,o=G.others.get('zz1abcdef');G.mobs.clear();m.x=m.tx=1600;m.y=m.ty=2300;o.p.x=o.rx=1600+a;o.p.y=o.ry=2300+b}",[dx,dy]);await P.wait_for_timeout(1500);f=f'/tmp/o/ov{len(ims)}.png';await P.screenshot(path=f);ims.append(Image.open(f).crop((60,480,660,1000)))
        c=Image.new('RGB',(1820,1060),'white')
        for i,m in enumerate(ims):c.paste(m,(i%3*610,i//3*530))
        c.save('/tmp/o/ov.png');print(errs[:2]);await b.close()
asyncio.run(main())
