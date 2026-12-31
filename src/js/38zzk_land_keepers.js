/* ===== v0.99633 the four keepers of the land: big bosses for the maps that had none =====
   kstag พญากวางพันราก (forest 30) · ktort เฒ่าเต่าแบกโอเอซิส (desert 38) · ksnail นางพญาหอยทากปราสาทเห็ด (mushroom wood 48) · klion ราชสีห์เมฆคำราม (canyon 72).
   They are not killed: they calm down, stand quietly, say one sentence (T.say) and fade. Art: feet at 0,0, facing right, runs on ph. Moves: TKA / TKP / TKX of 25 and 38zf, new warnings below. ===== */
const BOSS4=(MK=>{const{O,P,F,L,G,E,f,S,at,leaf,flower,eye,flame,claws,emb,dots,tube,cap}=MK;
const seam=(p,c)=>{P(p,0);L(1.3,c||'rgba(30,20,40,.3)')},shine=(p,w,c)=>{P(p,0);L(w||2.2,c||'rgba(255,255,255,.6)')};
/* ---------- the stag whose antlers are a tree ---------- */
function stag(t,ph){const s=Math.sin(ph),b=s*1.2,pu=.5+.5*Math.sin(ph*2),A='#c9a27a',M='#8a5f4a',B='#3e2636',fur=(p,x0,y0,x1,y1)=>{P(p);F(A,B,x0,y0,x1,y1,M)};
 const lamp=(x,y,r,c,k)=>{G(x,y,r*3.4,c,.5+.25*Math.sin(ph*2+k));E(x,y,r,r*1.12);F('#fffbd8',`rgb(${c})`,x-r,y-r,x+r,y+r);E(x-r*.3,y-r*.4,r*.32,r*.28);f('#fff')};
 /* far legs: twisted roots */
 for(const[x,k]of[[-22,0],[23,1]]){tube([[x,-44],[x-3,-30,x+2,-20],[x+3,-8,x,-2]],7.4,'#5a3c40');for(const d of[-5,0,5]){P([[x,-4],[x+d*1.2,-1,x+d*1.9,1]],0);L(3.6,O);P([[x,-4],[x+d*1.2,-1,x+d*1.9,1]],0);L(2,'#5a3c40')}}
 g.save();g.translate(0,-b);
 /* far antler branch */tube([[25,-86],[36,-98,38,-112],[42,-120,52,-124]],5,'#6a4a46');tube([[37,-108],[30,-116,31,-126]],3.6,'#6a4a46');for(const[x,y,r,h]of[[52,-124,1.3,13],[46,-121,.4,12],[31,-126,0,13],[27,-120,-.8,11],[39,-116,.1,11]])leaf(x,y,r,h,'#8ad0a0','#2f6a5a');
 /* tail of moss */P([[-38,-60],[-50,-56,-50+s*2,-42],[-46,-34,-42+s,-40],[-40,-50,-34,-52]]);F('#c8f08a','#3a7a4a',-46,-60,-42,-36,'#7ac060');
 /* body */fur([[-38,-62],[-30,-76,-8,-72],[14,-76,28,-70],[36,-58,30,-44],[8,-34,-18,-38],[-40,-40,-38,-62]],-20,-76,8,-36);
 for(const[x,y,r]of[[-24,-50,2.4],[-14,-45,2],[-6,-51,2.2],[4,-45,1.9],[-30,-57,1.9]]){E(x,y,r,r*.86);f('rgba(255,240,205,.75)')}
 /* moss mantle with flowers */P([[-37,-64],[-30,-79,-8,-75],[14,-79,27,-73],[31,-64,24,-59],[20,-54,15,-60],[10,-50,4,-58],[-2,-49,-8,-58],[-14,-50,-20,-58],[-27,-52,-31,-58],[-36,-56,-37,-64]]);F('#e0ff9a','#3f8a4a',-20,-78,4,-52,'#8fd060');shine([[-30,-70],[-20,-76,-8,-73]],2.4,'rgba(255,255,230,.75)');for(const[x,y,r,c]of[[-24,-67,5,'#ffb8d8'],[-6,-68,4.2,'#fff0f8'],[11,-68,5,'#c8b4ff'],[-15,-60,3.4,'#fff0f8'],[3,-61,3.4,'#ffb8d8']])flower(x,y,r,c);
 for(const[x,h]of[[-32,9],[19,8]]){tube([[x,-73],[x+1,-73-h]],2.6,'#efe0c8');cap(x+1,-73-h,5.6,6,'#b0f4ff','#3a7ac0','#6ac8f0',[[-.3,.6,.16],[.3,.5,.13]])}
 /* near legs: roots woven round each other */
 for(const[x,k]of[[-29,1],[17,-1]]){tube([[x,-46],[x+4*k,-32,x-2,-20],[x-4*k,-10,x,-1]],10,'#8a5f4a','rgba(255,226,190,.4)');P([[x+4,-44],[x-5,-34,x+3,-24],[x+7,-14,x-2,-6]],0);L(4.4,O);P([[x+4,-44],[x-5,-34,x+3,-24],[x+7,-14,x-2,-6]],0);L(2.6,'#b98a68');for(const d of[-8,-3,3,8]){P([[x,-5],[x+d*.8,-3,x+d*1.3,1.6]],0);L(4.6,O);P([[x,-5],[x+d*.8,-3,x+d*1.3,1.6]],0);L(2.8,'#a87a5c')}leaf(x+5*k,-28,.9*k,8)}
 /* neck and chest beard of lichen */fur([[12,-66],[18,-84,24,-92],[38,-94,40,-82],[38,-66,30,-52],[18,-50,12,-66]],16,-90,36,-54);P([[18,-60],[20,-72,27,-76],[36,-74,37,-64],[37,-50,31+s,-40],[28,-46,26+s,-38],[23,-46,20+s,-42],[17,-50,18,-60]]);F('#fffbe8','#9ab890',24,-76,28,-40,'#dff0c8');seam([[25,-68],[25,-56,26,-46]],'rgba(90,130,100,.45)');seam([[31,-68],[32,-58,30,-48]],'rgba(90,130,100,.45)');
 /* ears */at(20,-92,-1.1+s*.05,1,1,()=>{P([[0,0],[-6,-8,0,-17],[6,-8,0,0]]);F(A,B,0,-17,0,0,M);P([[0,-3],[-3,-8,0,-13],[3,-8,0,-3]]);f('#f0b8a8')});
 /* head */at(33,-92,.12+s*.025,1,1,()=>{fur([[-12,-5],[-10,-15,2,-15],[13,-13,20,-2],[25,4,20,9],[12,12,4,9],[-10,8,-12,-5]],-6,-15,10,10);P([[11,-2],[19,-2,23,4],[21,9,14,9],[8,6,11,-2]]);F('#fff2dc','#c09a80',12,-3,18,9);E(21.6,2.6,2.6,2);f('#33202c');E(21,2,.8,.6);f('#fff');G(5,-3,12,'140,255,200',.8);E(5,-3,4.4,4.8);F('#eafff4','#1a8a72',5,-8,5,2,'#5ae0b0');E(6,-2.6,1.5,3.2);f('#0c3a34');E(3.8,-5,1.3,1.2);f('#fff');P([[-1,-8],[4,-11,10,-8]],0);L(2,'#3e2636');S(3,-13.4,4.4,'#fff6b8',ph*.0)});
 /* the great antler: a tree */
 const w='#a87c5e',hi='rgba(255,232,196,.55)';tube([[24,-102],[14,-114,14,-126],[8,-138,-4,-142]],7.4,w,hi);tube([[15,-120],[26,-128,27,-142],[32,-149,41,-150]],5.6,w,hi);tube([[12,-131],[0,-128,-10,-130],[-20,-130,-25,-138]],5,w,hi);tube([[24,-133],[34,-132,41,-137]],4,w);tube([[4,-138],[4,-146,10,-153]],4,w);
 for(const[x,y,r,h,c]of[[-4,-142,-.9,16],[-1,-143,-.2,17],[41,-150,1.5,15],[37,-151,.6,16],[31,-148,-.1,15],[-25,-138,-1.2,15],[-20,-134,-.4,14],[-12,-130,-2.4,12],[10,-153,.1,16],[7,-150,-.8,14],[13,-151,.9,14],[41,-137,1.9,13],[40,-138,.9,13],[27,-140,-.7,13],[14,-124,-1.4,13],[-6,-137,-1.8,13],[24,-128,1.5,11]])leaf(x,y,r+s*.05,h,'#e6ff9c','#3a8a56');
 for(const[x,y]of[[-12,-139],[20,-146],[34,-142]])flower(x,y,4.6,'#ffd0e4');
 for(const[x,y,l,c,k]of[[-18,-131,10,'255,200,90',0],[2,-134,13,'255,170,120',2],[37,-133,10,'255,214,110',4],[27,-126,0,'190,255,170',1]]){const q=s*1.4;if(l){P([[x,y],[x+q*.6,y+l*.5,x+q,y+l]],0);L(1.4,'#5a3c40')}lamp(x+q,y+l+4,4.2,c,k)}
 g.restore();dots(ph,8,50,-10,130,'190,255,160')}
/* ---------- the tortoise that carries an oasis ---------- */
function tort(t,ph){const s=Math.sin(ph),b=s*1,pu=.5+.5*Math.sin(ph*2),A='#f2d79a',M='#b98a55',B='#55304a',sk=(p,x0,y0,x1,y1)=>{P(p);F(A,B,x0,y0,x1,y1,M)};
 /* far legs, tail */for(const x of[-26,34])sk([[x-10,-26],[x+10,-26],[x+9,-6],[x+12,1],[x-10,1],[x-9,-6]],x,-26,x,2);sk([[-54,-30],[-70,-26,-74+s*2,-14],[-62,-16,-50,-20]],-60,-30,-60,-14);
 g.save();g.translate(0,-b);
 /* head on a long wrinkled neck */sk([[44,-44],[56,-52,62,-66],[74,-72,78,-60],[76,-40,62,-28],[50,-20,42,-26]],50,-68,66,-26);for(const[x,y,k]of[[56,-46,0],[60,-38,1],[52,-36,2]])seam([[x-5,y-5],[x+3,y-3,x+8,y+4]],'rgba(80,44,60,.4)');
 at(76,-72,s*.03,1.12,1.12,()=>{sk([[-14,2],[-15,-12,-2,-16],[12,-16,17,-4],[19,3,13,7],[2,12,-12,9]],-8,-16,8,10);P([[6,-3],[15,-6,18,0],[18,5,12,7],[4,8,6,-3]]);F('#ffecc0','#b98a55',8,-5,14,8);E(15,-1.6,1.2,.9);f('#55304a');eye(3,-5,4.6,5,'#fff0a8','#d08a1a');P([[-4,-9],[2,-13.5,9,-9.6],[3,-8.6,-4,-9]]);F('#d8a860','#7a4a48',0,-13,0,-8);
  /* eyebrows and beard of dry grass */P([[-5,-10],[-10,-14,-14,-11],[-9,-8,-3,-8]]);F('#fffbe6','#c8b890',-14,-14,-3,-8);for(const[x,l,k]of[[2,16,-.2],[6,20,0],[10,16,.25],[-2,12,-.4]]){P([[x-2.4,7],[x-2+k*8,7+l*.6,x+k*l+s,7+l],[x+3,7+l*.5,x+2.6,7]]);F('#fffef2','#cdbd98',x,7,x,7+l)}});
 /* shell: sandstone plates */
 P([[-60,-28],[-62,-60,-34,-76],[-4,-88,24,-76],[52,-62,52,-28],[20,-16,-4,-16],[-36,-16,-60,-28]]);F('#ffdf9c','#7a3e4c',-30,-84,10,-18,'#d08a56');
 for(const p of[[[-42,-64],[-22,-74],[-8,-60],[-18,-42],[-40,-44]],[[-4,-60],[14,-74],[34,-62],[32,-44],[8,-42]],[[-56,-40],[-42,-41],[-36,-24],[-52,-28]],[[-36,-40],[-18,-39],[-10,-20],[-30,-22]],[[-13,-39],[8,-39],[14,-20],[-6,-19]],[[13,-39],[33,-40],[36,-23],[18,-20]],[[38,-42],[47,-44],[49,-30],[40,-25]]]){P(p);F('#ffe9b0','#a05a4a',p[0][0],-74,p[2][0],-24,'#e0a060');P([p[0],p[1]],0);L(1.2,'rgba(255,255,235,.55)')}
 /* carved suns on two plates */for(const[x,y]of[[-26,-57],[15,-57]]){E(x,y,5.4,4.6);L(1.6,'rgba(110,50,50,.65)');for(let i=0;i<8;i++){const a=i*.785;P([[x+Math.cos(a)*7.2,y+Math.sin(a)*6],[x+Math.cos(a)*9.6,y+Math.sin(a)*8.2]],0);L(1.4,'rgba(110,50,50,.6)')}}
 /* rim */P([[-62,-30],[-36,-14,-4,-14],[22,-14,54,-30],[56,-24,50,-20],[22,-7,-4,-7],[-36,-7,-58,-20],[-66,-24,-62,-30]]);F('#ffe6a8','#8a4a4a',0,-30,0,-7,'#d0985c');for(let i=0;i<7;i++){const x=-46+i*15;P([[x-3,-15+Math.abs(x+3)*-.07],[x+3,-15+Math.abs(x+3)*-.07],[x,-10+Math.abs(x+3)*-.07]]);f('#3aa8a0')}
 /* oasis on top: grass, pool falling over the edge */
 P([[-46,-70],[-34,-82,-6,-88],[22,-88,38,-72],[30,-66,20,-70],[8,-64,-4,-70],[-18,-64,-28,-68],[-38,-62,-46,-70]]);F('#d8f88a','#3f8a4a',-10,-88,0,-64,'#8ccc58');
 E(8,-80,17,5.4);F('#e8ffff','#2a90c0',0,-86,8,-74,'#6ad8e8');P([[0,-82],[8,-84,16,-82]],0);L(1.6,'#fff');P([[18,-78],[24,-72,24,-58],[25,-44,22,-34],[30,-34,31,-46],[32,-66,25,-79]]);F('#f4ffff','#3aa0d0',20,-78,30,-34,'#8ae4f0');for(let i=0;i<3;i++){const q=((ph/6.2832+i/3)%1);P([[25,-74+q*36],[26,-68+q*36]],0);L(1.8,'rgba(255,255,255,.9)')}G(26,-34,9,'200,250,255',.7);
 /* broken gate with a moon */P([[-14,-84],[-14,-108],[-7,-108],[-7,-84]]);F('#fff0c8','#a8705a',-14,-108,-7,-84,'#e0b080');P([[-15,-108],[-16,-114],[2,-117],[1,-109],[-6,-108]]);F('#fff0c8','#a8705a',-10,-116,-6,-107,'#e0b080');E(-10.4,-98,2.4,2.4);f('#8a4a5a');E(-9.4,-98.6,1.9,1.9);f('#f6d49a');
 /* palms */const palm=(x,y,h,k,z)=>{P([[x,y],[x+k*.2,y-h*.5,x+k,y-h]],0);L(6.4*z,O);P([[x,y],[x+k*.2,y-h*.5,x+k,y-h]],0);L(4.4*z,'#b07a4c');for(let i=1;i<5;i++){const q=i/5;E(x+k*q*q,y-h*q,2.8*z,1);f('rgba(80,40,40,.45)')}for(const[a,l]of[[-2.75,20],[-2.2,19],[-1.55,17],[-.9,19],[-.35,20],[.15,16],[-3.3,16]]){const X=x+k,Y=y-h,c=Math.cos(a)*l*z,q=Math.sin(a)*l*z+s*.8;P([[X,Y],[X+c*.5,Y+q*.9-4*z,X+c,Y+q+7*z],[X+c*.6,Y+q*.4+2*z,X,Y+2]]);F('#d0ff8a','#2f7a4a',X,Y-12,X,Y+8,'#6abc50')}for(const d of[-2.6,2.6]){E(x+k+d*z,y-h+3*z,2.6*z,2.8*z);F('#ffc890','#9a4a2a',0,y-h,0,y-h+6)}};
 palm(-28,-77,36,-7,1.05);palm(-22,-78,24,7,.8);
 /* little tent and flag of travellers */P([[-2,-86],[4,-99],[11,-86]]);F('#ff9a8a','#a83a5a',2,-99,6,-86,'#e8606a');P([[2,-86],[4,-95],[6.6,-86]]);f('#5a1e3a');P([[4,-99],[4,-106]],0);L(1.4,O);P([[4,-106],[11,-104+s],[4,-101.6]]);f('#ffd84a');
 for(const[x,y,c]of[[-38,-72,'#ff9ac0'],[30,-74,'#ffd84a'],[-16,-72,'#fff']])flower(x,y,3.4,c);
 g.restore();
 /* near legs */for(const[x,k]of[[-40,1],[26,0]]){sk([[x-12,-26],[x,-32,x+13,-26],[x+12,-8],[x+16,2],[x-14,2],[x-12,-8]],x-10,-30,x+10,2);seam([[x-8,-18],[x,-15,x+8,-18]],'rgba(80,44,60,.4)');seam([[x-8,-11],[x,-8,x+8,-11]],'rgba(80,44,60,.4)');claws(x-8,1,4,6.4);shine([[x-8,-24],[x-9,-16]],2)}
 dots(ph,7,60,-6,40,'255,220,140')}
/* ---------- the snail queen with a mushroom castle ---------- */
function snail(t,ph){const s=Math.sin(ph),b=s*1.1,pu=.5+.5*Math.sin(ph*2),A='#ecfff0',M='#8fe0c8',B='#2f6a8a',win=(x,y,r)=>{G(x,y-r*.6,r*3.6,'255,210,110',.55+.25*pu);P([[x-r,y],[x-r,y-r],[x-r,y-r*2.1,x,y-r*2.1],[x+r,y-r*2.1,x+r,y-r],[x+r,y]]);F('#fffbd0','#f2a83a',x,y-r*2,x,y,'#ffde78');P([[x,y],[x,y-r*2]],0);L(1.2,'#7a4a3a');P([[x-r,y-r*.8],[x+r,y-r*.8]],0);L(1.2,'#7a4a3a')};
 /* glowing trail */G(-40,-1,26,'120,255,210',.3);
 g.save();g.translate(0,-b*.4);
 /* foot */P([[-70,1],[-62,-14,-34,-20],[10,-26,40,-22],[62,-20,60,-4],[58,4,40,3],[-30,4,-70,1]]);F(A,B,-20,-24,0,4,M);P([[-62,-3],[-54,-1,-46,-3],[-38,-1,-30,-3],[-22,-1,-14,-3],[-6,-1,2,-3],[10,-1,18,-3],[26,-1,34,-3],[42,-1,52,-4]],0);L(2.4,'#ffb8e0');shine([[-44,-15],[-20,-20,4,-21]],2.4);for(const[x,y]of[[-50,-8],[-34,-11],[22,-13],[34,-9]]){E(x,y,2,1.6);f('#d8fff0')}
 /* shell = castle: big cap rises from a spiral */
 P([[-52,-22],[-60,-48,-40,-62],[-14,-76,12,-60],[30,-44,18,-22],[-14,-12,-52,-22]]);F('#ffd8f0','#6a3a8a',-40,-70,0,-16,'#c07ac8');
 P([[14,-34],[14,-56,-14,-60],[-44,-60,-46,-38],[-44,-20,-20,-22],[0,-26,-4,-42],[-12,-52,-24,-46],[-30,-38,-20,-34]],0);L(6.4,'rgba(80,30,110,.45)');P([[14,-34],[14,-56,-14,-60],[-44,-60,-46,-38],[-44,-20,-20,-22],[0,-26,-4,-42],[-12,-52,-24,-46],[-30,-38,-20,-34]],0);L(3,'#ffe8a8');
 for(const[x,y,r]of[[-37,-49,3],[-36,-29,2.6],[6,-48,2.8],[4,-29,2.4]]){G(x,y,r*3,'255,190,240',.5);E(x,y,r,r);F('#fff','#ff9ad8',x,y-r,x,y+r)}
 /* side tower */P([[-44,-60],[-46,-84],[-30,-84],[-28,-64]]);F('#fff6e6','#b88aa8',-46,-84,-28,-62,'#f0d8d8');win(-37,-68,3.4);cap(-38,-83,15,17,'#a8f0ff','#3a50b0','#5ab4e8',[[-.45,.4,.13],[.1,.66,.16],[.5,.34,.12]]);tube([[-38,-100],[-38,-107]],1.6,'#7a4a6a');P([[-38,-108],[-28,-105+s],[-38,-101.6]]);f('#ffd84a');
 /* main tower */P([[-22,-64],[-25,-94],[8,-94],[8,-62],[-6,-68]]);F('#fffaf0','#b88aa8',-24,-94,8,-62,'#f4dede');win(-15,-76,3.6);win(0,-76,3.6);P([[-24,-88],[-8,-84,8,-88]],0);L(2,'rgba(150,90,130,.5)');
 cap(-8,-93,33,34,'#ffb0d8','#8a1e6a','#ee4a9a',[[-.6,.34,.12],[-.3,.66,.15],[.12,.42,.13],[.44,.68,.11],[.66,.28,.1]]);P([[-40,-92],[-8,-84,24,-92]],0);L(2.6,'#ffe0f0');for(const x of[-32,-20,-8,4,16]){const y=-88+Math.abs(x+8)*-.13;P([[x,y],[x,y+7]],0);L(1.2,'#7a3a6a');G(x,y+10,8,'255,220,120',.5+.3*Math.sin(ph*2+x));E(x,y+9,2.4,2.8);F('#fffbd0','#f0a030',x,y+6,x,y+12)}
 at(-8,-127,0,1,1,()=>{S(0,-7,9.4,'#c8862a',0);S(0,-7,7.4,'#fff0a0',0)});
 /* balcony tower by the neck */P([[12,-56],[12,-72],[25,-72],[24,-50]]);F('#fff6e6','#b88aa8',12,-72,25,-50,'#f0d8d8');win(18.4,-59,2.9);cap(18.6,-71,11.4,12,'#e8d0ff','#5a2a9a','#a06ae0',[[-.3,.6,.15],[.36,.44,.13]]);
 /* neck and head */P([[30,-18],[38,-40,42,-56],[52,-66,66,-60],[74,-50,66,-40],[60,-34,60,-14],[48,-8,30,-18]]);F(A,B,40,-62,62,-12,M);shine([[41,-44],[43,-54,51,-58]],2.6);
 P([[34,-24],[44,-18,60,-24],[60,-15,48,-10],[36,-12,34,-24]]);F('#ffe0f2','#b04a9a',40,-24,50,-10,'#ff9ad4');for(const x of[41,48,55]){E(x,-15,1.8,1.8);f('#fff')}
 E(66,-46,4,2.6);f('rgba(255,140,180,.65)');
 /* eye stalks */for(const[x0,x1,y1,z]of[[60,74,-80,.92],[49,52,-86,1]]){const q=s*(z<1?1.6:-1.4);P([[x0,-58],[x0+1,-70,x1+q,y1+4]],0);L(7*z,O);P([[x0,-58],[x0+1,-70,x1+q,y1+4]],0);L(5*z,'#a8ecd4');eye(x1+q,y1,7*z,7.6*z,'#fff6c8','#ff9a3a');P([[x1+q-7*z,y1-3],[x1+q-2,y1-10*z,x1+q+6*z,y1-6*z]],0);L(2.6,'#2f6a8a');for(const d of[-1,0,1]){P([[x1+q+4*z+d*2,y1-6*z],[x1+q+7*z+d*3,y1-11*z]],0);L(1.3,O)}}
 /* crown */at(58,-61,.14,1,1,()=>{P([[-10,2],[-12,-9],[-6,-4],[0,-14],[6,-4],[12,-9],[10,2],[0,5]]);F('#fff8c8','#b8741c',0,-14,0,4,'#ffce4a');for(const[x,y,c]of[[-12,-10,'#8af0ff'],[0,-15,'#ff8ac0'],[12,-10,'#8af0ff']]){E(x,y,2,2);F('#fff',c,x,y-2,x,y+2)}});
 g.restore();dots(ph,9,60,-14,110,'150,255,220')}
/* ---------- the lion with a mane of storm cloud ---------- */
function lion(t,ph){const s=Math.sin(ph),b=s*1.3,pu=.5+.5*Math.sin(ph*2),A='#fff0d2',M='#d6a878',B='#5a3a58',fu=(p,x0,y0,x1,y1)=>{P(p);F(A,B,x0,y0,x1,y1,M)};
 const puff=(L0,c0,c1,cm)=>{g.beginPath();for(const[x,y,r]of L0){g.moveTo(x+r+1.2,y);g.arc(x,y,r+1.2,0,7)}f(O);for(const[x,y,r]of L0){E(x,y,r,r);const q=g.createLinearGradient(x-r*.4,y-r,x+r*.4,y+r);q.addColorStop(0,c0);q.addColorStop(.55,cm);q.addColorStop(1,c1);g.fillStyle=q;g.fill()}},
  chime=(x,y,l,c)=>{const q=s*2.2;P([[x,y],[x+q*.5,y+l]],0);L(1.4,'#4a3a58');at(x+q*.5,y+l,q*.05,1,1,()=>{P([[-4.4,8],[-4.6,-1,0,-2.6],[4.6,-1,4.4,8]]);F('#fffbe0',c,0,-3,0,8,'#ffdc7a');P([[0,8],[q*.3,16]],0);L(1.2,'#4a3a58');P([[-2.6+q*.3,14],[2.6+q*.3,14],[2.2+q*.3,22],[-2.2+q*.3,22]]);f('#9ae0f0')})};
 /* far legs of stone */for(const x of[-24,27]){fu([[x-8,-40],[x+8,-40],[x+7,-10],[x+13,-3],[x+12,1.6],[x-8,1.6],[x-7,-12]],x-6,-40,x+4,2)}
 g.save();g.translate(0,-b);
 /* tail ends in a small whirlwind with a chime */tube([[-36,-58],[-56,-58,-60,-76],[-62,-92,-52,-98]],6,'#c89a70','rgba(255,250,230,.5)');at(-50,-104,0,1,1,()=>{for(let i=0;i<4;i++){const y=6-i*8,w=5+i*4.4;E(Math.sin(ph+i)*1.6,y,w,w*.36);F('#ffffff','#7ab8d8',0,y-4,0,y+4,'#d4f2fa');P([[-w*.6+Math.sin(ph+i)*1.6,y],[Math.sin(ph+i)*1.6,y+w*.22,w*.7,y-1]],0);L(1.2,'rgba(70,130,170,.6)')}});
 /* body */fu([[-40,-62],[-34,-76,-10,-72],[14,-76,28,-68],[34,-50,24,-40],[4,-34,-18,-38],[-42,-40,-40,-62]],-20,-76,6,-36);shine([[-32,-68],[-18,-73,-2,-70]],2.6);
 /* slate plates along the back with crystals of the canyon */for(const[x,y,r,k]of[[-34,-66,9,-.5],[-23,-72,11,-.25],[-10,-73,11.6,0],[3,-74,11,.15]])at(x,y,k,1,1,()=>{P([[-r*.7,3],[-r*.62,-r*.7],[0,-r*1.35],[r*.66,-r*.6],[r*.7,3]]);F('#e6ecf4','#54608a',-r*.4,-r,r*.4,3,'#9aa8c8');P([[-r*.4,-r*.5],[0,-r*1.1]],0);L(1.8,'rgba(255,255,255,.85)')});
 for(const[x,y]of[[-30,-50],[-20,-46]]){seam([[x-5,y],[x,y+3,x+5,y]],'rgba(90,58,88,.4)')}
 /* near back leg */fu([[-46,-54],[-34,-62,-22,-52],[-18,-38,-24,-28],[-25,-12],[-16,-4],[-17,2],[-40,2],[-39,-10],[-37,-24],[-50,-36,-46,-54]],-44,-58,-22,2);claws(-34,1,4,5);P([[-41,-14],[-23,-14],[-23,-8],[-41,-8]]);F('#cfe4f4','#4a5a90',0,-14,0,-8,'#8aa0d0');
 /* near front leg */fu([[6,-56],[22,-64,36,-50],[35,-36,30,-26],[31,-14],[42,-10,42,-1],[41,2],[15,2],[13,-6,15,-14],[9,-32,6,-56]],10,-58,34,2);claws(20,1,4,5.2);P([[13,-15],[31,-15],[31,-8.6],[13,-8.6]]);F('#cfe4f4','#4a5a90',0,-15,0,-8,'#8aa0d0');for(const x of[17,22,27]){E(x,-11.8,1.5,1.5);f('#fff')}
 /* storm mane, far then near */const k=s*1.2;
 puff([[10,-88-k,13],[22,-104,15],[42,-112+k,15],[60,-104,13],[66,-88,11],[6,-70,12],[16,-54+k,12],[32,-46,11.6],[52,-56,11],[64,-70,10]],'#e4f0fc','#5a6a9c','#a8bcdc');
 puff([[16,-80,14],[28,-98,14],[46,-104,12.4],[14,-64-k*.6,12],[27,-56,12],[42,-54+k*.5,9.6]],'#ffffff','#8296c4','#d4e2f4');
 /* lightning inside the cloud */const z=(p,a)=>{g.globalAlpha=a;P(p,0);L(4.4,'rgba(120,200,255,.8)');P(p,0);L(1.9,'#ffffff');g.globalAlpha=1};z([[12,-92],[20,-86],[16,-80],[26,-74]],.35+.6*pu);z([[56,-112],[50,-104],[58,-102],[54,-94]],.95-.6*pu);G(20,-82,18,'150,215,255',.35*pu);
 /* head */at(49,-79,.05+s*.025,1.32,1.32,()=>{for(const[x,r]of[[-11,-.5],[11,.35]])at(x,-13,r,1,1,()=>{P([[-6,3],[-7,-8,0,-11],[7,-8,6,3]]);F(A,B,0,-11,0,3,M);P([[-3,1],[-3,-5,0,-7],[3,-5,3,1]]);f('#f0a8a0')});
  /* curled stone horns */for(const q of[-1,1])at(q*9,-14,0,q,1,()=>{P([[-3,2],[0,-12,10,-14],[20,-13,19,-3],[16,2,12,-2],[14,-7,9,-7],[5,-5,4,3]]);F('#f4f6fa','#54608a',0,-14,14,2,'#a4b0cc');for(const[x,y]of[[3,-7],[8,-10.6],[14,-10]])seam([[x-1,y-3],[x+2,y+3]],'rgba(50,60,100,.45)')});
  fu([[-15,-6],[-13,-17,0,-17],[14,-17,17,-5],[18,6,10,13],[0,18,-9,13],[-17,6,-15,-6]],-10,-17,8,14);
  P([[-6,3],[-4,-3,4,-3],[13,-3,15,4],[13,12,4,13],[-6,12,-6,3]]);F('#ffffff','#d8b490',2,-3,6,13,'#fff0da');P([[1,-2],[9,-2],[5,3.4]]);F('#8a5a78','#3e2440',5,-2,5,4);P([[5,3.4],[5,7]],0);L(1.4,'#5a3a58');for(const[x,y]of[[-1,6],[-2.6,9],[11,6],[12,9]]){E(x,y,.8,.8);f('#a87c70')}
  for(const x of[-6,10]){G(x,-5,10,'130,220,255',.75);E(x,-5,3.8,4.2);F('#f0ffff','#1a7ac0',x,-9,x,0,'#6ad4f4');E(x+.6,-4.8,1.4,2.9);f('#0c2a4a');E(x-1,-6.8,1.1,1);f('#fff')}P([[-11,-9],[-7,-12.4,-2,-9]],0);L(2.6,'#5a3a58');P([[6,-9],[11,-12.4,15,-9.4]],0);L(2.6,'#5a3a58');
  /* wind sign on the brow */P([[-1,-13],[4,-15.6,6,-12],[5,-9.6,2.4,-11]],0);L(1.8,'#5ac8e8')});
 /* collar rope with chimes */P([[8,-58],[30,-34,58,-54]],0);L(5.4,O);P([[8,-58],[30,-34,58,-54]],0);L(3.4,'#e0584a');chime(19,-49,3,'#c8821c');chime(32,-45,5,'#c8821c');chime(45,-47.6,3,'#c8821c');
 g.restore();
 /* leaves carried by the wind */for(let i=0;i<5;i++){const p=(ph/6.2832+i/5)%1;g.globalAlpha=Math.sin(p*3.14)*.9;at(-66+p*140,-30-i*22+Math.sin(p*9+i)*7,p*9+i,1,1,()=>{P([[0,-4],[4,0,0,4],[-4,0,0,-4]]);f(['#ffd27a','#9ae0f0','#ffb088'][i%3])});g.globalAlpha=1}}
return{bstag:stag,btort:tort,bsnail:snail,blion:lion}})(MK);
{const big=(f,k)=>(t,ph)=>MK.at(0,0,0,k,k,()=>f(t,ph));Object.assign(NMOB,{kstag:big(BOSS4.bstag,1.18),ktort:big(BOSS4.btort,1.18),ksnail:big(BOSS4.bsnail,1.16),klion:big(BOSS4.blion,1.2)});for(const k of['kstag','ktort','ksnail','klion']){GHK.add(k);XHAT[k]=null}
Object.assign(FSM,{kstag:'hard',ktort:'stone',ksnail:'soft'});Object.assign(MCO,{c_kstag:'forest',c_ktort:'sand',c_ksnail:'shroom',c_klion:'canyon'})}
const LK0=MT.length;
MT.push({n:'พญากวางพันราก',lv:30,hp:9000,atk:108,exp:5600,jx:4600,sp:55,ag:1,d:'kstag',dv:'kstag',bk:'kstag',r:40,h:200,bx:6,boss:1,el:'e',sz:'l',rc:'plant',mn:-1,say:'โคมพวกนี้… แขวนไว้ให้คนที่ยังหาทางกลับไม่เจอ',
  dr:[['wood',1],['blue',1],['larmor',.3],['bcape',.35],['lboots',.35],['gbow',.2],['smithc',.1],['c_kstag',.1]],mvp:[['blue',1],['c_kstag',.1],['larmor',.3],['gstaff',.25]]},
 {n:'เฒ่าเต่าแบกโอเอซิส',lv:38,hp:17000,atk:158,exp:11500,jx:9200,sp:38,ag:1,d:'ktort',dv:'ktort',bk:'ktort',r:46,h:146,bx:18,boss:1,el:'w',sz:'l',rc:'brute',mn:-1,say:'ตรงนี้เคยมีคลื่น ข้ายังจำเสียงได้',
  dr:[['blue',1],['orange',1],['bshield',.3],['bring',.12],['fangneck',.15],['smace',.3],['smithc',.15],['c_ktort',.1]],mvp:[['blue',1],['c_ktort',.1],['bshield',.3],['w4mac',.15],['w4swd',.15]]},
 {n:'นางพญาหอยทากปราสาทเห็ด',lv:48,hp:36000,atk:222,exp:23000,jx:18500,sp:42,ag:1,d:'ksnail',dv:'ksnail',bk:'ksnail',r:44,h:168,bx:16,boss:1,el:'e',sz:'l',rc:'insect',mn:-1,say:'ยังมีห้องว่างเสมอ สำหรับคนที่ไม่มีใครถามถึง',
  dr:[['blue',1],['mwbloom',1],['mwhat',.25],['mwcape',.25],['mwboots',.25],['mwshield',.25],['moonneck',.06],['smithc',.25],['c_ksnail',.1]],mvp:[['blue',1],['c_ksnail',.1],['astaff',.2],['featherear',.2],['mwbloom',1]]},
 {n:'ราชสีห์เมฆคำราม',lv:72,hp:155000,atk:368,exp:84000,jx:67000,sp:72,ag:1,cr:10,d:'klion',dv:'klion',bk:'klion',r:42,h:160,bx:30,boss:1,el:'a',sz:'l',rc:'brute',mn:-1,say:'ลมนี้… มาจากข้างนอก',
  dr:[['blue',1],['orange',1],['cg_armor',.15],['cg_cape',.15],['cg_boots',.15],['cg_sword',.1],['cg_bow',.1],['cg_staff',.1],['cg_kat',.1],['smithc',.45],['c_klion',.1]],mvp:[['blue',1],['c_klion',.1],['cg_armor',.25],['cg_dag',.2],['cg_mace',.2]]});
