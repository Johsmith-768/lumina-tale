# v0.99630: katar fights: fewer pictures (128 -> 48 swings), made ahead, no live drawing after hit 3 or when a swing starts while still walking; the A/B log tells how many pictures were made and how full the shelf is
import os
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
def ed(f,L,root='src/'):
    p=D+root+f;s=open(p,encoding='utf8',newline='').read()
    for a,b in L:
        assert s.count(a)==1,(f,s.count(a),a[:90]);s=s.replace(a,b)
    open(p,'w',encoding='utf8',newline='').write(s)
ed('js/16_hud_dialog_draw.js',[
 ("HFMAX=((+navigator.deviceMemory||4)>=6?42:25)*1024*1024","HFMAX=((+navigator.deviceMemory||4)>=6?42:(+navigator.deviceMemory||4)>=4?36:25)*1024*1024"),
 ("function hStore(c,o,t,S,atk,busy,wq,mine,id){","function hStore(c,o,t,S,atk,busy,wq,mine,id){/* v0.99630: a swing that begins while the feet still move uses the standing swing, and once the blade is back the walk goes on; it was drawn anew in every frame */if(mine&&atk&&o.mv){if(t-o.atkA>300)atk=false;else o=Object.assign({},o,{mv:false})}"),
 ("h3=NH?o.h3P:null,hd=","KT=wt0(c,o)==='katar'&&!jyJob(c);let h3=NH?o.h3P:null;/* katar: the pose of hit 3 belongs to its own swing only */if(KT&&h3&&!(atk&&Math.abs(h3.t-o.atkA)<60))h3=null;const hd="),
 ("Math.floor(o.atkA/97)%2:0,n=lv>=10&&mine?2:1,","KT&&near?0:Math.floor(o.atkA/97)%2:0,n=lv>=10&&mine&&!KT?2:1,"),
 ("if(wt0(c,o)!=='katar')add('a',16*na);","if(wt0(c,o)==='katar')add('k',48);else add('a',16*na);"),
 (" else if(z==='b'){t2=T0+"," else if(z==='k'){/* left, right, hit 3 */const w=i>>4;o2.atkA=97*(32400+(w===1?1:0))+1;if(w===2)o2.h3P={k:'katar',t:o2.atkA};t2=o2.atkA+((i&15)+.5)*30;atk=true}\n else if(z==='b'){t2=T0+")])
ed('js/27b_gpu_probe.js',[
 ("GP.res.push([GPC[cur[0]][0],fps,b,fps-b,dr,ok,GP.lt/sec,st,GP.bst[GP.bst.length-1]||0])","GP.res.push([GPC[cur[0]][0],fps,b,fps-b,dr,ok,GP.lt/sec,st,GP.bst[GP.bst.length-1]||0,(HFN-GP.hn)*60/sec])"),
 ("GP.base.push(fps);","GP.base.push(fps);(GP.bn=GP.base.length<2?[]:GP.bn).push(Math.round((HFN-GP.hn)*60/sec));"),
 ("t0=ts;GP.st=","t0=ts;GP.hn=HFN;GP.st="),
 ("'draw '+r[4].toFixed(1)]","'draw '+r[4].toFixed(1),'new '+(r[9]||0).toFixed(0)]"),
 ("+'\\nbase '+","+' | shelf '+Math.round(HFB/1048576)+'/'+Math.round(HFMAX/1048576)+' MB '+HFS.size+' mem '+(navigator.deviceMemory||'?')+' '+(me&&me.eq.wing?'wings':'no wings')+' '+(me&&der(me).wt||'')+'\\nnew/min '+(GP.bn||[]).join(' ')+'\\nbase '+")])
p=D+'src/js/39_start_news.js';s=open(p,encoding='utf8').read();i=s.find('const NEWS=[');j=s.find("'];",i)
s=s[:j]+"','🗡️ สู้ด้วยคาทาร์ลื่นขึ้น ภาพท่าฟันเตรียมไว้ก่อนเริ่มสู้"+s[j:]
s=s.replace("VER='0.99629'","VER='0.99630'").replace('NEWSN=284','NEWSN=285');open(p,'w',encoding='utf8').write(s)
