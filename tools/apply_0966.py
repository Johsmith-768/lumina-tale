# v0.9.66: GM device test (new src/js/27b_gpu_probe.js) to find what fills "การ์ดจอ/อื่น" on phones:
# 7 setups x 5 s (normal, no shadowBlur, no 'lighter', no atmosphere passes/#atmo, hidden HUD, 1x resolution, all off).
# Opaque canvas option (getContext alpha:false) behind localStorage lumina-cvop, GM toggle + reload.
import sys;sys.path.insert(0,'tools')
from srcpatch import rep,done
rep("const cv=$('#cv'),main=cv.getContext('2d');let g=main;","const cv=$('#cv'),main=cv.getContext('2d',(()=>{try{if(localStorage.getItem('lumina-cvop')==='1')return{alpha:false}}catch(e){}})());let g=main;")
rep("<b>${PERF?'เปิด':'ปิด'}</b></button>`}",
    "<b>${PERF?'เปิด':'ปิด'}</b></button>${PERF?`<button data-gmgpu=\"1\" style=\"width:100%;margin:0 0 6px\">🧪 ทดสอบการ์ดจอ (~35 วินาที, อยู่นิ่งๆ)</button><button data-gmcvop=\"1\" style=\"width:100%;margin:0 0 8px\">ผืนผ้าใบทึบ (alpha:false): <b>${CVOP?'เปิด':'ปิด'}</b> · รีโหลดเอง</button>`:''}`}")
rep(" if(d.gmperf){"," if(d.gmgpu){closeDlg();setTimeout(gpuProbe,300);return true}\n if(d.gmcvop){CVOP=CVOP?0:1;try{localStorage.setItem('lumina-cvop',CVOP?'1':'0')}catch(e){}toast(CVOP?'เปิดผืนผ้าใบทึบ · รีโหลดหน้าเพื่อใช้':'ปิดผืนผ้าใบทึบ · รีโหลดหน้าเพื่อใช้');if(gmTab==='mod')modUI();else gmUI2();return true}\n if(d.gmperf){")
rep("#atmo{position:fixed;inset:0;pointer-events:none;overflow:hidden}","#atmo{position:fixed;inset:0;pointer-events:none;overflow:hidden}\nbody.gpNoHud>*:not(#cv):not(#gpP):not(#atmo){visibility:hidden!important}")
rep("const VER='0.9.65',NEWSD='17 ธ.ค.',NEWSN=51;","const VER='0.9.66',NEWSD='18 ธ.ค.',NEWSN=51;")
done()
