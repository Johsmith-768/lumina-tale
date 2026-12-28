"""Night music for the town, the forest and the mountain top. The first part is the day tune of the place (SONGS in 07_audio_ui.js, 22f_peak.js), slower and softer; the second part is new.
All instruments are computed here. Every piece is a seamless loop. usage: python3 tools/night_music.py OUTDIR -> night_town night_forest night_peak .wav"""
import numpy as np,sys,re,wave
from numpy.fft import rfft,irfft,rfftfreq
SR=48000;out=sys.argv[1];NT=dict(C=0,D=2,E=4,F=5,G=7,A=9,B=11)
def midi(n):m=re.match(r'([A-G])([#b]?)(\d)$',n);return 12*(int(m[3])+1)+NT[m[1]]+{'#':1,'b':-1,'':0}[m[2]]
hz=lambda m:440*2**((m-69)/12)
Q={'':[0,4,7,12],'m':[0,3,7,12],'M7':[0,4,7,11],'m7':[0,3,7,10],'a9':[0,4,7,14],'s':[0,5,7,12],'7':[0,4,7,10]}
def chord(c):m=re.match(r'([A-G])([#b]?)(.*)$',c);r=NT[m[1]]+{'#':1,'b':-1,'':0}[m[2]];return r,Q[m[3]]
class P:
    def __init__(s,sec,seed):s.N=int(round(sec*SR));s.r=np.random.default_rng(seed);s.dry=np.zeros((2,s.N));s.wet=np.zeros((2,s.N))
    def put(s,x,t,pan=0.,v=1.,wet=.35):
        i=(int(round(t*SR))+np.arange(x.shape[-1]))%s.N;a=(pan+1)*np.pi/4
        for c,k in((0,np.cos(a)*1.414),(1,np.sin(a)*1.414)):y=(x if x.ndim==1 else x[c])*v*k;np.add.at(s.dry[c],i,y*(1-wet*.6));np.add.at(s.wet[c],i,y*wet)
    def save(s,name,rt,hall,lvl,top):
        F=rfftfreq(s.N,1/SR);n=int(rt*1.5*SR);e=np.exp(-6.9*np.arange(n)/(rt*SR))*np.minimum(1,np.arange(n)/(.03*SR));o=[]
        for c in 0,1:H=np.zeros(s.N);H[:n]=s.r.normal(size=n)*e;h=rfft(H)/np.sqrt((H*H).sum());o.append(irfft((rfft(s.dry[c])+rfft(s.wet[c])*h/(1+(F/2600)**2)*hall)*(F>28)/(1+(F/top)**4)**.5,s.N))
        o=np.array(o);o/=np.sqrt((o*o).mean());o*=10**(lvl/20);pk=np.abs(o).max();o=np.where(np.abs(o)>.7,np.sign(o)*(.7+.25*np.tanh((np.abs(o)-.7)/.25)),o)
        w=wave.open(f'{out}/{name}.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((o.T*32767).astype('<i2').tobytes());print(name,'%.2f s peak %.2f'%(s.N/SR,pk))
q=lambda L:np.arange(int(L*SR))/SR
def tail(x,L,r=.12):t=q(L)[:x.shape[-1]];return x*np.clip((L-t)/r,0,1)
def piano(m,v,hold):  # felt piano: few high partials, two strings that beat slowly
    f=hz(m);L=min(6.,hold+1.6);t=q(L);x=0
    for i in range(1,9):
        fi=f*i*np.sqrt(1+.0004*i*i)
        if fi>9000:break
        a=i**-1.75*np.exp(-(i-1)*(1.05-v)*.55);d=.55*(f/262)**.45*(1+.42*(i-1));x=x+a*(np.sin(2*np.pi*fi*t)*np.exp(-d*t)+.6*np.sin(2*np.pi*fi*1.0009*t+1)*np.exp(-d*.7*t))
    k=np.exp(-np.maximum(0,t-hold)*3.2);n=np.random.default_rng(m).normal(size=t.size);n=np.convolve(n,np.ones(40)/40,'same')*np.exp(-t*70)*.5;return tail((x*k+n)*np.minimum(1,t/.007),L)*v
def harp(m,v):
    f=hz(m);t=q(3.2);x=sum(np.sin(np.pi*i*.32)/i**1.25*np.sin(2*np.pi*f*i*t)*np.exp(-t*(1.1+.75*i)*(f/300)**.4) for i in range(1,8) if f*i<9000);return tail(x*np.minimum(1,t/.004),3.2)*v
def box(m,v):  # music box
    f=hz(m);t=q(3.6);x=np.sin(2*np.pi*f*t)*np.exp(-t*1.5)+.22*np.sin(2*np.pi*f*3.0*t)*np.exp(-t*4.5)+.13*np.sin(2*np.pi*f*5.93*t)*np.exp(-t*10);return tail(x*np.minimum(1,t/.0025),3.6)*v
def glass(m,v):  # soft bell for the mountain
    f=hz(m);t=q(5.5);x=sum(a*np.sin(2*np.pi*f*r*t+i)*np.exp(-t*k) for i,(r,a,k) in enumerate([(1,1,.75),(1.002,.6,.7),(2.0,.25,1.4),(2.76,.12,2.8),(4.1,.05,5)]));return tail(x*np.minimum(1,t/.012),5.5,.5)*v
def flute(m,v,L,rng,prev=None):  # wooden flute with breath and a late vibrato
    L=L+.12;t=q(L);f=hz(m)*np.ones(t.size)
    if prev:f*=2**((prev-m)/12*np.exp(-t/.022))
    vb=np.clip((t-.35)/.5,0,1);f*=1+.0045*vb*np.sin(2*np.pi*4.9*t);ph=2*np.pi*np.cumsum(f)/SR;e=np.minimum(1,t/.085)**1.3*np.clip((L-t)/.16,0,1)**1.2*(1-.12*np.exp(-t*3))*(1+.07*vb*np.sin(2*np.pi*4.9*t+.6))
    n=rng.normal(size=t.size);X=rfft(n);F=rfftfreq(t.size,1/SR);c=hz(m);n=irfft(X*(np.exp(-((F-c*1.0)/(c*.22))**2)+.35*np.exp(-((F-c*2.1)/(c*.7))**2)),t.size);n/=np.abs(n).max()
    return (np.sin(ph)+.2*np.sin(2*ph)+.075*np.sin(3*ph)+.02*np.sin(4*ph)+n*(.05+.16*np.exp(-t*16)))*e*v
def pad(ms,v,L,rng,bright=900):  # slow strings, stereo
    L2=L+1.6;t=q(L2);e=np.minimum(1,t/1.3)**1.4*np.clip((L2-t)/1.6,0,1)**1.3;o=np.zeros((2,t.size))
    for m in ms:
        for c in 0,1:
            for d in(-5,4):
                f=hz(m+(d+rng.normal()*1.5)/100)
                for i in range(1,7):
                    if f*i<4500:o[c]+=np.sin(2*np.pi*f*i*t+rng.uniform(0,6.28))/i/(1+(f*i/bright)**2)
    return o*e*v/len(ms)
def bass(m,v,L):t=q(L+.4);f=hz(m);return (np.sin(2*np.pi*f*t)+.28*np.sin(4*np.pi*f*t)+.07*np.sin(6*np.pi*f*t))*np.minimum(1,t/.03)*np.exp(-t*.55)*np.clip((L+.4-t)/.4,0,1)*v
def mel(s):
    T=s.replace('|',' ').split();r=[]
    for i,k in enumerate(T):
        if k in'-.':continue
        n=1
        while i+n<len(T) and T[i+n]=='-':n+=1
        r.append((i,midi(k),n))
    assert len(T)%8==0,len(T);return r,len(T)
def close(r,qs,lo):return sorted(lo+(r+x-lo)%12 for x in qs)  # chord notes gathered just above lo, so that the pad moves little
def piece(name,bpm,parts,seed,fn,**kw):
    e=30/bpm;bars=sum(mel(p[0])[1]//8 for p in parts);s=P(bars*8*e,seed);b0=0
    for k,(m,ch) in enumerate(parts):N,n=mel(m);C=[chord(c) for c in ch.split()];assert len(C)==n//8,(len(C),n//8);fn(s,k,N,C,b0*8*e,e);b0+=n//8
    s.save(name,**kw)
hum=lambda s:s.r.normal()*.009
def arc(i,n=32):x=(i%n)/n;return .78+.22*np.sin(np.pi*x)
def town(s,k,N,C,T,e):
    prev=None
    for i,m,n in N:
        t=T+i*e+hum(s);v=arc(i)*(1 if i%8==0 else .88)
        if k==0:s.put(box(m,.17*v),t,.12,1,.6)
        elif k==1:s.put(piano(m,.3*v+.02,n*e),t,.05,.95,.45);(n>=4) and s.put(box(m+12,.03*v),t+e*2,.4,1,.8)
        else:s.put(piano(m,.27*v+.02,n*e),t,.05,.95,.45);s.put(flute(m-12,.045*v,n*e,s.r,prev),t+.02,-.3,1,.7);prev=m-12
    for b,(r,ql) in enumerate(C):
        t=T+b*8*e;L=8*e;V=close(r,ql,55);s.put(pad(V,.1 if k else .07,L,s.r,700),t-.25,0,1,.5);s.put(bass(36+r if r<8 else 24+r,.15,L*.9),t,0,1,.1)
        A=[48+r if r<7 else 36+r]+[x for x in close(r,ql,60)];pat=[0,2,3,4,3,2,1,2] if k else [0,None,2,None,3,None,2,None]
        for j,p in enumerate(pat):
            if p is not None:s.put(harp(A[min(p,len(A)-1)],(.085 if k else .075)*s.r.uniform(.8,1.05)),t+j*e+hum(s),-.35+.1*p,1,.45)
def forest(s,k,N,C,T,e):
    prev=None;pe=-9
    for i,m,n in N:
        t=T+i*e+hum(s);v=arc(i);s.put(flute(m-(0 if k else 0),.13*v,n*e,s.r,prev if pe==i else None),t,.15,1,.62);prev=m;pe=i+n
        if k and n>=2 and i%8==0:s.put(harp(m-12,.05),t+.03,.4,1,.6)
    for b,(r,ql) in enumerate(C):
        t=T+b*8*e;L=8*e;s.put(pad(close(r,ql,53),.12,L,s.r,560),t-.3,0,1,.55);s.put(bass(36+r if r<8 else 24+r,.13,L*.9),t,0,1,.12)
        A=[48+r if r<7 else 36+r]+close(r,ql,57)+[close(r,ql,57)[0]+12];pat=[0,None,2,3,None,4,None,3] if not k else [0,2,3,4,5,4,3,2]
        for j,p in enumerate(pat):
            if p is not None:s.put(harp(A[min(p,len(A)-1)],.1*s.r.uniform(.75,1.05)),t+j*e+hum(s),-.45+.14*p,1,.5)
def peak(s,k,N,C,T,e):
    for i,m,n in N:
        t=T+i*e+hum(s);v=arc(i);s.put(glass(m,.12*v),t,.1*np.sin(i),1,.75);s.put(piano(m-12,.13*v,n*e),t+.012,-.1,1,.6)
        if n>=5:s.put(glass(m+12,.022),t+e*3,.6,1,.95);s.put(glass(m+7 if (m+7)%12 in(0,2,4,7,9) else m+12,.016),t+e*4,-.6,1,.95)
    for b,(r,ql) in enumerate(C):
        t=T+b*8*e;L=8*e;V=close(r,ql,55);s.put(pad(V,.15,L,s.r,620),t-.5,0,1,.65);s.put(pad([V[-1]+12],.018,L,s.r,1500),t-.3,.3,1,.9);s.put(bass(36+r if r<8 else 24+r,.12,L*.95),t,0,1,.2)
        for j,p in((0,0),(3,2),(5,3)):s.put(harp(close(r,ql,60)[min(p,3)],.045),t+j*e+hum(s),.5-.33*p,1,.7)
if __name__=='__main__':
    A='E5 - G5 - C6 - B5 A5|G5 - E5 - D5 - - -|F5 - A5 - C6 - B5 A5|G5 - - - - - . .|E5 F5 G5 - A5 G5 E5 C5|D5 - E5 - F5 - E5 D5|C5 - E5 - G5 - A5 B5|C6 - - - . . . .'
    piece('night_town',69,[(A,'Ca9 G FM7 Ca9 Am7 Dm7 G Ca9'),(A,'Am7 Em7 FM7 Ca9 Am7 Dm7 Gs Ca9'),('A5 - - G5 F5 - - E5|G5 - - F5 D5 - - -|G5 - - E5 B4 - - D5|C5 - - - A4 - - -|A4 - C5 - F5 - - E5|D5 - - E5 G5 - - -|E5 - - - D5 - C5 -|C5 - - - - - . .','FM7 G Em7 Am7 FM7 Gs Ca9 Ca9')],5,town,rt=2.4,hall=.9,lvl=-25,top=7000)
    piece('night_forest',60,[('D5 - - F5 E5 - D5 C5|A4 - - - - - . .|D5 - - F5 G5 - A5 -|C6 - B5 - A5 - - -|G5 - F5 - E5 - D5 -|C5 - D5 - E5 - - -|F5 - E5 - D5 - C5 A4|D5 - - - - - . .','Dm7 Am7 Dm7 FM7 G C FM7 Dm'),('F5 - - D5 F5 - A5 -|G5 - - E5 C5 - - -|E5 - - C5 E5 - G5 -|F5 - - - D5 - - -|D5 - G5 - Bb5 - A5 G5|E5 - - - C5 - E5 -|D5 - F5 - A5 - - -|A5 - - G5 E5 - C#5 -','BbM7 C Am7 Dm7 Gm7 Am7 BbM7 A')],6,forest,rt=3.0,hall=1.0,lvl=-25,top=6500)
    piece('night_peak',54,[('G5 - - - E5 - D5 -|C5 - - - - - . .|E5 - - - G5 - A5 -|G5 - - - - - . .|A5 - G5 - E5 - D5 -|C5 - D5 - E5 - - -|D5 - - - G4 - - -|C5 - - - - - . .','Ca9 Am7 FM7 Ca9 FM7 Ca9 Gs Ca9'),('E5 - - - A5 - G5 -|E5 - - - C5 - - -|G5 - - - E5 - D5 -|D5 - - - - - . .|E5 - - - A5 - B5 -|G5 - - - E5 - - -|A5 - G5 - E5 - C5 -|D5 - - - - - . .','Am7 FM7 Ca9 Gs Am7 Em7 FM7 Gs')],7,peak,rt=4.2,hall=1.15,lvl=-26,top=7500)
