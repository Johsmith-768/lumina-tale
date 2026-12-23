s=open('/home/claude/mock/mech4/m_front.js').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:70]);s=s.replace(a,b)
for k in('knight','strider','rig','valk'):
    r("function K(ph){".replace('K',k),"function K(ph,bk){if(bk){g.save();g.scale(-1,1);try{K_(ph,1)}finally{g.restore()}}else K_(ph,0)}\nfunction K_(ph,bk){".replace('K',k))
i=s.index(" /* wings */for(const q of B2)at(q*9,-76");j=s.index("\n g.restore();\n /* legs */",i);w=s[i:j]
s=s[:i]+" const WG=()=>{"+w.replace(" /* wings */","",1)+"};if(!bk)WG();"+s[j:]
r("core(0,-74,5.4,ph);\n","if(!bk)core(0,-74,5.4,ph);else{met([[-8,-84],[8,-84],[10,-66],[0,-60],[-10,-66]],STL,-8,-84,8,-62);met([[-5,-81],[5,-81],[6,-70],[0,-66],[-6,-70]],GLD,-4,-81,4,-67);WG();moon(-.6,-74,5,.5,'#ffffff','#7ad0ff');G(0,-74,14,'130,220,255',.6)}\n")
r("P([[-7,-1],[0,2.6],[7,-1],[6,4],[0,7],[-6,4]]);f('#101634');lit(","if(bk){ln([[0,-12],[0,9]],1.6,'#e8b444');ln([[-8,2],[0,5],[8,2]],1.1)}else{P([[-7,-1],[0,2.6],[7,-1],[6,4],[0,7],[-6,4]]);f('#101634');lit(")
r("for(const q of B2)ln([[q*2.6,7],[q*2.2,9.6]],1,'#5a6a9a');","for(const q of B2)ln([[q*2.6,7],[q*2.2,9.6]],1,'#5a6a9a')}")
r("cres(0,-8.4,4.6,1.8,-1.571,GLD);","if(!bk)cres(0,-8.4,4.6,1.8,-1.571,GLD);")
r("E(0,0,15,17.6);F('#ffffff','#6a88c8',-10,-16,10,17,'#d0e0fa');","if(bk){E(0,0,15,17.6);F('#8a94b8','#2a3050',-10,-16,10,17,'#565e7c');ln([[-9,-4],[9,-4]],3,'#8a5218');ln([[-9,5],[9,5]],3,'#8a5218');return}E(0,0,15,17.6);F('#ffffff','#6a88c8',-10,-16,10,17,'#d0e0fa');")
i=s.index(" /* canopy */met([[-17,-88]");j=s.index(" met([[-13,-47],[13,-47],[10,-38],[-10,-38]],STL",i);w=s[i:j]
s=s[:i]+" if(!bk){"+w.rstrip()+"}else{met([[-18,-90],[18,-90],[20,-66],[-20,-66]],STL,-16,-90,16,-66);for(let i=0;i<6;i++)ln([[-14+i*5.6,-87],[-14+i*5.6,-69]],2.4,'#12162a');G(0,-78,20,'255,140,50',.35+.25*pu);for(const q of B2){met([[q*5,-64],[q*17,-64],[q*15,-48],[q*7,-48]],DRK,0,-64,0,-48);E(q*11,-52,4,4);F(GLD[0],GLD[2],q*11-3,-55,q*11+3,-48,GLD[1]);E(q*11,-52,2.4,2.4);f('#ff8a3a');G(q*11,-51,10,'255,140,50',.6)}ln([[-20,-46],[20,-46]],2,'#ffc83a')}\n"+s[j:]
i=s.index(" /* face screen */");j=s.index(" for(const q of B2){G(q*20,-96,14",i);w=s[i:j]
s=s[:i]+" if(!bk){"+w.rstrip()+"}else{met([[-19,-90],[19,-90],[22,-62],[-22,-62]],WHT,-16,-90,16,-62);for(let i=0;i<4;i++){const on=(i+(ph/1.5708|0))%4!==0;met([[-15+i*8,-85],[-9+i*8,-85],[-9+i*8,-68],[-15+i*8,-68]],on?['#d8ffe4','#3ad080','#12603a']:DRK,0,-85,0,-68);if(on)G(-12+i*8,-76,7,'90,255,150',.35)}}\n"+s[j:]
r("core(0,-55,5,ph,'#a8ffd0','110,255,170');","if(!bk)core(0,-55,5,ph,'#a8ffd0','110,255,170');")
i=s.index(" /* swallow wings */for(const q of B2)");j=s.index("\n /* legs: blades */",i);w=s[i:j]
s=s[:i]+" const WG=()=>{"+w.replace(" /* swallow wings */","",1)+"};if(!bk)WG();"+s[j:]
r("core(0,-71,4.2,ph,'#ff9ab8','255,80,130');","if(!bk)core(0,-71,4.2,ph,'#ff9ab8','255,80,130');")
r(" /* long rifle across */at("," if(!bk)at(")
r(" for(const[x,y]of[[-15,-41],[21,-61]]){"," if(bk){WG();met([[-8,-82],[8,-82],[10,-62],[0,-56],[-10,-62]],K,-7,-82,7,-58);met([[-3,-80],[3,-80],[4,-64],[0,-60],[-4,-64]],R,-3,-80,3,-62);for(const q of B2)jet(q*7,-60,1.1)}for(const[x,y]of bk?[]:[[-15,-41],[21,-61]]){")
r("P([[-6.6,-2.4],[0,1.4],[6.6,-2.4],[5,2.4],[0,4.4],[-5,2.4]]);f('#12061a');","if(!bk){P([[-6.6,-2.4],[0,1.4],[6.6,-2.4],[5,2.4],[0,4.4],[-5,2.4]]);f('#12061a');")
r("G(0,1.4,10,'255,60,110',.7);hi([[-5,-6],[-2.6,-9]],1.2,.6)","G(0,1.4,10,'255,60,110',.7)}hi([[-5,-6],[-2.6,-9]],1.2,.6)")
r("return{knight,strider,rig,valk}","//SIDE\nreturn{knight,strider,rig,valk,SD}")
open('/home/claude/mock/mech4/m.js','w').write(s)
