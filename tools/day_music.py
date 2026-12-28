"""Day music with the soft instruments of night_music.py, for the town, the forest and the mountain top: the present tunes, then the middle part of the night tunes, so that day and night belong together.
usage: python3 tools/day_music.py OUTDIR -> day_town day_forest day_peak .wav"""
from night_music import *
def guitar(m,v,L=1.9):  # nylon strings
    f=hz(m);t=q(L);x=sum(np.sin(np.pi*i*.21)/i**1.05*np.sin(2*np.pi*f*i*t*(1+.00008*i*i))*np.exp(-t*(1.5+.62*i)*(f/220)**.45) for i in range(1,12) if f*i<8000);return tail(x*np.minimum(1,t/.003),L)*v
def marimba(m,v):f=hz(m);t=q(1.3);return tail((np.sin(2*np.pi*f*t)*np.exp(-t*4.2)+.24*np.sin(2*np.pi*f*3.93*t)*np.exp(-t*15)+.06*np.sin(2*np.pi*f*9.2*t)*np.exp(-t*40))*np.minimum(1,t/.002),1.3)*v
def glock(m,v):f=hz(m);t=q(2.);return tail((np.sin(2*np.pi*f*t)*np.exp(-t*2.6)+.16*np.sin(2*np.pi*f*2.76*t)*np.exp(-t*8))*np.minimum(1,t/.002),2.)*v
def shaker(rng,v,L=.07):
    n=int(L*SR);x=rng.normal(size=n);X=rfft(x);F=rfftfreq(n,1/SR);x=irfft(X*np.exp(-((F-5200)/1500)**2),n);t=np.arange(n)/SR;return x/np.abs(x).max()*np.minimum(1,t/.018)*np.clip((L-t)/.045,0,1)*v
def drum(v,f=92,d=9):t=q(.5);return tail(np.sin(2*np.pi*(f*t+f*.35*(1-np.exp(-t*30))/30))*np.exp(-t*d)*np.minimum(1,t/.004),.5)*v
def bow(m,v,L,rng):  # one soft string line
    L=L+.25;t=q(L);f=hz(m)*(1+.003*np.clip((t-.25)/.4,0,1)*np.sin(2*np.pi*5.2*t));o=0
    for d in(-4,0,5):
        ph=2*np.pi*np.cumsum(f*2**(d/1200))/SR+rng.uniform(0,6)
        for i in range(1,8):o=o+np.sin(i*ph)/i/(1+(hz(m)*i/1500)**2)
    return o/3*np.minimum(1,t/.14)*np.clip((L-t)/.25,0,1)*v
SC=[0,2,4,5,7,9,11]
def third(m):o,p=divmod(m,12);return m-4 if p not in SC else (lambda i:12*(o-(i<2))+SC[(i-2)%7])(SC.index(p))
def strum(s,ms,v,t,up=0):
    for j,m in enumerate(ms[::-1] if up else ms):s.put(guitar(m,v*(.9**j)*s.r.uniform(.9,1.05)),t+j*.014,-.35,1,.25)
def town(s,k,N,C,T,e):
    prev=None
    for i,m,n in N:
        t=T+i*e+hum(s)*.8;v=arc(i)*(1 if i%4==0 else .9);L=n*e
        if k==0:s.put(flute(m,.1*v,L,s.r,prev if n<3 else None),t,.12,1,.42)
        elif k==1:s.put(piano(m,.27*v+.05,L),t,.08,.9,.32);i>=32 and s.put(flute(third(m),.045*v,L,s.r),t,-.3,1,.5)
        elif k==2:s.put(bow(m-12,.085*v,L,s.r),t,-.25,1,.5);s.put(piano(m,.2*v+.04,L),t+.008,.1,.8,.35)
        else:s.put(flute(m,.085*v,L,s.r),t,.15,1,.42);s.put(piano(m,.14*v+.03,L),t,.05,.9,.32);i%8==0 and s.put(glock(m+12,.05),t,.45,1,.6);i>=32 and s.put(bow(third(m)-0,.03*v,L,s.r),t,-.35,1,.5)
        prev=m
    for b,(r,ql) in enumerate(C):
        t=T+b*8*e;V=close(r,ql,55);lo=36+r if r<8 else 24+r
        s.put(pad(V,.05+.025*(k>1),8*e,s.r,800),t-.2,0,1,.4)
        for j,m in((0,lo),(4,lo+7 if lo+7<48 else lo-5)):s.put(guitar(m,.2,1.4)+.0,t+j*e+hum(s)*.5,0,1,.1);s.put(bass(m,.085,3*e),t+j*e,0,1,.05)
        for j,u,w in((2,0,.052),(3,1,.026),(6,0,.052),(7,1,.03)):strum(s,close(r,ql,59),w,t+j*e+hum(s)*.4,u)
        if k:
            for j in range(8):s.put(shaker(s.r,.03 if j%2 else .015),t+j*e+hum(s)*.3,.4,1,.2)
            s.put(drum(.11),t,0,1,.12);s.put(drum(.06,120,13),t+4*e,.1,1,.15);k>1 and s.put(drum(.04,120,13),t+7*e,.1,1,.15)
