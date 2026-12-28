"""Soft tunes for the tomb, the cathedral, the star temple, the old factory, the towers and the arena. See map_music.py. usage: python3 tools/map_music3.py OUTDIR -> tune_dungeon tune_cathedral tune_starfall tune_mfactory tune_tower tune_arena .wav"""
from map_music2 import *
def organ(ms,v,L):  # small pipe organ, flute stops
    L2=L+.35;t=q(L2);o=np.zeros((2,t.size))
    for m in ms:
        f=hz(m)
        for c,d in((0,1.0),(1,1.0012)):o[c]+=sum(a*np.sin(2*np.pi*f*r*d*t+r+c) for r,a in((.5,.35),(1,1),(2,.42),(3,.1),(4,.16)) if f*r<5000)
    return o*np.minimum(1,t/.07)*np.clip((L2-t)/.35,0,1)*v/len(ms)
def bell(m,v):f=hz(m);t=q(6.5);return tail(sum(a*np.sin(2*np.pi*f*r*t+i)*np.exp(-t*k) for i,(r,a,k) in enumerate([(.5,.5,.45),(1,1,.7),(1.19,.5,.95),(1.5,.3,1.2),(2,.4,1.5),(2.74,.18,2.6)]))*np.minimum(1,t/.004),6.5,.6)*v
def tick(v,f=2400):t=q(.05);return (np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*1.62*t))*np.exp(-t*170)*np.minimum(1,t/.0008)*v
def ting(m,v):f=hz(m);t=q(.9);return tail((np.sin(2*np.pi*f*t)+.45*np.sin(2*np.pi*f*2.41*t)+.2*np.sin(2*np.pi*f*4.3*t))*np.exp(-t*8)*np.minimum(1,t/.0015),.9)*v
def horn(m,v,L):  # soft brass
    L=L+.2;t=q(L);f=hz(m);e=np.minimum(1,t/.11)*np.clip((L-t)/.2,0,1);b=.55+.45*np.minimum(1,t/.25);return sum(np.sin(2*np.pi*f*i*t+.2*i)/i**(1.15+.5*(1-b)*i**.3)/(1+(f*i/1000)**2) for i in range(1,10))*e*v
def low(r):return 36+r if r<8 else 24+r
def tomb(s,k,N,C,T,e):
    for i,m,n in N:
        t=T+i*e+hum(s);v=arc(i);L=n*e
        if k!=1:s.put(ney(m,.1*v,L,s.r),t,.1,1,.6)
        if k:s.put(cello(m-12,.1*v,L,s.r),t,-.2,1,.5)
        if k==1:s.put(oud(m,.15*v),t,.15,1,.45)
    for b,(r,ql) in enumerate(C):
        t=T+b*8*e;V=close(r,ql,50);s.put(pad(V,.1,8*e,s.r,460),t-.4,0,1,.6);s.put(bass(low(r),.13,6*e),t,0,1,.15);k and s.put(voice(V[:3],.07,8*e,s.r),t-.3,0,1,.85)
        for j,p in((0,0),(2,1),(3,2),(6,1)):s.put(oud(close(r,ql,45)[p]+(0 if p else 0),.12*s.r.uniform(.85,1.05)),t+j*e+hum(s),-.4,1,.4)
        s.put(drum(.12,70,6),t,0,1,.45);s.put(tek(s.r,.028,1700),t+5*e,.35,1,.6);k and s.put(drum(.06,96,9),t+3*e,.15,1,.45);b%4==3 and s.put(zill(.01),t+4*e,-.6,1,.9)
