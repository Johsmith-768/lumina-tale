# v0.9.9918: adds ban / tlog / tday / grow to online/database.rules.json (run once on the v0.9.9917 rules; safe to run again)
import json
P='online/database.rules.json';J=json.load(open(P));R=J['rules']
OWN="auth!=null&&auth.uid===root.child('config/owner').val()"
NB="(!root.child('ban').child(auth.uid).exists()||root.child('ban').child(auth.uid).val()<now)"
CAP=5000000;NMAX=300;DAY=86400000
no={".validate":False}
s=lambda n,m=0:{".validate":"newData.isString()&&newData.val().length<=%d"%n+("&&newData.val().length>=%d"%m if m else '')}
num=lambda a,b:{".validate":"newData.isNumber()&&newData.val()>=%d&&newData.val()<=%d"%(a,b)}
# a banned account cannot appear in a room, but its old entry can still go away
peer=R['rooms']['$room']['$peer'];w=peer['.write']
if 'ban' not in w:peer['.write']=w.replace("auth != null && (","auth != null && (!newData.exists() || "+NB+") && (",1)
gu=R['guser']['$u']
if 'ban' not in gu['.write']:gu['.write']="auth!=null&&auth.uid===$u&&(!newData.exists()||"+NB+")"
R['ban']={".read":OWN,".write":OWN,"$u":{".validate":"newData.isNumber()"}}
def half(a,b):
    O="root.child('tday').child(auth.uid)";D="newData.parent().parent().parent().child('tday').child(auth.uid)";o="newData.parent().child('%s')"%b
    op=f"({O}.child('t').exists()&&{O}.child('t').val()>now-{DAY})"
    v="newData.hasChildren(['u','to','n','lv','o','w','z','r','t'])&&(data.exists()||(newData.child('to').val()!==auth.uid&&"
    v+=f"(!{o}.exists()||({o}.child('to').val()===auth.uid&&{o}.child('u').val()===newData.child('to').val()&&{o}.child('o').val()===newData.child('w').val()&&{o}.child('w').val()===newData.child('o').val()&&{o}.child('z').val()===newData.child('r').val()&&{o}.child('r').val()===newData.child('z').val()))&&"
    v+=f"{D}.child('id').val()===$id&&{D}.child('s').val()==='{a}'&&{D}.child('t').val()===({op}?{O}.child('t').val():now)&&"
    for k,x in(('o',"newData.child('z').val()"),('i',"newData.child('r').val()"),('n','1')):v+=f"{D}.child('{k}').val()===({op}?{O}.child('{k}').val():0)+{x}&&"
    v+=f"{D}.child('o').val()<={CAP}&&{D}.child('i').val()<={CAP}&&{D}.child('n').val()<={NMAX}))"
    return{".write":"auth!=null&&!data.exists()&&newData.exists()&&newData.child('u').val()===auth.uid&&"+NB+"&&!data.parent().child('x').exists()&&!newData.parent().child('x').exists()",".validate":v,
     "u":s(128),"to":s(128,1),"n":s(16,1),"lv":num(20,300),"o":s(3000,2),"w":s(3000,2),"z":num(0,CAP),"r":num(0,CAP),"t":{".validate":"newData.val()===now||newData.val()===data.val()"},"$other":no}
mine=lambda d:"("+"||".join("%s.child('%s').child('%s').val()===auth.uid"%(d,a,k) for a in'ab' for k in('u','to'))+")"
top=lambda ok,v:{".write":"auth!=null&&!data.exists()&&newData.exists()",".validate":v}
R['tlog']={".read":OWN,".indexOn":["t"],"$id":{
 ".read":"auth!=null&&(!data.exists()||"+mine('data')+")",".write":OWN+"&&!newData.exists()",
 ".validate":"$id.length>=8&&$id.length<=24&&newData.hasChildren(['t','k'])&&(newData.child('a').exists()||newData.child('b').exists()||newData.child('x').exists())",
 "t":top(0,"newData.val()===(data.exists()?data.val():now)"),"k":top(0,"newData.val()==='t'||newData.val()==='v'"),
 "a":half('a','b'),"b":half('b','a'),
 "x":{".write":"auth!=null&&!data.exists()&&newData.exists()&&!(data.parent().child('a').exists()&&data.parent().child('b').exists())&&((!data.parent().child('a').exists()&&!data.parent().child('b').exists())||"+mine('data.parent()')+")",
  ".validate":"newData.hasChildren(['u','t'])","u":{".validate":"newData.val()===auth.uid"},"t":{".validate":"newData.val()===now"},"$other":no},
 "$other":no}}
same="data.parent().child('t').exists()&&data.parent().child('t').val()>now-%d"%DAY
up=lambda m:{".validate":"newData.isNumber()&&newData.val()>=((%s)?data.val():0)&&newData.val()<=%d"%(same,m)}
R['tday']={"$u":{".read":"auth!=null&&(auth.uid===$u||auth.uid===root.child('config/owner').val())",
 ".write":"auth!=null&&auth.uid===$u&&(newData.exists()?"+NB+":data.child('t').val()<now-%d)"%DAY,".validate":"newData.hasChildren(['t','o','i','n','id','s'])",
 "t":{".validate":"(data.exists()&&data.val()>now-%d)?newData.val()===data.val():newData.val()===now"%DAY},"o":up(CAP),"i":up(CAP),"n":up(NMAX),
 "id":s(24,8),"s":{".validate":"newData.val()==='a'||newData.val()==='b'"},"$other":no}}
# growth: the newest numbers of a character, the numbers of about a day ago, and the biggest rise in one day (can only go up)
def g(k):return{".validate":"newData.isNumber()&&newData.val()>=newData.parent().child('%s').val()-newData.parent().child('%s0').val()&&(!data.exists()||newData.val()>=data.val())"%(k,k)}
rot="newData.parent().child('t0').val()===data.parent().child('t0').val()"
def z0(k):return{".validate":"newData.isNumber()&&(data.exists()?(%s?newData.val()===data.val():newData.val()===data.parent().child('%s').val()):newData.val()===newData.parent().child('%s').val())"%(rot,k,k)}
keep=lambda k:{".validate":"newData.val()===(data.exists()?data.val():%s)"%k}
R['grow']={".read":OWN,"$u":{".read":"auth!=null&&auth.uid===$u",".write":"auth!=null&&auth.uid===$u&&!newData.exists()","$f":{
 ".write":"auth!=null&&auth.uid===$u&&newData.exists()",".validate":"$f.length===6&&newData.hasChildren(['n','c','lv','z','t','f','lv1','lv0','z0','t0','gl','gz'])",
 "n":s(16,1),"c":s(3),"lv":num(1,300),"z":num(0,10**12),"t":{".validate":"newData.val()===now"},"f":keep('now'),"lv1":keep("newData.parent().child('lv').val()"),
 "t0":{".validate":"data.exists()?(newData.val()===data.val()||(newData.val()===now&&data.val()<now-%d)):newData.val()===now"%DAY},"lv0":z0('lv'),"z0":z0('z'),"gl":g('lv'),"gz":g('z'),"$other":no}}}
t=json.dumps(J,indent=2,ensure_ascii=False)
for p in(P,'../../lumina-tale/database.rules.json'):open(p,'w').write(t)
print(len(t))
