import re,json,subprocess,sys
P='/home/claude/src/proj/';S=P+'src/js/'
# [tale, file, pictures in the order of the story as (name, beginning of the line it comes with)]; a picture may come twice
L=[('const BKT={','38zzd3_berk.js',[('berk4','สมัยก่อน แค่เห็นเงา'),('berk1','แต่ดูตอนนี้สิ'),('berk2','วันแรกที่ข้ามาถึง ข้าแบก'),('berk3','พอข้าเริ่มปลูกถั่ว'),('berk4','ทั้งชีวิตของข้า'),('berk5','แต่พอมาอยู่ที่นี่')]),
('const RPT={','38zzd4_two_tales.js',[('rope4','เอมิลเป็นคนหาของป่า'),('rope5','คืนที่แปด'),('rope1','นางเดินตามด้ายแดง'),('rope6','หมาป่าเดินวน'),('rope7','ด้ายปมสุดท้าย'),('rope8','นางนับเสียงดัง'),('rope2','นางแก้ผ้าคลุมไหล่จาก'),('rope3','รุ่งเช้า คนทั้งเมือง'),('rope9','“กลับบ้านกันเถอะ')]),
('const FNT={','38zzd4_two_tales.js',[('finn1','เฮ้! ทางนี้ๆ'),('finn3','เจอแล้ว! ของจริง!'),('finn2','เอ๊ะ… เดี๋ยวนะ'),('finn4','“ถึงผู้ที่ตามมา'),('finn2','ให้ตายสิ…'),('finn5','เอ้า ฝากเอาเมล็ด')]),
('const SUQT={','38zzd5_soup.js',[('soup1','เดิมร้านนี้'),('soup2','สวัสดีค่ะ ที่นี่รับฝาก'),('soup3','หนึ่งชั่วโมงต่อมา'),('soup5','คุณลูมิ… วันนี้'),('soup4','ความหิวของข้า'),('soup6','หนึ่งสัปดาห์ต่อมา'),('soup2','สนใจค่ะ พอดี'),('soup7','เขาวิ่งหนีไปทาง')]),
('const TLS=','38zzd2_tale.js',[('crane1','นานมาแล้ว มีชาย'),('crane6','แล้วเขาก็แต่งกลอน'),('crane7','คืนนั้นมีผู้หญิง'),('crane2','เธอทอผ้าเก่งมาก'),('crane3','คืนหนึ่งเสียงกี่'),('crane4','เธอคือนกตัวนั้น'),('crane5','พอฟ้าจะสว่าง')])]
for h,f,q in L:
    t=open(S+f,encoding='utf8',newline='').read();assert t.count(h)==1,h;i=t.index(h);j=min(x for x in(t.find(']};',i),t.find('}];\nSSC.tale0',i))if x>0)
    b=t[i:j];b=re.sub(r'\{p:\d\},','',b);I=list(dict.fromkeys(n for n,_ in q))
    for n,w in q:
        m=re.findall(r"\[[01],'"+re.escape(w),b);assert len(m)==1,(w,len(m));b=b.replace(m[0],'{p:%d},'%I.index(n)+m[0])
    N='['+','.join(f"'{n}'" for n in I)+']'
    if h=='const TLS=':t=t[:i]+b+t[j:];assert len(re.findall(r'TLI=\[[^\]]*\]',t))==1;t=re.sub(r'TLI=\[[^\]]*\]','TLI='+N,t)
    else:b,c=re.subn(r'I:\[[^\]]*\]','I:'+N,b);assert c==1;t=t[:i]+b+t[j:]
    open(S+f,'w',encoding='utf8',newline='').write(t)
f='39_start_news.js';t=open(S+f,encoding='utf8').read();assert "VER='0.99664'" in t;t=t.replace("VER='0.99664'","VER='0.99665'");m=re.search(r'NEWSN=(\d+)',t);t=t.replace(m[0],f'NEWSN={int(m[1])+1}',1)
i=t.index('const NEWS=[');j=t.index('];',i);nw='เรื่องสั้นเป็นนิทานภาพเต็มเรื่องแล้ว เพิ่มภาพใหม่ 17 ภาพใน 5 เรื่อง เปิดอ่านซ้ำได้ที่ชั้นหนังสือ'
open(S+f,'w',encoding='utf8').write(t[:j]+f",'{nw}'"+t[j:])
p=P+'i18n/en.json';E=json.load(open(p,encoding='utf8'));E[nw]='The short stories are full picture books now: 17 new pictures in 5 tales. Read them again at the bookshelf';json.dump(E,open(p,'w',encoding='utf8'),ensure_ascii=False,indent=1)
subprocess.run([sys.executable,P+'tools/build.py'],check=True)
