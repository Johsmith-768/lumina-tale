"""Soft tunes for the windy canyon, the volcano and the sunken city. See map_music.py. usage: python3 tools/map_music2.py OUTDIR -> tune_canyon tune_volcano tune_abyss .wav"""
from map_music import *
def cello(m,v,L,rng):  # low and warm
    L=L+.3;t=q(L);f=hz(m)*(1+.0035*np.clip((t-.3)/.5,0,1)*np.sin(2*np.pi*4.8*t));ph=2*np.pi*np.cumsum(f)/SR;o=0
    for d in(0,3):o=o+sum(np.sin(i*ph*2**(d/1200)+d*i)/i**1.1/(1+(hz(m)*i/1100)**2)*(1+.6*np.exp(-((hz(m)*i-420)/160)**2)) for i in range(1,12))
    return o/2*np.minimum(1,t/.16)*np.clip((L-t)/.3,0,1)*v
def dulcimer(m,v):f=hz(m);t=q(2.2);return tail(sum(a*np.sin(2*np.pi*f*r*t)*np.exp(-t*k) for r,a,k in((1,1,2.2),(1.003,.7,2.0),(2.002,.5,3.4),(3.01,.28,5),(4.02,.14,7)))*np.minimum(1,t/.0025),2.2)*v
def taiko(v,f=58):t=q(1.1);return tail((np.sin(2*np.pi*(f*t+f*.5*(1-np.exp(-t*22))/22))*np.exp(-t*4.6)+.3*np.sin(2*np.pi*f*1.6*t)*np.exp(-t*9))*np.minimum(1,t/.004),1.1)*v
def canyon(s,k,N,C,T,e):
    prev=None
    for i,m,n in N:
        t=T+i*e+hum(s)*.8;v=arc(i);L=n*e
        if k!=1:
            x=ney(m,.095*v,L,s.r,prev if n<3 else None);s.put(x,t,.05,1,.45)
            for j,(g,p) in enumerate(((.26,.75),(.11,-.7))):s.put(x*g,t+(j+1)*3*e,p,1,.8)  # the far wall answers
        else:s.put(guitar(m,.27*v,2.4),t,-.05,1,.4);s.put(dulcimer(m,.07*v),t,.2,1,.5);i%8==0 and n>=2 and s.put(ney(m,.04*v,L,s.r),t,.4,1,.7)
        if k==2:s.put(bow(m-12,.05*v,L,s.r),t,-.3,1,.55)
        prev=m
    for b,(r,ql) in enumerate(C):
        t=T+b*8*e;lo=36+r if r<8 else 24+r;V=close(r,ql,54);s.put(pad(V,.06,8*e,s.r,760),t-.2,0,1,.5);s.put(bass(lo,.12,4*e),t,0,1,.08);s.put(bass(lo+7,.07,2.6*e),t+5*e,0,1,.08)
        A=[lo+12]+close(r,ql,57)
        for j,p in enumerate([0,2,3,1,4,2,3,2]):s.put(guitar(A[min(p,4)],.095*s.r.uniform(.8,1.05)*(1.2 if j in(0,3,6) else .85),1.8),t+j*e+hum(s)*.5,-.4,1,.28)
        if k or b>=4:
            for j,w in((0,.13),(3,.07),(5,.1)):s.put(drum(w,84,8),t+j*e+hum(s)*.4,.1,1,.25)
            for j in(1,2,4,6,7):s.put(shaker(s.r,.02 if j in(2,6) else .012),t+j*e,.35,1,.25)
        if b%4==0:[s.put(glock(x,.014),t+u*.13+5*e,.6-.15*u,1,.8) for u,x in enumerate((86,90,93,98))]
def volcano(s,k,N,C,T,e):
    for i,m,n in N:
        t=T+i*e+hum(s)*.7;v=arc(i);L=n*e
        s.put(cello(m-12,.15*v,L,s.r),t,-.12,1,.42)
        if k in(1,3):s.put(dulcimer(m,.1*v),t,.25,1,.45)
        if k>=2:s.put(voice([m-12,m],.09*v,L,s.r),t-.1,.1,1,.7)
        if k==3:s.put(bow(m,.03*v,L,s.r),t,.35,1,.6)
    for b,(r,ql) in enumerate(C):
        t=T+b*8*e;lo=36+r if r<8 else 24+r;V=close(r,ql,50);s.put(pad(V,.07,8*e,s.r,560),t-.2,0,1,.5);k>=2 and s.put(voice([x+12 for x in V[:3]],.07,8*e,s.r),t-.2,0,1,.8)
        for j,w in((0,.17),(3,.09),(4,.12),(6,.1)):s.put(bass(lo,w*.7,1.6*e),t+j*e,0,1,.08);s.put(guitar(lo+12,w*.7,1.),t+j*e+hum(s)*.4,-.25,1,.2)
        A=close(r,ql,62)
        for j,p in enumerate([0,1,2,1,3,1,2,1]):s.put(harp(A[p]-(12 if j%4==0 else 0),.035*s.r.uniform(.8,1.1)),t+j*e+hum(s)*.4,.5,1,.5)
        if k:
            for j,w in((0,.17),(3,.07),(6,.1)):s.put(taiko(w),t+j*e+hum(s)*.3,-.05,1,.35)
            b%2 and s.put(taiko(.06,74),t+7*e,.3,1,.4)
            for j in(2,5):s.put(tek(s.r,.022,1500),t+j*e,.3,1,.45)
        elif b%2==0:s.put(taiko(.13),t,0,1,.45)
