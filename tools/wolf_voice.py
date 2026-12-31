# voices and effects of the three wolves, made from nothing (harmonics shaped by a moving mouth + breath). usage: wolf_voice.py OUT_DIR
import numpy as np,os,subprocess
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
SR=44100;import sys;O=sys.argv[1]+'/';os.makedirs(O,exist_ok=True);rng=np.random.default_rng(7)
def cv(pts,n):# a curve through (share of the time, value)
    x=np.linspace(0,1,n);a,b=zip(*pts);i=np.clip(np.searchsorted(a,x,side='right')-1,0,len(a)-2);a=np.array(a);b=np.array(b);u=np.clip((x-a[i])/(a[i+1]-a[i]),0,1);u=u*u*(3-2*u);return b[i]+(b[i+1]-b[i])*u
def bp(x,lo,hi,o=2):return sosfilt(butter(o,[lo,min(hi,SR/2-200)],'band',fs=SR,output='sos'),x)
def lp(x,f,o=2):return sosfilt(butter(o,f,'low',fs=SR,output='sos'),x)
def voice(d,f0,env,F1,F2,breath=.12,rough=.02,tilt=1.0,vib=(0,0),growl=0):
    n=int(d*SR);t=np.arange(n)/SR;f=cv(f0,n);f*=1+rough*lp(rng.standard_normal(n),30)*6+vib[1]*np.sin(2*np.pi*vib[0]*t)*np.clip(t/d*3-.6,0,1)
    ph=2*np.pi*np.cumsum(f)/SR;f1=cv(F1,n);f2=cv(F2,n);e=cv(env,n);y=np.zeros(n)
    for k in range(1,60):
        fk=f*k
        if fk.min()>9500:break
        g=1/k**tilt*(1.0/(1+((fk-f1)/(.32*f1))**2)+.55/(1+((fk-f2)/(.2*f2))**2)+.12/(1+((fk-2900)/700)**2)+.03);g=np.where(fk<10000,g,0)
        y+=g*np.sin(k*ph+rng.random()*6)
    y/=np.abs(y).max()+1e-9
    if growl:y*=1-growl*.5*(1+np.sign(np.sin(2*np.pi*growl*70*t+np.sin(2*np.pi*9*t)))*.8)*.6
    nz=bp(rng.standard_normal(n),f1.mean()*.7,f2.mean()*2.2);nz/=np.abs(nz).max()+1e-9
    y=(y+breath*nz*(.6+.4*np.abs(y)))*e;y=np.tanh(1.5*y);m=int(.004*SR);y[:m]*=np.linspace(0,1,m);y[-m:]*=np.linspace(1,0,m);return y/np.abs(y).max()
SZ={'tueng':(1.0,1.0),'tang':(1.28,1.16),'tup':(2.35,1.55)}# pitch, size of the mouth
def bark(w,p=1,d=.17,end=.6):
    a,m=SZ[w];b=175*a*p;return voice(d,[(0,b*.95),(.22,b*1.75),(.55,b*1.35),(1,b*end)],[(0,0),(.09,1),(.45,.75),(1,0)],[(0,330*m),(.25,820*m),(.7,640*m),(1,380*m)],[(0,900*m),(.25,1500*m),(1,1000*m)],breath=.3 if w!='tup' else .16,rough=.035 if w!='tup' else .012,tilt=.75)
def grr(w,d=.5):a,m=SZ[w];return voice(d,[(0,88*a),(.4,104*a),(1,80*a)],[(0,0),(.15,.9),(.75,.8),(1,0)],[(0,360*m),(1,460*m)],[(0,1000*m),(1,900*m)],breath=.35,rough=.06,tilt=.7,growl=.5)
def howl(w,d,p=1):a,m=SZ[w];b=250*(a**.72)*p;return voice(d,[(0,b*.72),(.14,b*1.5),(.24,b*1.42),(.62,b*1.46),(.84,b*1.2),(1,b*.78)],[(0,0),(.1,.75),(.3,1),(.75,.9),(1,0)],[(0,420*m),(.18,640*m),(.7,520*m),(1,380*m)],[(0,900*m),(.2,1080*m),(1,820*m)],breath=.05,rough=.004,tilt=1.35,vib=(5.2,.012))
def whine(w,d=.7):a,m=SZ[w];b=430*a**.6;return voice(d,[(0,b*1.5),(.2,b*1.9),(.5,b*1.55),(.7,b*1.7),(1,b*1.1)],[(0,0),(.15,.8),(.5,.55),(.7,.8),(1,0)],[(0,700*m),(1,600*m)],[(0,1500*m),(1,1400*m)],breath=.06,rough=.01,tilt=1.5,vib=(9,.02))
def yelp(w,d=.2):a,m=SZ[w];b=360*a**.7;return voice(d,[(0,b*1.3),(.2,b*2.5),(1,b*1.2)],[(0,0),(.08,1),(.4,.7),(1,0)],[(0,800*m),(1,600*m)],[(0,1700*m),(1,1300*m)],breath=.1,rough=.01,tilt=1.0)
def whoosh(d,a,b,pk=.5):
    n=int(d*SR);x=rng.standard_normal(n);y=np.zeros(n);K=14
    for i in range(K):
        c=a*(b/a)**((i+.5)/K);w=np.exp(-((np.linspace(0,1,n)-(i+.5)/K)/.09)**2);y+=bp(x,c*.7,c*1.4)*w
    y*=np.sin(np.linspace(0,np.pi,n)**(1 if pk==.5 else 1.0))**1.2;return y/np.abs(y).max()