def nave(s,k,N,C,T,e):
    for i,m,n in N:
        t=T+i*e+hum(s)*.6;v=arc(i);L=n*e
        if k==0:s.put(organ([m],.1*v,L),t,.1,1,.6)
        if k==1:s.put(voice([m],.17*v,L,s.r),t-.1,.1,1,.8);s.put(harp(m,.05*v),t,-.3,1,.6)
        if k==2:s.put(voice([m-12,m],.17*v,L,s.r),t-.1,0,1,.8);s.put(organ([m],.045*v,L),t,.2,1,.7)
    for b,(r,ql) in enumerate(C):
        t=T+b*8*e;V=close(r,ql,52);s.put(organ(V[:3],.055 if k!=1 else .035,8*e-.1),t,0,1,.6);s.put(pad(V,.07,8*e,s.r,600),t-.3,0,1,.6);s.put(bass(low(r),.13,7*e),t,0,1,.2)
        if k:
            A=close(r,ql,57)
            for j,p in enumerate([0,1,2,3,2,1,2,1]):s.put(harp(A[p],.045*s.r.uniform(.8,1.05)),t+j*e+hum(s),-.4+.25*p,1,.6)
        if b%4==0:s.put(bell(45 if k<2 else 53,.05),t,.3,1,.9)
def stars(s,k,N,C,T,e):
    for i,m,n in N:
        t=T+i*e+hum(s)*.8;v=arc(i,24);L=n*e;s.put(glass(m,.1*v),t,.15*np.cos(i),1,.7)
        if k==0:s.put(box(m+12,.03*v),t+.01,.4,1,.9)
        if k in(1,3):s.put(piano(m,.17*v,L),t+.006,-.05,1,.5)
        if k in(2,4):s.put(voice([m-12,m],.13*v,L,s.r),t-.1,0,1,.8)
        if k>=3:s.put(bow(m-12,.05*v,L,s.r),t,-.3,1,.6)
    for b,(r,ql) in enumerate(C):
        t=T+b*6*e;V=close(r,ql,52);s.put(pad(V,.1,6*e,s.r,900),t-.3,0,1,.65);s.put(pad([V[-1]+12],.018,6*e,s.r,2200),t-.3,.4,1,.9);s.put(bass(low(r),.12,5*e),t,0,1,.15);A=close(r,ql,61)+[close(r,ql,61)[0]+12]
        for j,p in enumerate([0,2,4,3,1,2]):s.put(harp(A[p],.05*s.r.uniform(.75,1.05)),t+j*e+hum(s)*.5,-.5+.25*p,1,.6)
        if b%4==3:[s.put(box(x,.014),t+u*.09+2*e,-.6+.3*u,1,.95) for u,x in enumerate((104,100,99,95,92))]  # a falling star
def works(s,k,N,C,T,e):
    for i,m,n in N:
        t=T+i*e+hum(s)*.4;v=arc(i);L=n*e
        if k==0:s.put(marimba(m,.17*v),t,-.05,1,.35);s.put(box(m,.04*v),t,.2,1,.55)
        if k==1:s.put(guitar(m,.22*v,1.3),t,-.1,1,.3);s.put(box(m+12,.035*v),t,.3,1,.6)
        if k>=2:s.put(cello(m-12,.11*v,L,s.r),t,-.15,1,.45);s.put(box(m,.07*v),t,.2,1,.55)
        if k==3:s.put(marimba(m,.11*v),t,.05,1,.35)
    for b,(r,ql) in enumerate(C):
        t=T+b*8*e;V=close(r,ql,52);s.put(pad(V,.06,8*e,s.r,620),t-.2,0,1,.5);A=close(r,ql,60)
        for j,m,v in((0,low(r)+12,.2),(2,low(r)+19,.11),(4,low(r)+12,.16),(6,low(r)+19,.11)):s.put(guitar(m,v,.6),t+j*e,-.2,1,.15);j%4==0 and s.put(bass(low(r),.1,2*e),t+j*e,0,1,.05)
        for j,p in enumerate([0,2,1,3,0,2,1,3]):s.put(marimba(A[p],.032*s.r.uniform(.85,1.05)),t+j*e+e/2,.45,1,.45)
        for j in range(8):s.put(tick(.035 if j%2==0 else .02,2400 if j%2==0 else 1850),t+j*e,-.55 if j%2 else .55,1,.3)  # tick, tock
        if k:s.put(drum(.13,80,10),t,0,1,.15);s.put(drum(.09,80,10),t+4*e,0,1,.15);s.put(ting(91,.018),t+2*e,.6,1,.55);s.put(ting(86,.018),t+6*e,-.6,1,.55);b%4==3 and [s.put(tick(.03,1500+150*u),t+6*e+u*e/3,.3,1,.4) for u in range(5)]