def abyss(s,k,N,C,T,e):
    for i,m,n in N:
        t=T+i*e+hum(s);v=arc(i);L=n*e;s.put(glass(m,.1*v),t,.12*np.cos(i),1,.75)
        if k!=1:s.put(piano(m-12,.13*v,L),t+.01,-.1,1,.6)
        if k:s.put(voice([m-12] if k==1 else [m-12,m],.13*v,L,s.r),t-.12,-.15,1,.8)
    for b,(r,ql) in enumerate(C):
        t=T+b*8*e;V=close(r,ql,50);s.put(pad(V,.13,8*e,s.r,480),t-.5,0,1,.65);s.put(bass(36+r if r<8 else 24+r,.13,7*e),t,0,1,.2);A=close(r,ql,57)+[close(r,ql,57)[0]+12]
        up=[0,1,2,3,4,3,2,1] if b%2==0 else [4,3,2,1,0,1,2,3]
        for j,p in enumerate(up):s.put(harp(A[p],(.03+.03*np.sin(np.pi*(j+.5)/8))*(1.2 if k else .9)),t+j*e+hum(s),-.5+.25*p,1,.6)
        if b%4==2:s.put(glass(A[4]+12,.02),t+5*e,.7,1,.95)
        if b%2==0:s.put(taiko(.05,46),t,0,1,.6)
if __name__=='__main__':
    A='D5 - A4 - D5 E5 F#5 -|E5 - D5 - C5 - A4 -|G4 - A4 - C5 - D5 E5|D5 - - - - - . .|A5 - G5 - F#5 - E5 D5|C5 - D5 - E5 - G5 -|F#5 - E5 - D5 - C5 A4|D5 - - - - - . .'
    B='B4 - D5 - G5 - - -|F#5 - E5 - D5 - A4 -|C5 - E5 - G5 - E5 -|E5 - D5 - C5 - - -|D5 - G5 - B5 - - -|A5 - F#5 - D5 - - -|E5 - G5 - C6 - B5 A5|A5 - - - - - . .'
    piece2('tune_canyon',30/98,8,[(A,'D C G D D C Am7 D'),(A,'D C G D D C Am7 D'),(B,'G D Am7 C G D C D')],35,canyon,rt=2.2,hall=.8,lvl=-23.5,top=7500)
    A='D5 - F5 - A5 - G5 F5|E5 - - - C5 - - -|D5 - F5 - A5 - C6 A5|G5 - - - - - . .|A5 - G5 - F5 - E5 D5|C#5 - E5 - A4 - - -|D5 - F5 - E5 - C#5 -|D5 - - - . . . .';AC='Dm C Dm7 C Dm A BbM7 Dm'
    AC2='Dm C Dm7 C Dm A A Dm'
    B='D5 - - - G5 - F5 -|F5 - E5 - D5 - - -|D5 - F5 - Bb5 - A5 -|G5 - E5 - C5 - - -|Bb4 - D5 - G5 - - -|A5 - F5 - D5 - - -|F5 - D5 - Bb4 - D5 -|C#5 - - - E5 - - -'
    piece2('tune_volcano',30/112,8,[(A,AC2),(A,AC2),(B,'Gm7 Dm7 BbM7 C Gm7 Dm7 BbM7 A'),(A,AC2)],36,volcano,rt=2.2,hall=.8,lvl=-23.5,top=6500)
    A='D5 - - F5 A5 - - -|G5 - F5 - E5 - - -|C5 - - D5 E5 - - -|A4 - - - - - . .|D5 - - F5 A5 - C6 -|B5 - A5 - G5 - - -|F5 - E5 - D5 - C5 -|D5 - - - - - . .'
    B='D5 - - - F5 - A5 -|G5 - - - E5 - - -|C5 - E5 - G5 - - -|F5 - E5 - D5 - - -|D5 - F5 - Bb5 - - -|A5 - G5 - F5 - D5 -|E5 - - - C#5 - - -|E5 - - - - - . .'
    piece2('tune_abyss',30/72,8,[(A,'Dm7 C Am7 Dm7 Dm7 G Dm7 Dm'),(A,'Dm7 C Am7 Dm7 Dm7 G Dm7 Dm'),(B,'BbM7 C Am7 Dm7 BbM7 Dm7 A A')],37,abyss,rt=4.4,hall=1.15,lvl=-24.5,top=6000)
