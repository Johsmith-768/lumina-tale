/* assassin / guillotine cross wearing a hat: keep the eye band + face mask, drop the hood */
function cMaskAs(c,J){const gx=c==='gx';g.save();g.beginPath();g.rect(-14,-48,28,10);g.clip();g.beginPath();g.ellipse(2,-41.5,9.2,4.8,0,0,7);g.fillStyle=CSK;g.fill();g.restore();
  g.fillStyle='#2a2238';el(5.2,-41,1.9,2.6);el(-.8,-41,1.9,2.6);if(gx){g.fillStyle='rgba(255,60,80,.95)';el(5.2,-40.6,1.1,1.4);el(-.8,-40.6,1.1,1.4);cGlow(2,-41,7,'200,40,60',.35)}else{g.fillStyle='#fff';el(5.7,-42,.7,.9);el(-.3,-42,.7,.9)}
  g.strokeStyle=OL;g.lineWidth=1;g.beginPath();g.moveTo(-3,-44.4);g.lineTo(1.2,-43.6);g.moveTo(3.4,-43.6);g.lineTo(7.6,-44.4);g.stroke();
  g.beginPath();g.moveTo(-12,-39);g.quadraticCurveTo(2,-36,12.4,-39);g.quadraticCurveTo(11.4,-31,1,-30.4);g.quadraticCurveTo(-9.5,-31,-12,-39);g.closePath();cF(gx?'#1a1428':'#c8343a',-12,-39,12,-30);if(gx){g.strokeStyle='#c8202a';g.lineWidth=1;g.beginPath();g.moveTo(-10,-37.6);g.quadraticCurveTo(2,-35,11,-37.6);g.stroke()}}
