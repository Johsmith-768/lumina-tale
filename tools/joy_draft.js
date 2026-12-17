// draft: invisible floating joystick (mockup). Tap = old behaviour; drag past 12 px = joystick under the finger.
(()=>{const cv=document.getElementById('cv'),G=__g;let st=null;
 const ring=document.createElement('div'),nub=document.createElement('div');
 ring.style.cssText='position:fixed;width:120px;height:120px;margin:-60px 0 0 -60px;border-radius:50%;border:3px solid rgba(255,255,255,.55);background:radial-gradient(rgba(255,255,255,.10),rgba(255,255,255,.03));box-shadow:0 0 0 2px rgba(0,0,0,.12);pointer-events:none;z-index:30;display:none;transition:opacity .15s';
 nub.style.cssText='position:fixed;width:50px;height:50px;margin:-25px 0 0 -25px;border-radius:50%;background:radial-gradient(circle at 35% 35%,rgba(255,255,255,.85),rgba(220,230,255,.45));border:2px solid rgba(255,255,255,.8);box-shadow:0 3px 8px rgba(0,0,0,.25);pointer-events:none;z-index:31;display:none';
 document.body.append(ring,nub);
 cv.addEventListener('pointerdown',e=>{st={x:e.clientX,y:e.clientY,on:false,dx:0,dy:0}},true);
 cv.addEventListener('pointermove',e=>{if(!st)return;const dx=e.clientX-st.x,dy=e.clientY-st.y;if(!st.on&&Math.hypot(dx,dy)<12)return;
  if(!st.on){st.on=true;ring.style.display=nub.style.display='block';ring.style.left=st.x+'px';ring.style.top=st.y+'px';const me=G.me;me.at=0;me.npc=null;me.pick=0;me.pend=''}
  e.stopImmediatePropagation();const L=Math.hypot(dx,dy),k=L>48?48/L:1;st.dx=dx/(L||1);st.dy=dy/(L||1);nub.style.left=(st.x+dx*k)+'px';nub.style.top=(st.y+dy*k)+'px'},true);
 const up=()=>{if(st&&st.on){const me=G.me;me.tx=me.x;me.ty=me.y;ring.style.display=nub.style.display='none'}st=null};
 addEventListener('pointerup',up,true);addEventListener('pointercancel',up,true);
 window.__joyTick=()=>{if(st&&st.on){const me=G.me;me.tx=me.x+st.dx*80;me.ty=me.y+st.dy*80;me.at=0}}})();
