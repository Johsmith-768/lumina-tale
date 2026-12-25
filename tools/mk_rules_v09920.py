# v0.9.9920 guild round 2: guild exp (guilds/<g>/x), weekly work (gwk), storage (gst), money (gbank), log (glog), day counts (gtake). Runs the older steps first; safe to run again
import json,runpy
runpy.run_path('tools/mk_rules_v09919.py')
P='online/database.rules.json';J=json.load(open(P));R=J['rules'];DAY=86400000;WK=604800000;OFF=320400000 # Monday 00:00 in Bangkok
NB="(!root.child('ban').child(auth.uid).exists()||root.child('ban').child(auth.uid).val()<now)"
no={".validate":False}
s=lambda n,m=0:{".validate":"newData.isString()&&newData.val().length<=%d"%n+("&&newData.val().length>=%d"%m if m else '')}
num=lambda a,b:{".validate":"newData.isNumber()&&newData.val()>=%d&&newData.val()<=%d&&newData.val()%%1===0"%(a,b)}
MEM="root.child('guilds').child($g).child('m').child(auth.uid)"
GX=[0,1000,3000,6000,10000,16000,24000,35000,50000,70000]
# exp of the guild grows only together with the points of a member
R['guilds']['$g']['x']={".write":f"auth!=null&&{MEM}.exists()&&newData.exists()",".validate":f"newData.isNumber()&&newData.parent().child('m').child(auth.uid).child('p').val()>{MEM}.child('p').val()&&newData.val()===(data.exists()?data.val():0)+newData.parent().child('m').child(auth.uid).child('p').val()-{MEM}.child('p').val()"}
R['glist']['$g']['lv']=num(1,10)
rd={".read":f"auth!=null&&{MEM}.exists()"}
gone="!newData.parent().parent().child('guilds').child($g).exists()&&"+MEM+".child('r').val()===4&&!newData.exists()"
# weekly work: one record for each member, starts again every Monday
nw="(!data.parent().child('w').exists()||data.parent().child('w').val()!==newData.parent().child('w').val())"
def cnt(step,top):return{".validate":f"newData.isNumber()&&newData.val()%1===0&&newData.val()<={top}&&newData.val()>=({nw}?0:data.val())&&newData.val()-({nw}?0:data.val())<={step}"}
R['gwk']={"$g":dict(rd,**{".write":"auth!=null&&"+gone,"$u":{".write":f"auth!=null&&auth.uid===$u&&(newData.exists()?({MEM}.exists()&&{NB}):!newData.parent().parent().parent().child('guilds').child($g).child('m').child(auth.uid).exists())",
 ".validate":"newData.hasChildren(['w','q','b','f','t','n'])&&newData.child('t').val()===now&&(!data.exists()||data.child('t').val()<now-20000||newData.child('c').val()===1)",
 "w":{".validate":f"newData.isNumber()&&newData.val()%{WK}==={OFF}&&newData.val()<=now&&newData.val()>now-{WK}&&(!data.exists()||newData.val()>=data.val())"},
 "q":cnt(20,100),"b":cnt(30,500),"f":cnt(60,2000),"n":s(16,1),"t":{".validate":"newData.val()===now"},
 "c":{".validate":"newData.val()===1&&newData.parent().child('q').val()+newData.parent().child('b').val()+newData.parent().child('f').val()>=5"},"$other":no}})}
# storage: every change needs a fresh line in the log, and the line says exactly what changed
TK="newData.parent().parent().parent().child('gtake').child(auth.uid)";TK2="newData.parent().parent().child('gtake').child(auth.uid)"
def tied(tk,up,ks,extra=''):
    L=f"{up}.child('glog').child($g).child({tk}.child('id').val())"
    return f"{tk}.child('g').val()===$g&&{L}.child('u').val()===auth.uid&&!root.child('glog').child($g).child({tk}.child('id').val()).exists()&&({'||'.join(L+f'.child(\'k\').val()===\'{k}\'' for k in ks)}){extra.replace('L.',L+'.')}"
