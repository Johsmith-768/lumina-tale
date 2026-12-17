p='/tmp/srv/dbg.html';s=open(p).read()
a="function saneSave(s){SANE=[];if(s.gm)"
assert a in s
s=s.replace(a,"function saneSave(s){SANE=[];if(s.gm||window.__nosane)",1);open(p,'w').write(s)
