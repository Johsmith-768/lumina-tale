import re,json,subprocess,sys,os
P='/home/claude/src/proj/';S=P+'src/'
rd=lambda f:open(S+f,encoding='utf8',newline='').read()
def wr(f,t):open(S+f,'w',encoding='utf8',newline='').write(t)
# old art out
t=rd('js/16_hud_dialog_draw.js');i=t.index('const SKN={\nsol:{');j=t.index('\n};\n/* goddess form',i);t=t[:i]+'const SKN={/* sol bmoon neon void dragon seraph: 25w_skins6.js */'+t[j+1:];wr('js/16_hud_dialog_draw.js',t)
t=rd('js/25d_skins3.js');i=t.index('SKN.bmoon=');j=t.index("for(const[nm,id]of[['ราชันย์ศพ'");t='/* ===== v0.9.74 three dark skins: boss drops 1% (MVP 4%). Their looks: 25w_skins6.js ===== */\n'+t[j:];wr('js/25d_skins3.js',t)
# helpers of the knights for everybody
t=rd('js/25p_knight_look.js');a='{const hi=(w,...P)';assert t.count(a)==1;t=t.replace(a,'let KNK=null;/* the tools below, used again in 25w */\n'+a)
a='Object.assign(SKN,{\nknA:';assert t.count(a)==1;t=t.replace(a,'KNK={wing,chest,tass,paul,cape,sun,tab,belt,arm,scales,horn};\n'+a);wr('js/25p_knight_look.js',t)
# the new looks
d=open(P+'handoff/drafts/skins6_draft.js',encoding='utf8').read()
def r(a,b,n=1):
    global d;assert d.count(a)==n,(d.count(a),a[:90]);d=d.replace(a,b)