slots="||".join(f"(root.child('guilds').child($g).child('x').val()>={GX[l]}&&$i<'{30+10*l:03d}')" if l else "$i<'030'" for l in range(10))
F=('it','r','c','xs')
R['gst']={"$g":dict(rd,**{".write":"auth!=null&&"+gone,"$i":{".write":f"auth!=null&&{MEM}.exists()&&{NB}&&"+tied(TK,"newData.parent().parent().parent()",('in','out'),"&&L.child('i').val()===$i"),
 ".validate":f"$i.matches(/^[0-9][0-9][0-9]$/)&&({slots})&&newData.hasChildren(['it','q','r','c','xs','n'])","it":s(24,1),"q":num(1,99999),"r":num(0,10),"c":s(120,2),"xs":num(0,1),"sn":s(8,8),"n":s(16,1),"$other":no}})}
R['gbank']={"$g":dict(rd,**{".write":f"auth!=null&&(({gone})||({MEM}.exists()&&{NB}&&"+tied(TK2,"newData.parent().parent()",('zin','zout'))+"))",**num(0,2*10**9)})}
N=lambda k:f"newData.child('{k}').val()";UP="newData.parent().parent().parent()"
O=f"root.child('gst').child($g).child({N('i')})";S=f"{UP}.child('gst').child($g).child({N('i')})"
T0="root.child('gtake').child(auth.uid)";T1=f"{UP}.child('gtake').child(auth.uid)";op=f"({T0}.child('t').exists()&&{T0}.child('t').val()>now-{DAY})"
base=lambda k:f"({op}?{T0}.child('{k}').val():0)"
RK=f"{MEM}.child('r').val()"
BK0=f"(root.child('gbank').child($g).exists()?root.child('gbank').child($g).val():0)";BK1=f"{UP}.child('gbank').child($g).val()"
eq=lambda A:"&&".join(f"{A}.child('{k}').val()==={N(k)}" for k in F+('sn',))
U=f"{UP}.child('uniq').child({N('sn')})"
cin=f"{N('k')}==='in'&&{eq(S)}&&(({O}.exists()&&{eq(O)}&&!{O}.child('sn').exists()&&{S}.child('q').val()==={O}.child('q').val()+{N('q')})||(!{O}.exists()&&{S}.child('q').val()==={N('q')}))&&(!newData.child('sn').exists()||({N('q')}===1&&{U}.child('h').val()===$g&&{U}.child('hi').val()==={N('i')}))&&{T1}.child('n').val()==={base('n')}&&{T1}.child('z').val()==={base('z')}&&{T1}.child('d').val()==={base('d')}"
cout=f"{N('k')}==='out'&&{O}.exists()&&{eq(O)}&&{RK}>=1&&(({N('q')}<{O}.child('q').val()&&{eq(S)}&&{S}.child('q').val()==={O}.child('q').val()-{N('q')})||({N('q')}==={O}.child('q').val()&&!{S}.exists()))&&(!newData.child('sn').exists()||({RK}>=2&&{U}.child('u').val()===auth.uid&&!{U}.child('h').exists()))&&{T1}.child('n').val()==={base('n')}+1&&{T1}.child('n').val()<=({RK}>=3?30:({RK}===2?10:3))&&{T1}.child('z').val()==={base('z')}&&{T1}.child('d').val()==={base('d')}"
zin=f"{N('k')}==='zin'&&{BK1}==={BK0}+{N('z')}&&{T1}.child('d').val()==={base('d')}+{N('z')}&&{T1}.child('d').val()<=1000000&&{T1}.child('n').val()==={base('n')}&&{T1}.child('z').val()==={base('z')}"
zout=f"{N('k')}==='zout'&&{RK}>=3&&{BK1}==={BK0}-{N('z')}&&{T1}.child('z').val()==={base('z')}+{N('z')}&&{T1}.child('z').val()<=1000000&&{T1}.child('n').val()==={base('n')}&&{T1}.child('d').val()==={base('d')}"
R['glog']={"$g":dict(rd,**{".indexOn":["t"],".write":"auth!=null&&"+gone,"$id":{".read":"auth!=null&&data.child('u').val()===auth.uid",
 ".write":f"auth!=null&&((!data.exists()&&newData.exists()&&{MEM}.exists()&&{NB})||(data.exists()&&!newData.exists()&&{RK}>=3&&data.child('t').val()<now-{60*DAY}))",
 ".validate":f"$id.length>=8&&$id.length<=24&&newData.hasChildren(['k','u','n','t'])&&{N('u')}===auth.uid&&{T1}.child('id').val()===$id&&{T1}.child('g').val()===$g&&{T1}.child('t').val()===({op}?{T0}.child('t').val():now)&&(({cin})||({cout})||({zin})||({zout}))",
 "k":s(4,2),"u":s(128,1),"n":s(16,1),"t":{".validate":"newData.val()===now"},"i":s(3,3),"it":s(24,1),"q":num(1,9999),"r":num(0,10),"c":s(120,2),"xs":num(0,1),"sn":s(8,8),"z":num(1,1000000),"$other":no}})}
