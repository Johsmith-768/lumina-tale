let AFX=null,ANI=null;const TAU2=6.28318;{const{P,E,L,S,G}=MK,V='110,190,255',ln=(p,w,c)=>{P(p,0);L(w,c)};
const ring=(x,y,r,a,w)=>{for(let i=0;i<2;i++){g.beginPath();g.arc(x,y,r,2.35-.0,4.1);g.lineWidth=(i?1:3.4)*w;g.strokeStyle=i?`rgba(240,250,255,${a})`:`rgba(110,190,255,${a*.6})`;g.stroke()}};
const dust=(x,n,a,s)=>{for(let i=0;i<n;i++){const k=(i*37%19)/19-.5;E(x+k*s,-4-(i*13%11),10+i%4*4,6+i%3*2);g.fillStyle=`rgba(200,214,240,${a*.35})`;g.fill()}};
AFX=(k,top,u)=>{if(k==='roar'&&top){const x=-236,y=-232;for(let i=0;i<4;i++){const v=(u+i/4)%1;ring(x+60,y+20,70+v*120,(1-v)*.95,1.6)}G(x,y,60,V,.5)}
 if(k==='crouch'&&!top){g.save();g.scale(1,.2);for(const r of[150,190]){g.beginPath();g.arc(20,0,r,0,7);g.lineWidth=r>160?3:7;g.strokeStyle='rgba(110,190,255,.55)';g.stroke()}g.restore()}
 if(k==='leap'&&!top){for(let i=0;i<9;i++){const y=-46-i*22,x=130+(i*53%70);ln([[x,y],[x+90+(i%3)*34,y+16]],1.4+(i%3),`rgba(150,210,255,${.5-(i%4)*.09})`)}dust(170,9,.8,110)}
 if(k==='snap'&&top){for(const[x,y,a,l]of[[-262,-50,2.6,44],[-262,-36,3.3,48],[-254,-24,3.9,34],[-262,-64,2.1,36]]){P([[x,y-3],[x+Math.cos(a)*l,y+Math.sin(a)*l],[x,y+3]]);g.fillStyle='#e8f8ff';g.fill();G(x,y,20,V,.7)}S(-262,-44,13,'#ffffff',.3);dust(-190,7,.7,90)}
 if(k==='down'){if(!top){g.save();g.scale(1,.2);G(0,0,230,'255,200,90',.55);g.restore()}else for(let i=0;i<34;i++){const v=(u+i*.137)%1,x=-190+(i*97%430)+Math.sin(v*6+i)*8,y=-14-v*210-(i%5)*8;g.globalAlpha=Math.sin(v*3.14);G(x,y,7,i%3?'255,210,100':V,.9);E(x,y,1.5,1.5);g.fillStyle=i%3?'#fff2c0':'#eaf8ff';g.fill();g.globalAlpha=1}}};
const A=ASP,go=(p,ph,s)=>A.draw(p,ph,s),es=t=>t*t*(3-2*t),seq=K=>f=>{let i=0;while(i<K.length-2&&f>=K[i+1][0])i++;const a=K[i],b=K[i+1],t=Math.min(1,Math.max(0,(f-a[0])/(b[0]-a[0])));return A.mix(A.P[a[1]],A.P[b[1]],es(t))};
const ro=seq([[0,'stalk'],[4,'roar0'],[8,'roar'],[17,'roar'],[22,'stalk']]),at2=seq([[0,'stalk'],[4,'crouch'],[9,'crouch'],[12,'leap'],[14,'leap'],[16,'bite'],[18,'snap'],[21,'snap'],[25,'stalk']]),fa=seq([[0,'stalk'],[4,'fall1'],[7,'fall1'],[12,'down'],[24,'down']]);
ANI={walk:{n:14,d:75,f:i=>go(A.walk(i/14),i*TAU2/14,3+i)},run:{n:10,d:60,f:i=>go(A.walk(i/10,1),i*TAU2/10,3+i)},
 roar:{n:23,d:80,f:i=>{const p=ro(i);if(i>=9&&i<=17){p.nr+=(i%2?.02:-.02);p.dx+=i%2?2:-2}go(p,i*.8,3+i);if(i>=8&&i<=18)AFX('roar',1,i*.13%1)}},
 attack:{n:26,d:70,f:i=>{if(i>=4&&i<=10)AFX('crouch',0,0);if(i>=12&&i<=14)AFX('leap',0,0);const p=at2(i);if(i>=5&&i<=9)p.dx+=i%2?1.6:-1.6;go(p,i*.8,3+i);if(i>=17&&i<=19)AFX('snap',1,0)}},
 fall:{n:26,d:90,f:i=>{if(i>12)AFX('down',0,0);const p=fa(Math.min(24,i));if(i>=17)g.globalAlpha=Math.max(0,1-(i-17)/8);go(p,i*.6,3+i);g.globalAlpha=1;if(i>10)AFX('down',1,i*.05)}}};}
