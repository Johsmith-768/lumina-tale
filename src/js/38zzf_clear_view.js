/* ---------- v0.99611 clear view: nothing tall hides the fighters, and town names and speech never cover each other ---------- */
/* tall things: the more of them stand in front of the hero, the thinner each one gets, so about 70% of the hero always shows */
const CVW={t:[],k:0,L:[],S:[],lk:'',P:null};
function cvBox(d){if(d._cb!==undefined)return d._cb;const k=propKind(d.k);if(!SCART[k])return d._cb=null;const s=d.s||1,P=propSprite(k,propVar(k,d.x,d.y),0),w=P.w*s,h=P.h*s;if(h<30)return d._cb=null;const x=d.x+(pHash(d.y,d.x)>.5?-(P.x+P.w):P.x)*s,i=w*(w>50?.1:0);return d._cb=[x+i,d.y+P.y*s,x+w-i,d.y+(P.y+P.h)*s]}
const cvHid=(B,d,x,y,r,h)=>y<d.y&&Math.min(B[2],x+r)-Math.max(B[0],x-r)>r*.55&&Math.min(B[3],y)-Math.max(B[1],y-h)>h*.22;
function cvFrame(vis){CVW.t.length=CVW.L.length=CVW.S.length=0;CVW.n=CVW.k||0;CVW.k=0;if(!me)return;for(const m of mobs.values())if(!m.pv&&vis(m.rx,m.ry)&&Math.abs(m.rx-me.x)<300&&Math.abs(m.ry-me.y)<300)CVW.t.push(m)}
function cvDeco(d){const B=cvBox(d);if(!B)return;let o=1;if(me){if(!me.dead&&cvHid(B,d,me.x,me.y,14,62)){CVW.k++;o=Math.max(.05,1-Math.pow(.7,1/Math.max(1,CVW.n)))}else for(const m of CVW.t)if(cvHid(B,d,m.rx,m.ry,16,Math.max(30,(m.t.r||18)*1.8))){o=.5;break}}
 const a=d._al==null?1:d._al;d._al=Math.abs(o-a)<.02?o:a+(o-a)*.2}
drawDeco=function(d){const t=now(),a=SWAY[d.k],al=d._al==null?1:d._al;let sk=0;if(a&&scnOn())sk=Math.sin(t/820+d.x*.013+d.y*.007)*.055*a*scnWind(t);
 if(!sk&&al===1){drawDeco0(d);return}
 g.save();try{if(al<1)g.globalAlpha*=al;if(sk){g.translate(d.x,d.y);g.transform(1,0,sk,1,0,0);g.translate(-d.x,-d.y)}drawDeco0(d)}finally{g.restore()}};
/* names: every name of a map gets the free place nearest to its owner, worked out once; names and speech are drawn after the people */
const cvOv=(a,b)=>Math.max(0,Math.min(a[2],b[2])-Math.max(a[0],b[0]))*Math.max(0,Math.min(a[3],b[3])-Math.max(a[1],b[1]));
let CVQ=null;function cvW(s,f){if(!CVQ)CVQ=document.createElement('canvas').getContext('2d');CVQ.font=f;return CVQ.measureText(s).width}
const cvSt=n=>tsOn(n)&&TSB[n.k].f?16:0;
function cvPlaces(){let k=MAP.id+TXK+'|'+(document.fonts&&document.fonts.status);for(const n of NPCS)if(!n.fk)k+=n.k+(n.x|0)+','+(n.y|0)+n.n.length;if(CVW.lk===k)return CVW.P;CVW.lk=k;
 const R=new Map(),ob=[],tg=[];for(const n of NPCS){if(n.fk)continue;ob.push([[n.x-19,n.y-70,n.x+19,n.y+2],3,n]);if(tsOn(n)){const B=TSB[n.k],x=n.x+B.d[0],y=n.y+B.d[1];ob.push([[x-54,y-100,x+54,y+2],.8,n])}}
 if(MAP.id==='field'){const w=cvW(TPST.n,'500 12px Mitr')/2+7;tg.push([SQS.x-w*TXK,SQS.y+31,SQS.x+w*TXK,SQS.y+31+19*TXK])}
 for(const n of NPCS.filter(n=>!n.fk).sort((a,b)=>a.y-b.y)){const w=(cvW(n.n,'500 12px Mitr')/2+7)*TXK,h=19*TXK,y0=n.y+7+cvSt(n);let best=1e18,p=[0,0],r=null;
  for(const dy of[0,6,12,18,24])for(const dx of[0,-10,10,-20,20,-32,32,-44,44]){const q=[n.x+dx-w,y0+dy,n.x+dx+w,y0+dy+h];let c=Math.abs(dx)*5+dy*7;for(const o of ob)if(o[2]!==n)c+=cvOv(q,o[0])*o[1];const Q=[q[0]-3,q[1]-2,q[2]+3,q[3]+2];for(const o of tg)c+=cvOv(Q,o)*8;if(c<best){best=c;p=[dx,dy];r=q}}
  tg.push(r);R.set(n,{dx:p[0],dy:p[1],r})}
 return CVW.P=R}
const cvTag=n=>{CVW.L.push(n)},cvSay=(n,t,y)=>{if(n._b)CVW.S.push([n,y])};
function cvDraw(t){const bx=[],hw=W/Z/2;for(const[n,y]of CVW.S){const tw=cvW(n._b||'','13px Mitr,sans-serif'),two=tw>176,w=Math.min(192,tw+16)/2,h=two?42:26;let x=n.x,Y=y-96;const lo=cam.x-hw+w+4,hi=cam.x+hw-w-4;if(lo<hi)x=cl(cl(x,lo,hi),n.x-60,n.x+60);
  for(let i=0;i<3;i++){const q=[x-w,Y-h,x+w,Y+5],c=bx.find(o=>cvOv(q,o)>0);if(!c)break;Y=c[1]-7}bx.push([x-w,Y-h,x+w,Y+5,n,x,Y])}
 if(CVW.L.length){const P=cvPlaces();for(const n of CVW.L){const p=P.get(n)||{dx:0,dy:0},r=p.r,hit=r&&me&&cvOv(r,[me.x-15,me.y-60,me.x+15,me.y+24])>0,a=n._ta==null?1:n._ta,o=r&&bx.some(b=>cvOv(r,b)>40)?0:hit?.3:1;n._ta=Math.abs(o-a)<.03?o:a+(o-a)*.2;if(!n._ta)continue;g.globalAlpha=n._ta;npcTag({n:n.n,k:n.k,x:n.x+p.dx,y:n.y+cvSt(n)+p.dy})}g.globalAlpha=1}
 for(const b of bx){const n=b[4],y0=n.y,x0=n.x;n.y=b[6]+96;n.x=b[5];try{drawNpcBub(n,t)}finally{n.y=y0;n.x=x0}}}
