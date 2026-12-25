# v0.9.9919: serial numbers (uniq, uday) and the consignment market (mkt, purse, mbuy, msold). Runs mk_rules_v09918 first; safe to run again
import json,runpy
runpy.run_path('tools/mk_rules_v09918.py')
P='online/database.rules.json';J=json.load(open(P));R=J['rules'];DAY=86400000;CAP=5000000
OWN="auth!=null&&auth.uid===root.child('config/owner').val()"
NB="(!root.child('ban').child(auth.uid).exists()||root.child('ban').child(auth.uid).val()<now)"
no={".validate":False};SID="matches(/^LT[A-Z0-9]{6}$/)"
s=lambda n,m=0:{".validate":"newData.isString()&&newData.val().length<=%d"%n+("&&newData.val().length>=%d"%m if m else '')}
num=lambda a,b:{".validate":"newData.isNumber()&&newData.val()>=%d&&newData.val()<=%d"%(a,b)}
once=lambda c:{".validate":"data.exists()?newData.val()===data.val():(%s)"%c}
# --- each half of a trade lists its numbered goods: os (what I give), ws (what I expect), sn (the same as os, one by one)
for a,b in('ab','ba'):
    h=R['tlog']['$id'][a];o="newData.parent().child('%s')"%b;v=h['.validate']
    v=v.replace(f"{o}.child('r').val()===newData.child('z').val()",f"{o}.child('r').val()===newData.child('z').val()&&{o}.child('os').val()===newData.child('ws').val()&&{o}.child('ws').val()===newData.child('os').val()")
    cat='+'.join("(newData.child('sn').child('%d').exists()?newData.child('sn').child('%d').val():'')"%(i,i) for i in range(10))
    h['.validate']=v+f"&&(newData.child('os').exists()?newData.child('os').val()==={cat}:!newData.child('sn').exists())"
    U="newData.parent().parent().parent().parent().parent().child('uniq').child(newData.val())"
    h['os']=s(80);h['ws']=s(80);h['sn']={"$i":{".validate":f"$i.matches(/^[0-9]$/)&&newData.isString()&&newData.val().{SID}&&(data.exists()?data.val()===newData.val():(root.child('uniq').child(newData.val()).child('u').val()===auth.uid&&{U}.child('u').val()===auth.uid&&{U}.child('l').val()===$id))"}}
# --- one owner for each number
T="newData.parent().parent()";N=lambda k:f"newData.child('{k}').val()";D=lambda k:f"data.child('{k}').val()"
def opn(n):o=f"root.child('{n}').child(auth.uid)";return f"({o}.child('t').exists()&&{o}.child('t').val()>now-{DAY})",o
op,OU=opn('uday');NU=f"{T}.child('uday').child(auth.uid)"
free=f"(!data.child('l').exists()||root.child('tlog').child({D('l')}).child('x').exists())&&(!data.child('m').exists()||root.child('mkt').child({D('m')}).child('sn').val()!==$s)"
create=f"!data.exists()&&{NB}&&{N('u')}===auth.uid&&{N('fu')}===auth.uid&&{N('n')}===0&&{N('f')}===now&&!newData.child('l').exists()&&!newData.child('m').exists()&&{NU}.child('s').val()===$s&&{NU}.child('t').val()===({op}?{OU}.child('t').val():now)&&{NU}.child('n').val()===({op}?{OU}.child('n').val():0)+1&&{NU}.child('n').val()<=100"
keep=f"data.exists()&&newData.exists()&&{N('i')}==={D('i')}&&{N('f')}==={D('f')}&&{N('fu')}==={D('fu')}"
side=lambda x:f"({T}.child('tlog').child({N('l')}).child('{x}').child('u').val()===auth.uid&&{T}.child('tlog').child({N('l')}).child('{x}').child('os').val().contains($s)&&!root.child('tlog').child({N('l')}).child('{x}').exists())"
stay=f"{D('u')}===auth.uid&&{N('u')}===auth.uid&&{N('n')}==={D('n')}&&{NB}&&{free}"
lockT=f"{stay}&&newData.child('l').exists()&&!newData.child('m').exists()&&({side('a')}||{side('b')})"
MK=f"{T}.child('mkt').child({N('m')})"
lockM=f"{stay}&&newData.child('m').exists()&&!newData.child('l').exists()&&{MK}.child('u').val()===auth.uid&&{MK}.child('sn').val()===$s&&!root.child('mkt').child({N('m')}).exists()"
take=f"{N('u')}===auth.uid&&{D('u')}!==auth.uid&&{N('n')}==={D('n')}+1&&!newData.child('l').exists()&&!newData.child('m').exists()"
L=f"root.child('tlog').child({D('l')})";to=lambda x:f"({L}.child('{x}').child('u').val()==={D('u')}&&{L}.child('{x}').child('to').val()===auth.uid)"
claimT=f"{take}&&data.child('l').exists()&&{L}.child('a').exists()&&{L}.child('b').exists()&&({to('a')}||{to('b')})"
OM=f"root.child('mkt').child({D('m')})"
claimM=f"{take}&&data.child('m').exists()&&{OM}.child('sn').val()===$s&&!{OM}.child('b').exists()&&{T}.child('mkt').child({D('m')}).child('b').child('u').val()===auth.uid"
R['uniq']={"$s":{".read":"auth!=null",".write":f"auth!=null&&(({create})||({keep}&&(({lockT})||({lockM})||({claimT})||({claimM}))))",
 ".validate":f"$s.{SID}&&newData.hasChildren(['u','i','r','n','f','fu'])","u":s(128,1),"i":s(24,1),"r":num(0,10),"n":num(0,10**6),"f":{".validate":"newData.isNumber()"},"fu":s(128,1),"l":s(24,8),"m":s(140,3),"$other":no}}
