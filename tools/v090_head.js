
/* ===== v0.9.0: Christmas event (auto 11 Dec – 7 Jan, owner can force on/off: GMS.xm) ===== */
let XMA=0,XMANN=0;
function xmDate(){const d=new Date(),m=d.getMonth(),day=d.getDate();return(m===11&&day>=11)||(m===0&&day<=7)}
function xmCalc(){const o=GMS&&GMS.xm;return o==='on'?1:o==='off'?0:xmDate()?1:0}
const XMON=()=>XMA===1,xmSnowOn=()=>XMA===1&&!!MAP&&MAP.id==='field';
const XSANTA={n:'ซานต้าลูมินา',k:'santa',x:1702,y:1664,c:'santa',hair:'#f4f4f4',hv:'xsanta',mo:'sb'};
function xmApply(){let a=0;try{a=xmCalc()}catch(e){return}if(xmApply.done&&a===XMA)return;const was=XMA;xmApply.done=1;XMA=a;MSPR.clear();
 const i=NPC.findIndex(n=>n.k==='santa');if(a&&i<0)NPC.push(XSANTA);else if(!a&&i>=0)NPC.splice(i,1);
 if(MAP&&MAP.id==='field')try{tpGen()}catch(e){}
 if(a&&!was&&me&&!XMANN){XMANN=1;sys('🎄 อีเวนต์คริสต์มาสมาแล้ว! เก็บถุงเท้าจากมอนไปแลกของกับซานต้าที่ด่านพักลูมินา')}}
setInterval(xmApply,5000);setTimeout(xmApply,0);
const XGC={};
function xmGlow(c0){if(XGC[c0])return XGC[c0];const c=document.createElement('canvas');c.width=c.height=64;const q=c.getContext('2d'),gr=q.createRadialGradient(32,32,0,32,32,32);gr.addColorStop(0,c0);gr.addColorStop(1,'rgba(0,0,0,0)');q.fillStyle=gr;q.fillRect(0,0,64,64);return XGC[c0]=c}
function xmHash(a,b){let h=(a*374761393+b*668265263)|0;h=(h^(h>>>13))*1274126177|0;return((h^(h>>>16))>>>0)/4294967295}
function xmStar(x,y,R,r,n){g.beginPath();for(let i=0;i<n*2;i++){const a=-Math.PI/2+i*Math.PI/n,q=i%2?r:R;g.lineTo(x+Math.cos(a)*q,y+Math.sin(a)*q)}g.closePath()}
