"""v0.9.9951 status bar top left, design ก (38zx_status_bar.js)."""
import re
def ed(p,S):
    s=open(p).read()
    for a,b in S:
        assert s.count(a)==1,(p,s.count(a),a[:90]);s=s.replace(a,b)
    open(p,'w').write(s)
p='src/js/38zx_status_bar.js';s=open(p).read()
i=s.index(" jmf:[");j=s.index(" adrn:[");s=s[:i]+""" jmf:['#b8ecff,#3f8fc0',SWO,sw(W,S)+HL,'<path d="M12.500 19.500c2-1.800 4 1 6-.8s1.500-3.700-.2-3.200M15.500 13c1.600-1 2.700.6 4.300-.4" stroke="#f2fcff" stroke-width="1.500" fill="none" stroke-linecap="round"/>'],
"""+s[j:];open(p,'w').write(s)
s=open('src/order.txt').read();assert 'zx_status' not in s;s=s.replace('js/38zw_same_text.js','js/38zw_same_text.js\njs/38zx_status_bar.js');open('src/order.txt','w').write(s)
ed('src/page/body.html',[
('<span class="badge" data-badge="menu" hidden></span></button>','<span class="badge" data-badge="menu" hidden></span><span class="lvb">Lv<b id="iLv"></b></span></button>'),
('<div class="l1"><b id="iName" class="ol"></b><span class="pill g">Lv<b id="iLv"></b></span></div>','<div class="l1"><b id="iName" class="ol"></b></div>'),
('<div class="trk"><i id="bHp"></i>','<div class="trk"><s id="bHpT"></s><i id="bHp"></i>'),
('<div id="buffs"></div>','<div id="buffs"><div id="bfq"></div><div id="bfs" hidden></div></div>')])
p='src/js/30_hotkey_exp.js';s=open(p).read()
a="barT($('#bHp'),hp/D.mhp);";assert s.count(a)==1;s=s.replace(a,a+"barT($('#bHpT'),hp/D.mhp);")
a="$('#bHp').parentNode.classList.toggle('low',hp<D.mhp*.3);";assert s.count(a)==1;s=s.replace(a,"hpLow(!me.dead&&hp<D.mhp*.25);")
a="setH($('#buffs'),tutLine()";assert s.count(a)==1;s=s.replace(a,"setH($('#bfq'),tutLine()")
i=s.index("+Object.entries(me.sts||{}).filter(([k,u])=>u>t)");j=s.index("s</span>`).join(''))}",i);k=s.index("Object.entries(me.buffs)",i);assert i<k<j
s=s[:i]+");bfRow(t)}"+s[j+len("s</span>`).join(''))}"):];open(p,'w').write(s)
p='src/page/styles.html';s=open(p).read();L=s.split('\n')
css="""/* v0.9.9951 status bar top left (38zx_status_bar.js) */
#info .imb{width:44px!important;height:44px!important;overflow:visible!important}#info .lvb{position:absolute;left:50%;bottom:-7px;transform:translateX(-50%);background:linear-gradient(#ffe38a,#e0a21a);color:#3a2400;border:1px solid #fff;font:600 10px/13px Mitr,sans-serif;padding:0 5px;border-radius:8px;white-space:nowrap;box-shadow:0 1px 3px rgba(0,0,0,.35)}#info .lvb b{font-weight:600}
#info{padding-bottom:5px}#info .ib{padding-top:5px}#info .l1{display:none}#info.op .l1{display:flex;margin-bottom:3px}#info.op .ib{padding-top:0}
#info .cap{position:relative;width:124px}#info .cap .trk{width:124px!important;height:17px;box-sizing:border-box;border:1.2px solid rgba(255,255,255,.85);border-radius:8px!important;background:rgba(12,18,36,.65)}#info .cap .trk.sp{height:12px;border-radius:6px!important}#info .cap+.cap{margin-top:4px}
#info .cap .trk span{font-size:12px;line-height:14.6px;padding:0;letter-spacing:-.1px}#info .cap .trk.sp span{font-size:9.5px;line-height:9.6px}
#info #bHpT{position:absolute;left:0;top:0;bottom:0;width:100%;background:#fff;transition:transform .45s ease-in .4s}
#info .cap .trk.low #bHp{background:linear-gradient(#ff9a7a,#e0341f)}
#info .cap.lowc::after{content:'';position:absolute;inset:-2.500px;border:2.500px solid #ff5a3c;border-radius:10.500px;box-shadow:0 0 8px 1px rgba(255,60,40,.9);pointer-events:none;will-change:opacity;animation:hpLo 1.100s ease-in-out infinite alternate}@keyframes hpLo{from{opacity:1}to{opacity:.25}}@media (prefers-reduced-motion:reduce){#info .cap.lowc::after{animation:none}}
#bfq{display:contents}#bfs{flex-basis:100%;display:flex;flex-wrap:wrap;gap:9px 5px;padding:1px 0 8px}#bfs[hidden]{display:none}
#bfs .bf{position:relative;width:28px;height:28px;min-height:0!important;padding:2.500px;border:0;border-radius:50%;background:conic-gradient(#fff var(--p,100%),rgba(12,18,36,.6) 0);box-shadow:0 1px 3px rgba(0,0,0,.45);pointer-events:auto;cursor:pointer;touch-action:manipulation}#bfs .bf.bad{background:conic-gradient(#ff4a3a var(--p,100%),rgba(12,18,36,.6) 0)}
#bfs .bf i{display:block;width:23px;height:23px;border-radius:50%}#bfs .bf svg{display:block;width:23px;height:23px}
#bfs .bf u{position:absolute;left:50%;bottom:-7px;transform:translateX(-50%);text-decoration:none;white-space:nowrap;font:600 10px/11px Mitr,sans-serif;color:#fff;text-shadow:0 1px 0 #10162a,0 -1px 0 #10162a,1px 0 0 #10162a,-1px 0 0 #10162a}#bfs .bf.bad u{color:#ffc4ba}#bfs .bf.end{animation:bfE .5s ease-in-out infinite alternate}@keyframes bfE{to{opacity:.45}}"""
k=next(i for i,l in enumerate(L) if l.startswith('/* v0.9.9945 app card'));L.insert(k,css);open(p,'w').write('\n'.join(L))
ed('src/js/38zx_status_bar.js',[
("n>99?Math.round(n/60)+'น.':String(n)","n>99?(n/60|0)+':'+String(n%60).padStart(2,'0'):String(n)"),
("/* hits: the white trace waits a moment, then follows (CSS). Low","""/* hits: the white trace stays where the bar was, .45 s after the last blow (1.2 s at most) it runs down to it. Slow healing does not hold it up */
const HPT={v:1,l:1,t:0,t0:0};function hpTrace(p,t){const H=HPT;if(p<H.l-.004){if(H.v<=H.l+.004)H.t0=t;H.t=t}H.l=p;if(p>=H.v||t-H.t>450||t-H.t0>1200)H.v=p;barT($('#bHpT'),H.v)}
/* Low"""),
])
ed('src/js/30_hotkey_exp.js',[("barT($('#bHpT'),hp/D.mhp);","hpTrace(hp/D.mhp,t);")])
ed('src/page/styles.html',[("transition:transform .45s ease-in .4s}","transition:transform .3s ease-in}#info .xt .gold{color:#ffd86a}")])
