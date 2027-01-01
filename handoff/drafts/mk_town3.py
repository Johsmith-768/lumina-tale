# town3_draft.js = the helpers of town2_draft.js + a square plan (owner 1 Jan 2027: "เขตปลอดภัยเป็นสี่เหลี่ยม")
import os;D=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(D+'town2_draft.js').read();a,b=s.split('/* list of things',1);tail=b[b.index('window.__town='):]
def r(x,y):
    global a;assert a.count(x)==1,(a.count(x),x[:60]);a=a.replace(x,y)
r(a[:a.index('const TW=')],'/* square town plan (1 Jan 2027), made by mk_town3.py. 0,0 = statue, H = half a side of the safe square */\n')
r('const RX=692,RY=660,','const H=580,RX=H,RY=H,')
i=a.index(' const shp=[');j=a.index(' const all=(k,c)=>')
a=a[:i]+''' const RR=(x,y,w,h,q)=>g.roundRect(x,y,w,h,q),shp=[()=>{g.beginPath();RR(-168,-160,336,320,26)},()=>{g.beginPath();RR(-356,-356,712,712,34);g.roundRect(-300,-300,600,600,20)},()=>{g.beginPath();g.rect(-46,-900,92,1800)},()=>{g.beginPath();g.rect(-900,-44,1800,88)}],
 spur=[[-250,-395,-250,-340,56],[190,-395,190,-340,50],[462,-378,340,-330,46],[-470,-96,-470,-20,46],[470,-96,470,-20,46],[-470,186,-340,186,46],[440,120,440,20,60],[331,340,331,514,30],[331,516,455,516,30],[-300,400,-300,340,60],[225,-84,225,-20,52],[-225,-84,-225,-20,52],[225,222,225,330,52],[-225,222,-225,330,52],[190,500,190,340,56]];
'''+a[j:]
i=a.index("q.beginPath();q.ellipse(0,0,171,162");j=a.index(" g.save();g.setTransform(1,0,0,1,0,0);g.drawImage(L,0,0)")
a=a[:i]+'''q.beginPath();q.roundRect(-167,-159,334,318,25);q.fill();q.save();q.beginPath();q.roundRect(-166,-158,332,316,24);q.clip();
 for(let y=-160,j=0;y<160;y+=20,j++)for(let x=-168,i=0;x<168;x+=21,i++){const e=Math.max(Math.abs(x+10.5)/168,Math.abs(y+10)/160),b=e>.8&&e<.93;q.fillStyle=b?((i+j)%2?'#8aa4e0':'#dfe6f8'):['#f4e6c4','#ecd8ae','#e6cfa2','#f8edd0'][(i*7+j*3)%4];q.beginPath();q.roundRect(x+.9,y+.9,19.2,18.2,3);q.fill()}q.restore();
'''+a[j:]
i=a.index(' for(const[x,y]of[[0,-250]');j=a.index('const nL2=')
a=a[:i]+" for(const[x,y]of[[0,-328],[0,328],[-328,0],[328,0]]){g.save();g.translate(x,y);g.globalAlpha=.85;MK.S(0,0,17,'#e8b84a',0);MK.S(0,0,10,'#fff2c8',0);g.restore()}};\n"+a[j:]
L=r'''/* straight wall: blocks for the front, a strip seen from above for the sides */
const side=(x,y0,y1)=>{for(let y=y0;y<y1;y+=34){const i=Math.round((y+900)/34),yy=y;put0(yy+34,()=>{g.save();g.translate(x,yy);two(()=>{box('#cfc6bc',-15,-34,30,70,2);box('#efe8de',-17,-44,34,38,2);on(()=>{g.strokeStyle='rgba(90,76,76,.22)';g.lineWidth=1.2;g.beginPath();g.moveTo(-15,-10);g.lineTo(15,-10);g.stroke()});for(const s of[-1,1])box('#f8f3ea',s*12-5,-50,10,22,2)});g.restore()})}};let put0=null;
/* list of things: [y, fn] */
return(names)=>{ground();const L=[],put=(y,f)=>L.push([y,f]),A=(x,y,f,s)=>put(y,()=>{g.save();g.translate(x,y);g.scale(s||1,s||1);f();g.restore()}),NP=k=>NPC.concat(NPCS).find(n=>n.k===k),
 body=(k,x,y)=>A(x,y,()=>{const n=NP(k);if(n){g.fillStyle='rgba(30,26,30,.25)';el(0,0,15,5);drawNpcBody(Object.assign({},n,{x:0,y:0}),700)}}),
 shop=(k,x,y)=>{const B=TSB[k];put(y,()=>{g.save();g.translate(x,y);tsPut(k,0);const n=NP(k);g.save();g.translate(-B.d[0],-B.d[1]);drawNpcBody(Object.assign({},n,{x:0,y:0}),700);g.restore();if(B.f)tsPut(k,1);tsLive(k,700);if(k==='refine'){g.save();g.translate(-B.d[0]-36,-B.d[1]);g.scale(-1,1);tsPut('anvil',1);g.restore()}g.restore()})},
 tp=(o,x,y)=>put(y,()=>tpDraw(Object.assign({x,y},o))),lamp=(x,y)=>tp({k:'lamp',lt:1},x,y),pr=(k,v,x,y,s)=>put(y,()=>P([k,v],x,y,s));put0=put;
 [[-110,-262,34,16],[110,-262,34,16],[-110,262,34,16],[110,262,34,16],[-270,-60-190,20,11],[270,-250,20,11],[-90,-385,24,12],[90,-480,22,12],[-90,-500,24,12],[-500,-430,26,13],[-420,-500,26,13],[330,-440,26,12],[-400,40+22,24,11],[530,250,24,12],[400,210,24,12],[-98,420,24,12],[-98,500,24,12]].forEach((b,i)=>bed(...b,i+20));
 put(0,()=>{g.save();const sx=SQS.x,sy=SQS.y;g.translate(-sx,-sy+22);drawStatueBack();const f=LSF;LSF=1;drawStatue(LSFT||700);LSF=f;g.restore()});
 shop('shop',-225,-84);shop('heal',225,-84);shop('refine',-225,208);shop('stor',225,208);
 A(-250,-392,hall);body('guild',-205,-364);tp({k:'qboard'},180,-398);body('quest',246,-384);A(464,-376,mage);body('tower',514,-362);
 shop('eqshop',-470,-96);shop('craft',-470,208);body('arena',-392,34);shop('hair',470,-96);
 put(150,()=>{g.save();g.translate(476-XTP.x,150-XTP.y);xmTree(XTP.x,XTP.y,700,0);g.restore()});body('santa',402,142);body('berk',240,-672);
 A(457,502,inn);shop('mkt',190,416);
 [0,1,2,3].forEach(j=>[0,1].forEach(s=>put(-1e3,()=>{const e=TSP.get('plot'+(j+s*4));if(e)tsImg(e,98+j*61,474+s*38)})));
 put(-1e3,()=>{g.fillStyle='rgba(90,60,30,.25)';g.beginPath();g.roundRect(-534,392,384,134,26);g.fill();g.fillStyle='#e2be86';g.beginPath();g.roundRect(-530,390,376,130,24);g.fill();const r=rnd(4);for(let i=0;i<52;i++){g.fillStyle=i%2?'rgba(255,240,200,.3)':'rgba(140,90,50,.16)';el(-515+r()*346,402+r()*106,6+r()*14,3+r()*5)}});
 for(const[x,y]of[[-480,446],[-430,432],[-380,446],[-220,446],[-180,432]])tp({k:'dummy'},x,y);body('job',-300,462);tp({k:'crates'},-500,500);for(let i=0;i<7;i++)if(i!==3)pr('fence',0,-516+i*56,530,.8);
 /* wall, towers, gates */let i=0;for(const s of[-1,1]){for(let x=-H+36;x<H-20;x+=36.4){if(Math.abs(x)<88)continue;const k=i++,X=x;put(s*H+4,()=>wBlk(X,s*H+4,k))}side(s*H,-H+34,-84);side(s*H,84,H-30);for(const t of[-1,1])A(s*H,t*H+10,wTow)}
 for(const s of[-1,1]){for(const X of[-72,72])A(X,s*H+6,()=>pil(1));A(0,s*H+7,()=>arch(62));for(const Y of[-62,82])A(s*H,Y,()=>pil(1))}
 for(const s of[-1,1]){for(const y of[-545,-440,-200,210,545])lamp(s*62,y);lamp(s*290,-60);lamp(s*290,66);lamp(s*372,-60);lamp(s*372,66);lamp(s*540,-60);A(s*112,-196,bench);A(s*112,206,bench);lamp(s*372,-372);lamp(s*372,372)}
 A(-100,462,bench,.9);for(const[k,v,x,y,s]of[['tree',1,-500,-470,1],['tree',0,-420,-400,.9],['tree',2,-530,-330,.9],['tree',1,-90,-430,.75],['tree',0,330,-490,.9],['tree',2,90,-395+10,.75],['tree',1,530,-250,.9],['tree',0,400,-215,.85],['bush',0,420,-300,.9],['tree',0,-530,-240,.9],['bush',1,-410,-210,.9],['tree',2,-400,-140,.75],['tree',0,-268,-196,.7],['tree',1,268,-196,.7],['tree',1,-96,300-14,.7],['tree',2,96,286,.7],['bush',2,-400,110,.8],['tree',2,-532,300,.9],['tree',1,-410,290,.85],['bush',0,-470,330,.8],['tree',1,532,230,.85],['tree',2,398,268,.75],['bush',2,-540,-150,.8],['bush',0,540,-160,.8]])pr(k,v,x,y,s);
 const r=rnd(77);for(let k=0;k<44;k++){const t=k/44*8,q=t|0,f=(t%1)*.5+((q%2)?.5:0),u=(f*2-1)*760,o=H+70+r()*90,[x,y]=q<2?[u,-o]:q<4?[u,o+40]:q<6?[-o,u]:[o,u];if(Math.abs(x)<120||Math.abs(y)<110||Math.hypot(x-240,y+672)<150)continue;pr(['tree','bush','tree'][k%3],k%3,x,y,1)}
 tp({k:'wagon',c:'#e9c46a'},-150,690);tp({k:'wagon',c:'#e9e2cc'},150,690);tp({k:'sign',t:'ป่านิลวัน ↑',d:-1},-90,-640);tp({k:'sign',t:'⚔ ลานประลอง ←',d:-1},-660,96);tp({k:'sign',t:'ทะเลทราย →',d:1},660,96);
 const mob=(t,x,y,f)=>put(y,()=>{g.save();try{g.fillStyle='rgba(30,26,30,.22)';el(x,y,18,6);drawMob({t,rx:x,ry:y,x,y,f:f||1,hp:1e9,mhp:1e9,fl:-1e9,k:t+'z',at:-1e9,born:-1e9},700)}catch(e){window.__me=''+e}g.restore()});[[0,-690,-300],[1,700,-330,-1],[0,-430,690],[1,420,700,-1],[1,-690,420],[0,700,380,-1]].forEach(q=>mob(...q));
 put(112,()=>{g.save();g.translate(0,112);drawPlayer(Object.assign(meO(700),{x:0,y:0,mv:false}),0,0,700,true);g.restore()});
 L.sort((a,b)=>a[0]-b[0]);for(const[,f]of L){g.save();try{f()}catch(e){window.__te=(window.__te||'')+' '+e}g.restore();g.globalAlpha=1;g.globalCompositeOperation='source-over'}}
})();
'''
open(D+'town3_draft.js','w').write(a+L+tail)
