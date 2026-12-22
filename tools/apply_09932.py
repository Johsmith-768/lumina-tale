# v0.9.932 อสนีกาฬ hunter + golden guardian rescue. New file src/js/38d_asani.js (written directly), items group asani, hooks below.
import os,sys
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');sys.path.insert(0,R+'/tools')
from srcpatch import rep,done
rep("const VER='0.9.931',NEWSD='22 ธ.ค.',NEWSN=85;","const VER='0.9.932',NEWSD='22 ธ.ค.',NEWSN=86;")
rep("'ข้อความโหมดเล่นคนเดียว/ออนไลน์อ่านง่ายขึ้น'];","'ข้อความโหมดเล่นคนเดียว/ออนไลน์อ่านง่ายขึ้น','⚡ อสนีกาฬ นักล่าแห่งพายุ (Lv50+): ถ้าคุณแข็งแกร่งเกินไป มันจะออกล่าคุณ 3 นาที หนีเข้าเมือง รอดให้ครบ หรือล้มมันให้ได้… และบางที อาจมีใครบางคนมาช่วย'];")
# host AI / counting skip
rep("for(const m of mobs.values()){const T0=MT[m.t];if(T0.wb||T0.xm)continue;","for(const m of mobs.values()){if(m.ah)continue;const T0=MT[m.t];if(T0.wb||T0.xm)continue;")
rep("for(const m of mobs.values()){const T=MT[m.t];if(T.un)uTick(m,T,t,dt,pl);","for(const m of mobs.values()){if(m.ah)continue;const T=MT[m.t];if(T.un)uTick(m,T,t,dt,pl);")
rep("function hostHit(id,dmg,by,prov,st,sd){const m=mobs.get(id);if(!m)return;","function hostHit(id,dmg,by,prov,st,sd){const m=mobs.get(id);if(!m)return;if(m.ah){ahHit(m,dmg);return}")
rep("if(m.pv){pvHit(m,dmg);return}dmg=bHitMod(","if(m.pv){pvHit(m,dmg);return}if(m.ah){ahHit(m,dmg);return}dmg=bHitMod(")
# net
rep("o.m=[...mobs.values()].map(m=>","o.m=[...mobs.values()].filter(m=>!m.ah).map(m=>")
rep("for(const[id,m]of[...mobs])if(!ids.has(id)){deadPos.set","for(const[id,m]of[...mobs])if(!ids.has(id)&&!m.ah){deadPos.set")
rep("for(const m of mobs.values()){if(m.pv)continue;m.x=m.rx;","for(const m of mobs.values()){if(m.pv||m.ah)continue;m.x=m.rx;")
# tick, speed, draw, kills, save
rep("bfgRegen(D,dt);petSkTick(D);if(MAP.peak)pkClamp();","bfgRegen(D,dt);petSkTick(D);if(MAP.peak)pkClamp();try{ahTick(dt)}catch(e){}")
rep("*(me.slowU>t?.55:1));me.x+=dx/dd*s;","*(me.slowU>t?.55:1)*(me.ahSpd>t?1.4:1)*(me.ahShk>t?.8:1));me.x+=dx/dd*s;")
rep("pfm(2);tpOver(t,vis);ambOver(t);if(MAP.peak)pkOver(t);","pfm(2);tpOver(t,vis);ambOver(t);if(MAP.peak)pkOver(t);try{ahOver(t)}catch(e){}")
rep("if(me&&Array.isArray(ps)&&ps.includes(my6())){questKill(t);","if(me&&Array.isArray(ps)&&ps.includes(my6())){try{ahKill(T)}catch(e){}questKill(t);")
rep("jbs:me.jbs||[],","jbs:me.jbs||[],ah:me.ah&&typeof me.ah==='object'?{cd:+me.ah.cd||0,gd:String(me.ah.gd||'').slice(0,20),k:me.ah.k|0,e:me.ah.e|0,c:me.ah.c|0}:{},")
done()