Object.assign(IT,{c_kstag:{n:'การ์ดพญากวางพันราก',k:'card',for:'garment',ic:'card',c:'#8fd060',agi:3,flee:8,hpP:5,w:1,s:5000,d:'เสียบผ้าคลุม: AGI +3, FLEE +8, MaxHP +5%'},
 c_ktort:{n:'การ์ดเฒ่าเต่าแบกโอเอซิส',k:'card',for:'shield',ic:'card',c:'#e0a060',def:8,de_w:15,w:1,s:6000,d:'เสียบโล่: DEF +8, ลดดาเมจธาตุน้ำ 15%'},
 c_ksnail:{n:'การ์ดนางพญาหอยทาก',k:'card',for:'shoes',ic:'card',c:'#ee4a9a',hpP:8,sp:100,w:1,s:8000,d:'เสียบรองเท้า: MaxHP +8%, MaxSP +100'},
 c_klion:{n:'การ์ดราชสีห์เมฆคำราม',k:'card',for:'weapon',ic:'card',c:'#8ab8e8',atkP:6,crit:7,w:1,s:9000,d:'เสียบอาวุธ: ATK +6%, CRIT +7'}});
MAPS.forest.boss={t:LK0,x:1880,y:640,first:120000,re:360000};MAPS.desert.boss={t:LK0+1,x:1820,y:1840,first:120000,re:420000};MAPS.mushwood.boss={t:LK0+2,x:1720,y:760,first:120000,re:480000};MAPS.canyon.boss={t:LK0+3,x:1200,y:520,first:150000,re:600000};
ALBC=null;cardMob=null;
/* the stone that holds the shell shut, and the soldiers from the castle */
const LKST=MT.length;MT.push(Object.assign({},MT[BCORE],{lv:38,hp:2600}));
const LKSO=MT.length;MT.push(Object.assign({},MT[MW0],{n:'ทหารหมวกเห็ด',lv:46,hp:3600,atk:Math.round(MT[MW0].atk*1.1),minion:1,bmin:1,ag:1,dr:[],mvp:null,exp:0,jx:0,mw:0}));
Object.assign(BZK,{root:{s:'l',m:1.6,c:'150,200,90',c2:'60,110,40'},lamp:{s:'c',m:1.5,c:'255,200,90'},flood:{s:'l',m:1.9,c:'110,200,230',c2:'30,110,170'},goo:{s:'c',m:.8,c:'130,240,210',slow:1},spo:{s:'c',m:1.6,c:'240,130,200'},spor:{s:'r',m:1.6,c:'240,130,200'},bolt:{s:'c',m:1.7,c:'150,210,255',c2:'40,80,170'},leap:{s:'c',m:2.3,c:'200,220,250',c2:'60,70,120'},gale:{s:'c',m:2,c:'190,225,240',c2:'60,110,150'}});
Object.assign(TKX,{kstag:['คำรามก้องป่า! ยืนชิดตัวจึงรอด','โกรธแล้ว! โคมร่วงถี่ขึ้น'],ktort:['หดกระดอง! ทำลายแกนหินเรืองข้างตัว','โกรธแล้ว! น้ำล้นสองทาง'],ksnail:['ทหารหมวกเห็ดออกจากปราสาท!','โกรธแล้ว! สปอร์บานเร็วขึ้น'],klion:['พายุหมุน! เดินสวนออกจากกลาง','โกรธแล้ว! ฟ้าผ่าไล่สองคน']});
/* what happens the moment a phase starts */
Object.assign(TKP,{
 kstag(m,p,t){if(p===2)m.bc.b=t+1800;else m.bc.c=t+1200},
 ktort(m,p,t){if(p!==2){m.bc.a=t+1500;return}bossEvent('arm',m.x,m.y,1,14000,m.t,0,0,m.id);const s=R()<.5?-1:1,c=spawnMob(LKST,cl(m.x+s*150,60,WS-60),m.y+40,-2);m.core=c.id;bLater(m,14000,()=>{const c=m.core;m.core=0;if(c&&mobs.has(c))mobs.delete(c)})},
 ksnail(m,p,t){lkSold(m);m.bc.a=t+2500},
 klion(m,p,t){if(p===2)m.bc.b=t+1800;else m.bc.a=t+1200}});