def climb(s,k,N,C,T,e,hard=0):
    for i,m,n in N:
        t=T+i*e+hum(s)*.6;v=arc(i);L=n*e
        if k==0:s.put(piano(m,.27*v+.03,L),t,.05,1,.4);hard and s.put(horn(m-12,.13*v,L),t,-.1,1,.5)
        if k==1:s.put(horn(m-12,.19*v,L),t,-.1,1,.5);s.put(piano(m,.17*v+.03,L),t,.1,1,.4)
        if k==2:s.put(bow(m,.06*v,L,s.r),t,-.15,1,.55);s.put(cello(m-12,.09*v,L,s.r),t,-.3,1,.5);s.put(flute(m,.04*v,L,s.r),t,.25,1,.6)
        if k==3:s.put(horn(m-12,.17*v,L),t,-.1,1,.5);s.put(bow(m,.055*v,L,s.r),t,.1,1,.55);s.put(piano(m,.15*v+.03,L),t,.05,1,.4)
    for b,(r,ql) in enumerate(C):
        t=T+b*8*e;V=close(r,ql,52);s.put(pad(V,.07,8*e,s.r,760),t-.2,0,1,.5);A=[low(r)+12]+close(r,ql,57);k==3 and s.put(voice([x+12 for x in V[:3]],.06,8*e,s.r),t-.2,0,1,.8)
        for j,p in enumerate([0,2,3,2,1,2,4,2] if not hard else [0,2,2,3,0,2,3,4]):s.put(guitar(A[p],(.1+.03*hard)*s.r.uniform(.8,1.05)*(1.2 if j%4==0 else .85),1.4),t+j*e+hum(s)*.4,-.4,1,.25)
        s.put(bass(low(r),.13,3.4*e),t,0,1,.06);s.put(bass(low(r),.08,3*e),t+4*e,0,1,.06)
        if k or hard:
            for j,w in((0,.16),(3,.07),(4,.09),(6,.08)) if not hard else((0,.19),(2,.07),(3,.1),(4,.14),(6,.12),(7,.07)):s.put(taiko(w,62 if j in(0,4) else 80),t+j*e+hum(s)*.3,.1 if j%2 else -.1,1,.3)
            for j in((2,6) if not hard else (1,2,5,6)):s.put(tek(s.r,.03,1900),t+j*e,.3,1,.4)
