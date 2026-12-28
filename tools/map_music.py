"""Soft tunes for the desert, the glowing mushroom wood and the ice castle: the present tune of the map, then a new middle part. Instruments from night_music.py and day_music.py.
usage: python3 tools/map_music.py OUTDIR -> tune_desert tune_mushwood tune_icecastle .wav"""
from day_music import *
def mel2(s,bl):
    T=s.replace('|',' ').split();r=[];assert len(T)%bl==0,(len(T),bl)
    for i,k in enumerate(T):
        if k in'-.':continue
        n=1
        while i+n<len(T) and T[i+n]=='-':n+=1
        r.append((i,midi(k),n))
    return r,len(T)//bl
def piece2(name,e,bl,parts,seed,fn,**kw):
    P2=[(mel2(m,bl),[chord(c) for c in ch.split()]) for m,ch in parts];s=P(sum(n for(_,n),_ in P2)*bl*e,seed);b=0
    for k,((N,n),C) in enumerate(P2):assert len(C)==n,(len(C),n);fn(s,k,N,C,b*bl*e,e);b+=n
    s.save(name,**kw)
def oud(m,v,L=1.7):  # short, woody, two strings a hair apart
    f=hz(m);t=q(L);x=0
    for d in(1,1.0025):x=x+sum(np.sin(np.pi*i*.13)/i**.95*np.sin(2*np.pi*f*d*i*t*(1+.0001*i*i))*np.exp(-t*(2.3+.8*i)*(f/200)**.4) for i in range(1,13) if f*i<7000)
    return tail(x*np.minimum(1,t/.002),L)*v*.6
def ney(m,v,L,rng,prev=None):  # reed flute: more breath, slides into the note
    x=flute(m,v,L,rng,prev if prev else m-1);t=np.arange(x.size)/SR;n=rng.normal(size=x.size);X=rfft(n);F=rfftfreq(x.size,1/SR);n=irfft(X*np.exp(-((F-hz(m)*2)/(hz(m)*.9))**2),x.size);return x+n/np.abs(n).max()*v*.13*np.minimum(1,t/.06)*np.clip((L-t)/.15,0,1)
def tek(rng,v,f=2100):n=int(.09*SR);t=np.arange(n)/SR;x=rng.normal(size=n);X=rfft(x);F=rfftfreq(n,1/SR);x=irfft(X*np.exp(-((F-f)/900)**2),n);return x/np.abs(x).max()*np.exp(-t*55)*np.minimum(1,t/.001)*v
def zill(v):t=q(1.4);return tail(sum(a*np.sin(2*np.pi*f*t+i)*np.exp(-t*k) for i,(f,a,k) in enumerate([(3150,1,3.4),(3178,.7,3.2),(5230,.4,6),(7480,.2,9)]))*np.minimum(1,t/.002),1.4)*v
def voice(ms,v,L,rng):  # far choir on "oo"
    L2=L+1.4;t=q(L2);o=np.zeros((2,t.size))
    for m in ms:
        for c in 0,1:
            for d in(-6,1,7):
                f=hz(m+d/100)*(1+.004*np.sin(2*np.pi*(4.6+.1*d)*t+rng.uniform(0,6)));ph=2*np.pi*np.cumsum(f)/SR+rng.uniform(0,6)
                for i in range(1,6):fr=hz(m)*i;o[c]+=np.sin(i*ph)/i*(np.exp(-((fr-380)/260)**2)+.25*np.exp(-((fr-850)/220)**2))
    return o*np.minimum(1,t/1.1)**1.3*np.clip((L2-t)/1.4,0,1)*v/len(ms)
def desert(s,k,N,C,T,e):
    prev=None
    for i,m,n in N:
        t=T+i*e+hum(s)*.8;v=arc(i);L=n*e
        if k!=1:s.put(ney(m-(12 if k==0 and 0 else 0),.095*v,L,s.r,prev if n<3 else None),t,.12,1,.5)
        if k==1:
            s.put(oud(m-12,.25*v),t,-.1,1,.3)
            if n>=3:
                for j in range(1,n):s.put(oud(m-12,.09*v*(.9**j)),t+j*e,-.1,1,.3)
        if k==2 and n>=2:s.put(oud(m-12,.17*v),t+.01,-.3,1,.3)
        prev=m
    for b,(r,ql) in enumerate(C):
        t=T+b*8*e;lo=36+r if r<8 else 24+r;s.put(pad([52,59],.05,8*e,s.r,620),t-.2,0,1,.5);s.put(pad(close(r,ql,55),.045,8*e,s.r,700),t-.2,0,1,.5)
        for j,m,v in((0,lo,.24),(3,lo+12,.13),(4,lo+7,.15),(6,lo,.17),(7,lo+12,.1)):s.put(oud(m+(12 if m<40 else 0),v),t+j*e+hum(s)*.5,-.35,1,.22);j in(0,4) and s.put(bass(m,.07,2.4*e),t+j*e,0,1,.05)
        if k or b>=4:
            for j,w in((0,.15),(3,.06),(4,.1)):s.put(drum(w,78,7),t+j*e+hum(s)*.4,.08,1,.25)
            for j,w in((2,.05),(5,.035),(6,.055),(7,.02)):s.put(tek(s.r,w),t+j*e+hum(s)*.4,.25,1,.3)
        if b%4==3:s.put(zill(.016),t+4*e,.55,1,.7)
