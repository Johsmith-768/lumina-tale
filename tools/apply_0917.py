"""v0.9.17: New Year 2027 — login calendar (20 Dec – 7 Jan, 14 claims, one per day), firework wings (ev 'wn' → WNG.fwk),
title "ผู้ต้อนรับปี 2027" (achievement ny27 at 5 claims), firecrackers (pushFx 'nyfw' → nyBurst for everyone around),
EXP x2 ticket (me.xpbU, real time), one-time mail about the v0.9.15 EXP curve with 2 tickets + 1 smith crystal."""
import sys,os
D=os.path.dirname(os.path.abspath(__file__))
P=sys.argv[1] if len(sys.argv)>1 else os.path.join(D,'..','index.html')
s=open(P).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:100],s.count(a));s=s.replace(a,b)
JS=open(os.path.join(D,'v0917.js')).read()
rep("function mailAdd(m){",JS+"\nfunction mailAdd(m){")
assert s.find('const EVS')<s.find('const NYR=')
rep("const WFP={seraph:[150,330,.42,.3],","const WFP={fwk:[150,330,.4,.28],seraph:[150,330,.42,.3],")
rep("function mailBar(force){if(!me)return;","function mailBar(force){if(!me)return;try{nyBar()}catch(e){}")
rep("function playFx(e,o){let[,k,x1,y1,x2,y2,dmg,c]=e;","function playFx(e,o){let[,k,x1,y1,x2,y2,dmg,c]=e;if(k==='nyfw'){nyBurst(x1,y1,dmg);return}")
rep("const D=der(me);me.potCd=now()+350;if(id==='uegg'){uEgg(x);return}","const D=der(me);me.potCd=now()+350;if(id==='uegg'){uEgg(x);return}if(id==='nyfw'||id==='nyexp'){nyUse(x,id);return}")
rep("function gainExp(v,jv){{const k=gmExpK();","function gainExp(v,jv){if(me&&me.xpbU>Date.now()){v*=2;jv=(jv||0)*2}{const k=gmExpK();")
rep("else if(d.ttl!==undefined){","else if(d.nyc!==undefined){nyClaim()}else if(d.ttl!==undefined){")
rep("else if(a==='mail'){mlSel='';mailUI()}","else if(a==='mail'){mlSel='';mailUI()}else if(a==='ny')nyUI();")
rep('<button data-act="friend">เพื่อน</button>','<button data-act="ny">🎆 ปฏิทินปีใหม่</button><button data-act="friend">เพื่อน</button>')
rep("const ACHM=Object.fromEntries(ACH.map(a=>[a[0],a]));","ACH.push(['ny27','ผู้ต้อนรับปี 2027','ปฏิทินปีใหม่ 2027 ครบ 5 วัน',p=>[(p.cn&&p.cn.nyd)|0,5]]);\nconst ACHM=Object.fromEntries(ACH.map(a=>[a[0],a]));")
# save + load
rep("ml:Array.isArray(me.ml)?me.ml.slice(-50):[],","ml:Array.isArray(me.ml)?me.ml.slice(-50):[],nyc:me.nyc||null,xpbU:+me.xpbU||0,")
rep("s.ttl=typeof s.ttl==='string'?s.ttl:'';","s.ttl=typeof s.ttl==='string'?s.ttl:'';s.nyc=s.nyc&&typeof s.nyc==='object'?{y:s.nyc.y|0,n:cl(s.nyc.n|0,0,14),d:String(s.nyc.d||'').slice(0,10)}:null;s.xpbU=Math.min(+s.xpbU||0,Date.now()+864e5);")
# icons
rep("function xmIcon(k,t){t=t||0;g.save();g.lineJoin='round';g.lineCap='round';\n if(k==='sock')",
"""function xmIcon(k,t){t=t||0;g.save();g.lineJoin='round';g.lineCap='round';
 if(k==='nyfw'){g.translate(24,26);g.rotate(-.5);cP(-7,-15,14,30,3);hS('#e5484d',-7,-15,7,15,1.4);g.fillStyle='#ffd84a';g.fillRect(-7,-9,14,3);g.fillRect(-7,6,14,3);
  g.strokeStyle='#6a4a2a';g.lineWidth=2;g.beginPath();g.moveTo(0,-15);g.quadraticCurveTo(4,-20,2,-24);g.stroke();spark(2,-25,4,'#ffd84a')}
 else if(k==='nyxp'){g.translate(24,24);g.rotate(-.12);cP(-18,-11,36,22,4);hS('#ffd36a',-18,-11,18,11,1.4);g.fillStyle='#7a4a00';g.font='bold 15px sans-serif';g.textAlign='center';g.fillText('x2',0,5);spark(13,-8,3,'#fff6c0')}
 else if(k==='sock')""")
rep("const VER='0.9.16',NEWSD='10 ธ.ค.',NEWSN=5;","const VER='0.9.17',NEWSD='10 ธ.ค.',NEWSN=6;")
i=s.find("const NEWS=[");j=s.find("];",i)
s=s[:j]+",'🎆 ปฏิทินปีใหม่ 2027 (20 ธ.ค. – 7 ม.ค.): ล็อกอินครบ 14 วันได้ปีกพลุปีใหม่ · วันที่ 5 ได้ฉายา ผู้ต้อนรับปี 2027 · ประทัดจุดพลุ · บัตร EXP x2'"+s[j:]
open(P,'w').write(s)
print('ok v0.9.17')
