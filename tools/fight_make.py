"""v0.99631 original fight sounds. Everything is computed here (no recordings): one file with all clips, a click at the start to find the exact beginning whatever the mp3 decoder adds.
usage: python3 tools/fight_make.py OUT.wav OUT.json"""
import numpy as np,sys,json,wave
SR=44100;r=np.random.default_rng(631);C={}
def t_(d):return np.arange(int(d*SR))/SR
def ns(n,lo,hi,s=2):  # noise with soft band edges
    m=max(n,4096);F=np.fft.rfftfreq(m,1/SR);X=(r.normal(size=F.size)+1j*r.normal(size=F.size))/(1+(lo/np.maximum(F,1))**(2*s))/(1+(F/hi)**(2*s));x=np.fft.irfft(X,m)[:n];return x/np.sqrt((x*x).mean()+1e-12)
def sweep(d,pts,w=.45,peak=.4,sh=2.,n=9):  # air: noise whose pitch follows the points (time 0..1, Hz); loudest at `peak`
    t=t_(d);x=t/d;c=np.exp(np.interp(x,[p[0] for p in pts],np.log([p[1] for p in pts])));f=np.geomspace(min(p[1] for p in pts)*.6,max(p[1] for p in pts)*1.6,n);o=np.zeros(t.size)
    for q in f:o+=ns(t.size,q*.82,q*1.22,3)*np.exp(-(np.log(c/q)/w)**2)
    a=np.where(x<peak,(x/peak)**sh,((1-x)/(1-peak))**(sh*.9));return o/np.sqrt(n)*a
def ring(d,f,dec,amps=None,att=.0008,fall=0):  # struck body: decaying partials
    t=t_(d);o=np.zeros(t.size);amps=amps or[1/(i+1)**.7 for i in range(len(f))]
    for i,q in enumerate(f):
        k=dec if np.isscalar(dec) else dec[i];ph=2*np.pi*q*(t+fall*(1-np.exp(-t/.02))*.02);o+=amps[i]*np.sin(ph+r.uniform(0,6))*np.exp(-t/k)
    return o*np.minimum(1,t/att)
def thump(d,f0,f1,k,g=.03):  # low body: pitch falls quickly
    t=t_(d);f=f1+(f0-f1)*np.exp(-t/g);return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t/k)*np.minimum(1,t/.0015)
def burst(d,lo,hi,k,att=.0008):t=t_(d);return ns(t.size,lo,hi)*np.exp(-t/k)*np.minimum(1,t/att)
def grains(d,rate,lo,hi,k,env):  # crackle, shards, dust
    n=int(d*SR);o=np.zeros(n)
    for _ in range(int(rate*d)):
        i=int(r.uniform(0,1)*n);v=env(i/n)*r.exponential(1.)
        if v<.05:continue
        q=np.exp(r.uniform(np.log(lo),np.log(hi)));m=min(int(k*6*SR),n-i);t=np.arange(m)/SR;o[i:i+m]+=v*np.sin(2*np.pi*q*t+r.uniform(0,6))*np.exp(-t/k)
    return o
def mix(d,*L):  # (sound, volume, start)
    o=np.zeros(int(d*SR))
    for x,v,*s in L:
        i=int((s[0] if s else 0)*SR);m=min(x.size,o.size-i);o[i:i+m]+=x[:m]*v
    return o
def lp(x,f):X=np.fft.rfft(x,x.size*2);F=np.fft.rfftfreq(x.size*2,1/SR);return np.fft.irfft(X/(1+(F/f)**4),x.size*2)[:x.size]
def room(x,wet=.12,rt=.22):  # a small warm space, so all clips belong together
    n=int(rt*SR);t=np.arange(n)/SR;h=ns(n,250,3200,1)*np.exp(-5*t/rt);h[:int(.006*SR)]=0;h/=np.sqrt((h*h).sum());y=np.concatenate([x,np.zeros(int(rt*.7*SR))]);N=y.size+n;return y+np.fft.irfft(np.fft.rfft(y,N)*np.fft.rfft(h,N),N)[:y.size]*wet
