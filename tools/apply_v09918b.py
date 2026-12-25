import sys
sys.path.insert(0,'tools')
from srcpatch import rep,done
rep("if(me.z<TR.z){trCancel('เงินไม่พอ');return}","if(me.z<TR.z){trCancel('เงินไม่พอ');return}if(JSON.stringify(trOffer())!==JSON.stringify(TR.lockO||[])){trCancel('ของในข้อเสนอเปลี่ยนไป ยกเลิกการแลก');return}")
rep("GMS=gmClean(v);gmApply()},()=>{})","GMS=gmClean(v);gmWatch.rdy=1;gmApply()},()=>{})")
rep("if(!BAN.rdy)return;","if(!BAN.rdy||!gmWatch.rdy)return;")
rep("if(g.lv1>=60&&g.t-g.f<H24)","if(g.lv1>=60&&g.f>f0+3*H24&&g.t-g.f<3*H24)")
rep("const growBad=g=>{","const growBad=(g,f0)=>{")
rep("const L=[];for(const u in v||{})for(const f in v[u])L.push(Object.assign({u,w:growBad(v[u][f])},v[u][f]));","const L=[];for(const u in v||{})for(const f in v[u])L.push(Object.assign({u},v[u][f]));const f0=Math.min(...L.map(g=>g.f));for(const g of L)g.w=growBad(g,f0);")
done()
