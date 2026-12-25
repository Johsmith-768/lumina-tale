/* chapter 9 draft: "the colour is leaving": ink and paper creatures and the Eraser of Names. Drawing only. Loaded inside the closure by fade_shot.py; FDA.<name>(x,t) draws round 0,0 = feet */
const FDA=(()=>{const INK='#1d1a38',P=(x,d,f,s,w)=>{x.beginPath();const p=new Path2D(d);if(f){x.fillStyle=f;x.fill(p)}if(s){x.strokeStyle=s;x.lineWidth=w||1.4;x.lineJoin=x.lineCap='round';x.stroke(p)}},
 LG=(x,a,b,c,d,L)=>{const q=x.createLinearGradient(a,b,c,d);L.forEach((k,i)=>q.addColorStop(i/(L.length-1),k));return q},RG=(x,a,b,r,L)=>{const q=x.createRadialGradient(a,b,0,a,b,r);L.forEach((k,i)=>q.addColorStop(i/(L.length-1),k));return q};
let SHQ=[];const sh=(...a)=>{SHQ.push(a)};
const rnd=s=>()=>(s=(s*16807)%2147483647)/2147483647;
/* scribbles that look like writing nobody can read any more */
const scr=(x,X,Y,W,n,c,h)=>{const r=rnd(n*91+7);x.strokeStyle=c;x.lineWidth=h||1;x.beginPath();let a=X;while(a<X+W){const w=3+r()*7;x.moveTo(a,Y+(r()-.5)*2);for(let k=0;k<4;k++)x.lineTo(a+w*(k+1)/4,Y+(r()-.5)*4);a+=w+3}x.stroke()};
/* 1 ink drop that swallowed a name */
const drop=(x)=>{sh(2,2,46,11);
 P(x,'M-40 0C-52 -10 -44 -30 -36 -40C-30 -52 -16 -62 -8 -84C-6 -92 2 -96 6 -90C6 -78 18 -66 28 -52C42 -38 50 -12 40 0C34 6 26 -2 18 3C10 8 2 1 -8 4C-18 8 -30 6 -40 0Z',RG(x,-10,-48,66,['#6a62b8','#3a3478','#1d1a42']));
 P(x,'M-29 -30C-26 -44 -16 -52 -10 -62C-12 -48 -22 -40 -23 -26Z','rgba(200,205,255,.75)');P(x,'M30 -34C36 -22 36 -10 30 -4C34 -16 32 -26 26 -36Z','rgba(150,140,240,.5)');
 for(const[a,b]of[[-9,-30],[12,-30]]){x.fillStyle='#fdfcff';x.beginPath();x.ellipse(a,b,7,9,0,0,7);x.fill();x.fillStyle=INK;x.beginPath();x.ellipse(a+1.5,b+1.5,3.2,5,0,0,7);x.fill();x.fillStyle='#fff';x.beginPath();x.arc(a+.4,b-1,1.4,0,7);x.fill()}
 P(x,'M-3 -16C0 -12 5 -12 8 -16',null,'#cfd0ff',1.8);
 x.save();x.translate(-24,-10);x.rotate(-.22);P(x,'M-14 -7L12 -7L16 0L12 7L-14 7Z',LG(x,0,-7,0,7,['#fffdf2','#e9dfc4']),'#8a7a5a',1);x.fillStyle='#b8a888';x.beginPath();x.arc(11,0,1.6,0,7);x.fill();scr(x,-10,0,17,3,'#5a5078',1.1);x.restore();
 for(const[a,b,r]of[[-58,-26,4],[54,-60,5],[-50,-70,3],[46,-88,3]]){x.fillStyle='#3a3478';x.beginPath();x.arc(a,b,r,0,7);x.fill();x.fillStyle='rgba(210,215,255,.8)';x.beginPath();x.arc(a-r*.3,b-r*.3,r*.3,0,7);x.fill()}};
/* 2 folded paper fox */
const fox=(x)=>{sh(0,2,62,10);const A='#ffffff',B='#dfe0f2',C='#b7b8dc',D='#8d8dc2',E='#6a69a6';
 const F=(p,c)=>{x.fillStyle=c;x.beginPath();p.forEach(([a,b],i)=>i?x.lineTo(a,b):x.moveTo(a,b));x.closePath();x.fill();x.strokeStyle='rgba(70,66,130,.45)';x.lineWidth=.7;x.stroke()};
 F([[34,-44],[76,-92],[88,-58]],B);F([[34,-44],[88,-58],[70,-26]],C);F([[76,-92],[92,-104],[88,-58]],'#4a4590');
 F([[24,-46],[42,-38],[38,0],[30,0]],D);F([[24,-46],[30,0],[22,-22]],E);F([[-24,-42],[-12,-34],[-16,0],[-24,0]],D);
 F([[-30,-58],[34,-50],[10,-26]],A);F([[34,-50],[42,-38],[10,-26]],C);F([[-30,-58],[10,-26],[-22,-30]],B);
 F([[-34,-44],[-24,-30],[-32,0],[-40,0]],B);F([[8,-28],[22,-30],[16,0],[8,0]],B);F([[-34,-44],[-40,0],[-42,-22]],C);
 F([[-30,-58],[-22,-30],[-46,-36]],B);
 F([[-34,-92],[-24,-70],[-40,-66]],B);F([[-66,-94],[-48,-68],[-64,-66]],C);F([[-33,-86],[-28,-72],[-37,-70]],'#4a4590');F([[-63,-87],[-53,-70],[-62,-69]],'#4a4590');
 F([[-64,-68],[-26,-70],[-46,-52]],A);F([[-64,-68],[-46,-52],[-58,-46]],C);F([[-26,-70],[-32,-46],[-46,-52]],B);F([[-58,-46],[-46,-52],[-32,-46],[-48,-30]],A);F([[-52,-35],[-44,-35],[-48,-30]],INK);
 for(const[a,k]of[[-55,1],[-37,-1]]){x.fillStyle='#e0406a';x.beginPath();x.moveTo(a-5*k,-60);x.lineTo(a+4*k,-57);x.lineTo(a-3*k,-54);x.closePath();x.fill()}
 scr(x,-14,-44,28,5,'rgba(60,55,120,.4)',.9);scr(x,-8,-38,18,8,'rgba(60,55,120,.35)',.9)};
/* 3 the unfinished one: a drawing of a warrior that nobody completed */
const sketch=(x)=>{sh(0,2,40,9);const r=rnd(77),L=(d,w,c)=>{for(let k=0;k<3;k++){x.save();x.translate((r()-.5)*2.4,(r()-.5)*2.4);P(x,d,null,c||'rgba(64,60,110,.75)',w||1.3);x.restore()}};
 P(x,'M-22 -74C-24 -40 -26 -30 -30 -4L-10 -2L-4 -34L8 -2L28 -4C24 -30 24 -44 20 -76Z','rgba(255,255,255,.92)');P(x,'M0 -78L20 -76C24 -44 24 -30 28 -4L8 -2L-2 -34Z',LG(x,0,-78,10,0,['#5b8ae0','#3a5cb8']));P(x,'M4 -74L16 -73L17 -50L4 -50Z','#8ab4f4');
 L('M-22 -74C-24 -40 -26 -30 -30 -4L-10 -2L-4 -34L8 -2L28 -4C24 -30 24 -44 20 -76Z');L('M-23 -48L22 -50',1.6);L('M-23 -44L22 -46',1);
 P(x,'M-24 -104C-24 -126 24 -126 24 -104C24 -86 12 -78 0 -78C-12 -78 -24 -86 -24 -104Z','rgba(255,255,255,.95)');P(x,'M0 -121C16 -121 24 -114 24 -104C24 -86 12 -78 0 -78Z',LG(x,0,-120,0,-78,['#ffe6d2','#f2c3a4']));P(x,'M0 -124C18 -126 30 -112 25 -98C20 -108 10 -112 0 -112Z','#7a4a2e');
 L('M-24 -104C-24 -126 24 -126 24 -104C24 -86 12 -78 0 -78C-12 -78 -24 -86 -24 -104Z');L('M0 -124L0 -80',.7,'rgba(90,120,220,.55)');L('M-27 -101L27 -101',.7,'rgba(90,120,220,.55)');x.fillStyle='#2a2450';x.beginPath();x.ellipse(10,-99,3,5,0,0,7);x.fill();L('M-13 -99m-4 0a4 5 0 1 0 8 0a4 5 0 1 0 -8 0',1);
 P(x,'M-22 -72C-34 -64 -42 -52 -44 -44L-34 -40C-30 -50 -26 -54 -20 -58Z','rgba(255,255,255,.95)');L('M-22 -72C-34 -64 -42 -52 -44 -44L-34 -40C-30 -50 -26 -54 -20 -58');P(x,'M20 -74C32 -66 38 -56 40 -46L30 -42C27 -52 24 -56 20 -60Z','#4a74d0');L('M20 -74C32 -66 38 -56 40 -46L30 -42C27 -52 24 -56 20 -60');
 L('M-40 -42L-66 -112L-60 -120L-52 -115L-30 -46Z',1.2);L('M-52 -44L-24 -52',2);P(x,'M-40 -42L-66 -112L-60 -120L-52 -115L-30 -46Z','rgba(255,255,255,.6)');
 for(let k=0;k<7;k++)P(x,`M${-20+k*3} ${-70+k*3}l-3 9`,null,'rgba(64,60,110,.35)',.8)};
/* 4 word eater: a book with teeth of paper */
const book=(x)=>{sh(0,4,60,11);
 P(x,'M-58 -16C-40 -6 -16 -4 0 2C16 -4 40 -6 58 -16L56 -2C38 6 16 8 0 14C-16 8 -38 6 -56 -2Z',LG(x,0,-16,0,14,['#7a3a6a','#46204e']));
 for(let k=0;k<4;k++)P(x,`M-54 ${-18+k*3}C-36 ${-8+k*3} -14 ${-8+k*3} 0 ${-2+k*2}C14 ${-8+k*3} 36 ${-8+k*3} 54 ${-18+k*3}`,null,k%2?'#fffaf0':'#d9cfb8',3);
 P(x,'M-50 -22C-34 -14 -12 -12 0 -6C12 -12 34 -14 50 -22C44 -34 -44 -34 -50 -22Z',RG(x,0,-22,46,['#7a2048','#3a1036']));P(x,'M-16 -16C-10 -26 10 -26 16 -16C20 -4 8 6 0 4C-8 6 -20 -4 -16 -16Z','#e8587c');P(x,'M0 -18L0 0',null,'#b03058',1.4);
 P(x,'M-60 -30C-62 -78 -30 -94 0 -86C30 -94 62 -78 60 -30C42 -40 16 -40 0 -34C-16 -40 -42 -40 -60 -30Z',LG(x,0,-94,0,-30,['#a85890','#7a3a72','#4a2050']));P(x,'M0 -86L0 -35',null,'#e8c060',4);P(x,'M-52 -38C-54 -70 -30 -84 -8 -79L-8 -42C-24 -46 -40 -44 -52 -38Z',null,'#e8c060',1.8);P(x,'M52 -38C54 -70 30 -84 8 -79L8 -42C24 -46 40 -44 52 -38Z',null,'#e8c060',1.8);
 x.fillStyle='#fffaf0';for(let k=0;k<9;k++){const a=-48+k*12,b=-35-Math.sin(k/8*3.14)*3;P(x,`M${a-5} ${b}L${a+5} ${b}L${a} ${b+11}Z`,'#fffaf0','#c8bca0',.7)}for(let k=0;k<8;k++){const a=-42+k*12,b=-17+Math.sin(k/7*3.14)*9;P(x,`M${a-5} ${b}L${a+5} ${b}L${a} ${b-10}Z`,'#fffaf0','#c8bca0',.7)}
 for(const[a,k]of[[-28,1],[28,-1]]){x.fillStyle=RG(x,a,-62,13,['#fff6c0','#ffd048','#e08a20']);x.beginPath();x.ellipse(a,-61,11,12,0,0,7);x.fill();x.fillStyle=INK;x.beginPath();x.ellipse(a+2*k,-60,3,9,0,0,7);x.fill();P(x,`M${a-13*k} -76L${a+11*k} -68`,null,'#3a1840',4)}
 P(x,'M20 8C24 24 18 34 26 44L32 38L36 46C30 30 32 20 28 6Z','#e0406a');x.font='700 15px serif';x.fillStyle='#4a4590';[['ก',-70,-54,-.4],['ม',72,-70,.3],['a',-56,-92,.2],['า',58,-100,-.3],['ร',4,-108,.1]].forEach(([s,a,b,r])=>{x.save();x.translate(a,b);x.rotate(r);x.fillText(s,-5,5);x.restore()})};
/* boss: the Eraser of Names */
const quill=(x,L,c1,c2)=>{P(x,`M0 0C${L*.09} ${-L*.3} ${L*.15} ${-L*.65} ${L*.02} ${-L}C${-L*.13} ${-L*.75} ${-L*.13} ${-L*.35} 0 0Z`,LG(x,0,-L,0,0,[c1,c2]));x.save();x.clip(new Path2D(`M0 0C${L*.09} ${-L*.3} ${L*.15} ${-L*.65} ${L*.02} ${-L}C${-L*.13} ${-L*.75} ${-L*.13} ${-L*.35} 0 0Z`));for(let k=1;k<9;k++){const y=-L*(.2+k*.083);P(x,`M0 ${y}L${L*.085} ${y-L*.055}`,null,'rgba(80,74,150,.35)',.8);P(x,`M0 ${y}L${-L*.085} ${y-L*.055}`,null,'rgba(80,74,150,.35)',.8)}x.restore();P(x,`M0 ${L*.14}L0 ${-L*.95}`,null,'#4a4590',1.6);P(x,`M-2.4 ${L*.08}L2.4 ${L*.08}L0 ${L*.2}Z`,INK)};
const boss=(x)=>{const r=rnd(41);
 sh(0,6,150,34);
 /* fan of quills */for(let i=-4;i<=4;i++){if(!i)continue;x.save();x.translate(i*7,-236);x.rotate(i*.33);x.translate(0,-34);quill(x,132-Math.abs(i)*7,i%2?'#ffffff':'#e8e4ff',i%2?'#b8b4e8':'#8a84d0');x.restore()}
 x.strokeStyle='#e8c060';x.lineWidth=3;x.beginPath();x.arc(0,-250,56,0,7);x.stroke();x.lineWidth=1.2;x.beginPath();x.arc(0,-250,63,0,7);x.stroke();for(let k=0;k<24;k++){const a=k*.2618;x.beginPath();x.moveTo(Math.cos(a)*57,-250+Math.sin(a)*57);x.lineTo(Math.cos(a)*(k%2?61:66),-250+Math.sin(a)*(k%2?61:66));x.stroke()}
 /* robe of loose pages */const lay=(y0,w0,w1,h,n,c,o)=>{for(let k=0;k<n;k++){const f=(k+.5)/n*2-1,a=f*w0,b=f*w1,q=w1/n*1.25,j=(r()-.5)*18;P(x,`M${a-w0/n*1.1} ${y0}L${a+w0/n*1.1} ${y0}C${b+q} ${y0+h*.4} ${b+q+4} ${y0+h*.7} ${b+q*.8} ${y0+h+j}L${b} ${y0+h+j-9}L${b-q*.8} ${y0+h+j+4}C${b-q-3} ${y0+h*.6} ${a-w0/n} ${y0+h*.3} ${a-w0/n*1.1} ${y0}Z`,LG(x,0,y0,0,y0+h,c),'rgba(70,64,140,.55)',.9);if(o)for(let m=0;m<4;m++)scr(x,(a+b)/2-q*.5,y0+h*(.36+m*.13),q,(k+1)*(m+2),`rgba(60,54,120,${.42-m*.07})`,1)}};
 P(x,'M-40 -200L40 -200L96 -40L70 -14L-70 -14L-96 -40Z','#7e78ba');
 lay(-118,44,112,122,9,['#5a549e','#3a3478','#1d1a42']);lay(-150,42,96,128,8,['#d6d2f2','#a8a2d8','#6e68ae'],1);lay(-196,38,72,112,7,['#ffffff','#e8e4fa','#bab5e4'],1);
 P(x,'M-14 -200L14 -200L20 -24L8 -8L0 -22L-8 -8L-20 -24Z',LG(x,0,-200,0,-8,['#4a4494','#2a2560','#1a163e']),'#e8c060',1.6);for(let k=0;k<6;k++){x.save();x.translate(0,-176+k*25);x.rotate(.785);P(x,'M-6 -6L6 -6L6 6L-6 6Z',k%2?'#e0406a':'#e8c060','#fff3c8',.8);x.restore()}
 /* arms */P(x,'M-34 -206C-66 -196 -92 -160 -98 -128L-62 -108C-56 -140 -44 -160 -26 -172Z',LG(x,-90,-200,-30,-110,['#ffffff','#cfcaf0','#8e88cc']),'rgba(70,64,140,.6)',1);P(x,'M34 -206C70 -204 104 -186 122 -160L96 -130C78 -152 52 -166 28 -172Z',LG(x,120,-200,30,-130,['#8e88cc','#cfcaf0','#ffffff']),'rgba(70,64,140,.6)',1);
 for(const p of['M-98 -128L-62 -108L-66 -98L-103 -119Z','M122 -160L96 -130L104 -123L131 -153Z'])P(x,p,'#e8c060','#8a6a20',.9);
 for(const[a,b,s,ro]of[[-86,-104,1,.5],[118,-132,-1,-.7]]){x.save();x.translate(a,b);x.rotate(ro);x.scale(s,1);P(x,'M-8 -8C-10 4 -8 10 -12 22L-7 23L-3 11L-2 27L3 27L4 11L8 24L13 22L10 6L14 -2L9 -8Z',LG(x,0,-8,0,27,['#5a549e','#1d1a42']));x.restore()}
 /* great quill */x.save();x.translate(122,-112);x.rotate(.3);quill(x,214,'#ffffff','#a49ee0');P(x,'M-7 26L7 26L5 92L0 128L-5 92Z',LG(x,-7,0,7,0,['#8a6a20','#ffe9a0','#b08830']),'#5a4010',.8);P(x,'M-3 92L3 92L0 132Z',INK);P(x,'M-9 22L9 22L9 30L-9 30Z','#e0406a');x.restore();
 for(const[a,b,s]of[[166,18,7],[178,-4,4],[152,24,4]]){x.fillStyle='#2a2560';x.beginPath();x.arc(a,b-14,s,0,7);x.fill()}
 /* shoulders, collar, hood */P(x,'M-50 -210C-44 -232 -20 -238 0 -236C20 -238 44 -232 50 -210C36 -192 18 -186 0 -178C-18 -186 -36 -192 -50 -210Z',LG(x,0,-238,0,-180,['#fffdf4','#d8d2f4','#9c96d6']),'#e8c060',1.8);
 P(x,'M-36 -232C-46 -276 -26 -312 0 -318C26 -312 46 -276 36 -232C24 -218 12 -212 0 -210C-12 -212 -24 -218 -36 -232Z',LG(x,0,-318,0,-210,['#ffffff','#d6d1f4','#8a84cc']),'rgba(70,64,140,.7)',1.2);P(x,'M-26 -238C-32 -270 -18 -294 0 -298C18 -294 32 -270 26 -238C18 -226 8 -222 0 -221C-8 -222 -18 -226 -26 -238Z','#17133a');
 /* blank mask, one line of ink */P(x,'M-19 -262C-19 -284 19 -284 19 -262C19 -244 10 -231 0 -228C-10 -231 -19 -244 -19 -262Z',LG(x,-14,-284,14,-228,['#ffffff','#f2effe','#c4bfe8']),'#4a4590',1);P(x,'M0 -279C1.5 -262 -1 -250 0 -230',null,INK,2.2);P(x,'M0 -230L0 -214',null,INK,1.4);x.fillStyle='#e0406a';x.beginPath();x.ellipse(0,-262,3.4,5.6,0,0,7);x.fill();x.fillStyle='#ffd0dc';x.beginPath();x.arc(-1,-264,1.3,0,7);x.fill();
 P(x,'M0 -334L7 -318L0 -304L-7 -318Z','#e8c060','#8a6a20',.9);
 /* names he took off */const pg=(a,b,ro,s,n)=>{x.save();x.translate(a,b);x.rotate(ro);x.scale(s,s);P(x,'M-16 -11L15 -12L17 10L-14 12Z',LG(x,0,-12,0,12,['#ffffff','#d8d2f0']),'rgba(70,64,140,.6)',1);scr(x,-10,-4,20,n,'rgba(60,54,120,.6)',1);scr(x,-10,3,15,n+3,'rgba(60,54,120,.45)',1);x.restore()};pg(-146,-190,-.4,1,2);pg(-128,-60,.5,.8,5);pg(176,-216,.5,.85,7);pg(-160,-118,.2,.65,9);pg(150,-40,-.3,.7,4)};
/* thin dark line only around the outside */
const spr=(fn,w,h,ox,oy,S)=>{const c=document.createElement('canvas');c.width=w*S;c.height=h*S;const x=c.getContext('2d');const i=document.createElement('canvas');i.width=c.width;i.height=c.height;const y=i.getContext('2d');y.setTransform(S,0,0,S,ox*S,oy*S);SHQ=[];fn(y);x.setTransform(S,0,0,S,ox*S,oy*S);for(const[a,b,w1,h1]of SHQ){x.save();x.translate(a,b);x.scale(1,h1/w1);x.fillStyle=RG(x,0,0,w1,['rgba(30,26,60,.5)','rgba(30,26,60,.38)','rgba(30,26,60,0)']);x.beginPath();x.arc(0,0,w1,0,7);x.fill();x.restore()}x.setTransform(1,0,0,1,0,0);const s=document.createElement('canvas');s.width=c.width;s.height=c.height;const z=s.getContext('2d');z.drawImage(i,0,0);z.globalCompositeOperation='source-in';z.fillStyle='#17142e';z.fillRect(0,0,c.width,c.height);for(let k=0;k<16;k++)x.drawImage(s,Math.cos(k*.3927)*S*1.1,Math.sin(k*.3927)*S*1.1);x.drawImage(i,0,0);return c.toDataURL()};
return{A:{drop:[drop,150,120,75,104],fox:[fox,200,130,96,112],sketch:[sketch,150,150,76,132],book:[book,170,180,85,124],boss:[boss,430,480,190,440]},png(k,S){const a=this.A[k];return spr(a[0],a[1],a[2],a[3],a[4],S)}}})();window.__fda=FDA;