same=f"data.parent().child('t').exists()&&data.parent().child('t').val()>now-{DAY}"
up=lambda m:{".validate":f"newData.isNumber()&&newData.val()>=(({same})?data.val():0)&&newData.val()<={m}"}
R['gtake']={"$u":{".read":"auth!=null&&auth.uid===$u",".write":f"auth!=null&&auth.uid===$u&&(newData.exists()||data.child('t').val()<now-{DAY})",".validate":"newData.hasChildren(['t','n','z','d','id','g'])",
 "t":{".validate":f"(data.exists()&&data.val()>now-{DAY})?newData.val()===data.val():newData.val()===now"},"n":up(30),"z":up(1000000),"d":up(1000000),"id":s(24,8),"g":s(12,1),"$other":no}}
# numbered goods: h = guild, hi = place in its storage
Q=R['uniq']['$s'];w=Q['.write']
if "'h'" not in w:
    free0="(!data.child('m').exists()||root.child('mkt').child(data.child('m').val()).child('sn').val()!==$s)"
    assert w.count(free0)==2
    HS="root.child('gst').child(data.child('h').val()).child(data.child('hi').val())"
    w=w.replace(free0,free0+f"&&(!data.child('h').exists()||{HS}.child('sn').val()!==$s)")
    n0="!newData.child('l').exists()&&!newData.child('m').exists()"
    w=w.replace(n0,n0+"&&!newData.child('h').exists()")
    w=w.replace("newData.child('l').exists()&&!newData.child('m').exists()&&((","newData.child('l').exists()&&!newData.child('m').exists()&&!newData.child('h').exists()&&((")
    w=w.replace("newData.child('m').exists()&&!newData.child('l').exists()&&","newData.child('m').exists()&&!newData.child('l').exists()&&!newData.child('h').exists()&&")
    TT="newData.parent().parent()";NH=f"{TT}.child('gst').child(newData.child('h').val()).child(newData.child('hi').val())"
    i=w.index("data.child('u').val()===auth.uid&&newData.child('u').val()===auth.uid&&newData.child('n').val()===data.child('n').val()");stay=w[i:w.index("&&newData.child('l').exists()&&",i)]
    lockG=f"{stay}&&newData.child('h').exists()&&newData.child('hi').exists()&&!newData.child('l').exists()&&!newData.child('m').exists()&&{NH}.child('sn').val()===$s&&!root.child('gst').child(newData.child('h').val()).child(newData.child('hi').val()).exists()"
    claimG=f"newData.child('u').val()===auth.uid&&newData.child('n').val()===data.child('n').val()+1&&{n0}&&!newData.child('h').exists()&&data.child('h').exists()&&{HS}.child('sn').val()===$s&&!{TT}.child('gst').child(data.child('h').val()).child(data.child('hi').val()).exists()&&{TT}.child('gtake').child(auth.uid).child('g').val()===data.child('h').val()&&{TT}.child('glog').child(data.child('h').val()).child({TT}.child('gtake').child(auth.uid).child('id').val()).child('sn').val()===$s"
    assert w.endswith("))))");w=w[:-3]+f"||({lockG})||({claimG})"+w[-3:]
    Q['.write']=w;Q['h']=s(12,1);Q['hi']=s(3,3)
t=json.dumps(J,indent=2,ensure_ascii=False)
for p in(P,'../../lumina-tale/database.rules.json'):open(p,'w').write(t)
print(len(t))
