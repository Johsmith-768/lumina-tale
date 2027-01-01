# v0.99655 portraits in windows: same picture as before, kept, ready ahead when near, never whole in one go, every window; monster pictures of the quest window the same too
import sys;sys.path.insert(0,'/tmp')
from h import *
ok=bad=0
def T(n,c,x=''):
    global ok,bad
    ok+=bool(c);bad+=not c;print('ok ' if c else 'BAD',n,'' if c else x)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[];ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=2,locale='th-TH');await ctx.add_init_script("window.__inM=3;window.__duskT=0")
    A=await page(ctx,e,'x',sv('คุณ','jm',60,'main',[{'u':'a','id':'darmor','q':1,'r':8}],900000,50));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q);W=A.wait_for_timeout;X=lambda q:A.evaluate("s=>__g[s]",q)
    await E("(me.tut=9,me.god=1,setInterval(()=>mobs.clear(),30),0)");await W(9000)
    DIFF="(a,b)=>{const f=c=>{const o=document.createElement('canvas');o.width=c.width;o.height=c.height;const q=o.getContext('2d',{willReadFrequently:true});q.fillStyle='#fff';q.fillRect(0,0,o.width,o.height);q.drawImage(c,0,0);return q.getImageData(0,0,o.width,o.height).data};const A=f(a),B=f(b);let n=0,m=0;for(let i=0;i<A.length;i+=4){const d=Math.abs(A[i]-B[i])+Math.abs(A[i+1]-B[i+1])+Math.abs(A[i+2]-B[i+2]);if(d>60)n++;if(A[i]+A[i+1]+A[i+2]<740)m++}return[n,m]}"
    for k in('quest','guild','shop','eqshop','refine','tower','job','hair','craft','mkt','innw','fkG','fkS','santa'):
        r=await X(f"(async()=>{{const n=NPC.find(n=>n.k==='{k}');if(!n)return'none';me.x=me.tx=n.x;me.y=me.ty=n.y+50;const mk=()=>{{const c=document.createElement('canvas');c.width=c.height=186;return c}},a=mk();const og=g,c=a.getContext('2d');g=c;c.save();c.translate(93,205);c.scale(3.6,3.6);drawChar(n.c,{{f:1,wk:0,mv:false,sit:false,dead:false,hair:n.hair,hs:n.hs|0,skn:n.skn,wt:n.wt,wr:0,hv:'',we:'',atkA:0}},900);c.restore();g=og;const b=mk();document.body.append(b);const j=ponNpc(n);PONP.delete(j.k);const t0=performance.now();ponAsk(b,j,ponSmall(n));const first=b.getContext('2d').getImageData(93,120,1,1).data[3]>0;for(let i=0;i<400&&!ponHave(j);i++)await new Promise(r=>setTimeout(r,16));b.remove();const D={DIFF};return[...D(a,b),first,ponHave(j),Math.round(performance.now()-t0)]}})()")
        T(f'{k}: the same portrait',isinstance(r,list) and r[3] and r[1]>3000 and r[0]<r[1]*.02,r)
        if isinstance(r,list):T('   something to see at once (the smith stands in another pose on the map, he is ready in a moment)',r[2] or k=='refine' and r[4]<400,r)
    # mine, bag and round one
    await E("(closeDlg(),PORC.clear(),0)");r=await X("(async()=>{const q=c=>{const[w,h]=c;const o=document.createElement('canvas');o.width=w;o.height=h;return o},a1=q([186,186]),a2=q([300,600]),o=ponMe()[1].o;mePor0(a1);ivPort0(a2,Object.assign({},o));toggleDlg('inv');if(!$('#ivPor')){bgTab=['wear','eq','on','set','gear'].find(x=>{bgTab=x;invUI();return !!$('#ivPor')})||bgTab}for(let i=0;i<400&&!ponMe().every(ponHave);i++)await new Promise(r=>setTimeout(r,16));await new Promise(r=>setTimeout(r,60));const D="+DIFF+";return[D(a1,$('#mePor')),D(a2,$('#ivPor')),ponMe().every(ponHave)]})()")
    T('mine in the title: the same',r[0][1]>2000 and r[0][0]<r[0][1]*.02,r);T('mine in the bag: the same',r[1][1]>8000 and r[1][0]<r[1][1]*.06,r);await A.screenshot(path='/tmp/o/t449a.png')
    # ahead of time
    await E("(closeDlg(),PONP.clear(),me.x=me.tx=1316,me.y=me.ty=1420,0)");await W(5000);r=await E("NPCS.filter(n=>dist(me.x,me.y,n.x,n.y)<300).map(n=>[n.k,ponHave(ponNpc(n))])");T('all who are near are ready before I ask',all(x[1] for x in r),r)
    r=await X("(async()=>{const n=NPC.find(n=>n.k==='innw');let c=0;const P=CanvasRenderingContext2D.prototype,f=P.getImageData;P.getImageData=function(...a){c++;return f.apply(this,a)};const d0=drawChar0;let w=0;drawChar0=function(...a){if(g!==main)w++;return d0(...a)};openNpc(n);const r=[c,w];$('[data-inq]').click();r.push(c,w);P.getImageData=f;drawChar0=d0;return r})()");T('opening and the next line: nothing painted, nothing read back',r==[0,0,0,0],r)
    T('kept within bounds',await E("PONP.size<=ponMax()&&PORC.size<=8"))
    # quest window pictures
    await E("(closeDlg(),0)");r=await X("(async()=>{const ids=['0_1','3_1','5_1'],out=[];for(const id of ids){const[t,k]=id.split('_').map(Number);delete WPIC[id];const u=mobPicC(t,k);delete WPIC[id];openDlg('x','<div class=\"kaf nw\"><img data-wmp=\"'+id+'\"></div>',null,'zz');winPics();for(let i=0;i<300&&!WPIC[id];i++)await new Promise(r=>setTimeout(r,16));const im=async s=>{const i=new Image;i.src=s;await i.decode();const c=document.createElement('canvas');c.width=i.width;c.height=i.height;c.getContext('2d').drawImage(i,0,0);return c};const A=await im(u),B=await im(WPIC[id]||u);out.push([A.width===B.width&&A.height===B.height,WPIC[id]?("+DIFF+")(A,B):'none'])}closeDlg();return out})()")
    T('monster pictures the same',all(x[0] and x[1]!='none' and x[1][0]<=x[1][1]*.01 for x in r),r)
    # every window still opens with a face
    for k in('quest','shop','stor','refine','innw'):
        await E(f"(me.x=me.tx=NPC.find(n=>n.k==='{k}').x,me.y=me.ty=NPC.find(n=>n.k==='{k}').y+50,openNpc(NPC.find(n=>n.k==='{k}')),0)");await W(1200);r=await A.evaluate("()=>{const c=document.querySelector('#nwPor,#shPor,#kPor,#rfPor');if(!c)return -1;const d=c.getContext('2d').getImageData(0,0,186,186).data;let n=0;for(let i=3;i<d.length;i+=4)if(d[i]>200)n++;return n}");T('a face in '+k,r>6000,r)
        if k=='stor':await A.screenshot(path='/tmp/o/t449b.png')
        await E("(closeDlg(),0)")
    T('draw errors none',await E("ERRL.length")==0,await E("JSON.stringify(ERRL).slice(0,500)"));T('no page errors',not e,e[:2]);print(f'{ok}/{ok+bad}');await b.close()
asyncio.run(main())
