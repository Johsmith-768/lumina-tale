const PKD=(()=>{const{PF,RV,LN,GL,SPK,SM}=RBH,{SG,JT}=RB3H;
const EYE=(x,y,r,t,blink)=>{g.beginPath();g.arc(x,y,r,0,7);cF('#2a3038',x-r,y-r,x+r,y+r);const op=blink?.15:1;g.save();g.scale(1,op);g.beginPath();g.arc(x/1,y/op,r*.66,0,7);g.fillStyle='#6ae8ff';g.fill();g.restore();if(!blink){GL(x,y,r*2,'110,230,255',.6);g.fillStyle='#e8fdff';g.beginPath();g.arc(x+r*.25,y-r*.3,r*.22,0,7);g.fill()}};
return{
 can(t,mv){const b=mv?-Math.abs(Math.sin(t/110))*2:Math.sin(t/500)*.8,st=mv?Math.sin(t/110):0,bl=(t%3200)<120;g.fillStyle='rgba(0,0,0,.22)';el(0,0,10,3);
  for(const[x,o]of[[-4,0],[4,Math.PI]]){const l=mv?Math.max(0,Math.sin(t/110+o))*3:0;SG(x,-8+b,x+(mv?Math.sin(t/110+o)*2:0),-2-l,3.2,'#7a6a58');PF([x-3,-2-l,x+3.5,-2-l,x+4,0-l,x-3,0-l],'#4a3e34')}
  g.save();g.translate(0,b);g.rotate(st*.05);
  g.save();g.translate(-9,-17);g.rotate(t/400);LN(OL,2,0,0,-4,0);LN('#c8a040',1.2,0,0,-4,0);g.beginPath();g.arc(-5.5,0,2,0,7);g.arc(-5.5,0,.8,0,7,true);g.fillStyle='#c8a040';g.fill('evenodd');g.restore();
  g.beginPath();g.ellipse(0,-16,9,10,0,0,7);cF('#b8865a',-9,-26,9,-6);g.fillStyle='rgba(120,60,30,.55)';g.beginPath();g.ellipse(-4,-11,3,2,.4,0,7);g.fill();g.beginPath();g.ellipse(5,-21,2,1.4,0,0,7);g.fill();
  LN('rgba(40,20,10,.5)',.7,-8.5,-15,8.5,-15);for(const x of[-6,6])RV(x,-12,.6);
  EYE(1,-18,4.6,t,bl);
  g.fillStyle='#e04a3a';g.beginPath();g.moveTo(-6,-9);g.quadraticCurveTo(0,-6,6,-9);g.lineTo(5,-7);g.quadraticCurveTo(0,-4.5,-5,-7);g.closePath();g.fill();g.strokeStyle=OL;g.lineWidth=.6;g.stroke();PF([3,-7,7,-3,5,-2],'#e04a3a');
  LN(OL,1.4,0,-26,1+Math.sin(t/300)*1.5,-31);LN('#8a8e96',.8,0,-26,1+Math.sin(t/300)*1.5,-31);const p=.6+.4*Math.sin(t/200);g.fillStyle=`rgb(255,${200+40*p|0},90)`;g.beginPath();g.arc(1+Math.sin(t/300)*1.5,-32,1.8,0,7);g.fill();GL(1+Math.sin(t/300)*1.5,-32,5,'255,220,120',.7*p);
  for(const s of[-1,1]){SG(s*8.5,-15,s*11,-10+(mv?Math.sin(t/110)*s*1.5:Math.sin(t/600)*s),2.4,'#9a7a58');g.beginPath();g.arc(s*11.4,-9.6,1.6,0,7);cF('#6a5a48',s*11-2,-11,s*11+2,-8)}
  g.restore()},
 egg(t,mv){const b=Math.sin(t/450)*.8,bl=(t%3600)<120,w=mv?t/60:0;g.fillStyle='rgba(0,0,0,.22)';el(0,0,10,3);
  g.save();g.translate(0,-4);g.beginPath();g.arc(0,0,4.4,0,7);cF('#3a3e46',-4.4,-4.4,4.4,4.4);g.rotate(w);LN('#8a8e96',1,-3.4,0,3.4,0);LN('#8a8e96',1,0,-3.4,0,3.4);g.restore();
  g.save();g.translate(0,b);PF([-3,-9,3,-9,2,-4,-2,-4],'#5a5e66');
  g.beginPath();g.ellipse(0,-18,8.5,11,0,0,7);cF('#d8c8a8',-9,-29,9,-7);g.fillStyle='rgba(150,90,40,.5)';g.beginPath();g.ellipse(-4,-12,2.6,1.8,0,0,7);g.fill();
  g.beginPath();g.ellipse(1.5,-21,6.6,3.6,0,0,7);g.fillStyle='#22282e';g.fill();g.strokeStyle=OL;g.lineWidth=.8;g.stroke();const ex=1.5+(mv?1.5:Math.sin(t/900)*2);g.fillStyle=bl?'#3a6a78':'#6ae8ff';g.fillRect(ex-1.8,-22.4,3.6,bl?.6:2.8);if(!bl)GL(ex,-21,6,'110,230,255',.6);
  g.save();g.translate(-8.5,-16);g.rotate(t/500);g.beginPath();for(let i=0;i<16;i++){const a=i*Math.PI/8,r=i%2?4:3.2;g.lineTo(Math.cos(a)*r,Math.sin(a)*r)}g.closePath();cF('#c8a040',-4,-4,4,4);g.fillStyle='#5a4a20';g.beginPath();g.arc(0,0,1.2,0,7);g.fill();g.restore();
  SG(7,-15,11,-11+Math.sin(t/400)*1.5,2.4,'#8a8e96');for(const a of[-.4,.4])SPK(11,-11+Math.sin(t/400)*1.5,.8+a,3,.9,'#5a5e66');
  LN(OL,1.2,-2,-28.5,-4,-33);LN('#c8a040',.7,-2,-28.5,-4,-33);g.fillStyle='#ffd25a';g.beginPath();g.arc(-4,-33.5,1.4,0,7);g.fill();
  g.restore()},
 moon(t,mv){const b=Math.sin(t/380)*2.2,bl=(t%3000)<120,tl=mv?.18:Math.sin(t/700)*.06;g.fillStyle='rgba(0,0,0,.16)';el(0,0,8,2.4);
  g.save();g.translate(0,-20+b);g.rotate(tl);
  g.save();g.translate(0,-11);g.scale(1,.25);g.rotate(t/30);g.fillStyle='rgba(200,210,225,.5)';g.beginPath();g.arc(0,0,9,0,7);g.fill();g.restore();LN(OL,1.3,0,-8,0,-11);
  g.beginPath();g.arc(0,0,9,0,7);cF('#c8ccd4',-9,-9,9,9);g.fillStyle='rgba(140,90,50,.45)';g.beginPath();g.ellipse(-4.5,3.5,3,2,.3,0,7);g.fill();
  LN('rgba(40,40,50,.5)',.7,-9,1,9,1);
  g.beginPath();g.arc(1.5,-1.5,4.8,0,7);g.fillStyle='#22282e';g.fill();g.strokeStyle=OL;g.lineWidth=.8;g.stroke();g.save();g.beginPath();g.arc(2,-1.5,3.2,0,7);g.fillStyle=bl?'#3a6a78':'#ffe9a0';g.fill();if(!bl){g.beginPath();g.arc(3.6,-2.6,2.6,0,7);g.fillStyle='#22282e';g.fill();GL(1.5,-1.5,8,'255,230,150',.5)}g.restore();
  PF([-8,-5,-15,-10,-10,-2],'#8a929e');PF([8,-5,15,-10,10,-2],'#8a929e');
  GL(0,10,7,'120,200,255',.6*(.6+.4*Math.sin(t/80)));g.fillStyle='rgba(160,220,255,.85)';g.beginPath();g.moveTo(-2,8.5);g.lineTo(0,13+Math.sin(t/60)*1.5);g.lineTo(2,8.5);g.fill();
  g.restore()}}})();
window.__pk=(cv,k,t,sc,ox,oy,mv,f)=>{const pg=g;g=cv.getContext('2d');g.save();g.translate(ox,oy);g.scale(sc*(f||1),sc);g.lineJoin='round';try{PKD[k](t,mv)}finally{g.restore();g=pg}};
window.__pc=(cv,c,t,sc,ox,oy)=>{const pg=g;g=cv.getContext('2d');g.save();g.translate(ox,oy);g.scale(sc,sc);try{drawChar0(c,{c,f:1,wk:0,mv:false,hair:'#6a3a22',hs:1,ax:[],atkA:-1e9,name:'x'},t)}finally{g.restore();g=pg}};
