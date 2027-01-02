"""which five notes (major pentatonic) fit each tune best: for the combo notes of 38zzi2. python3 tools/tune_keys.py -> {tune: semitones from C, -6..5}"""
import glob,subprocess,os,json
import numpy as np
P=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));SR=11025;N=8192;O={};F=np.fft.rfftfreq(N,1/SR);ok=(F>110)&(F<2200);pc=np.round(12*np.log2(np.maximum(F,1)/261.6256)).astype(int)%12;off=np.abs(12*np.log2(np.maximum(F,1)/261.6256)-np.round(12*np.log2(np.maximum(F,1)/261.6256)));ok&=off<.3
for f in sorted(glob.glob(P+'/src/snd/*-1.mp3')):
    n=os.path.basename(f)[:-6]
    if n.split('_')[0] not in('day','night','tune'):continue
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','s16le','-'],capture_output=True).stdout,'<i2')/32768.;C=np.zeros(12)
    for i in range(0,x.size-N,N//2):
        S=np.abs(np.fft.rfft(x[i:i+N]*np.hanning(N)));c=np.bincount(pc[ok],S[ok],12);C+=c/(c.sum()+1e-9)
    C/=C.sum();s=[sum(C[(r+k)%12] for k in(0,2,4,7,9)) for r in range(12)];o=np.argsort(s)[::-1];r=int(o[0]);O[n]=(r+6)%12-6;print(n,'CDbDEbEFGbGAbABbB'and r,'%.2f next %d %.2f worst %.2f'%(s[r],o[1],s[o[1]],min(s)))
print(json.dumps(O,separators=(',',':')))