def loud(x):  # how loud the ear finds it: middle pitches count, loudest 50 ms
    X=np.fft.rfft(x);F=np.fft.rfftfreq(x.size,1/SR);w=(F**2/(F**2+190**2))*(1+.8*(F/2800)**2/(1+(F/3600)**4));y=np.fft.irfft(X*w,x.size);m=int(.05*SR);e=np.convolve(y*y,np.ones(m)/m,'same');return np.sqrt(e.max())
def add(name,x,db=-20,wet=.12,cut=9000):
    x=lp(room(x,wet),cut);x*=10**(db/20)/loud(x);p=np.abs(x).max()
    if p>.8:x=np.tanh(x/.8)*.8
    e=np.abs(x);k=np.nonzero(e>e.max()*.004)[0][-1]+1;x=x[:k].copy();m=min(int(.012*SR),k);x[-m:]*=np.linspace(1,0,m);C.setdefault(name,[]).append(x)
u=lambda a,b:r.uniform(a,b)
# ---------- swings: what the arm does. Quiet; the hit is what counts
for i in range(3):
    k=u(.94,1.06);add('sw_sword',mix(.3,(sweep(.24,[(0,700*k),(.42,2300*k),(1,900*k)],.42,.45),1),(ring(.2,[2650*k,4130*k],.05),.02,.1)),-27)
    add('sw_two',mix(.42,(sweep(.36,[(0,320*k),(.5,1250*k),(1,420*k)],.5,.52),1),(sweep(.3,[(0,160),(.5,420*k),(1,200)],.5,.5),.6,.03)),-25)
    add('sw_dag',mix(.18,(sweep(.13,[(0,1500*k),(.4,3700*k),(1,2000*k)],.35,.4),1)),-28)
    add('sw_kat',mix(.24,(sweep(.11,[(0,1200*k),(.4,3100*k),(1,1700*k)],.36,.4),1),(sweep(.11,[(0,1400*k),(.4,3500*k),(1,1800*k)],.36,.4),.85,.07)),-28)
    add('sw_mace',mix(.36,(sweep(.3,[(0,260*k),(.5,900*k),(1,330*k)],.5,.5),1)),-26)
    add('sw_staff',mix(.28,(sweep(.23,[(0,520*k),(.45,1500*k),(1,640*k)],.4,.46),1)),-28)
    add('sw_none',mix(.2,(sweep(.16,[(0,500*k),(.45,1300*k),(1,560*k)],.45,.45),1)),-28)
    # bow: the string answers low and woody, then the arrow leaves
    f=u(150,172);add('bow',mix(.34,(ring(.22,[f,f*2.01,f*3.03,f*4.9],[.06,.045,.03,.015],[1,.6,.35,.2],.001),.55),(burst(.05,700,2600,.008),.3),(sweep(.24,[(0,3100*k),(.3,2500*k),(1,1200*k)],.32,.18,1.4),.5,.015)),-24)
    add('miss',mix(.2,(sweep(.17,[(0,1900*k),(.5,1050*k),(1,600*k)],.4,.3),1)),-31)
# ---------- what is hit
for i in range(3):
    k=u(.92,1.08)
    add('soft',mix(.2,(thump(.16,300*k,105*k,.045,.035),.8),(grains(.12,240,380,1300,.007,lambda x:np.exp(-x*5)),.16),(burst(.06,250,1100,.018,.003),.3)),-22)      # slime, mushroom, plush
    add('body',mix(.2,(thump(.15,210*k,82*k,.04),.9),(burst(.08,300,1500,.018),.5),(burst(.04,1800,4200,.007),.14)),-21)                                            # beasts
    add('hard',mix(.2,(thump(.1,240*k,120*k,.022),.55),(ring(.12,[640*k,1090*k,1720*k,2550*k],[.022,.016,.011,.008]),.5),(burst(.03,1500,5000,.005),.3)),-21)        # bone, wood, shell
    add('stone',mix(.24,(thump(.15,150*k,70*k,.04),.9),(ring(.1,[410*k,770*k,1340*k],[.02,.014,.01]),.4),(grains(.18,170,900,3300,.004,lambda x:np.exp(-x*4)),.2,.01)),-21)
    add('metal',mix(.36,(thump(.1,190*k,95*k,.025),.6),(ring(.32,[523*k,1190*k,1874*k,2790*k,3920*k],[.09,.07,.05,.035,.02],[.7,.6,.45,.25,.12]),.34),(burst(.03,2000,5200,.005),.2)),-22)
    add('air',mix(.3,(sweep(.24,[(0,900*k),(.25,1700*k),(1,520*k)],.35,.15,1.3),.9),(ring(.26,[880*k,1322*k],.07,[.5,.3],.006),.16)),-24)                              # ghosts and lights
