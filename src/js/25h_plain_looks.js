/* ===== v0.9.78 plain staffs / katars / bows look like their icons in the hand (owner: ข้อ 3)
   staffs + katars: the hand look is the icon art itself, turned upright (so they can never drift apart again);
   bows: the plain bow keeps its shape but takes the item colour (WSP). All of them are "signature" ids so other players see them too. ===== */
const WSP={bow:'#8a5a2b',cbow:'#5a3a1b',gbow:'#3a5a2a',w4bow:'#e9d8a6'};
for(const id of['rod','wand','gstaff','w4stf'])WSX[id]=t=>{const I=IT[id];g.save();g.translate(0,-9);g.scale(1.15,1.15);g.rotate(-.55);g.translate(1,-2);iconStaff(I,ICV[id]||{},I.c||'#ff8a3d');g.restore()};
for(const id of['jur','w4kat'])WSX[id]=t=>{const I=IT[id];g.save();g.translate(0,-7);g.scale(.85,.85);g.rotate(.45);g.translate(0,-3);iconKatar(I,ICV[id]||{},I.c||'#dfe4ec');g.restore()};