def forest(s,k,N,C,T,e):
    prev=None;pe=-9
    for i,m,n in N:
        t=T+i*e+hum(s)*.8;v=arc(i);L=n*e;s.put(flute(m,.12*v,L,s.r,prev if pe==i else None),t,.15,1,.55);prev=m;pe=i+n
        if k==1:s.put(harp(m-12,.09*v),t,-.2,1,.45)
        if k==2 and n>=2:s.put(bow(m-12,.045*v,L,s.r),t,-.3,1,.55)
    for b,(r,ql) in enumerate(C):
        t=T+b*8*e;s.put(pad(close(r,ql,53),.08,8*e,s.r,640),t-.25,0,1,.5);s.put(bass(36+r if r<8 else 24+r,.12,5*e),t,0,1,.1);s.put(bass(36+r if r<8 else 24+r,.06,2*e),t+5*e,0,1,.1)
        A=close(r,ql,57);A=A+[A[0]+12]
        for j,p in enumerate([0,2,1,3,2,4,3,2]):s.put(marimba(A[p]-(0),.075*s.r.uniform(.75,1.05)*(1.15 if j in(0,3,6) else .85)),t+j*e+hum(s)*.5,-.4,1,.4);(j%2==0) and s.put(harp(A[p]+12,.032),t+j*e+hum(s),.45,1,.55)
        if k:s.put(drum(.11,86),t,0,1,.2);s.put(drum(.055,130,12),t+3*e,.2,1,.25);s.put(drum(.07,104,11),t+6*e,-.1,1,.25);[s.put(shaker(s.r,.013),t+j*e,.35,1,.3) for j in(2,4,7)]
def peak(s,k,N,C,T,e):
    for i,m,n in N:
        t=T+i*e+hum(s);v=arc(i);L=n*e;s.put(piano(m,.27*v+.04,L),t,.05,1,.5)
        if k:s.put(flute(m,.05*v,L,s.r),t+.01,-.2,1,.7)
        if n>=5:s.put(glass(m+12,.03),t+3*e,.55,1,.9)
    for b,(r,ql) in enumerate(C):
        t=T+b*8*e;V=close(r,ql,55);s.put(pad(V,.13,8*e,s.r,900),t-.4,0,1,.6);k and s.put(pad([V[-1]+12],.022,8*e,s.r,2000),t-.3,.3,1,.8);s.put(bass(36+r if r<8 else 24+r,.12,7*e),t,0,1,.15)
        A=[V[0]-12 if V[0]>57 else V[0]]+close(r,ql,60)+[close(r,ql,60)[0]+12]
        for j,p in enumerate([0,2,3,4,5,4,3,2]):s.put(harp(A[p],(.085 if k else .07)*s.r.uniform(.8,1.05)),t+j*e+hum(s),-.45+.17*p,1,.5)
        if k==2:s.put(drum(.07,70,6),t,0,1,.4)
if __name__=='__main__':
    A='E5 - G5 - C6 - B5 A5|G5 - E5 - D5 - - -|F5 - A5 - C6 - B5 A5|G5 - - - - - . .|E5 F5 G5 - A5 G5 E5 C5|D5 - E5 - F5 - E5 D5|C5 - E5 - G5 - A5 B5|C6 - - - . . . .'
    B='A5 - - G5 F5 - - E5|G5 - - F5 D5 - - -|G5 - - E5 B4 - - D5|C5 - - - A4 - - -|A4 - C5 - F5 - - E5|D5 - - E5 G5 - - -|E5 - - - D5 - C5 -|D5 - - - G5 - - -'
    piece('day_town',106,[(A,'C G F C Am Dm7 G C'),(A,'Ca9 G FM7 C Am7 Dm7 G C'),(B,'FM7 G Em7 Am7 FM7 G Am7 Gs'),(A,'Ca9 G FM7 Em7 Am7 Dm7 Gs Ca9')],15,town,rt=1.5,hall=.6,lvl=-22,top=9000)
    FA='D5 - - F5 E5 - D5 C5|A4 - - - - - . .|D5 - - F5 G5 - A5 -|C6 - B5 - A5 - - -|G5 - F5 - E5 - D5 -|C5 - D5 - E5 - - -|F5 - E5 - D5 - C5 A4|D5 - - - - - . .'
    FB='F5 - - D5 F5 - A5 -|G5 - - E5 C5 - - -|E5 - - C5 E5 - G5 -|F5 - - - D5 - - -|D5 - G5 - Bb5 - A5 G5|E5 - - - C5 - E5 -|D5 - F5 - A5 - - -|A5 - - G5 E5 - C#5 -'
    piece('day_forest',88,[(FA,'Dm7 Am7 Dm7 FM7 G C FM7 Dm'),(FA,'Dm7 Am7 Dm7 FM7 G C FM7 Dm'),(FB,'BbM7 C Am7 Dm7 Gm7 Am7 BbM7 A')],16,forest,rt=2.2,hall=.8,lvl=-23,top=8000)
    PA='G5 - - - E5 - D5 -|C5 - - - - - . .|E5 - - - G5 - A5 -|G5 - - - - - . .|A5 - G5 - E5 - D5 -|C5 - D5 - E5 - - -|D5 - - - G4 - - -|C5 - - - - - . .'
    PB='E5 - - - A5 - G5 -|E5 - - - C5 - - -|G5 - - - E5 - D5 -|D5 - - - - - . .|E5 - - - A5 - B5 -|G5 - - - E5 - - -|A5 - G5 - E5 - C5 -|D5 - - - - - . .'
    piece('day_peak',72,[(PA,'Ca9 Am7 FM7 Ca9 FM7 Ca9 Gs Ca9'),(PA,'Am7 Em7 FM7 Ca9 FM7 Am7 Gs Ca9'),(PB,'Am7 FM7 Ca9 Gs Am7 Em7 FM7 Gs')],17,peak,rt=3.2,hall=.95,lvl=-24,top=8500)