# ---------- what hits: laid over the sound of the body
for i in range(3):
    k=u(.94,1.06)
    add('cut',mix(.18,(sweep(.13,[(0,5200*k),(.3,3300*k),(1,1700*k)],.45,.1,1.1),1),(ring(.14,[2900*k,4350*k],.03),.05)),-26,cut=8000)
    add('blunt',mix(.24,(thump(.2,170*k,58*k,.06),1),(burst(.05,220,900,.015),.45)),-22)
    add('stick',mix(.16,(ring(.09,[390*k,840*k,1310*k],[.022,.014,.008]),.7),(burst(.025,900,3600,.005),.5)),-24)
# ---------- big moments
for i in range(2):
    k=u(.96,1.04)
    add('crit',mix(.5,(sweep(.2,[(0,4800*k),(.2,3500*k),(1,1200*k)],.5,.08,1.1),.6),(thump(.22,230*k,62*k,.07),.8),(ring(.45,[1568*k,2349*k,3136*k],[.13,.1,.06],[.6,.4,.2]),.11,.012)),-18.5)
    add('fin',mix(.62,(thump(.5,150*k,44*k,.14,.05),1),(burst(.2,180,1400,.05),.45),(sweep(.3,[(0,2600*k),(.2,1700*k),(1,420*k)],.55,.08,1.2),.4)),-18,.2)
    add('block',mix(.4,(ring(.36,[640*k,1480*k,2210*k,3270*k],[.1,.08,.05,.03],[.8,.6,.35,.15]),.4),(thump(.1,210,110,.025),.5),(burst(.03,1500,4200,.005),.25)),-22)
    add('hurt',mix(.26,(thump(.2,175*k,66*k,.055),1),(burst(.1,260,1100,.028,.002),.55)),-20)
    # magic
    n=.75;x=t_(n)/n
    add('fire',mix(n,(sweep(n,[(0,300),(.16,1100*k),(1,240)],.6,.12,1.3)*(1+.35*np.sin(2*np.pi*(17*t_(n)+1.5*np.sin(9*t_(n))))),1),(thump(.4,120*k,46*k,.12,.05),.8),(grains(n,95,900,3600,.003,lambda q:np.exp(-q*2.4)),.12)),-19.5,.18)
    add('ice',mix(.7,(grains(.6,110,1500,4300,.022,lambda q:np.exp(-q*4.5)),.22),(ring(.6,[1318*k,1976*k,2637*k,3520*k],[.16,.13,.09,.06]),.16),(burst(.06,1200,5000,.012),.35),(thump(.12,260,110,.03),.4)),-21,.22)
    b=np.zeros(int(.5*SR));j=0
    while j<.34:
        L=u(.008,.03);q=t_(L);b[int(j*SR):int(j*SR)+q.size]+=np.sign(np.sin(2*np.pi*u(70,190)*q))*u(.4,1)*np.exp(-j*6);j+=L+u(0,.018)
    add('zap',mix(.62,(lp(b,3200)*(.5+.5*np.abs(ns(b.size,300,3000))),.5),(burst(.5,300,2600,.09),.5),(thump(.45,110*k,45*k,.14,.03),.7)),-20,.2,6500)
    add('holy',mix(1.1,*[(ring(1.0,[f*k,f*2.003*k],[.3,.16],[1,.25],.012),.3,d) for f,d in((784,0),(988,.05),(1175,.1),(1568,.17))],(sweep(.6,[(0,900),(.3,2400),(1,1500)],.4,.25,1.4),.14)),-22,.35)
    add('dark',mix(.8,(sweep(.6,[(0,2000*k),(.35,520*k),(1,170)],.5,.3,1.4),.8),(ring(.7,[146*k,174.6*k,207*k],[.2,.18,.15],[1,.7,.5],.02),.35),(thump(.4,105,42,.13,.05),.6,.08)),-20.5,.25,5000)
    add('earth',mix(.85,(thump(.6,105*k,38*k,.18,.06),1),(burst(.4,120,800,.1),.6),(grains(.75,120,350,1700,.007,lambda q:np.exp(-q*3)),.24,.03)),-18.5,.2,5000)
    add('poison',mix(.45,(grains(.4,70,300,900,.018,lambda q:np.exp(-q*2.6)),.4),(sweep(.35,[(0,2600),(.3,1700),(1,900)],.35,.15,1.3),.35)),-24)
    m=t_(.95);add('charge',mix(.95,(np.sin(2*np.pi*np.cumsum(294*k*2**(m/.95*.58))/SR)*np.sin(np.pi*m/.95)**1.3,.3),(np.sin(2*np.pi*np.cumsum(441*k*2**(m/.95*.58))/SR)*np.sin(np.pi*m/.95)**1.6,.18),(sweep(.9,[(0,500),(1,2100)],.35,.7,1.6),.22)),-29,.3)
    # falling
    add('d_soft',mix(.34,(np.sin(2*np.pi*np.cumsum(np.linspace(520*k,150,int(.2*SR)))/SR)*np.linspace(1,0,int(.2*SR))**1.4,.5),(grains(.25,150,350,1300,.009,lambda q:np.exp(-q*4)),.25,.04)),-24)
    add('d_body',mix(.5,(thump(.3,140*k,52*k,.09,.05),1),(burst(.22,200,900,.06,.004),.45),(sweep(.3,[(0,900),(1,300)],.45,.3,1.3),.25,.05)),-22)
    add('d_hard',mix(.6,*[(ring(.1,[u(500,900),u(1100,1600),u(1900,2600)],[.02,.014,.01]),.42*.82**q,.045*q+u(0,.02)) for q in range(8)],(thump(.14,160,75,.04),.5)),-22.5)
    add('d_metal',mix(.8,(thump(.3,130,50,.1),.7),*[(ring(.3,[u(380,620),u(900,1400),u(2000,2900)],[.08,.05,.03]),.22*.8**q,.06*q+u(0,.03)) for q in range(5)]),-22,.2)
    add('d_air',mix(.7,(sweep(.6,[(0,700),(.4,1500),(1,2700)],.35,.3,1.3),.6),(ring(.6,[660*k,990*k],.18,[.5,.3],.03),.16)),-26,.35)