function lkSold(m){let n=0;for(const c of mobs.values())if(c.t===LKSO)n++;if(n)return;for(let i=0;i<3;i++){const a=i*2.09+R();spawnMob(LKSO,cl(m.x+Math.cos(a)*140,60,WS-60),cl(m.y+Math.sin(a)*70,60,WS-60),-2)}}
Object.assign(TKA,{
 kstag(m,t,k,ph,v,pick){const ev=(kd,x,y,r,d,a,L)=>bossEvent(kd,cl(x,50,WS-50),cl(y,50,WS-50),r,d,m.t,a||0,L||0,m.id);
  if(t>m.bc.a){m.bc.a=t+7000*k;const a=bAng(m,v);bTxtAt(m.id,'🌿 รากพุ่ง! หลบเข้าช่องว่าง','#c8f0a0');for(const o of[-.42,0,.42])ev('root',m.x,m.y,30,1500,a+o,460)}
  if(t>m.bc.c){m.bc.c=t+8500*k;for(let i=0;i<(ph>=3?5:3);i++)bLater(m,i*380,()=>{const w=pick();ev('lamp',w.x+(i?(R()-.5)*150:0),w.y+(i?(R()-.5)*70:0),66,1450)})}
  if(ph>=2&&t>m.bc.b){m.bc.b=t+13000*k;m.bc.a=Math.max(m.bc.a,t+3400);ev('quake',m.x,m.y,95,1700,0,300);if(ph>=3)bLater(m,1800,()=>bStag(m,1800))}},
 ktort(m,t,k,ph,v,pick){const ev=(kd,x,y,r,d,a,L)=>bossEvent(kd,cl(x,50,WS-50),cl(y,50,WS-50),r,d,m.t,a||0,L||0,m.id);
  if(m.core&&!mobs.has(m.core)){m.core=0;bossEvent('arm',m.x,m.y,0,0,m.t,0,0,m.id);bStag(m,4000);return}
  if(t>m.bc.a){m.bc.a=t+7500*k;const a=bAng(m,v);bTxtAt(m.id,'🌊 น้ำล้น! ออกด้านข้าง','#a8e8ff');ev('flood',m.x,m.y,62,1600,a,560);if(ph>=3)bLater(m,1300,()=>ev('flood',m.x,m.y,62,1300,a+Math.PI,560))}
  if(t>m.bc.c){m.bc.c=t+9500*k;for(let i=0;i<3;i++){const w=pick();ev('sand',w.x+(i?(R()-.5)*260:0),w.y+(i?(R()-.5)*110:0),76,1500+i*180)}}
  if(ph>=3&&t>m.bc.b){m.bc.b=t+13000*k;m.bc.a=Math.max(m.bc.a,t+4000);ev('stomp',m.x,m.y,165,1700);bLater(m,1800,()=>bStag(m,2200))}},
 ksnail(m,t,k,ph,v,pick){const ev=(kd,x,y,r,d,a,L)=>bossEvent(kd,cl(x,50,WS-50),cl(y,50,WS-50),r,d,m.t,a||0,L||0,m.id);
  if(t>m.bc.a){const z=ph>=3?.72:1;m.bc.a=t+10500*k;bTxtAt(m.id,'🍄 สปอร์บาน! จากในออกนอก','#ffc0e4');ev('spo',m.x,m.y,120,1500*z);bLater(m,1000*z,()=>ev('spor',m.x,m.y,120,1500*z,0,235));bLater(m,2000*z,()=>ev('spor',m.x,m.y,235,1500*z,0,345));if(ph>=2)bLater(m,3600*z,()=>bStag(m,1800))}
  if(t>m.bc.c){m.bc.c=t+9000*k;for(let i=0;i<3;i++){const w=pick();ev('goo',w.x+(i?(R()-.5)*230:0),w.y+(i?(R()-.5)*100:0),72,1300+i*160)}}
  if(ph>=2&&t>m.bc.b){m.bc.b=t+26000;lkSold(m)}},
 klion(m,t,k,ph,v,pick){const ev=(kd,x,y,r,d,a,L)=>bossEvent(kd,cl(x,50,WS-50),cl(y,50,WS-50),r,d,m.t,a||0,L||0,m.id);
  if(t>m.bc.a){m.bc.a=t+8500*k;bTxtAt(m.id,'⚡ ฟ้าผ่าไล่ตาม! ขยับหนีต่อเนื่อง','#c8e4ff');const go=p=>{for(let i=0;i<4;i++)bLater(m,i*430,()=>{const w=pick2(p,pick);ev('bolt',w.x,w.y,64,1050)})};go(v.p);if(ph>=3){const w=pick();if(w.p!==v.p)go(w.p);else bLater(m,2100,()=>go(v.p))}}
  if(t>m.bc.c){m.bc.c=t+12000*k;const w=pick(),x=cl(w.x,60,WS-60),y=cl(w.y,60,WS-60);bTxtAt(m.id,'🦁 กระโจน!','#ffe0b0');ev('leap',x,y,130,1500);m.chg={at:t+1150,x,y,sp:Math.max(700,dist(x,y,m.x,m.y)/.33),stag:0};bLater(m,1560,()=>{m.x=x;m.y=y;m.chg=null;bStag(m,2000)})}
  if(ph>=2&&t>m.bc.b){m.bc.b=t+17000*k;m.bc.a=Math.max(m.bc.a,t+4200);m.bc.c=Math.max(m.bc.c,t+5200);bossEvent('pull',m.x,m.y,0,2800,m.t,0,0,m.id);ev('gale',m.x,m.y,145,2900)}}});
