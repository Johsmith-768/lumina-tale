/* ===== v0.9.81 credits: Lumina Tale © 2026 JohSmith1768. All rights reserved. ===== */
const WMK=[30,96,57,73,79,193,220,140];
/* icon finish: a few fully opaque pixels are set to alpha 254 (invisible) */
function wmIcon(cv){try{const x=cv.getContext('2d'),w=cv.width,h=cv.height,D=x.getImageData(0,0,w,h),d=D.data;for(let k=0;k<8;k++){const px=(WMK[k]*3+k*11)%w,py=(WMK[(k+3)&7]*5+k*7)%h,i=(py*w+px)*4+3;if(d[i]===255)d[i]=254}x.putImageData(D,0,0)}catch(e){}return cv}
/* credit guard: the title credit must stay, and copies on other hosts show who made the game */
const CRH=['johsmith-768.github.io','localhost','127.0.0.1',''];
function crCheck(){try{const h=location.hostname||'',own=CRH.includes(h)||/claude/i.test(h),el=document.getElementById('sxCredit'),ok=own&&!!el&&/JohSmith1768/.test(el.textContent);
 let b=document.getElementById('crBan');if(ok){if(b)b.remove();return}
 if(!b){b=document.createElement('div');b.id='crBan';document.body.appendChild(b)}b.textContent='Lumina Tale © 2026 JohSmith1768 · เกมต้นฉบับ johsmith-768.github.io/lumina-tale'}catch(e){}}
setTimeout(crCheck,4000);setInterval(crCheck,30000);
