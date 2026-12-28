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
main()
