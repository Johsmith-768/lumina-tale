import sys
sys.path.insert(0,'tools')
from srcpatch import rep,done
rep("SX={k:1,w:360,h:648,cw:360,key:'',ih:0,q:2,L:null}","SX={k:1,w:360,h:648,cw:360,key:'',ih:0,q:2,fq:2,L:null}")
rep("SX.q=k*Math.min(devicePixelRatio||1,GFX===0?1.5:3);SX.key='';","SX.q=k*Math.min(devicePixelRatio||1,GFX===0?1.5:3);SX.fq=k*Math.min(devicePixelRatio||1,GFX===0?1:GFX===1?1.5:2.5)/* the moving layer */;SX.key='';")
rep("f.width=c.width;f.height=c.height;","f.width=Math.ceil(SX.w*SX.fq);f.height=Math.ceil(SX.h*SX.fq);")
rep("/* the living part: heroes, my character, people in the lobby, petals */\nfunction sxLive(t){const c=$('#sxFx'),x=c.getContext('2d'),q=SX.q,","""/* v0.9.9936 moving characters without painting them every frame: each one is painted n times (one loop) and then only played back.
   A = my character on the choose screen (one swing every 2.4 s), else standing; the last frames fade into the ones before the start, so turning lights do not jump. Freed on a change of screen and in the game */
const SXF=new Map();let SXN=0,SXS1='';
/* a painted frame without its empty margins (searched on a copy an eighth of the size) */
let SXC=null;function sxTrim(v,B,S){const w=Math.ceil(v.width/8),h=Math.ceil(v.height/8);if(!SXC)SXC=document.createElement('canvas').getContext('2d',{willReadFrequently:true});const q=SXC;q.canvas.width=w;q.canvas.height=h;q.drawImage(v,0,0,w,h);const d=q.getImageData(0,0,w,h).data;let a=w,b=h,c=-1,e=-1;for(let y=0;y<h;y++)for(let x=0;x<w;x++)if(d[(y*w+x)*4+3]>3){if(x<a)a=x;if(x>c)c=x;if(y<b)b=y;if(y>e)e=y}
 if(c<0){a=b=0;c=e=0}a=Math.max(0,a-1)*8;b=Math.max(0,b-1)*8;const W=Math.max(1,Math.min(v.width,(c+2)*8)-a),H=Math.max(1,Math.min(v.height,(e+2)*8)-b),o=document.createElement('canvas');o.width=W;o.height=H;o.getContext('2d').drawImage(v,-a,-b);v.width=v.height=0;o.bx=[B[0]+a/S,B[1]+b/S,W/S,H/S];return o}
function sxFree(){for(const E of SXF.values())for(const c of E.f)c.width=c.height=0;SXF.clear()}
function sxAct(i,m,c,x,y,s,o,t,f,A){sh4(x,y,s);const B=A?[-92,-128,184,158]:[-74,-112,148,132],S0=Math.min(s*SX.fq,9)*((+navigator.deviceMemory||4)<4?.7:1),n=A?27:16,at=j=>A?j<0?j*128:j<12?j*40:480+(j-12)*128:j*120/* the swing itself gets more frames */,P=3,O=Object.assign({f:f||1,mv:false,hair:HAIR[0],hs:1},o||{}),k=i+c+S0.toFixed(2)+JSON.stringify(O);let E=SXF.get(k);
 if(!E){for(const[q,e]of SXF)if(e.i===i){for(const v of e.f)v.width=v.height=0;SXF.delete(q)}E={i,S:S0,f:[],b:0,z:0,T:Math.ceil(t/2400)*2400};SXF.set(k,E)}
 const L=E.f.length,S=E.S;if(L<n+P&&(!L||(A?!L||t-E.b>=at(L)-at(L-1)-14||t<E.b:SXN%m===i))){const j=L<n?L:L-n-P,T=E.T+at(j),v=document.createElement('canvas');v.width=Math.ceil(B[2]*S);v.height=Math.ceil(B[3]*S);const G=g;g=v.getContext('2d');g.setTransform(S,0,0,S,-B[0]*S,-B[1]*S);try{drawChar(c,Object.assign({},O,{wk:T/300},A?{atkA:j<0?E.T-2400:E.T}:0),T)}finally{g=G}const w=sxTrim(v,B,S);if(!L){const mb=w.width*w.height*4*(n+P)/1048576,mx=(A?72:16)*(GFX>1?1:.6);if(mb>mx)E.S=S*Math.sqrt(mx/mb)/* the store has a size limit: the rest is painted a little smaller */}E.f.push(w);E.b=t;if(E.f.length===n+P)E.z=A?t-at(n-1):t}
 const K=E.f.length,p=(a,w)=>{g.globalAlpha=w;g.drawImage(E.f[a],...E.f[a].bx)};at4(x,y,s,()=>{if(K<n+P){p(A?Math.min(K-1,n-1):0,1);return}const u=Math.max(0,t-E.z)%at(n);let a=n-1;while(a&&at(a)>u)a--;p(a,1);if(a>=n-P)p(n+a-n+P,(a-n+P+1)/(P+1))})}
/* the living part: heroes, my character, people in the lobby, petals */
function sxLive(t){SXN++;if(SXS1!==sxScr){SXS1=sxScr;sxFree()}const c=$('#sxFx'),x=c.getContext('2d'),q=SX.fq,""")
rep("for(const[k,o,dx,dy,s,f]of SXH)ch4(k,cx+dx,P.hy+dy,s,o,t+dx*9,f);","for(let i=0;i<5;i++){const[k,o,dx,dy,s,f]=SXH[i];sxAct(i,5,k,cx+dx,P.hy+dy,s,o,t,f)}")
rep("if(lk)ch4(lk.c,cx,P.dy+1,P.s,Object.assign(lookO(lk),{atkA:Math.floor(t/2400)*2400}),t);","if(lk)sxAct(0,1,lk.c,cx,P.dy+1,P.s,lookO(lk),t,1,1);")
rep("ch4('nv',cx,P.dy+2,P.s,{hair:HAIR[hr],hs:hsel},t);","sxAct(0,1,'nv',cx,P.dy+2,P.s,{hair:HAIR[hr],hs:hsel},t);")
rep("ch4(CLS[p.c]?p.c:'nv',cx+d*118*f,Y(284),1.1*f,{hair:HAIR[lbHash(nm).charCodeAt(0)%HAIR.length],hs:nm.length%5},t+i*700,-d);","sxAct(i,3,CLS[p.c]?p.c:'nv',cx+d*118*f,Y(284),1.1*f,{hair:HAIR[lbHash(nm).charCodeAt(0)%HAIR.length],hs:nm.length%5},t,-d);")
rep("ch4(lk.c,cx,Y(288),1.18*f,lookO(lk),t);","sxAct(0,3,lk.c,cx,Y(288),1.18*f,lookO(lk),t);")
rep("function drawSlots(ts){if($('#start').hidden)return;","function drawSlots(ts){if($('#start').hidden){sxFree();return}")
rep("VER='0.9.9935',NEWSD='26 ธ.ค.',NEWSN=203;","VER='0.9.9936',NEWSD='26 ธ.ค.',NEWSN=204;")
rep("ครั้งต่อไปโอกาสที่จะมีคนมาช่วยจะสูงขึ้น'];","ครั้งต่อไปโอกาสที่จะมีคนมาช่วยจะสูงขึ้น','✨ หน้าแรกและหน้าเลือกตัวละครลื่นขึ้นมาก'];")
done()
