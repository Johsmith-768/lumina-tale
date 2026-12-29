/* v0.99626 players standing on each other: names step aside, and a friend in front of me turns see-through.
   ndPlan() runs once a frame before the list is sorted; me first (my name never moves), then the others from top to bottom. */
const NDQ=[],NDMAX=96;let NDT=0;
const ndW=o=>Math.max(38,(o.__nw||70*TXK),(o.__gw||0))/2+3;
/* height of the block under the feet: name, HP bar, title, guild; from = y of its first line */
const ndBox=(o,x,y,np)=>{const K=TXK,h=(o.__tl?13:0)+(o.__gn?17:0);return[x-ndW(o),y+6+np,x+ndW(o),y+6+np+22*K+h*K]};
function ndPlan(t,vis){NDQ.length=0;if(!me||!others.size)return;const dt=Math.min(200,Math.max(0,t-NDT));NDT=t;const k=1-Math.exp(-dt/90),P=[],pv=!!(MAP&&MAP.arena);
 for(const[id,o]of others){if(!vis(o.rx,o.ry)||o.p.hid){o.__ns=0;o.__nd=0;o.__ba=o.__wa=1;continue}P.push([o.ry,id,o])}
 if(!P.length)return;P.sort((a,b)=>Math.round(a[0]/8)-Math.round(b[0]/8)||(a[1]<b[1]?-1:1));me.__nd=0;
 const M=ndBox(me,me.x,me.y,me.dead?0:npRing(me.__ar|0)),B=[[M,me]];
 for(const[,,o]of P){const b=ndBox(o,o.rx,o.ry,o.p.dead?0:npRing(o.p.ar|0));let s=0;for(let i=0;i<6;i++){let hit=0;for(const[q,w]of B)if(b[0]<q[2]&&b[2]>q[0]&&b[1]+s<q[3]&&b[3]+s>q[1]){hit=q[3]+1-b[1];w.__nd=1;o.__nd=2;break}if(!hit)break;s=hit}
  if(s>NDMAX)s=0;if(o.__nd===2)o.__nd=1;else o.__nd=Math.abs(o.__ns||0)>.5?1:0;o.__ns=(o.__ns||0)+(s-(o.__ns||0))*k;if(Math.abs(o.__ns-s)<.4)o.__ns=s;B.push([[b[0],b[1]+s,b[2],b[3]+s],o]);
  /* in front of me: the wings reach 70 to each side, the body 26 */
  const dx=Math.abs(o.rx-me.x),dy=o.ry-me.y,w=WEV[o.p.ey]&&!o.p.dead,f=dy>0&&!pv&&!me.dead,ba=f&&dx<30&&dy<64?.34:1,wa=f&&w&&dx<78&&dy<96?.25:1;
  o.__ba=(o.__ba==null?1:o.__ba)+(ba-(o.__ba==null?1:o.__ba))*k;o.__wa=(o.__wa==null?1:o.__wa)+(wa-(o.__wa==null?1:o.__wa))*k;if(Math.abs(o.__ba-ba)<.02)o.__ba=ba;if(Math.abs(o.__wa-wa)<.02)o.__wa=wa}
 /* a name whose place is under somebody's body is drawn after the bodies too */
 for(const[,,o]of P){const y=o.ry,x=o.rx;for(const[,,q]of P)if(q!==o&&q.ry>y&&q.ry-y<105&&Math.abs(q.rx-x)<ndW(o)+20){o.__nd=1;break}if(y>me.y&&y-me.y<105&&Math.abs(x-me.x)<ndW(me)+20)me.__nd=1;if(me.y>y&&me.y-y<105&&Math.abs(x-me.x)<ndW(o)+20)o.__nd=1}}
/* name, hearts of the title, guild and HP bar: the part of drawPlayer that can wait */
function ndTag(o,x,y,t,mine,NPY){const TY=TXK-1,r=mine?me:o.lnk,w=label(o.name,x,y+18+NPY+TY*12,o.gm?'#ff7a6a':mine?'#ffe38a':'#fff',12);if(r){r.__nw=w;r.__tl=o.ttl?1:0;r.__gn=o.gd?1:0;r.__gw=o.gd?String(o.gd.n||'').length*7*TXK+40:0}
 if(mine)h3Pips(x,y+6+NPY,t);if(o.ttl)label('«'+o.ttl+'»',x,y+39+NPY+TY*24,'#ffd54a',10.5);if(o.gd)gdTag(o,x,y+NPY+(o.ttl?13:0));
 const hp=cl(o.hp/o.mhp,0,1);g.fillStyle='rgba(20,20,30,.75)';g.fillRect(x-19,y+22+NPY+TY*14,38,5);g.fillStyle=hp<.3?'#ff5a4a':'#5fe36a';g.fillRect(x-18,y+23+NPY+TY*14,36*hp,3)}
function ndName(o,x,y,t,mine,NPY){const r=mine?me:o.lnk;if(mine)me.__ar=o.ar;if(r&&r.__nd&&g===main&&!HWM){const a=g.globalAlpha/(mine?1:r.__ba||1);NDQ.push([a>1?1:a,o,x,y+(mine?0:r.__ns||0),t,mine,o.dead?0:npRing(o.ar)]);return}ndTag(o,x,y,t,mine,NPY)}
function ndFlush(){if(!NDQ.length)return;const a=g.globalAlpha;for(const q of NDQ.splice(0)){g.globalAlpha=q[0];ndTag(...q.slice(1))}g.globalAlpha=a}
