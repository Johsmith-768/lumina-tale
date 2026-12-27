"""v0.9.9955 first minutes after opening: poses and monsters made at the character list (38zz_prewarm.js)."""
def ed(p,S):
    s=open(p).read()
    for a,b in S:
        assert s.count(a)==1,(p,s.count(a),a[:90]);s=s.replace(a,b)
    open(p,'w').write(s)
s=open('src/order.txt').read();assert 'zz_prewarm' not in s;open('src/order.txt','w').write(s.replace('js/38zy_round_map.js','js/38zy_round_map.js\njs/38zz_prewarm.js'))
p='src/js/27_flight_frame.js';s=open(p).read()
i=s.index("drawPlayer({c:me.c,f:me.f,wk:me.wk")+len("drawPlayer(");d=0;k=i
while True:
    ch=s[k]
    if ch in'{(['and 1:d+=1
    if ch in'})]':d-=1
    k+=1
    if d==0:break
lit=s[i:k];assert lit.startswith('{c:me.c') and lit.endswith('x:me.x}'),lit[-60:]
s=s[:i]+"meO(t)"+s[k:]
a="function draw0(){";assert s.count(a)==1
s=s.replace(a,"/* what the drawing of a character needs to know about me (also used to make my pictures ahead: 38zz) */\nfunction meO(t){const D=der(me);return"+lit+"}\n"+a);open(p,'w').write(s)
ed('src/js/38zz_prewarm.js',[("T0=5e6,A0=3240*1500+800","T0=Math.floor(now()/3240)*3240,A0=T0+800")])
ed('src/js/27_flight_frame.js',[("try{bWarmTick();","try{if(ENT.on)pwWork(18);bWarmTick();")])
ed('src/js/12_net.js',[("if(d>(MAP&&MAP.peak&&!PKM.O?1400:800)||(d>200","if(d>(PW.q.length?1800:MAP&&MAP.peak&&!PKM.O?1400:800)||(!PW.q.length&&d>200"),("setTimeout(()=>{if(ENT.on&&ENT.t0===k)entEnd()},1600)","setTimeout(()=>{if(ENT.on&&ENT.t0===k)entEnd()},2200)"),("function entEnd(){ENT.on=0;","function entEnd(){ENT.on=0;PW.q.length=0;")])
ed('src/js/38zz_prewarm.js',[("T0=Math.floor(now()/3240)*3240,","T0=Math.max(1,Math.floor(now()/3240))*3240/* never 0: a time of 0 means 'never hit' */,"),("A0+(i+.5)*30);for","A0+i*30+(i>14?6:15));for"),("pwWork(12)},55)","pwWork(15)},42)")])