if __name__=='__main__':
    A='A4 - - - C5 - - -|B4 - - - E4 - - -|A4 - - - C5 - D5 -|E5 - - - - - - -|F5 - - - E5 - - -|D5 - - - C5 - - -|B4 - - - G#4 - - -|A4 - - - - - - -';C='Am E Am7 Am FM7 Dm7 E Am'
    B='C5 - - - A4 - F4 -|E4 - G4 - C5 - - -|D5 - - - C5 - A4 -|E5 - - - C5 - - -|A4 - C5 - F5 - E5 -|D5 - - - F5 - D5 -|E5 - D5 - B4 - G#4 -|B4 - - - - - - -'
    piece2('tune_dungeon',30/72,8,[(A,C),(A,C),(B,'FM7 C Dm7 Am7 FM7 Dm7 E E')],45,tomb,rt=3.4,hall=1.0,lvl=-24,top=6000)
    A='A4 - C5 - E5 - - -|D5 - C5 - B4 - - -|C5 - D5 - E5 - A5 -|G#5 - - - - - . .|F5 - E5 - D5 - C5 -|B4 - C5 - D5 - - -|C5 - B4 - A4 - G#4 -|A4 - - - - - . .';C='Am G Am7 E FM7 G E Am'
    B='F5 - - - E5 - D5 -|D5 - E5 - F5 - G5 -|E5 - - - G5 - - -|C5 - - - E5 - - -|A5 - - - F5 - D5 -|E5 - - - G#4 - B4 -|C5 - D5 - E5 - C5 -|B4 - - - - - - -'
    piece2('tune_cathedral',30/76,8,[(A,C),(A,C),(B,'Dm7 G C Am7 Dm7 E Am7 E')],46,nave,rt=4.4,hall=1.05,lvl=-24,top=6500)
    A='B4 - E5 - G#5 -|F#5 - - - E5 -|C#5 - E5 - A5 -|G#5 - - - - -|A5 - G#5 - F#5 -|E5 - F#5 - G#5 -|F#5 - - - D#5 -|E5 - - - - -';C='E B AM7 E AM7 E B E'
    B='C#5 - - E5 - A5|G#5 - - D#5 - B4|A4 - - C#5 - F#5|F#5 - - D#5 - -|E5 - - G#5 - C#6|B5 - A5 - E5 -|F#5 - - E5 - F#5|D#5 - - B4 - -';D='AM7 G#m7 F#m7 B C#m7 AM7 Bs B'
    piece2('tune_starfall',30/112,6,[(A,C),(A,C),(B,D),(A,C),(B,D)],47,stars,rt=4.2,hall=1.1,lvl=-24,top=8500)
    A='D5 D5 . D5 F5 - D5 .|C5 C5 . C5 E5 - C5 .|A#4 A#4 . A#4 D5 - F5 -|A5 - G5 - F5 - E5 -|D5 D5 . D5 F5 - A5 .|G5 G5 . F5 E5 - C5 .|D5 - F5 - A5 - C6 -|D6 - - - . . . .';C='Dm C BbM7 A Dm7 C Dm7 Dm'
    B='Bb4 - D5 - G5 - F5 -|F5 - D5 - A4 - - -|D5 - F5 - Bb5 - A5 -|A5 - F5 - C5 - - -|Bb4 - D5 - G5 - Bb5 -|A5 - F5 - D5 - - -|E5 - C#5 - A4 - C#5 -|E5 - - - - - - -'
    piece2('tune_mfactory',30/110,8,[(A,C),(A,C),(B,'Gm7 Dm7 BbM7 F Gm7 Dm7 A A'),(A,C)],48,works,rt=1.9,hall=.65,lvl=-23.5,top=7500)
    A='E5 - D5 - C5 - B4 -|A4 - - - E4 - - -|F4 - A4 - C5 - E5 -|D5 - - - - - - -|E5 - D5 - C5 - B4 -|A4 - - - C5 - E5 -|F5 - E5 - D5 - B4 -|A4 - - - - - - -';C='Am Am7 FM7 G Am Am7 E Am'
    B='A5 - - - G5 - F5 -|G5 - - - D5 - G5 -|G5 - E5 - B4 - E5 -|C5 - E5 - A5 - - -|F5 - A5 - D5 - F5 -|E5 - C5 - A4 - - -|B4 - E5 - G#5 - B5 -|B5 - - - - - - -';D='FM7 G Em7 Am7 Dm7 Am7 E E'
    P4=[(A,C),(A,C),(B,D),(A,C)]
    piece2('tune_tower',30/104,8,P4,49,climb,rt=2.6,hall=.85,lvl=-23.5,top=7000)
    piece2('tune_arena',30/122,8,P4,50,lambda *a:climb(*a,hard=1),rt=1.8,hall=.7,lvl=-22.5,top=7500)
