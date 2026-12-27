"""v0.99608 the old paintings of the story and the finale: colours as told in the story."""
import json
def ed(p,S):
    s=open(p).read()
    for a,b in S:
        assert s.count(a)==1,(p,s.count(a),a[:100]);s=s.replace(a,b)
    open(p,'w').write(s)
ed('src/js/34b_murals.js',[("hair:'#7a2e3a',white:","hair:'#f0c040',white:")])
ed('src/js/34_story.js',[("'ภาพวาดเก่า: หญิงสาวผมแดงยืนกลางเมืองที่ยังรุ่งเรือง'","'ภาพวาดเก่า: หญิงสาวผมทองยืนกลางเมืองที่ยังรุ่งเรือง'"),("dead:false,hair:n.hair||'#7a2e3a',hs:1,wt:'none',ax:[],skn:'lumina_g'","dead:false,hair:'#f2c445',hs:1,wt:'none',ax:[],skn:'lumina_g'")])
p='src/js/39_start_news.js';s=open(p).read();s=s.replace("VER='0.99607'","VER='0.99608'").replace("NEWSN=246","NEWSN=247")
a="'🌙 ยอดเขาสายลมมีกลางคืนแล้ว ขึ้นไปดูดาว พระจันทร์ และหิ่งห้อยได้'";assert s.count(a)==1
n='ปรับภาพวาดโบราณในเนื้อเรื่องหลักให้ตรงกับเรื่องราวยิ่งขึ้น';e='The old paintings of the main story now fit the tale better';s=s.replace(a,a+",'🖼️ "+n+"'");open(p,'w').write(s)
p='i18n/en.json';d=json.load(open(p));k='ภาพวาดเก่า: หญิงสาวผมแดงยืนกลางเมืองที่ยังรุ่งเรือง';v=d.pop(k);assert 'red-haired' in v
d[k.replace('ผมแดง','ผมทอง')]=v.replace('red-haired','golden-haired');d[n]=e;d['🖼️ '+n]='🖼️ '+e
open(p,'w').write(json.dumps(d,ensure_ascii=False,indent=1))
