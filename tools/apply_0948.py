import sys
P=sys.argv[1] if len(sys.argv)>1 else 'index.html'
s=open(P).read()
def rep(a,b,n=1):
    global s;c=s.count(a);assert c==n,(a[:70],c);s=s.replace(a,b)
# 1) combo could hang forever if the pending target vanished (killed by someone else) or a cast never resolved
rep(" CMB={i,k:0,tw:0,nx:0,at0:me.at||0,st:C.s.map(()=>0)};cbHud()}"," CMB={i,k:0,tw:0,nx:0,t0:now(),at0:me.at||0,st:C.s.map(()=>0)};cbHud()}")
rep(" if(me.cast||me.pend||t<me.acd||t<CMB.nx)return;"," if(t-CMB.t0>25000){cbStop('');return}if(me.pend&&!(me.at&&mobs.has(me.at))){me.pend='';cbStop('คอมโบหยุด: เป้าหมายล้มแล้ว');return}\n if(me.cast||me.pend||t<me.acd||t<CMB.nx)return;")
# 2) quest credit for breaking Astra's reactor core even when another player landed the last hit
rep("function onKill(id,t,x,y,ps,mvp,ex){ex=!!ex;if(seenK.has(id))return;seenK.add(id);const T=Number.isInteger(t)?MT[t]:null;if(!T)return;","function onKill(id,t,x,y,ps,mvp,ex){ex=!!ex;if(seenK.has(id))return;seenK.add(id);const T=Number.isInteger(t)?MT[t]:null;if(!T)return;if(t===RB0+5&&me&&me.fq&&me.fq.s===6&&!me.fq.core&&MAP&&MAP.id==='mfactory'&&dist(me.x,me.y,x,y)<900){me.fq.core=1;toast('⚙️ แกนปฏิกรณ์แตก! ปราบอัสตราได้แล้ว')}")
# 3) long-press alt action only when released on the same slot (not when the drag is abandoned elsewhere)
rep("if((!o||o===lp.el)&&isBA(me.hot[k])){","if(o===lp.el&&isBA(me.hot[k])){")
rep("const VER='0.9.47',NEWSD='12 ธ.ค.',NEWSN=34;","const VER='0.9.48',NEWSD='12 ธ.ค.',NEWSN=34;")
open(P,'w').write(s);print('ok')