/* how the new blows look and sound */
Object.assign(BFX2,{
 root(v,t,near){for(let u=30;u<v.L;u+=42){const x=v.x+Math.cos(v.a)*u,y=v.y+Math.sin(v.a)*u*.42;bfx.push({k:'spk',x,y,t0:t+u*.7,d:760,c:['#a87a4a','#4a3020']})}VFX('dust',v.x+Math.cos(v.a)*v.L*.6,v.y+Math.sin(v.a)*v.L*.25,0,0,700,{r:70,n:7});sfxAt('hit',v.x,v.y,.8);if(near)shake=Math.max(shake,5)},
 lamp(v,t){VFX('glow',v.x,v.y-14,0,0,700,{r:v.r*1.5,rgb:'255,205,110',a:.8});VFX('motes',v.x,v.y,0,0,1100,{r:v.r,n:14,shape:'spark',rgb:'255,220,130',up:50});VFX('shards',v.x,v.y,0,0,600,{r:v.r,n:8,rgb:'255,230,160',sz:4,grav:1,lift:20});sfxAt('ice',v.x,v.y,.6)},
 flood(v,t,near){bfx.push({k:'trail',x:v.x,y:v.y,a:v.a,L:v.L,t0:t,d:800,c:'150,225,245'});for(let u=80;u<v.L;u+=110)VFX('shards',v.x+Math.cos(v.a)*u,v.y+Math.sin(v.a)*u*.42,0,0,700,{r:60,n:7,rgb:'190,240,255',sz:5,grav:1,lift:34});sfxAt('ice',v.x,v.y,.9);if(near)shake=Math.max(shake,5)},
 goo(v){addFx('ring',v.x,v.y,0,0,600,{r:v.r,c:'#9af0d8'});VFX('motes',v.x,v.y,0,0,1000,{r:v.r,n:14,shape:'spark',rgb:'160,255,225',up:20});sfxAt('ice',v.x,v.y,.4)},
 spo(v){lkSpore(v,v.r)},spor(v){lkSpore(v,v.L)},
 bolt(v,t,near){VFX('lbolt',v.x,v.y,0,0,380,{pal:'elec',h:420});VFX('boom',v.x,v.y-6,0,0,420,{pal:'ice',r:v.r*.8,n:12});sfxAt('zap',v.x,v.y,.9);if(near)shake=Math.max(shake,4)},
 leap(v,t,near){VFX('crack',v.x,v.y,0,0,900,{r:v.r*.7,n:10});VFX('dust',v.x,v.y+6,0,0,900,{r:v.r,n:14});sfxAt('hit',v.x,v.y,1);if(near)shake=Math.max(shake,10)},
 gale(v,t,near){for(let i=0;i<3;i++)addFx('ring',v.x,v.y,0,0,420+i*160,{r:v.r*(.6+i*.25),c:'#e4f4fa'});VFX('motes',v.x,v.y,0,0,900,{r:v.r,n:22,shape:'spark',rgb:'220,240,250',up:90});sfxAt('hit',v.x,v.y,.8);if(near)shake=Math.max(shake,7)}});
function lkSpore(v,r){addFx('ring',v.x,v.y,0,0,650,{r,c:'#ffa8dc'});VFX('motes',v.x,v.y,0,0,1100,{r,n:26,shape:'spark',rgb:'255,180,230',up:30});sfxAt('ice',v.x,v.y,.5)}
/* calm again */
function lkCalm(T,x,y){VFX('motes',x,y-30,0,0,2600,{r:90,n:34,shape:'spark',rgb:'255,240,190',up:70});VFX('glow',x,y-50,0,0,1800,{r:130,rgb:'255,240,200',a:.6});if(me&&dist(me.x,me.y,x,y)<1000)setTimeout(()=>{if(!me)return;bBanner(T.n,'“'+T.say+'”','#fff0c0');logAdd(`<span class="j">${esc(T.n)}: “${esc(T.say)}”</span>`)},900)}
