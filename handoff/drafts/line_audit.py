# audit of the art rule: every category drawn by the real game code. metric k = share of the inside (away from the edge) that is a dark line, from raw picture against a softened one
import asyncio,sys,base64,json
sys.path.insert(0,'/tmp')
import h
from h import page,sv
from playwright.async_api import async_playwright
JS=r"""(what)=>{const S=what==='icon'?4:3;const out={};
const inner=c=>{const w=c.width,h=c.height,d=c.getContext('2d').getImageData(0,0,w,h).data,R=Math.round(S*2.2),al=new Uint8Array(w*h);for(let i=0;i<w*h;i++)al[i]=d[i*4+3]>200?1:0;const I=new Int32Array((w+1)*(h+1));for(let y=0;y<h;y++){let r=0;for(let x=0;x<w;x++){r+=al[y*w+x];I[(y+1)*(w+1)+x+1]=I[y*(w+1)+x+1]+r}}
 const L=(x,y)=>{const o=(y*w+x)*4;return d[o]*.3+d[o+1]*.59+d[o+2]*.11};let n=0,b=0;const q=Math.max(2,Math.round(S*1.1));for(let y=R;y<h-R;y++)for(let x=R;x<w-R;x++){const A=(2*R+1)**2,s=I[(y+R+1)*(w+1)+x+R+1]-I[(y-R)*(w+1)+x+R+1]-I[(y+R+1)*(w+1)+x-R]+I[(y-R)*(w+1)+x-R];if(s<A)continue;n++;const l=L(x,y);if(l<72){const a=L(x-q,y),e=L(x+q,y),u=L(x,y-q),v=L(x,y+q);if((a>l+38&&e>l+38)||(u>l+38&&v>l+38))b++}}return n?b/n*100:0};
const mk=(w,h,fn)=>{const c=document.createElement('canvas');c.width=w;c.height=h;const x=c.getContext('2d'),og=g;g=x;try{fn(x)}catch(e){out.err=String(e)}g=og;return c};
const L=[];
if(what==='mob')MT.forEach((T,i)=>{const c=mk(330,330,x=>{SPB=9;const s=mobSprite(T,i,3);const cv=s.c||s.cv||s;const k=Math.min(300/cv.width,300/cv.height);x.drawImage(cv,165-cv.width*k/2,320-cv.height*k,cv.width*k,cv.height*k)});L.push([T.n+' '+i,c])});
if(what==='job')for(const j in CLS)for(const d of[0]){const c=mk(330,390,x=>{x.setTransform(S,0,0,S,165,330);const w=Object.entries(IT).filter(([k,I])=>I.k==='eq'&&I.sl==='weapon'&&canJob(I,j)).sort((a,b)=>(b[1].lv||0)-(a[1].lv||0))[0];drawChar(j,{f:1,wk:0,mv:false,hair:HAIR[2],hs:1,wt:w?w[1].wt:'none',atkA:-1e9,x:0,ax:[]},1000)});L.push([CLS[j].n+' '+j,c])}
if(what==='npc')NPC.forEach(n=>{const c=mk(330,390,x=>{x.setTransform(S,0,0,S,165,330);drawChar(n.c,{f:1,wk:0,mv:false,hair:n.hair,hs:n.hs|0,skn:n.skn,wt:n.wt,atkA:-1e9,x:0,hv:n.hv,mo:n.mo},1000)});L.push([n.n+' '+n.k,c])});
if(what==='icon')Object.entries(IT).filter(([k,I])=>I.k!=='card').forEach(([k,I])=>{let c;try{c=drawIcon(I,k,S)}catch(e){return}L.push([(I.n||'')+' '+k,c,I.ic,I.sl||I.k])});
if(what==='wing')Object.keys(WNG).forEach(k=>{const c=mk(480,390,x=>{x.setTransform(2,0,0,2,240,270);for(const sd of[-1,1]){g.save();g.scale(sd,1);WNG[k].draw(400,true);g.restore()}});L.push([k,c])});
if(what==='prop')for(const k in SCART)if(Array.isArray(SCART[k])||typeof SCART[k]==='object'&&k!=='H')(SCART[k]||[]).forEach&&SCART[k].forEach((f,v)=>{const c=mk(360,390,x=>{x.setTransform(2.6,0,0,2.6,180,330);x.lineCap='round';f(0)});L.push([k+v,c])});
window.__L=L;return L.map(([n,c,a,b])=>[n,+inner(c).toFixed(2),a||'',b||''])}"""
SH=r"""([lo,hi,cols,cw,ch,dark])=>{const L=window.__L.slice(lo,hi),R=Math.ceil(L.length/cols),c=document.createElement('canvas');c.width=cols*cw;c.height=R*(ch+22);const x=c.getContext('2d');x.fillStyle=dark||'#9ac070';x.fillRect(0,0,c.width,c.height);L.forEach(([n,q],i)=>{const X=(i%cols)*cw,Y=(i/cols|0)*(ch+22),k=Math.min(cw/q.width,ch/q.height);x.drawImage(q,X+(cw-q.width*k)/2,Y,q.width*k,q.height*k);x.fillStyle='#102010';x.font='13px Mitr';x.textAlign='center';x.fillText(n.slice(0,24),X+cw/2,Y+ch+14)});return c.toDataURL('image/png')}"""
CF={'mob':(9,170,170),'job':(8,180,212),'npc':(8,180,212),'icon':(16,100,100),'wing':(6,250,203),'prop':(9,170,184)}
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[];ctx=await b.new_context(viewport={'width':360,'height':760},device_scale_factor=2);await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
    s=open('/tmp/srv/dbg.html').read();k=s.rindex("sxFit();renderSlots();");open('/tmp/srv/au.html','w').write(s[:k]+"window.__au="+JS+";\n"+s[k:]);h.U='http://localhost:8765/au.html'
    A=await page(ctx,e,'A',sv('m','rk',110,'main',[],3000));await A.wait_for_timeout(1300);M={}
    for w in(sys.argv[1:] or CF):
        r=await A.evaluate("w=>__au(w)",w);M[w]=r;c,cw,ch=CF[w];per=c*(8 if w!='icon' else 14)
        for i in range(0,len(r),per):open('/tmp/o/au/%s%d.png'%(w,i//per),'wb').write(base64.b64decode((await A.evaluate(SH,[i,i+per,c,cw,ch,None])).split(',')[1]))
        q=sorted(r,key=lambda z:-z[1]);v=[z[1] for z in r];print(w,len(r),'mean %.2f'%(sum(v)/max(1,len(v))),[(z[0],z[1]) for z in q[:14]])
    json.dump(M,open('/tmp/o/au/m.json','w'),ensure_ascii=False);print(e[:3]);await b.close()
asyncio.run(m())
