# v0.99619: the skill "+" did nothing since v0.99605: the "new version" sign listened to every [data-up] on the page
import json,os
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
p=D+'src/js/38zzb_update.js';s=open(p,encoding='utf8').read()
assert s.count('data-up')==4 and s.count('b.dataset.up===')==1
s=s.replace('data-up','data-updb').replace('b.dataset.up===','b.dataset.updb===').replace("closest('[data-updb]')","closest('#updS [data-updb]')")
open(p,'w',encoding='utf8').write(s)
N='🛠️ แก้แล้ว: กดปุ่ม + ในหน้าสกิลอัปได้ตามปกติ'
E_='🛠️ Fixed: the + button in the Skills window works again'
p=D+'src/js/39_start_news.js';s=open(p,encoding='utf8').read()
i=s.find('const NEWS=[');j=s.find("'];",i);s=s[:j]+"','"+N+s[j:]
open(p,'w',encoding='utf8').write(s)
import glob
c=v=0
for f in glob.glob(D+'src/**/*.*',recursive=True):
    if not f.endswith(('.js','.html','.json')):continue
    s=open(f,encoding='utf8',newline='').read();t=s.replace("VER='0.99618'","VER='0.99619'").replace('NEWSN=265','NEWSN=266')
    if t!=s:v+=s.count("VER='0.99618'");c+=s.count('NEWSN=265');open(f,'w',encoding='utf8',newline='').write(t)
print('ver',v,'news',c)
p=D+'i18n/en.json';d=json.load(open(p,encoding='utf8'));d[N]=E_;d[N.split(' ',1)[1]]=E_.split(' ',1)[1]
json.dump(d,open(p,'w',encoding='utf8'),ensure_ascii=False,indent=1)
