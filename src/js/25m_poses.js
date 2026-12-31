/* ===== v0.9.937 poses, round 3 of the new look: hands with fingers and a thumb instead of plain balls, a slightly bent back arm, maces held out to the side so they
   no longer cover the face, feet that stay closer to the ground while walking (legs2 turns the boot back by 62% of the shin's swing). ===== */
function poArm(col){g.beginPath();g.moveTo(-2.3,1.2);g.quadraticCurveTo(-2,-1.2,0,-1.2);g.quadraticCurveTo(2.2,-1.2,2.4,1.4);g.quadraticCurveTo(1.4,7.4,2.5,13.6);g.quadraticCurveTo(0,14.8,-2,13.7);g.quadraticCurveTo(-3.9,7.2,-2.3,1.2);g.closePath();cF(col,-3,0,2.4,14)}
const poLn=()=>{g.strokeStyle=RBK?'rgba(150,165,200,.6)':'rgba(176,104,84,.8)';g.lineWidth=.5;g.lineCap='round'};
/* relaxed hand hanging down */
function poHand(x,y){g.beginPath();g.moveTo(x-2.4,y-1.8);g.quadraticCurveTo(x-3.2,y+1.6,x-1.4,y+3.2);g.quadraticCurveTo(x+.4,y+4,x+1.8,y+2.8);g.quadraticCurveTo(x+3.4,y+2,x+3,y-.2);g.quadraticCurveTo(x+2.8,y-1.6,x+2.2,y-2);g.closePath();cF(CSK,x-3,y-2,x+3,y+4);poLn();g.beginPath();g.moveTo(x-.8,y+3);g.lineTo(x-.6,y+1.3);g.moveTo(x+.7,y+3.1);g.lineTo(x+.7,y+1.4);g.moveTo(x+2.6,y-.4);g.quadraticCurveTo(x+1.6,y+.4,x+1.5,y+1.3);g.stroke()}
/* closed fist seen from the side */
function poFist(x,y){cP(x-3,y-2.7,6,5.6,2.4);cF(CSK,x-3,y-3,x+3,y+3);poLn();g.beginPath();for(const k of[-1,.7])g.moveTo(x+.2,y+k),g.lineTo(x+2.6,y+k);g.stroke()}
/* the hand on the grip, in weapon space (grip runs along y) */
function poGrip(wt){if(wt==='none'){cP(-2.9,-2.7,5.8,5.6,2.4);cF(CSK,-3,-3,3,3);poLn();g.beginPath();g.moveTo(-2.4,-.6);g.quadraticCurveTo(-.4,-1.6,.4,-.2);g.stroke();return}
 cP(-3.2,-2.8,6.3,5.8,2.2);cF(CSK,-3.2,-3,3.2,3);poLn();g.beginPath();for(const k of[-1.1,.7]){g.moveTo(-.4,k);g.lineTo(2.8,k)}g.moveTo(-2.7,-1.7);g.quadraticCurveTo(-.9,-2,-.6,-.4);g.stroke()}
const poMace=c=>c==='ac'||c==='pr'||c==='ab'?1.02:.35;