R['uday']={"$u":{".read":"auth!=null&&auth.uid===$u",".write":f"auth!=null&&auth.uid===$u&&(newData.exists()||data.child('t').val()<now-{DAY})",".validate":"newData.hasChildren(['t','n','s'])",
 "t":{".validate":f"(data.exists()&&data.val()>now-{DAY})?newData.val()===data.val():newData.val()===now"},"n":{".validate":f"newData.isNumber()&&newData.val()>=((data.parent().child('t').exists()&&data.parent().child('t').val()>now-{DAY})?data.val():0)&&newData.val()<=100"},"s":s(8,8),"$other":no}}
# --- market purse: only four things change it: deposit (d), withdraw (w), buy (b), money of a sale (s)
o=lambda k:f"data.parent().child('{k}')";n=lambda k:f"newData.parent().child('{k}')";RT="newData.parent().parent().parent()"
oz=f"({o('z')}.exists()?{o('z')}.val():0)";win=f"({o('dt')}.exists()&&{o('dt')}.val()>now-{DAY})"
same="&&".join(f"{n(k)}.val()==={o(k)}.val()" for k in('d','dt','lo'));F=f"root.child('mkt').child({n('f')}.val())";FN=f"{RT}.child('mkt').child({n('f')}.val())"
amt=f"{n('a')}.isNumber()&&{n('a')}.val()>=1&&{n('a')}.val()%1===0&&{n('lo')}.isString()&&{n('lo')}.val()!=={o('lo')}.val()"
MASTER="(("+")||(".join([
 f"{n('k')}.val()==='d'&&{amt}&&{n('z')}.val()==={oz}+{n('a')}.val()&&{n('dt')}.val()===({win}?{o('dt')}.val():now)&&{n('d')}.val()===({win}?{o('d')}.val():0)+{n('a')}.val()&&{n('d')}.val()<={CAP}",
 f"{n('k')}.val()==='w'&&{amt}&&{n('z')}.val()==={oz}-{n('a')}.val()&&{n('d')}.val()==={o('d')}.val()&&{n('dt')}.val()==={o('dt')}.val()",
 f"{n('k')}.val()==='b'&&{same}&&{F}.exists()&&!{F}.child('b').exists()&&{FN}.child('b').child('u').val()===auth.uid&&{n('z')}.val()==={oz}-{F}.child('p').val()",
 f"{n('k')}.val()==='s'&&{same}&&{F}.child('b').exists()&&{F}.child('u').val()===auth.uid&&!{FN}.exists()&&{n('z')}.val()==={oz}+{F}.child('g').val()"])+"))"
m=lambda extra='':{".validate":MASTER+extra}
R['purse']={"$u":{".read":"auth!=null&&auth.uid===$u",".write":f"auth!=null&&auth.uid===$u&&(newData.exists()?{NB}:(!data.child('dt').exists()||data.child('dt').val()<now-{DAY}))",".validate":"newData.hasChildren(['z','k'])",
 "z":m("&&newData.isNumber()&&newData.val()>=0&&newData.val()<=2000000000"),"d":m(),"dt":m(),"lo":m("&&newData.val().length<=24"),"k":m(),"a":m("&&newData.isNumber()"),"f":m("&&newData.isString()&&newData.val().length<=140"),"$other":no}}
