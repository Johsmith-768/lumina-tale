"""Original background sound for three places, day and evening. Everything is computed here (no recordings): seamless 40 s stereo loops.
usage: python3 tools/amb_make.py OUTDIR   -> town_d town_n forest_d forest_n peak_d peak_n .wav"""
import numpy as np,sys,os,wave
from numpy.fft import rfft,irfft,rfftfreq
SR=48000;D=40;N=SR*D;T=np.arange(N)/SR;F=rfftfreq(N,1/SR);W=2*np.pi/D;out=sys.argv[1]
class G:  # one scene
    def __init__(s,seed):s.r=np.random.default_rng(seed);s.dry=np.zeros((2,N));s.wet=np.zeros((2,N))
    def slow(s,k,p=1.0):  # slow random curve 0..1 that repeats every loop
        x=np.zeros(N)
        for i in range(1,k+1):x+=s.r.normal()/i**p*np.sin(W*i*T+s.r.uniform(0,6.28))
        x-=x.min();return x/x.max()
    def shaped(s,curve):  # stereo noise with a given spectrum, loops by itself
        o=[]
        for _ in 0,1:
            X=(s.r.normal(size=F.size)+1j*s.r.normal(size=F.size))*curve;X[0]=0;x=irfft(X,N);o.append(x/np.sqrt((x*x).mean()))
        return np.array(o)
    def put(s,x,t,pan=0.,v=1.,wet=.3):  # mono event at time t, wraps round the end of the loop
        i=(int(t*SR)+np.arange(x.size))%N;a=(pan+1)*np.pi/4;L,R=np.cos(a),np.sin(a)
        for c,k in((0,L),(1,R)):np.add.at(s.dry[c],i,x*v*k*(1-wet));np.add.at(s.wet[c],i,x*v*k*wet)
    def done(s,rt,lvl,name,hall=1.):
        n=int(rt*1.6*SR);e=np.exp(-6.9*np.arange(n)/(rt*SR))
        o=s.dry.copy()
        for c in 0,1:
            h=s.r.normal(size=n)*e;h[:int(.012*SR)]=0;H=np.zeros(N);H[:n]=h;Hf=rfft(H)/np.sqrt((h*h).sum())*(1/(1+(F/3800)**2))
            o[c]+=irfft(rfft(s.wet[c])*Hf,N)*hall
        o/=np.sqrt((o*o).mean());o*=10**(lvl/20);p=np.abs(o).max()
        if p>.9:o=np.tanh(o/.9)*.9
        w=wave.open(f'{out}/{name}.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((o.T*32767).astype('<i2').tobytes());w.close();print(name,'peak %.2f'%np.abs(o).max())
def band(lo,hi,s=2):return 1/(1+(lo/np.maximum(F,1))**(2*s))/(1+(F/hi)**(2*s))
def env(n,a,d):  # soft attack and release, in seconds
    t=np.arange(n)/SR;L=n/SR;return np.clip(t/a,0,1)**.8*np.clip((L-t)/d,0,1)**1.4
def gliss(pts,L,h=(1,.12,.04),wob=0,wf=0):  # a whistled note: pitch follows the points
    n=int(L*SR);x=np.linspace(0,1,n);f=np.exp(np.interp(x,[p[0] for p in pts],np.log([p[1] for p in pts])))
    if wob:f*=1+wob*np.sin(2*np.pi*wf*np.arange(n)/SR)
    ph=2*np.pi*np.cumsum(f)/SR;return sum(a*np.sin((i+1)*ph) for i,a in enumerate(h))
# ---- wind: five soft bands; the loudest one follows a slowly moving centre, so the wind rises and falls in pitch
def wind(s,v,lo=140,hi=900,gust=7,hiss=.12):
    c=[lo*(hi/lo)**(i/4) for i in range(5)];g=s.slow(gust,.7);pos=g*4;o=np.zeros((2,N))
    for i,f in enumerate(c):o+=s.shaped(np.exp(-(np.log(np.maximum(F,1)/f)/.33)**2))*np.exp(-((pos-i)/1.05)**2)*(.35+.65*g)
    o+=s.shaped(band(1500,5200,1)/np.sqrt(np.maximum(F,1)))*hiss*g**2;s.dry+=o*v;return g
def leaves(s,v,g):  # rustle: many tiny grains on a soft bed, stronger in the gusts
    b=s.shaped(band(1300,6500,1)/np.maximum(F,1)**.4);gr=(s.r.random((2,N))<.0011)*s.r.exponential(1,(2,N));k=np.exp(-np.arange(1200)/210.);K=np.zeros(N);K[:1200]=k
    for c in 0,1:e=irfft(rfft(gr[c])*rfft(K),N);s.dry[c]+=b[c]*(.35+e*.8)*(.12+.88*g**1.6)*v
def water(s,v,rate=170,lo=420,hi=2600,bed=.5,pan=0.):  # bubbles: each one a tiny note that rises and dies
    n=int(rate*D);f=np.exp(s.r.uniform(np.log(lo),np.log(hi),n));a=s.r.pareto(2.6,n)+.15;a=np.minimum(a,3.2);t=s.r.uniform(0,D,n);p=np.clip(pan+s.r.normal(0,.3,n),-1,1)
    for i in range(n):
        d=.006+9./f[i]*s.r.uniform(.6,1.8);m=int(d*6*SR);q=np.arange(m)/SR;s.put(np.sin(2*np.pi*f[i]*(q+q*q*s.r.uniform(.5,5)))*np.exp(-q/d)*np.minimum(1,q/.0012),t[i],p[i],a[i]*.05*v*(700/f[i])**.35,.22)
    s.dry+=s.shaped(band(500,3600,1)/np.maximum(F,1)**.75)*bed*.05*v*(.85+.15*s.slow(20,.4))
def chime(s,f,t,v,pan,L=3.2,wet=.45):
    n=int(L*SR);q=np.arange(n)/SR;x=sum(a*np.sin(2*np.pi*f*r*q+i)*np.exp(-q*k) for i,(r,a,k) in enumerate([(1,1,1.5),(1.003,.5,1.3),(2.756,.28,4),(5.404,.09,9)]))*np.minimum(1,q/.003)*np.clip((L-q)/.4,0,1);s.put(x,t,pan,v,wet)
# ---- birds, each with its own song
def b_robin(s,t,pan,v,wet):  # short phrases of falling and rising notes
    r=s.r;k=r.integers(4,8);f0=r.uniform(2500,3200)
    for i in range(k):
        L=r.uniform(.07,.19);f=f0*r.choice([.84,1,1.12,1.26,1.5]);x=gliss([(0,f*r.uniform(.8,1.2)),(.35,f),(1,f*r.uniform(.75,1.15))],L);s.put(x*env(x.size,.015,.05),t,pan,v*r.uniform(.6,1),wet);t+=L+r.uniform(.03,.12)
def b_tit(s,t,pan,v,wet):  # two notes, again and again
    for i in range(s.r.integers(2,5)):
        for f,L in((4100,.13),(3150,.2)):x=gliss([(0,f*1.03),(1,f*.98)],L,(1,.06));s.put(x*env(x.size,.02,.07),t,pan,v*.8,wet);t+=L+.045
        t+=.07
def b_trill(s,t,pan,v,wet):
    f=s.r.uniform(3500,4300);L=s.r.uniform(.7,1.2);x=gliss([(0,f),(.8,f*1.08),(1,f*.9)],L,(1,.08),.07,s.r.uniform(15,20));x*=env(x.size,.12,.3)*(.6+.4*np.sin(2*np.pi*17*np.arange(x.size)/SR));s.put(x,t,pan,v*.6,wet)
def b_dove(s,t,pan,v,wet):  # low and round
    for L,f,g in((.28,470,.6),(.62,560,1),(.4,480,.7),(.36,470,.55)):x=gliss([(0,f*.93),(.3,f),(1,f*.95)],L,(1,.16,.03));s.put(x*env(x.size,.07,.14),t,pan,v*g*.9,wet);t+=L+.09
def b_cuckoo(s,t,pan,v,wet):
    for _ in range(s.r.integers(2,4)):
        for f,L in((659,.2),(523,.32)):x=gliss([(0,f*.97),(.2,f),(1,f*.985)],L,(1,.1,.02));s.put(x*env(x.size,.03,.1),t,pan,v,wet);t+=L+.09
        t+=.75
def sparrow(s,t,pan,v,wet):
    for _ in range(s.r.integers(2,6)):f=s.r.uniform(3000,4200);L=s.r.uniform(.04,.08);x=gliss([(0,f*.8),(.4,f*1.2),(1,f*.85)],L,(1,.2,.08));s.put(x*env(x.size,.01,.03),t,pan,v*s.r.uniform(.5,1),wet);t+=s.r.uniform(.12,.3)
def pecker(s,t,pan,v,wet):
    n=s.r.integers(12,17)
    for i in range(n):q=np.arange(int(.05*SR))/SR;x=(np.sin(2*np.pi*720*q)+.6*np.sin(2*np.pi*1310*q))*np.exp(-q*130)*np.minimum(1,q/.0008);s.put(x,t,pan,v*(1-.6*i/n),wet);t+=.052-.0009*i
def owl(s,t,pan,v,wet):
    for L,f,g,w in((.42,370,.8,.55),(.16,365,.5,.12),(.75,385,1,0)):x=gliss([(0,f*.9),(.25,f),(.8,f*.99),(1,f*.92)],L,(1,.2,.05),.006,5.5);s.put(x*env(x.size,.09,.22),t,pan,v*g,wet);t+=L+w
def eagle(s,t,pan,v,wet):
    for i in range(2):x=gliss([(0,2300),(.12,2850),(1,1750)],.7,(1,.3,.14),.012,28);s.put(x*env(x.size,.05,.4),t,pan,v*(1-.3*i),wet);t+=.95
def crickets(s,v,n=4,base=4300):  # each one keeps its own place, pitch and beat
    for k in range(n):
        f=base*s.r.uniform(.92,1.12);per=D/round(D/s.r.uniform(.62,1.05));pan=s.r.uniform(-.9,.9);g=s.slow(4,.6)*.6+.4;g[g<.5]*=.35;x=np.zeros(int(.13*SR));q=np.arange(int(.026*SR))/SR
        for i in range(3):p=np.sin(2*np.pi*f*q)*np.sin(np.pi*q/.026)**2;j=int(i*.04*SR);x[j:j+p.size]+=p*(.7+.15*i)
        t=s.r.uniform(0,per)
        while t<D+0.001-per*.0:
            if t<D:s.put(x,t,pan,v*g[int(t*SR)%N]*s.r.uniform(.85,1),.35)
            t+=per
def frog(s,t,pan,v,wet):
    for i in range(s.r.integers(2,5)):q=np.arange(int(.17*SR))/SR;x=np.sin(2*np.pi*(430+60*q/.17)*q)*(.5+.5*np.sign(np.sin(2*np.pi*46*q))*np.abs(np.sin(2*np.pi*46*q))**.5);s.put(x*env(q.size,.03,.06),t,pan,v,wet);t+=.34
def anvil(s,t,pan,v,wet):
    for d,g in((0,1),(.46,.55),(.62,.8)):q=np.arange(int(.7*SR))/SR;x=sum(a*np.sin(2*np.pi*f*q)*np.exp(-q*k) for f,a,k in((1180,.7,7),(1935,.5,9),(3120,.22,16)))*np.minimum(1,q/.002);s.put(x,t+d,pan,v*g,wet)
def spread(s,n,gap=2.):  # n moments, never crowded
    t=np.sort(s.r.uniform(0,D,n))
    for _ in range(60):
        for i in range(n):
            d=(t[(i+1)%n]-t[i])%D
            if d<gap:t[(i+1)%n]=(t[(i+1)%n]+.3)%D
    return t
def drip(s,t,pan,v,wet):  # a drop into still water, in an echoing place
    f=s.r.uniform(700,1500);q=np.arange(int(.16*SR))/SR;s.put(np.sin(2*np.pi*f*(q+2.2*q*q))*np.exp(-q*34)*np.minimum(1,q/.001),t,pan,v,wet)
def creak(s,t,pan,v,wet):  # old ice giving way a little
    n=int(s.r.uniform(.5,1.1)*SR);x=np.zeros(n);k=0.
    while k<n-2000:q=np.arange(1800)/SR;j=int(k);x[j:j+1800]+=(np.sin(2*np.pi*310*q)+.6*np.sin(2*np.pi*905*q)+.3*np.sin(2*np.pi*2100*q))*np.exp(-q*190)*np.sin(np.pi*k/n);k+=SR/(38+50*(k/n))*s.r.uniform(.8,1.25)
    s.put(x,t,pan,v,wet)
def crack(s,t,pan,v,wet):
    q=np.arange(int(.5*SR))/SR;s.put((np.sin(2*np.pi*(180*q+90*(1-np.exp(-q*30))/30))*np.exp(-q*11)+s.r.normal(size=q.size)*np.exp(-q*160)*.5)*np.minimum(1,q/.0006),t,pan,v,wet)
def whistle(s,v,f0):  # wind singing in a gap
    x=s.r.normal(size=N);X=rfft(x);o=irfft(X*np.exp(-((F-f0)/(f0*.055))**2),N)+.5*irfft(X*np.exp(-((F-f0*1.5)/(f0*.03))**2),N);o/=np.sqrt((o*o).mean());g=s.slow(9,.6)**2.5;s.dry+=np.array([o*g,np.roll(o*g,900)])*v*.4;s.wet+=np.array([o*g,np.roll(o*g,-900)])*v*.6
def sand(s,v,g):s.dry+=s.shaped(band(2600,8500,1)/np.maximum(F,1)**.3)*(.1+.9*g**2.2)*(.7+.3*s.slow(60,.2))*v
def pebbles(s,t,pan,v,wet):  # a few small stones rolling down
    d=.02
    for i in range(s.r.integers(5,11)):f=s.r.uniform(900,2600);q=np.arange(int(.05*SR))/SR;s.put((np.sin(2*np.pi*f*q)+.5*np.sin(2*np.pi*f*1.73*q))*np.exp(-q*140)*np.minimum(1,q/.0006),t,pan+.03*i,v*s.r.uniform(.3,1)*(1-i/14),wet);t+=d;d*=s.r.uniform(1.1,1.5)
def lava(s,v,n):  # thick slow bubbles
    for t in s.r.uniform(0,D,n):f=s.r.uniform(110,310);L=s.r.uniform(.12,.3);q=np.arange(int(L*SR))/SR;s.put(np.sin(2*np.pi*f*(q+q*q*1.6/L))*np.sin(np.pi*q/L)**1.5,t,s.r.uniform(-.8,.8),v*s.r.uniform(.3,1),.35)
def ember(s,v,n):
    for t in s.r.uniform(0,D,n):q=np.arange(int(.012*SR))/SR;s.put(s.r.normal(size=q.size)*np.exp(-q*s.r.uniform(300,900)),t,s.r.uniform(-.95,.95),v*min(3,s.r.pareto(2.)+.2),.2)
def vent(s,t,pan,v,L):  # steam
    n=int(L*SR);x=s.r.normal(size=n);X=rfft(x);f=rfftfreq(n,1/SR);x=irfft(X*band_f(f,900,4200),n);s.put(x/np.abs(x).max()*env(n,L*.25,L*.6),t,pan,v,.5)
def band_f(f,lo,hi):return 1/(1+(lo/np.maximum(f,1))**4)/(1+(f/hi)**4)
def whale(s,t,pan,v,wet):
    for pts,L in(([(0,170),(.3,260),(.7,240),(1,190)],2.6),([(0,240),(.5,360),(1,420)],1.9),([(0,330),(.4,250),(1,150)],3.)):x=gliss([(a,b*s.r.uniform(.94,1.06)) for a,b in pts],L,(1,.35,.14,.05),.008,4.2);s.put(x*env(x.size,.5,.9),t,pan,v,wet);t+=L+s.r.uniform(.4,1.2)
def stream(s,t,pan,v):  # a string of rising bubbles
    f=s.r.uniform(380,700)
    for i in range(s.r.integers(8,18)):q=np.arange(int(.09*SR))/SR;s.put(np.sin(2*np.pi*f*(q+3*q*q))*np.exp(-q*45)*np.minimum(1,q/.003),t,pan,v*s.r.uniform(.4,1),.6);t+=s.r.uniform(.05,.16);f*=s.r.uniform(1.,1.07)
def trickle(s,t,pan,v,L):  # sand running down a wall
    n=int(L*SR);x=s.r.normal(size=n)*(.4+.6*np.abs(np.interp(np.arange(n),np.linspace(0,n,int(L*9)+2),s.r.normal(size=int(L*9)+2))));X=rfft(x);f=rfftfreq(n,1/SR);x=irfft(X*band_f(f,2200,7000),n);s.put(x/np.abs(x).max()*env(n,.4,L*.6),t,pan,v,.45)
def grind(s,t,pan,v,L):  # one great stone moving on another, far off
    n=int(L*SR);x=s.r.normal(size=n);X=rfft(x);f=rfftfreq(n,1/SR);x=irfft(X*band_f(f,130,620),n)*(.5+.5*np.abs(np.interp(np.arange(n),np.linspace(0,n,int(L*17)+2),s.r.normal(size=int(L*17)+2))));s.put(x/np.abs(x).max()*env(n,.5,.9),t,pan,v,.9)
def chain(s,t,pan,v):
    for i in range(s.r.integers(4,9)):q=np.arange(int(.12*SR))/SR;f=s.r.uniform(1700,3600);s.put((np.sin(2*np.pi*f*q)+.6*np.sin(2*np.pi*f*1.53*q))*np.exp(-q*48)*np.minimum(1,q/.0008),t,pan,v*s.r.uniform(.4,1),.8);t+=s.r.uniform(.05,.2)
def toll(s,t,pan,v,f):  # great bell a long way off
    q=np.arange(int(8*SR))/SR;s.put(sum(a*np.sin(2*np.pi*f*r*q+i)*np.exp(-q*k) for i,(r,a,k) in enumerate([(.5,.4,.35),(1,1,.5),(1.19,.6,.7),(1.5,.35,.9),(2,.4,1.2),(2.67,.2,2),(4.1,.08,3.4)]))*np.minimum(1,q/.006)*np.clip((8-q)/1.5,0,1),t,pan,v,.9)
def shoot(s,t,pan,v):  # a falling star: a shower of tiny bells going down
    f=5200.
    for i in range(22):q=np.arange(int(.5*SR))/SR;s.put(np.sin(2*np.pi*f*q)*np.exp(-q*9)*np.minimum(1,q/.002),t,pan+.03*i,v*np.sin(np.pi*(i+1)/23),.8);t+=.045;f*=.945
def gears(s,v,per,f,pan):  # a machine that never stopped: one soft clack every so often, exactly on time
    per=D/round(D/per);t=s.r.uniform(0,per);i=0
    while t<D:q=np.arange(int(.09*SR))/SR;g=f*(1 if i%2 else 1.19);s.put((np.sin(2*np.pi*g*q)+.5*np.sin(2*np.pi*g*2.76*q)+.2*np.sin(2*np.pi*g*5.4*q))*np.exp(-q*70)*np.minimum(1,q/.0008),t,pan,v*(1 if i%2 else .7),.45);t+=per;i+=1
def flap(s,t,pan,v):  # a flag in the wind
    for i in range(s.r.integers(5,12)):L=s.r.uniform(.06,.13);n=int(L*SR);x=s.r.normal(size=n);X=rfft(x);f=rfftfreq(n,1/SR);x=irfft(X*band_f(f,170,900),n);s.put(x/np.abs(x).max()*env(n,.02,L*.7),t,pan,v*s.r.uniform(.4,1),.3);t+=s.r.uniform(.1,.24)
def fardrum(s,t,pan,v):
    for d,g in((0,1),(.42,.5),(.63,.7),(1.05,1)):q=np.arange(int(.6*SR))/SR;s.put((np.sin(2*np.pi*(120*q+50*(1-np.exp(-q*25))/25))*np.exp(-q*8)+.3*np.sin(2*np.pi*265*q)*np.exp(-q*20))*np.minimum(1,q/.004),t+d,pan,v*g,.85)
def main():
    os.makedirs(out,exist_ok=True)
    P=[523.25,587.33,659.26,783.99,880.,1046.5]
    s=G(11);g=wind(s,.0045,160,600,5,.05);water(s,.42,95,380,1900,.22);[sparrow(s,t,s.r.uniform(-.9,.9),.05,.5) for t in spread(s,9)];[b_dove(s,t,p,.055,.6) for t,p in((6.5,-.7),(27,-.7))];[anvil(s,t,-.8,.022,.8) for t in(12,14.2,33)];[chime(s,s.r.choice(P)*2,t+j*.21,.016,.6) for t in(3,19,30.5) for j in range(3)];s.done(1.1,-27,'town_d')
    s=G(12);g=wind(s,.004,130,480,4,.03);water(s,.36,80,380,1700,.2);crickets(s,.022,4);owl(s,9,.75,.035,.75);owl(s,30,.75,.03,.75);[chime(s,s.r.choice(P)*2,t+j*.3,.016,.6) for t in(4,17,25.5,36) for j in range(2)];s.done(1.4,-29,'town_n')
    s=G(21);g=wind(s,.006,170,700,6,.05);leaves(s,.011,g);water(s,.13,80,600,2600,.2,-.7);B=[b_robin,b_tit,b_trill,b_robin]
    [B[i%4](s,t,s.r.uniform(-.95,.95),s.r.uniform(.022,.06),s.r.uniform(.35,.7)) for i,t in enumerate(spread(s,15,2.))];b_cuckoo(s,8,.5,.035,.8);b_cuckoo(s,28,.5,.03,.8);pecker(s,17,-.6,.03,.75);pecker(s,34,-.6,.024,.75);s.done(1.7,-27,'forest_d')
    s=G(22);g=wind(s,.005,130,520,5,.03);leaves(s,.006,g);water(s,.14,80,600,2400,.2,-.7);crickets(s,.02,6);[frog(s,t,-.7,.02,.55) for t in spread(s,6,4)];owl(s,7,.6,.05,.75);owl(s,26,-.3,.03,.85);s.done(2.,-29,'forest_n')
    s=G(31);g=wind(s,.032,150,850,8,.1);water(s,.42,85,500,2300,.3,.5);[eagle(s,t,p,.02,.8) for t,p in((11,-.5),(29,.6))];[chime(s,P[i]*1.0,t,.03,.35,4.5,.6) for t,i in((4,3),(4.7,5),(16.5,2),(17.4,4),(33,3),(33.6,4),(34.9,5))];s.done(2.4,-27,'peak_d')
    s=G(32);g=wind(s,.03,110,560,5,.04);water(s,.3,70,480,2000,.25,.5);crickets(s,.006,2,4500);[chime(s,P[i]*2.,t,.022,p,5,.7) for t,i,p in((2,0,-.4),(3.2,2,.3),(9.5,4,.5),(15,3,-.5),(15.9,5,.1),(22,1,.4),(27.5,2,-.3),(28.8,4,.2),(36,0,-.1))];s.done(3.,-29,'peak_n')
    s=G(41);g=wind(s,.03,170,760,7,.05);sand(s,.012,g);[eagle(s,t,p,.017,.75) for t,p in((9,.6),(31,-.5))];[chime(s,f,t,.02,-.7,2.2,.6) for t,f in((3,1244),(3.55,1244),(4.1,1109),(4.7,1244),(20,1244),(20.55,1109),(21.1,1244),(36,1109),(36.6,1244))]
    for k in range(3):  # cicadas far away in the heat
        f=s.r.uniform(4700,5600);e=np.clip(s.slow(5,.5)*1.7-.7,0,1);s.wet+=np.outer([.5+.3*(k-1),.5-.3*(k-1)],np.sin(2*np.pi*round(f*D)/D*T)*(.5+.5*np.sin(2*np.pi*round(31*D)/D*T+k))**2*e)*.006
    s.done(1.,-28,'desert',.8)
    s=G(42);g=wind(s,.006,120,420,4,.02);water(s,.07,30,500,1500,.12,.6);[drip(s,t,s.r.uniform(-.95,.95),s.r.uniform(.03,.09),.7) for t in spread(s,30,.4)];crickets(s,.006,3,3300);[chime(s,s.r.choice([659.26,739.99,987.77,1174.66,1318.5])*2,t,.013,s.r.uniform(-.8,.8),3.5,.8) for t in spread(s,9,2.5)];[frog(s,t,p,.012,.8) for t,p in((6,.6),(18.5,-.8),(33,.7))];owl(s,24,-.6,.014,.95);s.done(3.2,-29,'mushwood')
    s=G(43);g=wind(s,.022,190,900,8,.07);whistle(s,.008,620);whistle(s,.0035,930);[creak(s,t,p,.05,.75) for t,p in((7,-.6),(23,.7),(34.5,-.2))];[crack(s,t,p,.05,.85) for t,p in((14,.8),(29,-.8))];[chime(s,s.r.choice([987.77,1174.66,1318.5,1479.98,1975.5])*2,t+j*s.r.uniform(.07,.16),.011,s.r.uniform(-.7,.7),2.4,.75) for t in spread(s,8,3) for j in range(s.r.integers(2,5))];s.done(3.6,-28,'icecastle')
    s=G(51);g=wind(s,.034,150,1050,11,.1);whistle(s,.005,480);water(s,.12,45,500,1800,.25,-.6)
    for t,p in((8,-.5),(27,.6)):eagle(s,t,p,.022,.7);eagle(s,t+.62,-p,.007,.9)
    [pebbles(s,t,p,.05,.6) for t,p in((4,.6),(17.5,-.7),(35,.3))];[chime(s,f,t+j*.24,.014,.45,2.8,.65) for t in(12,22.5,38) for j,f in enumerate((1174.66,1479.98,1760.))];s.done(1.9,-27.5,'canyon')
    s=G(52);g=wind(s,.006,90,300,5,.03);s.dry+=s.shaped(np.exp(-(np.log(np.maximum(F,1)/52)/.45)**2))*(.45+.55*s.slow(9,.6))*.006;lava(s,.045,170);ember(s,.04,300);[vent(s,t,p,.022,L) for t,p,L in((5,.7,2.6),(16,-.8,3.2),(28,.2,2.2),(36,-.4,2.8))];s.done(1.5,-28,'volcano')
    s=G(53);b=s.shaped(np.exp(-(np.log(np.maximum(F,1)/170)/.6)**2)+.4*np.exp(-(np.log(np.maximum(F,1)/560)/.45)**2));s.dry+=b*(.4+.6*s.slow(6,.6))*.012;water(s,.16,30,340,1200,0.,0.);[stream(s,t,s.r.uniform(-.9,.9),.035) for t in spread(s,9,2.5)];whale(s,6,-.5,.03,.88);whale(s,26,.6,.02,.94);[chime(s,s.r.choice([880.,1046.5,1174.66,1396.9]),t,.009,s.r.uniform(-.7,.7),4.5,.9) for t in spread(s,6,4)];s.done(4.2,-28,'abyss')
    s=G(61);g=wind(s,.012,150,520,4,.02);whistle(s,.004,390);[trickle(s,t,p,.02,L) for t,p,L in((2,-.7,4),(13,.6,3),(24,-.3,5),(34,.8,3.5))];[grind(s,t,p,.03,2.6) for t,p in((9,.5),(29,-.6))];[drip(s,t,s.r.uniform(-.9,.9),.03,.85) for t in spread(s,7,3)];ember(s,.016,150);chain(s,19,.7,.01);chain(s,37,-.6,.008);s.done(3.4,-28,'dungeon')
    s=G(62);g=wind(s,.014,170,560,5,.03);whistle(s,.004,440);toll(s,3,.4,.05,220.);toll(s,21,.4,.04,220.);ember(s,.012,190);[creak(s,t,p,.022,.85) for t,p in((12,-.7),(31,.6))]
    for t,p,f in((9,-.6,440.),(16.5,.6,523.25),(27,-.4,493.88),(35,.5,440.)):  # breath of a choir that is not there
        n=int(3.4*SR);q=np.arange(n)/SR;s.put(sum(a*np.sin(2*np.pi*f*r*q+.3*np.sin(2*np.pi*4.7*q)) for r,a in((1,1),(2,.3),(3,.1)))*env(n,1.4,1.7),t,p,.014,.97)
    s.done(4.6,-28.5,'cathedral')
    s=G(63);g=wind(s,.012,240,780,5,.03);[shoot(s,t,p,.012) for t,p in((5,-.6),(18,.1),(31,-.2))];[chime(s,s.r.choice([1318.5,1661.2,1975.5,2217.5,2637.]),t+j*s.r.uniform(.12,.3),.013,s.r.uniform(-.8,.8),4,.8) for t in spread(s,9,2.8) for j in range(s.r.integers(1,4))]
    for f,p in((329.63,-.5),(493.88,.5),(659.26,0.)):s.wet+=np.outer([.7-.4*p,.7+.4*p],np.sin(2*np.pi*round(f*D)/D*T)*s.slow(5,.6)**2)*.007
    s.done(4.8,-29,'starfall')
    s=G(64);g=wind(s,.006,140,420,4,.02)
    for f,a in((120,1),(180,.5),(240,.45),(360,.25),(480,.1)):s.dry+=np.sin(2*np.pi*f*T)*a*(.7+.3*s.slow(8,.6))*.0011
    gears(s,.02,.5,900,-.6);gears(s,.014,.8,1350,.55);gears(s,.03,2.,420,.1);[vent(s,t,p,.022,L) for t,p,L in((6,.7,1.6),(17,-.7,2.2),(25.5,.3,1.3),(35,-.4,1.9))];[anvil(s,t,p,.012,.9) for t,p in((11,.8),(30,-.8))];[creak(s,t,p,.02,.7) for t,p in((21,-.5),(38,.5))];s.done(1.7,-28.5,'mfactory')
    s=G(65);g=wind(s,.026,170,820,8,.07);whistle(s,.005,520);ember(s,.02,230);[flap(s,t,p,.03) for t,p in((3,-.7),(12,.7),(22,-.7),(32,.7))];toll(s,16,-.4,.022,262.);chain(s,27,.5,.008);s.done(2.4,-28.5,'tower')
    s=G(66);g=wind(s,.02,160,640,7,.05);ember(s,.024,260);[flap(s,t,p,.04) for t,p in((1.5,-.8),(7,.8),(13,-.8),(20,.8),(26,-.8),(33,.8),(37.5,0.))];[fardrum(s,t,p,.05) for t,p in((4,.5),(6.1,.5),(23,-.5),(25.1,-.5))];s.done(1.6,-28.5,'arena')
main()
