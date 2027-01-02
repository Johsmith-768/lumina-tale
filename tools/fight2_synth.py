"""livelier fight sounds: fight2.wav/json in OUTDIR, used by fight2_make.py"""
import sys,os
src=open(os.path.dirname(os.path.abspath(__file__))+'/fight_make.py').read();D=sys.argv[1]
exec(src[:src.index('# ---------- swings')]);r=np.random.default_rng(99665)
def fat(x,k=2.2):return np.tanh(x/np.abs(x).max()*k)/np.tanh(k)
def snap(k=1):return burst(.03,1800*k,7500*k,.0045,.0003)
def up(d,a,b,w=.5):return sweep(d,[(0,a),(1,b)],w,.86,1.8)
# swings: shorter, sharper than now, so the hit comes sooner
for i in range(3):
    k=u(.95,1.06)
    add('sw',mix(.2,(sweep(.15,[(0,900*k),(.5,4200*k),(1,1500*k)],.45,.5),1)),-25)
    add('swh',mix(.3,(sweep(.24,[(0,260*k),(.55,1500*k),(1,420*k)],.55,.56),1)),-23)
    # the body: crack, meat, and a low punch that the phone speaker still shows (120-240 Hz with overtones)
    add('punch',fat(mix(.26,(thump(.24,330*k,92*k,.06,.022),1),(thump(.2,165*k,56*k,.07,.03),.6),(burst(.09,260,1700,.02),.55),(snap(k),.5)),2.6),-16,.1)
    add('slash',mix(.34,(fat(sweep(.16,[(0,7800*k),(.25,4700*k),(1,1900*k)],.5,.06,1.),1.6),1),(ring(.3,[2960*k,4180*k,5570*k],[.07,.05,.035],[.6,.5,.3]),.16),(snap(k),.35)),-20,.14,11000)
    add('smash',fat(mix(.42,(thump(.4,240*k,50*k,.11,.035),1.1),(burst(.14,160,1100,.035),.7),(grains(.3,140,700,2600,.006,lambda x:np.exp(-x*4)),.16,.01),(snap(.7*k),.4)),2.8),-15,.16)
    add('thunk',fat(mix(.22,(ring(.14,[410*k,905*k,1490*k],[.03,.018,.01]),.7),(thump(.14,260*k,95*k,.035),.8),(snap(k),.5)),2),-18,.1)
# critical: a tiny suck of air, then the crack, glass on top, a deep boom under it
for i in range(2):
    k=u(.97,1.03)
    add('crit',mix(.75,(fat(mix(.5,(thump(.48,260*k,42*k,.14,.04),1.1),(burst(.2,300,2600,.04),.7),(snap(k),.9)),3),.8),(sweep(.34,[(0,8200*k),(.15,5200*k),(1,1300*k)],.55,.05,1.1),.5),(ring(.6,[1568*k,2093*k,3136*k,4186*k],[.18,.15,.1,.07],[.6,.5,.35,.2]),.13,.008),(grains(.5,70,3000,7000,.02,lambda q:np.exp(-q*4)),.1,.02)),-13,.24,11000)
# combo step: a bright pluck, played higher with each blow (C D E G A ...); made on C5
n=.4;t=t_(n);f=523.25;add('note',(np.sin(2*np.pi*f*t+1.8*np.exp(-t/.03)*np.sin(2*np.pi*f*3*t))*np.exp(-t/.09)+.35*np.sin(2*np.pi*2*f*t)*np.exp(-t/.06)+.12*np.sin(2*np.pi*4*f*t)*np.exp(-t/.03))*np.minimum(1,t/.001),-22,.25,10000)
# a monster falls: pop, then three quick notes up and coins of light
for i in range(2):
    k=1
    add('ko',mix(.75,(fat(mix(.3,(thump(.28,420,70,.06,.03),1),(burst(.1,400,2400,.025),.6)),2.4),.75),*[(ring(.34,[q,q*2.003,q*3.01],[.13,.07,.03],[1,.35,.12],.002),.2,d) for q,d in((1046.5,.05),(1318.5,.105),(1568,.16),(2093,.215))],(grains(.4,60,3500,8000,.014,lambda q:np.exp(-q*3)),.06,.2)),-16.5,.25,11000)
# many at once: a short brass shout C-G-C
def brass(m,d):
    t=t_(d);o=np.zeros(t.size)
    for q in m:
        for dt in(-.004,.004):
            ph=q*(1+dt)*t;o+=2*(ph%1)-1
    X=np.minimum(1,t/.018)*np.minimum(1,(d-t)/.06);return lp(o/len(m),2600)*X
add('multi',mix(1.25,(brass([261.6,392,523.3],.13),.3),(brass([349.2,440,698.5],.13),.3,.14),(brass([392,493.9,784],.13),.32,.28),(brass([523.3,659.3,1046.5],.6),.36,.42),(thump(.5,120,48,.16),.7,.42),(burst(.6,3000,9000,.16,.002),.16,.42)),-15,.3,9000)
# the big skill: wind up 0.62 s, silence for a blink, then the blow
add('rise',mix(.66,(up(.62,300,5200,.5),1),(lp(np.sin(2*np.pi*np.cumsum(110*2**(t_(.62)/.62*2.2))/SR)*(t_(.62)/.62)**1.5,3000),.5)),-19,.1)
add('boom',mix(1.9,(fat(mix(1.5,(thump(1.4,170,31,.38,.09),1.2),(burst(.5,120,1500,.11),.8),(snap(.8),.8)),3.2),.9),(sweep(1.1,[(0,7000),(.1,3600),(1,320)],.6,.03,1.3),.5),(grains(1.5,110,500,3200,.009,lambda q:np.exp(-q*3)),.16,.06),(ring(1.2,[523.3,784,1046.5,1568],[.4,.32,.22,.14],[.5,.4,.3,.2]),.13,.01)),-11.5,.35,10000)
add('hurt',fat(mix(.26,(thump(.22,220,60,.06),1),(burst(.1,260,1400,.03,.001),.6)),2),-18)
ix={};gap=np.zeros(int(.06*SR));L=[];pos=0
for nme,V in C.items():
    ix[nme]=[]
    for x in V:ix[nme].append([round(pos/SR,4),round(x.size/SR,3)]);L+=[x,gap];pos+=x.size+gap.size
def save(f,y,ch=1):
    w=wave.open(f,'wb');w.setnchannels(ch);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(y,-1,1)*32767).astype('<i2').tobytes());w.close()
y=np.concatenate(L);print('clips %.1fs peak %.2f'%(y.size/SR,abs(y).max()));save(D+'/fight2.wav',y);json.dump(ix,open(D+'/fight2.json','w'),separators=(',',':'))