# --- listings: uid_0 .. uid_9 = ten places for each player
M=RT_="newData.parent().parent()";NP=f"{M}.child('purse').child(auth.uid)";OP="root.child('purse').child(auth.uid)"
MM="newData.parent().parent().parent()"
R['mkt']={".read":"auth!=null",".indexOn":["t","u"],"$k":{
 ".write":f"auth!=null&&((!data.exists()&&newData.child('u').val()===auth.uid&&$k.beginsWith(auth.uid+'_')&&{NB})||(data.exists()&&!newData.exists()&&data.child('u').val()===auth.uid&&(!data.child('b').exists()||({NP}.child('k').val()==='s'&&{NP}.child('f').val()===$k&&{NP}.child('z').val()===({OP}.child('z').exists()?{OP}.child('z').val():0)+data.child('g').val()))))",
 ".validate":"$k.matches(/^[^_]+_[0-9]$/)&&newData.hasChildren(['u','n','lv','l','o','it','r','q','p','g','t'])",
 "u":once("newData.val()===auth.uid"),"n":once("newData.isString()&&newData.val().length>=1&&newData.val().length<=16"),"lv":once("newData.isNumber()&&newData.val()>=20&&newData.val()<=300"),"l":once("newData.isString()&&newData.val().length>=8&&newData.val().length<=20"),
 "o":once("newData.isString()&&newData.val().length>=4&&newData.val().length<=400"),"it":once("newData.isString()&&newData.val().length>=1&&newData.val().length<=24"),"r":once("newData.isNumber()&&newData.val()>=0&&newData.val()<=10"),"q":once("newData.isNumber()&&newData.val()>=1&&newData.val()<=9999&&newData.val()%1===0"),
 "p":once("newData.isNumber()&&newData.val()>=1&&newData.val()<=50000000&&newData.val()%1===0"),
 "g":once("newData.isNumber()&&newData.val()>=0&&newData.val()%1===0&&newData.val()*100<=newData.parent().child('p').val()*95&&newData.val()*100>newData.parent().child('p').val()*95-100"),"t":once("newData.val()===now"),
 "sn":once(f"newData.isString()&&newData.val().{SID}&&{MM}.child('uniq').child(newData.val()).child('m').val()===$k&&{MM}.child('uniq').child(newData.val()).child('u').val()===auth.uid"),
 "x":{".write":OWN+"&&!data.exists()&&newData.exists()&&data.parent().child('u').exists()&&!data.parent().child('b').exists()",".validate":"newData.isNumber()"},
 "b":{".write":f"auth!=null&&!data.exists()&&newData.exists()&&newData.child('u').val()===auth.uid&&{NB}&&data.parent().child('u').exists()&&data.parent().child('u').val()!==auth.uid&&!data.parent().child('x').exists()&&data.parent().child('t').val()>now-{3*DAY}",
  ".validate":f"newData.hasChildren(['u','n','t'])&&(data.exists()||({MM}.child('purse').child(auth.uid).child('k').val()==='b'&&{MM}.child('purse').child(auth.uid).child('f').val()===$k&&{MM}.child('purse').child(auth.uid).child('z').val()===({OP}.child('z').exists()?{OP}.child('z').val():0)-data.parent().child('p').val()&&{MM}.child('mbuy').child(auth.uid).child(data.parent().child('l').val()).child('o').val()===data.parent().child('o').val()&&(!data.parent().child('sn').exists()||{MM}.child('uniq').child(data.parent().child('sn').val()).child('u').val()===auth.uid)))",
  "u":s(128,1),"n":s(16,1),"t":{".validate":"newData.val()===now||newData.val()===data.val()"},"$other":no},"$other":no}}
BK="newData.parent().parent().parent().child('mkt').child(newData.child('k').val())";RK="root.child('mkt').child(newData.child('k').val())"
fresh=f"{RK}.exists()&&!{RK}.child('b').exists()&&{BK}.child('b').child('u').val()===auth.uid"
R['mbuy']={"$u":{".read":"auth!=null&&auth.uid===$u",".write":"auth!=null&&auth.uid===$u&&!newData.exists()","$l":{".write":"auth!=null&&auth.uid===$u&&!data.exists()&&newData.exists()",".validate":f"newData.hasChildren(['o','k','p','t'])&&{fresh}&&{RK}.child('l').val()===$l&&{RK}.child('o').val()===newData.child('o').val()&&{RK}.child('p').val()===newData.child('p').val()","o":s(400,4),"k":s(140,3),"p":num(1,5*10**7),"t":{".validate":"newData.val()===now"},"$other":no}}}
R['mbuy']['$u']['$l'][".write"]="auth!=null&&auth.uid===$u&&data.exists()!==newData.exists()"
R['msold']={"$i":{".read":"auth!=null",".indexOn":["t"],"$l":{".write":"auth!=null&&!data.exists()&&newData.exists()",".validate":f"newData.hasChildren(['p','q','r','t','k'])&&{fresh}&&{RK}.child('l').val()===$l&&{RK}.child('it').val()===$i&&{RK}.child('p').val()===newData.child('p').val()&&{RK}.child('q').val()===newData.child('q').val()&&{RK}.child('r').val()===newData.child('r').val()","p":num(1,5*10**7),"q":num(1,9999),"r":num(0,10),"k":s(140,3),"t":{".validate":"newData.val()===now"},"$other":no}}}
t=json.dumps(J,indent=2,ensure_ascii=False)
for p in(P,'../../lumina-tale/database.rules.json'):open(p,'w').write(t)
print(len(t))
