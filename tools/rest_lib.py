# used by apply_09961/09962: builds src/js/38s_mob_kit.js (shared drawing helpers MK) and the monster files from handoff/drafts/rest/
import os,re
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');D=R+'/handoff/drafts/rest/'
rd=lambda p:open(p,encoding='utf-8').read()
def names(lib):
    out=[];d=0;i=0
    for m in re.finditer(r"(?:^const |,\n? *)([A-Za-z]+)=(?=\(|'|[a-z]+=>)",lib,re.M):
        k=lib[:m.start()];c=k.count('(')-k.count(')'),k.count('{')-k.count('}'),k.count('[')-k.count(']')
        if c==(0,0,0):out.append(m[1])
    return out
def kit():
    lib=rd(D+'lib.js');n=names(lib);open(R+'/src/js/38s_mob_kit.js','w',encoding='utf-8').write('/* ===== v0.9.961 drawing kit of the redrawn monsters: MK.{P path, F gradient fill + line, L stroke, G glow, E ellipse, f fill, S star, at place, leaf, flower, eye, flame, claws, emb, ic ice, flake, snow, dots, tube, cap mushroom}. Files 38t… use it. ===== */\nconst MK=(()=>{\n'+lib+'return{'+','.join(n)+'}})();\n');return n
def write(fn,var,head,sets,M,hats,n):
    o=[]
    for s in sets:
        d=rd(D+s+'.js');a=d.rindex('return{');body,ret=d[:a],d[a:]
        for nm,k,z,h,bx in M:
            t="'"+nm+"':"
            if t in ret:
                i=ret.index(t);j=i+len(t);e=min(x for x in(ret.find(',',j),ret.find('}',j)) if x>0);ret=ret[:i]+k+':(t,ph)=>at(0,0,0,%s,%s,()=>%s(t,ph))'%(z,z,ret[j:e])+ret[e:]
        assert "'" not in ret,ret;o.append('Object.assign('+var+',(()=>{\n'+body+ret.strip()+'})());\n')
    open(R+'/src/js/'+fn,'w',encoding='utf-8').write('/* ===== '+head+' ===== */\nconst '+var+'={};{const{'+','.join(n)+'}=MK;\n'+''.join(o)+'}\nObject.assign(NMOB,'+var+');for(const k in '+var+')GHK.add(k);\nObject.assign(XHAT,{'+','.join(k+':'+hats.get(k,'null') for _,k,*_ in M)+'});\nfor(const[n,k,h,bx]of['+','.join("['%s','%s',%d,%d]"%(a,k,h,bx) for a,k,z,h,bx in M)+'])for(const T of MT)if(T.n.startsWith(n)&&!T.mini){T.dv=k;T.h=T.un?Math.round(h*1.75):h;T.bx=bx;if(!T.un&&!T.umn)delete T.hue}\n')
def order(after,*new):
    o=R+'/src/order.txt';q=rd(o)
    for x in new:
        if x not in q:q=q.replace('js/'+after+'\n','js/'+after+'\njs/'+x+'\n')
        after=x
    open(o,'w',encoding='utf-8').write(q)
