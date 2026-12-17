P='/home/claude/work/proj/'
s=open(P+'index.html').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:100],s.count(a));s=s.replace(a,b)
rep("const EMG={};function emiSpr(rgb){const k=rgb.join(',');","const EMG={};let EMGn=0;function emiSpr(rgb){const k=rgb.map(v=>Math.min(255,Math.round(v/51)*51)).join(',');if(!EMG[k]&&EMGn>300){for(const q in EMG)delete EMG[q];EMGn=0}if(!EMG[k])EMGn++;")
open(P+'index.html','w').write(s);print('ok')
s=open(P+'index.html').read()
# halo rays: pre-rendered per hue step instead of 15 gradients per frame
i=s.index('function hatHalo(');j=s.index('\nfunction',i+5)
new='''const HALOC={};function haloSpr(b){let c=HALOC[b];if(c)return c;c=HALOC[b]=document.createElement('canvas');c.width=c.height=216;const x=c.getContext('2d');x.translate(108,108);x.scale(3,3);const N=14;
 for(let i=0;i<N;i++){const a=i/N*6.283,long=i%2===0,len=long?33:23,w=long?3.4:2.4,[r,g2,bb]=hsl2((i*360/N+b*15)%360,1,.58),al=long?.62:.48;x.save();x.rotate(a);const gr=x.createLinearGradient(0,-9,0,-len);gr.addColorStop(0,`rgba(${r},${g2},${bb},${al})`);gr.addColorStop(1,`rgba(${r},${g2},${bb},0)`);x.fillStyle=gr;x.beginPath();x.moveTo(-1,-9);x.lineTo(-w,-len);x.lineTo(w,-len);x.lineTo(1,-9);x.closePath();x.fill();x.restore()}return c}
function hatHalo(l,t){if(!(l>=10)||GFX<1)return;emiPush({k:'halo',l});const cy=-43;g.save();g.translate(0,cy);g.globalCompositeOperation='lighter';
 const [r0,g0,b0]=hsl2((t/8)%360,1,.78),ga=g.globalAlpha;g.globalAlpha=ga*.32;g.drawImage(emiSpr([r0,g0,b0]),-24,-24,48,48);g.globalAlpha=ga;
 g.globalCompositeOperation='source-over';g.rotate(t/2600);const sc=1+.07*Math.sin(t/380);g.drawImage(haloSpr(Math.floor(((t/6)%360)/15)),-36*sc,-36*sc,72*sc,72*sc);
 g.rotate(-t/2600);g.lineWidth=1.2;g.strokeStyle=`rgba(${r0},${g0},${b0},${.35+.15*Math.sin(t/400)})`;g.beginPath();g.arc(0,0,15.5,0,7);g.stroke();
 for(let i=0;i<5;i++){const p=((t/1600)+i/5)%1,a=i*1.256+t/1900,d=14+p*20,s=.8+1.6*(1-p),[r,g2,b]=hsl2((i*72+t/6)%360,1,.72);g.globalAlpha=ga*(1-p);g.fillStyle=`rgb(${r},${g2},${b})`;const x=Math.cos(a)*d,y=Math.sin(a)*d;g.fillRect(x-s,y-.5,s*2,1);g.fillRect(x-.5,y-s,1,s*2)}
 g.restore()}'''
s=s[:i]+new+s[j:]
# dynamic resolution: when frames are slow, render fewer pixels (keeps the chosen graphics level)
rep("let W=0,H=0,DPR=1,Z=1,GFX=2,CROWD=0,NORIM=0;","let W=0,H=0,DPR=1,Z=1,GFX=2,CROWD=0,NORIM=0,DRS=1;")
rep("function resize(){DPR=Math.min(GFX===2&&CROWD?1.5:[1,1.5,2][GFX],devicePixelRatio||1);","function resize(){DPR=Math.min(GFX===2&&CROWD?1.5:[1,1.5,2][GFX],devicePixelRatio||1);DPR=Math.max(Math.min(1,DPR),DPR*DRS);")
rep("/* auto quality: only while the player has never picked a graphics level themselves */","""/* v0.8.34 dynamic resolution: slow frames -> render fewer pixels (sharpness only, effects stay); fast again -> back up */
{let fs=0,fn=0,fl=0,t0=0,good=0;const st=[1,.85,.72,.6];let k=0;
 const tick=t=>{if(fl&&me&&!document.hidden){const d=t-fl;if(d<250){fs+=d;fn++}if(!t0)t0=t;if(t-t0>2000){const a=fn>20?fs/fn:0;
   if(a>21&&k<st.length-1){k++;good=0;DRS=st[k];resize()}else if(a&&a<14.5&&k>0){if(++good>=3){k--;good=0;DRS=st[k];resize()}}else good=0;fs=0;fn=0;t0=t}}fl=t;requestAnimationFrame(tick)};requestAnimationFrame(tick)}
/* auto quality: only while the player has never picked a graphics level themselves */""")
rep("const VER='0.8.33',NEWSD='4 ธ.ค.',NEWSN=1;","const VER='0.8.34',NEWSD='4 ธ.ค.',NEWSN=1;")
NEWS=["⚡ เกมลื่นขึ้น: แก้แสงเรืองตอนมืดที่สร้างภาพใหม่ทุกเฟรม · รัศมีรุ้งหมวก +10 วาดเร็วขึ้น · ถ้าเครื่องเริ่มหน่วง เกมลดความละเอียดภาพลงเล็กน้อยอัตโนมัติ แล้วกลับมาคมเมื่อลื่นแล้ว"]
i=s.index("NEWS=[");j=s.index("'];",i)
s=s[:j]+"','"+"','".join(NEWS)+s[j:]
open(P+'index.html','w').write(s);print('ok2')
s=open(P+'index.html').read()
rep("function drawWings(k,o,t,hi){const W=WNG[k];if(!W)return;","function drawWings(k,o,t,hi){const W=WNG[k];if(!W)return;if(hi&&DRS<.8)hi=false;")
open(P+'index.html','w').write(s);print('ok3')
