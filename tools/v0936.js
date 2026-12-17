/* ===== v0.9.36 outfit polish for every other job: flared robes that sway with the walk, hem folds, tunic flaps / tassets under the belt, light from the upper left ===== */
const TFLC={kn:'#a8b0bc',rk:'#5a5e6c',mt:'#6a7a8a',bs:'#6a4a2a'},TNOFL={sc:1};
function swOf(o,t,k){return o&&o.mv?Math.sin((+o.wk||0)+(k||0))*1.5:Math.sin(t/650+(k||0))*.3}
function robeP(sw){g.beginPath();g.moveTo(-8,-32.5);g.quadraticCurveTo(0,-34,8,-32.5);g.quadraticCurveTo(10.5,-18,12.5+sw,-4.5);g.quadraticCurveTo(0,-2.4+Math.abs(sw)*.3,-12.5+sw*.7,-4.5);g.quadraticCurveTo(-10.5,-18,-8,-32.5);g.closePath()}
function tunicP(){g.beginPath();g.moveTo(-8,-32.5);g.quadraticCurveTo(0,-34,8,-32.5);g.lineTo(8.6,-12);g.lineTo(-8.6,-12);g.closePath()}
function tBase(c,o,t,J){const sw=swOf(o,t);
 if(J.robe){robeP(sw);cF(J.b,-12.5,-34,12.5,-3);g.strokeStyle='rgba(0,0,0,.16)';g.lineWidth=.7;g.beginPath();g.moveTo(-5,-18);g.quadraticCurveTo(-6+sw*.3,-10,-7+sw*.6,-4.4);g.moveTo(5,-18);g.quadraticCurveTo(6+sw*.3,-10,7.4+sw*.8,-4.4);g.stroke();
  g.save();robeP(sw);g.clip();g.fillStyle=J.b2;g.beginPath();g.moveTo(-14,-7.6);g.quadraticCurveTo(0,-5.6,14,-7.6);g.lineTo(14,0);g.lineTo(-14,0);g.closePath();g.fill();g.restore()}
 else{if(!TNOFL[c]){const fc=TFLC[c]||J.b;for(const s of[-1,1]){g.beginPath();g.moveTo(s*.8,-14);g.lineTo(s*8.4,-14);g.lineTo(s*8.8+sw*.6,-6.2);g.quadraticCurveTo(s*5+sw*.8,-5.2,s*1.4+sw*.5,-6.6);g.closePath();cF(fc,-9,-14,9,-5);if(s<0){g.fillStyle='rgba(0,0,0,.14)';g.fill()}}}
  tunicP();cF(J.b,-8,-34,8,-12)}}
function tShade(c,o,t,J){sh2(J.robe?()=>robeP(swOf(o,t)):tunicP);g.fillStyle='rgba(0,0,0,.14)';g.beginPath();g.ellipse(0,-32.6,6,1.6,0,0,7);g.fill()}