def bell(f,d,h=((1,1),(2.01,.45),(3.02,.2),(4.2,.1))):t=np.arange(int(d*SR))/SR;y=sum(g*np.sin(2*np.pi*f*r*t)*np.exp(-t*(3.2/d)*(1+.5*r)) for r,g in h);y[:60]*=np.linspace(0,1,60);return y/np.abs(y).max()
def thud(f=70,d=.34):t=np.arange(int(d*SR))/SR;y=np.sin(2*np.pi*np.cumsum(f*(1+2.2*np.exp(-t*34)))/SR)*np.exp(-t*13)+.55*lp(rng.standard_normal(len(t)),900)*np.exp(-t*28);return np.tanh(1.7*y/np.abs(y).max())
def hop(p=1):t=np.arange(int(.15*SR))/SR;y=np.sin(2*np.pi*np.cumsum(300*p+900*p*(t/.15)**1.4)/SR)*np.sin(np.pi*t/.15);return y
def room(x,g=.2,d=1.3):n=int(d*SR);t=np.arange(n)/SR;ir=lp(rng.standard_normal(n),3400)*np.exp(-t*4.6);ir[:int(.03*SR)]=0;ir/=np.sqrt((ir**2).sum());N=len(x)+n;y=np.fft.irfft(np.fft.rfft(x,N)*np.fft.rfft(ir,N),N);x=np.pad(x,(0,n));return x+g*y
def mixat(L,d):
    y=np.zeros(int(d*SR)+1)
    for t,x,g in L:
        i=int(t*SR);k=min(len(x),len(y)-i)
        if k>0:y[i:i+k]+=x[:k]*g
    return y
# the parts a player hears
S={}
S['tang-talk']=mixat([(0,grr('tang',.3),.4),(.24,bark('tang',.95,.18),.85),(.5,bark('tang',1.08,.2,.5),.9)],.75)
S['tup-talk']=mixat([(0,bark('tup',1.1,.1),.7),(.15,bark('tup',.98,.1),.7),(.34,bark('tup',1.16,.11),.75),(.5,bark('tup',1.28,.13,.8),.85)],.68)
S['tueng-talk']=mixat([(0,bark('tueng',.95,.24,.45),1)],.3)
S['tup-alarm']=mixat([(0,bark('tup',1.0,.1),.75),(.14,bark('tup',1.15,.1),.8),(.28,bark('tup',1.36,.16,1.0),.95)],.5)
up=[523.25,659.25,783.99,1046.5]
S['merge']=mixat([(0,hop(.8),.28),(.1,hop(.95),.28),(.3,whoosh(.62,260,3800),.55),(.34,hop(1.35),.34)]+[(.42+i*.075,bell(f,.9),.24) for i,f in enumerate(up)]+[(.8,thud(82,.3),.62),(.82,bell(1567.98,1.3),.2),(.82,bell(1046.5,1.4),.24),(.82,bell(783.99,1.4),.22),(.84,whoosh(.42,3000,500),.3)],2.2)
S['howl']=room(mixat([(0,howl('tup',2.0),.62),(.22,howl('tueng',1.75,.86),.5),(.34,howl('tang',1.6,.93),.36)],2.15),.34,1.6)
S['tang-whine']=mixat([(0,whine('tang',.78),.7),(.62,grr('tueng',.4),.3)],1.05)
S['fall']=room(mixat([(0,yelp('tup',.24),.6),(.1,yelp('tang',.2),.55),(.2,yelp('tueng',.2),.5),(.44,thud(74),.85),(.53,thud(92,.26),.6),(.64,thud(120,.22),.5)]+[(.95+i*.13,bell(f,.5),.09) for i,f in enumerate([1975.5,2349.3,1760,2093,1568])],1.9),.1,.6)
for k,x in S.items():
    x=x if k in('merge','fall') else sosfilt(butter(2,75,'high',fs=SR,output='sos'),x)
    x=x/np.abs(x).max()*.89;S[k]=x;wavfile.write(O+k+'.wav',SR,(x*32767).astype(np.int16))