add('d_boss',mix(2.0,(thump(1.4,95,30,.45,.12),1),(burst(1.0,90,700,.28,.004),.6),(sweep(1.4,[(0,1500),(.15,900),(1,180)],.6,.1,1.3),.45),(grains(1.6,90,300,1500,.01,lambda q:np.exp(-q*2.6)),.25,.08)),-15.5,.35,5500)
# ---------- one file
gap=np.zeros(int(.09*SR));mark=np.zeros(int(.25*SR));mark[int(.1*SR):int(.1*SR)+int(.03*SR)]=.8*np.sin(2*np.pi*2000*np.arange(int(.03*SR))/SR);L=[mark];pos=mark.size;ix={}
for n,V in C.items():
    ix[n]=[]
    for x in V:ix[n].append([round((pos-int(.1*SR))/SR,4),round(x.size/SR,3),int(np.argmax(np.convolve(x*x,np.ones(441)/441,'same'))/SR*1000)]);L+=[x,gap];pos+=x.size+gap.size
y=np.concatenate(L);w=wave.open(sys.argv[1],'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(y,-1,1)*32767).astype('<i2').tobytes());w.close();json.dump(ix,open(sys.argv[2],'w'),separators=(',',':'))
print('%.1f s, %d clips'%(y.size/SR,sum(map(len,C.values()))),'peak %.2f'%np.abs(y[mark.size:]).max())
