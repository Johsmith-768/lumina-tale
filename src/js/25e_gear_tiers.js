/* ===== v0.9.75 gear gaps: Lv65 tier from the Wind Canyon / volcano / Snow Queen (items group crag_gear) + Glowcap Wood gear (mushwood_gear)
   Old monster indexes never move, so drops are attached here after every map exists. ===== */
Object.assign(IT,ITJ.crag_gear,ITJ.mushwood_gear);
{const add=(T,id,ch)=>{if(T&&IT[id])T.dr=(T.dr||[]).concat([[id,ch]])},byN=n=>MT.find(T=>T.n===n&&!T.mini),C=k=>MT[CY+k];
 // canyon: each mob two pieces (.004 like the other mid gear), mini-boss every piece at 5%
 for(const[k,ids]of[[0,['cg_sword','cg_mace','cg_boots']],[1,['cg_staff','cg_dag','cg_cape']],[2,['cg_kat','cg_mace','cg_armor']],[3,['cg_bow','cg_dag','cg_cape','cg_armor']]])for(const id of ids)add(C(k),id,.004);
 const MC=MINI.canyon&&MT[MINI.canyon.t];for(const id of Object.keys(ITJ.crag_gear))add(MC,id,.05);
 // volcano Salamander (Lv70) + Fire Imp (Lv78) and the Snow Queen (Lv65 boss)
 for(const id of['cg_sword','cg_staff','cg_bow'])add(MT[21],id,.003);for(const id of['cg_dag','cg_kat','cg_mace'])add(MT[22],id,.003);
 const SQ=MT.find(T=>T.n==='ราชินีหิมะ'&&T.boss);for(const id of['cg_sword','cg_staff','cg_bow','cg_kat','cg_dag','cg_mace'])add(SQ,id,.06);
 // Glowcap Wood: one piece per monster, mini-boss all four at 6%
 for(const[k,id]of[[0,'mwhat'],[1,'mwcape'],[2,'mwboots'],[3,'mwshield']])add(MT[MW0+k],id,.008);
 const MM=MINI.mushwood&&MT[MINI.mushwood.t];for(const id of Object.keys(ITJ.mushwood_gear))add(MM,id,.06)}
SETS.push({id:'crag',n:'เซ็ตหุบผาวายุ',it:['cg_armor','cg_cape','cg_boots'],t:[[2,{hpP:4,flee:5}],[3,{atkP:4,matkP:4,agi:2}]]},
 {id:'mwset',n:'เซ็ตป่าเห็ด',it:['mwhat','mwcape','mwboots','mwshield'],t:[[2,{luk:2,flee:4}],[4,{atkP:3,matkP:3,hpP:5}]]});
for(const S of SETS.slice(-2))for(const id of S.it)SETOF[id]=S;
/* หมวกดอกเห็ด: glowing blue cap with white spots */
HY.mwhat=t=>{const pu=.5+.5*Math.sin(t/600);if(GFX>0)cGlow(0,-56,20,'90,180,255',.22+.12*pu);
 g.beginPath();g.moveTo(-16,-49);g.quadraticCurveTo(-15,-66,0,-68);g.quadraticCurveTo(15,-66,16,-49);g.quadraticCurveTo(0,-53,-16,-49);g.closePath();hS('#4fa8e8',-16,-68,16,-49);
 g.fillStyle='rgba(255,255,255,.9)';for(const[x,y,r]of[[-8,-58,2.6],[1,-63,2.2],[8,-57,2.4],[-2,-55,1.5],[12,-52,1.3],[-12,-52,1.4]]){g.beginPath();g.arc(x,y,r,0,7);g.fill()}
 g.strokeStyle='rgba(20,60,110,.5)';g.lineWidth=.7;g.beginPath();g.moveTo(-14,-50);g.quadraticCurveTo(0,-54,14,-50);g.stroke();
 g.save();g.globalAlpha=.55+.35*pu;g.fillStyle='#c8f0ff';for(let i=0;i<3;i++){const p=(t/1800+i/3)%1;g.beginPath();g.arc(-6+i*6,-68-p*8,1,0,7);g.fill()}g.restore()};
/* โล่ดอกเห็ดหมี: round bark shield with a glowing mushroom */
SHY.N=t=>{g.beginPath();g.arc(0,0,9.6,0,7);hS('#8a5a34',-9,-9,9,9);g.strokeStyle='rgba(60,30,10,.5)';g.lineWidth=.6;for(const r of[3.5,6.5]){g.beginPath();g.arc(0,0,r,0,7);g.stroke()}
 g.beginPath();g.moveTo(-1.6,5);g.lineTo(-1.1,0);g.lineTo(1.1,0);g.lineTo(1.6,5);g.closePath();hS('#efe4cc',-2,0,2,5,.7);
 g.beginPath();g.moveTo(-6.5,.5);g.quadraticCurveTo(-6,-7,0,-7.5);g.quadraticCurveTo(6,-7,6.5,.5);g.quadraticCurveTo(0,-1.5,-6.5,.5);g.closePath();hS('#4fa8e8',-6.5,-7.5,6.5,.5,.8);
 g.fillStyle='rgba(255,255,255,.9)';for(const[x,y,r]of[[-3,-3.5,1.2],[1.5,-5.2,1],[3.6,-2.2,.9]]){g.beginPath();g.arc(x,y,r,0,7);g.fill()}if(GFX>0)cGlow(0,-3,9,'90,180,255',.25+.15*Math.sin(t/500))};
HVS.push('mwhat');SHV.mwshield='N';