def mush(s,k,N,C,T,e):
    for i,m,n in N:
        t=T+i*e+hum(s);v=arc(i);L=n*e
        if k!=2:s.put(marimba(m-12,.2*v),t,-.08,1,.4);s.put(box(m,.085*v),t+.006,.15,1,.65)
        if k:s.put(flute(m-12,.075*v,L,s.r),t+.01,.1 if k==2 else -.3,1,.6)
        if k==2:s.put(box(m+12,.03*v),t+.02,.35,1,.85);s.put(marimba(m-12,.1*v),t,-.2,1,.4)
    for b,(r,ql) in enumerate(C):
        t=T+b*8*e;V=close(r,ql,52);s.put(pad(V,.1,8*e,s.r,560),t-.35,0,1,.6);s.put(bass(36+r if r<8 else 24+r,.13,6*e),t,0,1,.12)
        A=close(r,ql,64);A+=[A[0]+12]
        for j,p in((1,0),(2,2),(4,1),(5,3),(7,2)) if k!=1 else((0,0),(1,2),(2,4),(3,1),(4,3),(5,2),(6,4),(7,1)):s.put(marimba(A[p]-(12 if j%2 else 0),.05*s.r.uniform(.75,1.05)),t+j*e+hum(s),.5-.25*p,1,.55)
        if b%2:s.put(glass(A[3],.02),t+3*e,-.6,1,.95);s.put(glass(A[1]+12,.013),t+4.5*e,.65,1,.95)  # like drops that shine
        if k:s.put(drum(.075,74,8),t,0,1,.3);s.put(drum(.03,120,14),t+5*e,.2,1,.4)
def ice(s,k,N,C,T,e):
    for i,m,n in N:
        t=T+i*e+hum(s)*.8;v=arc(i,24);L=n*e;s.put(box(m,.13*v),t,.12,1,.6)
        if k in(1,3):s.put(glass(m-12,.07*v),t+.01,-.15,1,.7);n>=4 and s.put(box(m+12,.026),t+2*e,.45,1,.9)
        if k in(2,4):s.put(bow(m-12,.07*v,L,s.r),t,-.2,1,.6)
        if k==4:s.put(flute(m,.04*v,L,s.r),t+.01,.25,1,.7)
    for b,(r,ql) in enumerate(C):
        t=T+b*6*e;V=close(r,ql,52);s.put(pad(V,.085,6*e,s.r,900),t-.25,0,1,.6);k>1 and s.put(voice([x+12 for x in V[:3]],.1,6*e,s.r),t-.2,0,1,.8);s.put(bass(36+r if r<8 else 24+r,.13,4.5*e),t,0,1,.15)
        A=close(r,ql,59)
        if k%2==0 and k<4:
            for j in(2,4):[s.put(harp(x,.036),t+j*e+u*.012+hum(s)*.4,.3-.2*u,1,.5) for u,x in enumerate(A[1:])]
        else:
            for j,p in enumerate([0,1,2,3,2,1]):s.put(harp(A[p],.062*s.r.uniform(.8,1.05)),t+j*e+hum(s)*.5,-.45+.28*p,1,.55)
if __name__=='__main__':
    D='E5 - F5 - G#5 - A5 -|B5 - A5 G#5 F5 - E5 -|E5 - F5 - G#5 - B5 -|C6 - B5 A5 G#5 - - -|A5 - G#5 - F5 - E5 -|D5 - E5 - F5 - - -|E5 F5 E5 D5 C5 - B4 -|E5 - - - - - . .'
    DB='A5 - - B5 C6 - B5 A5|G#5 - F5 - E5 - - -|A5 - - B5 C6 - D6 -|C6 - B5 A5 B5 - - -|D6 - C6 - B5 - A5 -|A5 - G#5 - F5 - E5 D5|F5 - E5 - D5 - C5 -|E5 - - - - - . .'
    piece2('tune_desert',30/96,8,[(D,'E F E Am Dm Am F E'),(D,'E F E Am Dm Am F E'),(DB,'Am E Am E Dm E F E')],25,desert,rt=1.9,hall=.7,lvl=-23.5,top=6000)
    M='E5 - G5 - B5 - A5 G5|E5 - - - D5 - . .|C5 - E5 - G5 - A5 -|B5 - - - - - . .|A5 - G5 - E5 - D5 -|C5 - D5 - E5 - G5 -|F#5 - E5 - D5 - B4 -|E5 - - - - - . .'
    MB='G5 - - F#5 E5 - B4 -|C5 - - E5 G5 - - -|F#5 - - E5 D5 - A4 -|B4 - - - - - . .|A4 - C5 - E5 - F#5 G5|B5 - A5 - G5 - E5 -|F#5 - G5 - A5 - F#5 -|B5 - - - - - . .'
    piece2('tune_mushwood',30/80,8,[(M,'Em7 CM7 G D Am7 CM7 D Em'),(M,'Em7 CM7 G D Am7 CM7 D Em'),(MB,'Em7 CM7 D G Am7 Em7 D Bs')],26,mush,rt=3.0,hall=1.0,lvl=-24,top=7500)
    I='E5 - - - B4 -|G5 - - - F#5 E5|F#5 - - - D5 -|B4 - - - - -|C5 - - - E5 -|A5 - - - G5 F#5|G5 - E5 - D#5 -|E5 - - - - -';IC='Em Em D Bm C Am B Em'
    IB='G5 - - B5 - A5|F#5 - - D5 - -|E5 - - G5 - F#5|D5 - - - - -|E5 - - C5 - E5|D5 - - G5 - B5|A5 - G5 - E5 -|F#5 - - D#5 - -';BC='G D Em Bm7 CM7 G Am7 B'
    piece2('tune_icecastle',30/112,6,[(I,IC),(I,IC),(IB,BC),(I,IC),(IB,BC)],27,ice,rt=3.6,hall=1.05,lvl=-24,top=9000)
