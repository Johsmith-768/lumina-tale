"""v0.9.9950 names over/under characters, monsters, NPCs and damage numbers follow the size setting: small = as before, medium +20 %, large +40 %."""
def ed(p,S):
    s=open(p).read()
    for a,b,*n in S:
        assert s.count(a)==(n[0] if n else 1),(p,s.count(a),a[:80]);s=s.replace(a,b)
    open(p,'w').write(s)
ed('src/js/20_dragon_wings_rainbow.js',[
("const LBC=new Map();let LBCN=0;","/* v0.9.9950 size of the texts in the world (names, damage): 1 / 1.2 / 1.4 with the size setting (uzSet) */\nlet TXK=1.2;const LBC=new Map();let LBCN=0;"),
("function label(s,x,y,c,sz){sz=sz||12;","function label(s,x,y,c,sz){sz=(sz||12)*TXK;"),
("M=g.getTransform(),ks=Math.min(4,Math.ceil(Math.hypot(M.a,M.b)*(g===main?DPS/DPR:1)*2-.02)/2||1);\n if(window.__lblOff","M=g.getTransform(),ks=Math.min(4,Math.ceil(Math.hypot(M.a,M.b)*TXK*(g===main?DPS/DPR:1)*2-.02)/2||1);\n if(window.__lblOff"),
("g.drawImage(e.c,n.x-e.w/2,n.y+7,e.w,e.h)}","g.drawImage(e.c,n.x-e.w*TXK/2,n.y+7,e.w*TXK,e.h*TXK)}"),
("m.rx,top-19)","m.rx,top-19*TXK)",2)])
ed('src/js/21_tower_daily_gm.js',[
("label(o.name,x,y+18+NPY,","const TY=TXK-1;label(o.name,x,y+18+NPY+TY*12,"),
("g.fillRect(x-19,y+22+NPY,38,5);","g.fillRect(x-19,y+22+NPY+TY*14,38,5);"),
("g.fillRect(x-18,y+23+NPY,36*hp,3);","g.fillRect(x-18,y+23+NPY+TY*14,36*hp,3);"),
("x,y+39+NPY,'#ffd54a',10.5)","x,y+39+NPY+TY*24,'#ffd54a',10.5)")])
ed('src/js/38zj_guild_art.js',[
("const w=label(G.n,x,y+41,'#bfffd0',11),q=Math.max(2,Math.ceil(DPS*Z*2)/2);","const K=TXK,yb=y+41+(K-1)*(o.ttl?38:24),yc=yb-12.4*K,w=label(G.n,x,yb,'#bfffd0',11),q=Math.max(2,Math.ceil(DPS*Z*K*2)/2);"),
("x-w/2-19,y+28.6,15,16.5)","x-w/2-4-15*K,yc,15*K,16.5*K)"),("x+w/2+2.5,y+28.6,17,17)","x+w/2+2.5,yc,17*K,17*K)")])
ed('src/js/32_input_pets_vending.js',[("label(nm,x,y+15,'#ffd9ea',9.5)","label(nm,x,y+15+(TXK-1)*9,'#ffd9ea',9.5)")])
ed('src/js/32c_petol.js',[("label(nm,x,y+15,'#ffd9ea',9.5)","label(nm,x,y+15+(TXK-1)*9,'#ffd9ea',9.5)")])
ed('src/js/27_flight_frame.js',[
("it.x,it.y+12,","it.x,it.y+12+(TXK-1)*9,"),
("const r=17*s,cy=y-6*s;","const r=17*s*TXK,cy=y-6*s*TXK;"),
("numPut(n.s,n.c,Math.round(17*n.big),4,","numPut(n.s,n.c,Math.round(17*n.big*TXK),4,"),
("numPut(n.tag,n.tc,11,3,xx,y-17*Math.min(1.3,s)","numPut(n.tag,n.tc,Math.round(11*TXK),3,xx,y-17*TXK*Math.min(1.3,s)")])
ed('src/js/07_audio_ui.js',[
("(n.big>1.15?27:22);if(n.offT>90){n.offT=Math.min(n.offT,112);","(n.big>1.15?27:22)*TXK;if(n.offT>90*TXK){n.offT=Math.min(n.offT,112*TXK);"),
("y-104","y-104-(TXK-1)*22",2)])
ed('src/js/38zu_feel.js',[("function uzSet(i){FEEL.uz=i;UZ=UZS[i];","function uzSet(i){FEEL.uz=i;UZ=UZS[i];TXK=[1,1.2,1.4][i];")])
