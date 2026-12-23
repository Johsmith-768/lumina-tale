# v0.9.963 part 2: warm the robot's sprites in the quiet moments after the call; knight's own hits glow blue like its sword. (Run after apply_09963.py)
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from srcpatch import rep,done
rep("while(MFC.size>=72)","while(MFC.size>=100)");rep("(MFC, at most 72,","(MFC, at most 100,")
rep("for(const k of LFK){RBF[k]=t=>mfDraw(k,'f',t);","""/* mfWarm: one hidden pose every 70 ms after the call (idle, walk, then the skills), so the first step or shot does not stutter */
function mfWarm(M,t){if(g!==main||M._wi>57||t-(M._wt||0)<70)return;M._wt=t;const i=M._wi=(M._wi|0)+1,n=i-1,T=6.28319,k=M.k,A=n<10?null:n<22?{mv:1,wk:(n-10+.5)/12*T}:{atk:{i:(n-22)/12|0,p:((n-22)%12+.5)/12}},key=k+(n<10?'i'+n:n<22?'w'+(n-10):'a'+((n-22)/12|0)+'_'+(n-22)%12)+(k==='strider'?MFPK:'');if(MFC.has(key))return;
 const q=n-10;mfSpr(key,()=>MF.SD[k](n<10?{ph:n/10*T,g:1}:n<22?{ph:q/12*T,g:1,mv:1,wk:q/12*T}:{ph:.7,g:1,atk:A.atk}))}
for(const k of LFK){RBF[k]=t=>mfDraw(k,'f',t);""")
rep("if(M&&LFS[M.k]){const a=t-M.t0","if(M&&LFS[M.k]){mfWarm(M,t);const a=t-M.t0")
rep("if(k==='knight')VFX('slash',m.rx,my,0,0,300,{pal:'gold'","if(k==='knight')VFX('slash',m.rx,my,0,0,300,{pal:'ice'")
done()
