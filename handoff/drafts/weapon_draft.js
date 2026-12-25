/* ===== draft 25 ธ.ค.: the real weapon on the smith's anvil ("ตอนตีบวกแสดงเป็นอาวุธนั้น"). rfArt draws the same art as in the hand (WSX / sgBow), lying on the anvil, moving, with the glow of its level (glowOn, wSheen, rbSparks).
   9 starter weapons share one look in the hand, so they and all armour use their own icon art, redrawn large. ===== */
const rfIco=new Map();
function rfBig(id){let c=rfIco.get(id);if(c)return c;c=document.createElement('canvas');const S=4;c.width=c.height=48*S;const mk=document.createElement;/* drawIcon sizes its own canvas: draw it at S instead of 2 */
 const real=document.createElement.bind(document);document.createElement=k=>{const e=real(k);if(k==='canvas'){const gc=e.getContext.bind(e);let first=1;e.getContext=(...a)=>{const x=gc(...a);if(first&&e.width===96){first=0;e.width=e.height=48*S;x.scale(S/2,S/2)}return x}}return e};
 try{c=drawIcon(IT[id],id)}finally{delete document.createElement;if(document.createElement!==mk)document.createElement=mk}
 rfIco.set(id,c);return c}
function rfArt(x,id,r,t){const I=IT[id],og=g,sv=CPZ;g=x;x.save();try{
 if(I.sl==='weapon'&&isSig(id)&&!WSP[id]){const bow=I.wt==='bow',L={staff:44,dagger:30,katar:32,mace:34}[I.wt]||46,s=I.wt==='staff'?2.5:I.wt==='dagger'||I.wt==='katar'?3.7:I.wt==='mace'?3.3:I.two?2.45:3;
   if(bow){x.rotate(-Math.PI/2);x.scale(3,3);x.translate(-9,0);if(r>=7&&GFX>0)glowOn(r,t,11);if(id==='lg_bow')AST.bow(t,{});else sgBow(t,{},...WSB[id]);glowOff()}
   else{x.rotate(1.2);x.scale(s,s);x.translate(0,(L-8)/2);x.translate(0,I.two?2:0);if(r>=7&&GFX>0)glowOn(r,t,11);WSX[id](t);glowOff();if(GFX>0&&r>=9)wSheen(r,t,L-6);if(GFX>0&&r>=10)rbSparks(t,L-4,8)}}
 else{const c=rfBig(id),w=I.sl==='weapon';if(r>=7&&GFX>0)glowOn(r,t,11);if(w){x.rotate(.33);x.translate(0,-6);x.scale(-1,1)}const z=w?150:112;x.drawImage(c,-z/2,-z/2+(w?0:-14),z,z);glowOff()}
 }finally{x.restore();g=og;CPZ=sv}}
window.__rfArt=rfArt;window.__IT=IT;
