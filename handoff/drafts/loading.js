// loading screen mock: draws with the game's own helpers, returns {frames:[png],sil:webp}
(()=>{const Q=3,w=360,h=648;sxShow('title');SX.key='';sxScene();const P=sxLay().title(),{cx,sy,ss,my,mr}=P;W4=w;H4=h;
const mk=f=>{const c=document.createElement('canvas');c.width=w*Q;c.height=h*Q;const o=g;g=c.getContext('2d');g.setTransform(Q,0,0,Q,0,0);try{f()}finally{g=o;SHM=0}return c};
const SL=mk(()=>{const b=sy-474;hill4([500,484,472,468,472,486,502].map(v=>v+b),'#000','#000',470+b,620+b);
 for(let x=cx-162,i=0;x>-60;x-=62,i++)ntr4(x,490+b-(i%2)*10,i%2?.8:1.05,i%2);for(let x=cx+164,i=0;x<w+60;x+=62,i++)ntr4(x,488+b-(i%2)*10,i%2?.8:1.1,!(i%2));ntr4(cx-118,480+b,.8,1);ntr4(cx+120,478+b,.8,0);
 at4(cx,sy,ss,()=>{LSTAT.rim(700,false);LSTAT.all(700,false,29)});for(const[x,y,s]of[[-164,P.hy+18,.9],[164,P.hy+22,.95]])ntr4(cx+x,y,s,0,'bush')});
const HR=mk(()=>{for(const[k,o,dx,dy,s,f]of SXH)ch4(k,cx+dx,P.hy+dy,s,o,900+dx*9,f)});
/* silhouette: hard edge, the moonlit blue back layer, darker heroes in front */
const RX=cx,RY=350,RR=63;
const clean=(src,hole)=>{const x=src.getContext('2d'),d=x.getImageData(0,0,src.width,src.height),a=d.data;for(let i=0,n=0;i<a.length;i+=4,n++){let v=(a[i+3]-150)*2.6;if(hole){const X=(n%src.width)/Q-RX,Y=Math.floor(n/src.width)/Q-RY;if(X*X+Y*Y<RR*RR&&Y<hole){const l=a[i]*.4+a[i+1]*.45+a[i+2]*.15;v=Math.min(v,(l-118)*9)}}a[i+3]=v<0?0:v>255?255:v}
 if(hole){const W=src.width,seen=new Uint8Array(a.length/4);for(let s=0;s<seen.length;s++){if(seen[s]||a[s*4+3]<20)continue;const st=[s],L=[];seen[s]=1;while(st.length){const n=st.pop();L.push(n);for(const m of[n-1,n+1,n-W,n+W])if(m>=0&&m<seen.length&&!seen[m]&&a[m*4+3]>=20){seen[m]=1;st.push(m)}}if(L.length<3000)for(const n of L)a[n*4+3]=0}
  /* small gaps inside the figure and the crescent star are filled */
  const s2=new Uint8Array(seen.length);for(let s=0;s<s2.length;s++){if(s2[s]||a[s*4+3]>235)continue;const st=[s],L=[];s2[s]=1;while(st.length){const n=st.pop();L.push(n);for(const m of[n-1,n+1,n-W,n+W])if(m>=0&&m<s2.length&&!s2[m]&&a[m*4+3]<=235){s2[m]=1;st.push(m)}}if(L.length<900)for(const n of L)a[n*4+3]=255}}
 x.putImageData(d,0,0);return src};
clean(SL,50);clean(HR);
const tint=(src,c0,c1)=>{const c=document.createElement('canvas');c.width=w*Q;c.height=h*Q;const x=c.getContext('2d');x.drawImage(src,0,0);x.globalCompositeOperation='source-in';const q=x.createLinearGradient(0,200*Q,0,h*Q);q.addColorStop(0,c0);q.addColorStop(1,c1);x.fillStyle=q;x.fillRect(0,0,c.width,c.height);return c};
const S1=tint(SL,'#2b2766','#1b1846'),S1r=tint(SL,'#8f86d8','#4b4594'),S2=tint(HR,'#121031','#0c0a26'),S2r=tint(HR,'#a79fe8','#7a70c4');
const put=(c,dx,dy)=>g.drawImage(c,dx||0,dy||0,w,h);
const phase=(x,y,r,p,big)=>{if(big)glow4(x,y,r*2.3,'255,232,180',.4*p); // p 0..1 lit part, light comes from the right
 g.save();g.beginPath();g.arc(x,y,r,0,7);g.fillStyle=big?'rgba(120,112,190,.28)':'rgba(255,255,255,.16)';g.fill();if(p>0.01){g.beginPath();g.arc(x,y,r,-Math.PI/2,Math.PI/2);const k=1-2*p;g.ellipse(x,y,Math.abs(k)*r,r,0,Math.PI/2,-Math.PI/2,k>0);g.clip();if(big){const G=g.globalCompositeOperation;moon4(x,y,r)}else{g.fillStyle='#ffe9b0';g.fillRect(x-r,y-r,r*2,r*2)}}g.restore();
 };
const text=(s,y,z)=>{g.font=`500 ${z}px Mitr,sans-serif`;g.textAlign='center';g.fillStyle='#fff3d0';g.shadowColor='rgba(10,8,40,.9)';g.shadowBlur=5*Q;g.fillText(s,cx,y);g.shadowBlur=0};
const A=p=>mk(()=>{sky4('#0b0d2c','#191a4e',[.55,'#2f2a70'],[1,'#4a3a86']);stars4(170,h*.62);phase(cx,my,mr,p,1);
 put(S1r,-.6,-1);put(S1);put(S2r,-.5,-.9);put(S2);
 g.fillStyle=lg4(0,h-130,0,h,'rgba(10,8,34,0)','rgba(10,8,34,.95)');g.fillRect(0,h-130,w,130);
 for(let i=0;i<5;i++)phase(cx-44+i*22,h-72,6.5,cl(p*5-i,0,1));text('กำลังโหลด…',h-40,15)});
const title=()=>mk(()=>{put($('#sxCv'));for(const[k,o,dx,dy,s,f]of SXH)ch4(k,cx+dx,P.hy+dy,s,o,900+dx*9,f);const L=$('#sxLogo');if(L.complete){const H=318*L.naturalHeight/L.naturalWidth;g.drawImage(L,cx-159,P.logo,318,H)}});
const T=title(),A4=A(1),mix=mk(()=>{put(A4);g.globalAlpha=.55;put(T)});
const B=p=>mk(()=>{sky4('#0b0d2c','#191a4e',[.6,'#2f2a70'],[1,'#5a3f86']);stars4(200,h);const y=270,r=58;glow4(cx,y,190,'130,120,255',.35);g.strokeStyle='rgba(233,201,135,.75)';g.lineWidth=1.4;g.beginPath();g.arc(cx,y,r+22,0,7);g.stroke();g.lineWidth=4;g.strokeStyle='#ffe0a0';g.lineCap='round';g.beginPath();g.arc(cx,y,r+22,-Math.PI/2,-Math.PI/2+Math.PI*2*p);g.stroke();
 phase(cx,y,r,p,1);text('กำลังโหลด…',y+130,17);g.font='13px Mitr,sans-serif';g.fillStyle='#cfc7f2';g.fillText('ลูมินากำลังจุดแสงจันทร์',cx,y+156)});
const half=document.createElement('canvas');half.width=w*2;half.height=h*2;const hx=half.getContext('2d');for(const c of[S1r,S1,S2r,S2])hx.drawImage(c,0,0,half.width,half.height);
return{a:[A(.18),A(.6),A4,mix,T].map(c=>c.toDataURL('image/png')),b:B(.6).toDataURL('image/png'),sil:half.toDataURL('image/webp',.7).length}})()
