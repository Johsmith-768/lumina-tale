# v0.99643 one file with the voices and effects of the guard post. usage: wolf_make.py DIR_WITH_WAVS OUT.mp3 OUT.json  (the wavs come from tools/wolf_voice.py)
import sys,json,subprocess,wave,numpy as np
from scipy.io import wavfile
from scipy.signal import resample_poly
D,O,J=sys.argv[1:4];SR=32000;gap=np.zeros(int(.08*SR));mark=np.zeros(int(.25*SR));mark[int(.1*SR):int(.13*SR)]=.8*np.sin(2*np.pi*2000*np.arange(int(.13*SR)-int(.1*SR))/SR);L=[mark];pos=mark.size;ix={}
for k,f in dict(tueng='tueng-talk',tang='tang-talk',tup='tup-talk',alarm='tup-alarm',merge='merge',howl='howl',whine='tang-whine',fall='fall').items():
    r,x=wavfile.read(D+'/'+f+'.wav');x=resample_poly(x/32768,320,441);ix[k]=[round((pos-int(.1*SR))/SR,4),round(x.size/SR,3)];L+=[x,gap];pos+=x.size+gap.size
y=np.concatenate(L);wavfile.write('/tmp/wolf.wav',SR,(np.clip(y,-1,1)*32767).astype('<i2'));subprocess.run(['ffmpeg','-y','-loglevel','error','-i','/tmp/wolf.wav','-ac','1','-b:a','56k',O],check=True);json.dump(ix,open(J,'w'),separators=(',',':'));print(y.size/SR,ix)
