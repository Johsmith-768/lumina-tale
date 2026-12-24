(()=>{/* silhouettes for src/page/loading.html, drawn with the game's own art in the title screen's coordinates (360×648, centre 180) */
const S=4,OUT=2,CX=180,SY=474,HY=528,SS=1.06;
const mk=(w,h,ox,oy,f)=>{const c=document.createElement('canvas');c.width=w*S;c.height=h*S;const o=g;g=c.getContext('2d',{willReadFrequently:true});g.setTransform(S,0,0,S,-ox*S,-oy*S);try{f()}finally{g=o;SHM=0}return c};
const alpha=(c,fn)=>{const x=c.getContext('2d'),d=x.getImageData(0,0,c.width,c.height),a=d.data;for(let i=0,n=0;i<a.length;i+=4,n++){const v=fn(a[i+3],a[i],a[i+1],a[i+2],n%c.width,(n/c.width)|0);a[i+3]=v<0?0:v>255?255:v}x.putImageData(d,0,0);return c};
/* flat two-tone picture: a thin moonlit edge up-left, the dark shape over it */
const bake=(c,top,hh,rim,c0,c1)=>{const o=document.createElement('canvas');o.width=c.width/S*OUT;o.height=c.height/S*OUT;const x=o.getContext('2d');x.imageSmoothingQuality='high';
 const t=(a,b)=>{const q=document.createElement('canvas');q.width=o.width;q.height=o.height;const y=q.getContext('2d');y.imageSmoothingQuality='high';y.drawImage(c,0,0,q.width,q.height);y.globalCompositeOperation='source-in';const l=y.createLinearGradient(0,(200-top)*OUT,0,(648-top)*OUT);l.addColorStop(0,a);l.addColorStop(1,b);y.fillStyle=l;y.fillRect(0,0,q.width,q.height);return q};
 x.drawImage(t(rim[0],rim[1]),-1.1,-1.8);x.drawImage(t(c0,c1),0,0);return o.toDataURL('image/png')};
/* trees and ground, wide enough for a tablet */
const TW=660,TT=360,TH=288,X0=CX-TW/2;W4=360;H4=648;
const trees=mk(TW,TH,X0,TT,()=>{g.fillStyle='#000';g.beginPath();const P=[500,484,472,468,472,486,502];g.moveTo(X0,660);g.lineTo(X0,506);g.lineTo(0,P[0]);for(let i=0;i<6;i++){const x=i*60,x2=x+60;g.bezierCurveTo(x+30,P[i],x2-30,P[i+1],x2,P[i+1])}g.lineTo(X0+TW,506);g.lineTo(X0+TW,660);g.fill();
 for(let x=CX-162,i=0;x>X0+30;x-=62,i++)ntr4(x,490-(i%2)*10,i%2?.8:1.05,i%2);for(let x=CX+164,i=0;x<X0+TW-30;x+=62,i++)ntr4(x,488-(i%2)*10,i%2?.8:1.1,!(i%2));ntr4(CX-118,480,.8,1);ntr4(CX+120,478,.8,0)});
alpha(trees,a=>(a-130)*2.2);
/* statue: the night inside the ring is cut out so the moon shines through behind her */
const ST=236,SL=70,RY=350,RR=62.5,stat=mk(220,300,SL,ST,()=>{at4(CX,SY,SS,()=>{LSTAT.rim(700,false);LSTAT.all(700,false,13)})});
alpha(stat,(a,r,gr,b,px,py)=>{const x=px/S+SL-CX,y=py/S+ST;let v=(a-150)*2.6;if(y<269)return 0;const Y=y-RY;if(x*x+Y*Y<RR*RR&&Y<50){const l=r*.4+gr*.45+b*.15;v=Math.min(v,(l-112)*8);if(x<-31||x>40||(Y<-46&&(x<-14||x>19)))v=0}return v});
/* specks out, holes in the figure closed */
{const x=stat.getContext('2d'),W=stat.width,d=x.getImageData(0,0,W,stat.height),a=d.data,N=a.length/4;const run=(hit,max,set)=>{const s=new Uint8Array(N);for(let i=0;i<N;i++){if(s[i]||!hit(a[i*4+3]))continue;const st=[i],L=[];s[i]=1;while(st.length){const n=st.pop();L.push(n);for(const m of[n-1,n+1,n-W,n+W])if(m>=0&&m<N&&!s[m]&&hit(a[m*4+3])){s[m]=1;st.push(m)}}if(L.length<max)for(const n of L)a[n*4+3]=set}};run(v=>v>90,9000,0);run(v=>v<=90,260,255);run(v=>v>90,9000,0);
 x.putImageData(d,0,0)}
/* round the corners a little, then the crescent and star on top drawn cleanly */
{const c=document.createElement('canvas');c.width=stat.width;c.height=stat.height;const y=c.getContext('2d');y.filter='blur(1.3px)';y.drawImage(stat,0,0);y.filter='none';const x=stat.getContext('2d');x.setTransform(1,0,0,1,0,0);x.clearRect(0,0,c.width,c.height);x.drawImage(c,0,0);alpha(stat,a=>(a-90)*3.4);
 x.setTransform(S,0,0,S,-SL*S,-ST*S);x.fillStyle='#000';const cy=257;x.beginPath();x.arc(CX,cy,11.5,0,7);x.fill();x.save();x.globalCompositeOperation='destination-out';x.beginPath();x.arc(CX,cy-5.2,10,0,7);x.fill();x.restore();
 x.beginPath();for(let i=0;i<10;i++){const r=i%2?1.9:4.6,b=-Math.PI/2+i*Math.PI/5;x.lineTo(CX+Math.cos(b)*r,cy-5.4+Math.sin(b)*r)}x.fill();x.fillRect(CX-3,266,6,5);x.lineWidth=20;x.beginPath();x.arc(CX,RY,72.8,-Math.PI/2-.34,-Math.PI/2+.34);x.stroke();
 /* the water from her jug */x.lineWidth=5.6;x.lineCap='round';x.beginPath();x.moveTo(211.5,357);x.quadraticCurveTo(217.5,362,217.8,376);x.lineTo(218,402);x.stroke()}
const HL=0,HT=390,her=mk(360,170,HL,HT,()=>{for(const[k,o,dx,dy,s,f]of SXH)at4(CX+dx,HY+dy,s,()=>drawChar(k,Object.assign({f,wk:0,mv:false,hair:HAIR[0],hs:1},o),1200))});alpha(her,a=>(a-150)*2.6);
return{trees:bake(trees,TT,TH,['#8f86d8','#4b4594'],'#2b2766','#1b1846'),stat:bake(stat,ST,300,['#8f86d8','#4b4594'],'#2b2766','#1b1846'),her:bake(her,HT,170,['#a79fe8','#7a70c4'],'#121031','#0c0a26')}})()
