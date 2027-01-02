"""the second clip file of the fight sounds (combo style): snd/fight2-1.mp3 + its table. Synthesised by private/fight2_make.py (kept as tools/fight2_synth.py). python3 tools/fight2_make.py OUT.mp3 OUT.json"""
import sys,os,json,wave,subprocess,tempfile
import numpy as np
P=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));D=tempfile.mkdtemp();subprocess.run([sys.executable,P+'/tools/fight2_synth.py',D],check=True)
w=wave.open(D+'/fight2.wav');SR=w.getframerate();y=np.frombuffer(w.readframes(w.getnframes()),'<i2')/32768.;ix=json.load(open(D+'/fight2.json'))
mark=np.zeros(int(.25*SR));n=int(.03*SR);mark[int(.1*SR):int(.1*SR)+n]=.8*np.sin(2*np.pi*2000*np.arange(n)/SR);gap=np.zeros(int(.09*SR));L=[mark];pos=mark.size;O={}
for k,V in ix.items():
    O['2'+k]=[]
    for a,d in V:
        x=y[int(a*SR):int((a+d)*SR)];O['2'+k].append([round((pos-int(.1*SR))/SR,4),round(x.size/SR,3),int(np.argmax(np.convolve(x*x,np.ones(441)/441,'same'))/SR*1000)]);L+=[x,gap];pos+=x.size+gap.size
z=np.concatenate(L);f=D+'/o.wav';w=wave.open(f,'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(z,-1,1)*32767).astype('<i2').tobytes());w.close()
subprocess.run(['ffmpeg','-y','-v','error','-i',f,'-ac','1','-ar','44100','-b:a','64k',sys.argv[1]],check=True);json.dump(O,open(sys.argv[2],'w'),separators=(',',':'));print('%.1f s'%(z.size/SR),os.path.getsize(sys.argv[1]))