d=d[d.index('\n')+1:]
r("const GLW=(x,y,r,c,a)=>{if(GFX>0)cGlow(x,y,r,c,a)},","""const GLW=(x,y,r,c,a)=>{if(PQ6)PQ6(x,y,r,c,a);else if(GFX>0)cGlow(x,y,r,c,a)},""")
r("N6={};","N6={};\nlet VS6=0;")
head='''/* ===== v0.99662 six old skins drawn anew (owner 1 Jan 2027; draft handoff/drafts/skins6_draft.js): sol bmoon neon void dragon seraph. Same items, drops and letters as before, only the look.
   Hair and face show and any show hat can be worn (h:1). What stands behind (sun, moon, rings, black star, wings) steps aside for real wings (wing()). Tools of 25p come through KNK.
   Parts that do not bend are painted once for a scale and put down as pictures (p6); their lights stay live. ===== */
{const{wing,chest,tass,paul,cape,sun,tab,belt,arm,scales,horn}=KNK;
let PQ6=null;const PM6=new Map(),p6=(n,x,y,w,h,fn)=>{if(!V2||SHM)return fn();const M=g.getTransform(),S=Math.min(7,Math.ceil(Math.hypot(M.a,M.b)*5)/4),cpu=isCpu(g),k=n+S+cpu;let e=PM6.get(k);
 if(e){PM6.delete(k);PM6.set(k,e)}else{const W=Math.ceil(w*S),H=Math.ceil(h*S);let c;if(cpu)c=rcv(W,H);else{c=document.createElement('canvas');c.width=W;c.height=H}const og=g,L=[],q0=PQ6;g=c.getContext('2d');g.setTransform(S,0,0,S,-x*S,-y*S);g.lineCap=g.lineJoin='round';PQ6=(a,b,r,co,al)=>{const m=g.getTransform();L.push([(m.a*a+m.c*b+m.e)/S+x,(m.b*a+m.d*b+m.f)/S+y,r*Math.hypot(m.a,m.b)/S,co,al])};try{fn()}finally{g=og;PQ6=q0}if(PM6.size>=30)PM6.delete(PM6.keys().next().value);PM6.set(k,e={c,L})}
 g.drawImage(e.c,x,y,e.c.width/S,e.c.height/S);for(const l of e.L)GLW(...l)};
'''
# --- what is kept as a picture
r("rot(0,-43,Math.sin(t/2600)*.05,()=>{for(let i=0;i<16","rot(0,-43,Math.sin(t/2600)*.05,()=>p6('solb',-43,-43,86,86,()=>{for(let i=0;i<16")
r("g.arc(0,0,16.4,0,7);g.stroke()})}\n cape(t,'#b01c2c'","g.arc(0,0,16.4,0,7);g.stroke()}))}\n cape(t,'#b01c2c'")
r("GLW(-1,-46,46,'255,40,64',.5);rot(-1,-46,0,()=>{const R=25;","GLW(-1,-46,46,'255,40,64',.5);rot(-1,-46,0,()=>p6('moonb',-27,-27,54,54,()=>{const R=25;")
r("g.ellipse(x,y,w,2,0,0,7);g.fill()}})})}","g.ellipse(x,y,w,2,0,0,7);g.fill()}})}))}")
r("rot(0,-42,t/5200,()=>{for(const[a,b,r,w,c,rgb]of","rot(0,-42,t/5200,()=>p6('neob',-32,-32,64,64,()=>{for(const[a,b,r,w,c,rgb]of")
r("g.arc(0,0,r,a,b);g.stroke()}}});rot(0,-42,-t/3600,()=>{","g.arc(0,0,r,a,b);g.stroke()}}}));rot(0,-42,-t/3600,()=>p6('neoc',-25,-25,50,50,()=>{")
r("g.fillRect(-.35,-22.6,.7,i%5?1.6:3)})});","g.fillRect(-.35,-22.6,.7,i%5?1.6:3)})}));")
r("rot(0,-46,-.36,()=>{const ring=","rot(0,-46,-.36,()=>{p6('voib',-36,-24,72,48,()=>{const ring=")
r("ring(0,3.14);\n","ring(0,3.14)});\n")
r("g.rotate(f-.04);const W=()=>","g.rotate(f-.04);p6('drab',-3,-37,42,50,()=>{const W=()=>")
r("horn(17,-26,-.1,8,1.8,'#fff0cc','#b07a30');g.restore()}}","horn(17,-26,-.1,8,1.8,'#fff0cc','#b07a30')});g.restore()}}")
r("for(const[y,a0,n,L,da,c]of[[-27,1.72","for(const[q6,y,a0,n,L,da,c]of[[0,-27,1.72");r("[-31,1.0,6,31","[1,-31,1.0,6,31");r("[-33,.34,5,32","[2,-33,.34,5,32")
r("g.scale(k,1);for(let i=n-1;i>=0;i--)rot(1.4,0,a0+i*da+f,()=>fea(L-i*i*.55-(i===0?2:0),3.1,0,c));g.restore()}}","g.scale(k,1);g.rotate(f);p6('serb'+q6,-9,-36,46,58,()=>{for(let i=n-1;i>=0;i--)rot(1.4,0,a0+i*da,()=>fea(L-i*i*.55-(i===0?2:0),3.1,0,c))});g.restore()}}")
r("rot(0,-47,0,()=>{for(let i=0;i<12;i++)rot(0,0,i*.5236+t/9000,()=>{","rot(0,-47,t/9000,()=>p6('serh',-28,-28,56,56,()=>{for(let i=0;i<12;i++)rot(0,0,i*.5236,()=>{")
r("g.arc(0,0,17,0,7);g.stroke()}});\n cape(t,'#fffaf0'","g.arc(0,0,17,0,7);g.stroke()}}));\n cape(t,'#fffaf0'")
# chests with shoulders
r("chest('#f6c24a','#a8701c','#fff2b8');\n for(const k","p6('solt',-26,-47,52,33,()=>{chest('#f6c24a','#a8701c','#fff2b8');\n for(const k");r("jewel(k*10.6,-32.8,1.3,1.7,'#ff4a2c','255,90,40','#fff0b0')}},\nhead","jewel(k*10.6,-32.8,1.3,1.7,'#ff4a2c','255,90,40','#fff0b0')}})},\nhead")
r("chest('#34303e','#121018','#e0293f');","p6('moot',-22,-41,44,29,()=>{chest('#34303e','#121018','#e0293f');");r("nC('#ffd35a',0,.2,1.2)})},\nhead","nC('#ffd35a',0,.2,1.2)})})},\nhead")
r("chest('#4a2e96','#1a0e3c','#e4dcff');jewel","p6('voit',-26,-47,52,33,()=>{chest('#4a2e96','#1a0e3c','#e4dcff');jewel");r("paul(k,'#4a2e96','#e4dcff',6.8,3,-31)}},\nhead","paul(k,'#4a2e96','#e4dcff',6.8,3,-31)}})},\nhead")
r("chest('#f4bc44','#9a5a18','#fff2b8');vClip","p6('drat',-28,-47,56,33,()=>{chest('#f4bc44','#9a5a18','#fff2b8');vClip");r("const p=.7+.3*Math.sin(t/200);nC('#c8801e'","const p=.85;nC('#c8801e'");r("nC('#ff5a2c',k*11,-32.6,1.5)}},\nhead","nC('#ff5a2c',k*11,-32.6,1.5)}})},\nhead")
r("chest('#fffdf6','#d4c49a','#f0bc50');for","p6('sert',-26,-47,52,33,()=>{chest('#fffdf6','#d4c49a','#f0bc50');for");r("jewel(k*10.6,-32.6,1.1,1.5,'#5acbff','100,210,255','#fff0b8')}},\nhead","jewel(k*10.6,-32.6,1.1,1.5,'#5acbff','100,210,255','#fff0b8')}})},\nhead")
# helmets
r("head(t){for(const[a,l,w]of[[-1.02,8,2]","head(t){p6('solh',-25,-76,50,43,()=>{for(const[a,l,w]of[[-1.02,8,2]");r("const q=Math.sin(t/260+a*5)*.5;nP(-w*.7","const q=Math.sin(a*5)*.5;nP(-w*.7");r("nC('#ff5a34',k*12.8,-43,1.1)}},","nC('#ff5a34',k*12.8,-43,1.1)}})},")
r("head(t){/* neck guard */","head(t){p6('mooh',-23,-73,46,47,()=>{/* neck guard */");r("jS('rgba(255,255,255,.3)',.6,-7,-34.4,[-5.4,-32])},","jS('rgba(255,255,255,.3)',.6,-7,-34.4,[-5.4,-32])})},")
r("head(t){const p=.75+.25*Math.sin(t/260);/* head band and ear units with fins */","head(t){p6('neoh',-22,-68,44,34,()=>{const p=.9;/* head band and ear units with fins */");r("GLW(k*12.6,-42.6,8,k<0?'255,60,192':'56,236,255',.5*p)}\n","GLW(k*12.6,-42.6,8,k<0?'255,60,192':'56,236,255',.5*p)}});\n")
r("const b=Math.sin(t/520)*1.1;for(const[a,l,w]of[[-.92","const b=Math.sin(t/520)*1.1;g.save();g.translate(0,b);p6('voic',-30,-80,60,44,()=>{for(const[a,l,w]of[[-.92");r("const y=-15.4+b*(1-Math.abs(a)*.5);","const y=-15.4;");r("GLW(0,y-l*.4,6,'190,120,255',.32)});\n jS('#3a2272',3,","GLW(0,y-l*.4,6,'190,120,255',.32)})});g.restore();\n jS('#3a2272',3,")
r("head(t){const p=.75+.25*Math.sin(t/260);/* back spikes */","head(t){p6('drah',-30,-76,60,45,()=>{const p=.9;/* back spikes */");r("[x+1.3,-49.4+Math.abs(x-.4)*.26])},","[x+1.3,-49.4+Math.abs(x-.4)*.26])})},")
r("head(t){/* wings at the temples */","head(t){p6('serq',-26,-68,52,34,()=>{/* wings at the temples */");r("const f=Math.sin(t/560)*.06;g.save();g.translate(k*10.6","const f=0;g.save();g.translate(k*10.6");r("jewel(.4,-49.8,1.7,2.5,'#5acbff','100,210,255','#fff0b8')},","jewel(.4,-49.8,1.7,2.5,'#5acbff','100,210,255','#fff0b8')})},")
d=d.replace("\nlet VS6=0;","")
i=d.index("for(const k in N6){")
d=d[:i]+"for(const[k,n]of[['sol','ราชันสุริยะ'],['bmoon','โชกุนจันทร์เลือด'],['neon','ไซเบอร์นีออน'],['void','จักรพรรดิดาราอเวจี'],['dragon','มังกรทองคำ'],['seraph','เทวทูตทองคำ']]){const d=N6[k],h=d.head;d.h=1;d.n=n;d.head=t=>{if(!jHat(t))h(t);d.arm()};SKN[k]=d}}\n"
wr('js/25w_skins6.js',head+d)
o=rd('order.txt')
if '25w_' not in o:wr('order.txt',o.replace('js/25v_robot_suits.js\n','js/25v_robot_suits.js\njs/25w_skins6.js\n'))
# words of the items
T=rd('data/items.json');EN=json.load(open(P+'i18n/en.json',encoding='utf8'));C=' (เปลี่ยนหน้าตาอย่างเดียว ไม่มีสเตตัส) · '
for a,b,c in[
('สกินเกราะทอง'+C+'หมวกมงกุฎรัศมี ผ้าคลุมแดง วงรัศมีหมุนด้านหลัง','สกินเกราะแดงทอง'+C+'มงกุฎเปลวไฟ ผ้าคลุมลายตะวัน สุริยุปราคาด้านหลัง ใส่หมวกโชว์ได้','Crimson and gold armor skin (looks only, no stats) · flame crown, sun-patterned cape, an eclipse behind you, show hats fit'),
('สกินซามูไรดำแดง'+C+'จันทร์เลือดหลังศีรษะ หน้ากากตาแดง ผ้าพันคอปลิว','สกินซามูไรดำแดง'+C+'หมวกเขาจันทร์เสี้ยว หน้ากากครึ่งหน้า ผ้าพันคอปลิว จันทร์เลือดด้านหลัง ใส่หมวกโชว์ได้','Black-and-red samurai skin (looks only, no stats) · crescent-horned helm, half mask, flowing scarf, a blood moon behind you, show hats fit'),
('สกินเกราะไซไฟ'+C+'กระบังหน้าแสงสแกน ไอพ่นคู่ วงโฮโลแกรม','สกินเกราะไซไฟ'+C+'แว่นกระจกใส หูฟังมีครีบ ใบมีดแสง วงโฮโลแกรมด้านหลัง ใส่หมวกโชว์ได้','Sci-fi armor skin (looks only, no stats) · glass visor, finned headset, blades of light, a hologram ring behind you, show hats fit'),
('สกินจักรพรรดิแห่งดวงดาว'+C+'ผ้าคลุมทางช้างเผือก มงกุฎคริสตัลลอย ดาวเคราะห์โคจร','สกินจักรพรรดิแห่งดวงดาว'+C+'มงกุฎคริสตัลลอย ชุดลายดวงดาว ดาวดำมีวงแหวนและดาวเคราะห์โคจรด้านหลัง ใส่หมวกโชว์ได้','Star emperor skin (looks only, no stats) · floating crystal crown, robe of stars, a ringed black star with planets behind you, show hats fit'),
('สกินเกราะทอง'+C+'หมวกหัวมังกร ปีกมังกร ไฟลุกรอบเท้า','สกินเกราะแดงทอง'+C+'หมวกหัวมังกร เกราะเกล็ด ปีกมังกรคู่ หางปลายไฟ ใส่หมวกโชว์ได้','Crimson and gold armor skin (looks only, no stats) · dragon-head helm, scale armor, a pair of dragon wings, a tail tipped with fire, show hats fit'),
('สกินเกราะทอง'+C+'ปีกดาบทอง 6 เล่ม วงแหวนแสง','สกินเกราะขาวทอง'+C+'ปีกขนนก 6 ข้าง วงแหวนแสง อัญมณีฟ้า ใส่หมวกโชว์ได้','White and gold armor skin (looks only, no stats) · six feathered wings, a halo, sky-blue jewels, show hats fit')]:
    assert T.count(a)==1,a;k=[k for k in EN if k.startswith(a)][0];tail=k[len(a):];T=T.replace(a,b);EN[b+tail]=c+' · '+EN[k].rsplit(' · ',1)[1];del EN[k]
wr('data/items.json',T)
# version and news
t=rd('js/39_start_news.js').replace("VER='0.99661'","VER='0.99662'");m=re.search(r'NEWSN=(\d+)',t);t=t.replace(m[0],f'NEWSN={int(m[1])+1}',1)
i=t.index('const NEWS=[');j=t.index('];',i);nw='สกินเก่า 6 ชุดวาดใหม่หมด: ราชันสุริยะ โชกุนจันทร์เลือด ไซเบอร์นีออน จักรพรรดิดาราอเวจี มังกรทองคำ เทวทูตทองคำ · เห็นหน้าและทรงผม ใส่หมวกโชว์กับปีกได้ · ใครมีอยู่แล้วได้ของใหม่เลย'
t=t[:j]+f",'{nw}'"+t[j:];wr('js/39_start_news.js',t);EN[nw]='Six older skins redrawn from scratch: Sun Sovereign, Blood Moon Shogun, Cyber Neon, Void Star Emperor, Golden Dragon, Golden Seraph · your face and hair show, and show hats and wings can be worn with them · if you own one you already have the new look'
json.dump(EN,open(P+'i18n/en.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
subprocess.run([sys.executable,P+'tools/build.py'],check=True)
