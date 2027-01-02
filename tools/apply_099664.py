import re,json,subprocess,sys
P='/home/claude/src/proj/';S=P+'src/js/'
def ed(f,L):
    t=open(S+f,encoding='utf8',newline='').read()
    for a,b in L:
        assert t.count(a)==1,(f,t.count(a),a[:80]);t=t.replace(a,b)
    open(S+f,'w',encoding='utf8',newline='').write(t)
ed('38zzd4_two_tales.js',[("{p:1},[1,'นางนับเสียงดัง","[1,'นางนับเสียงดัง"),("[1,'นางแก้ผ้าคลุมไหล่จาก","{p:1},[1,'นางแก้ผ้าคลุมไหล่จาก"),("{p:2},[1,'ที่เมือง คนที่เคย","[1,'ที่เมือง คนที่เคย"),("[1,'รุ่งเช้า คนทั้งเมือง","{p:2},[1,'รุ่งเช้า คนทั้งเมือง"),("{p:1},[1,'เจอแล้ว! ของจริง!","[1,'เจอแล้ว! ของจริง!"),("[1,'เอ๊ะ… เดี๋ยวนะ","{p:1},[1,'เอ๊ะ… เดี๋ยวนะ")])
ed('38zzd5_soup.js',[("{p:2},[1,'ยินดีต้อนรับสู่","[1,'ยินดีต้อนรับสู่"),("[0,'หนึ่งชั่วโมงต่อมา']","{p:2},[0,'หนึ่งชั่วโมงต่อมา']"),("{p:3},[1,'คุณลูมิ…","[1,'คุณลูมิ…"),("[1,'ความหิวของข้า","{p:3},[1,'ความหิวของข้า")])
ed('38zb_windows.js',[("`จาก ${esc(T.n)} `:'')+`Lv${T.lv} · ${esc(EL[T.el])}${qMap","`จาก ${esc(T.n)} `:'')+`<span style=\"white-space:nowrap\">Lv${T.lv} · ${esc(EL[T.el])}</span>${qMap")])
ed('21b_hunt.js',[('flex:none">เปิดแล้ว</small>','flex:none">เปิดหีบแล้ว</small>')])
f='39_start_news.js';t=open(S+f,encoding='utf8').read().replace("VER='0.99663'","VER='0.99664'");m=re.search(r'NEWSN=(\d+)',t);t=t.replace(m[0],f'NEWSN={int(m[1])+1}',1)
i=t.index('const NEWS=[');j=t.index('];',i);nw='เรื่องสั้น 3 เรื่อง (เชือกที่ยาวที่สุดในเมือง มหาสมบัติแห่งภาพทั้งสิบสอง ซุปสิบสองถ้วย) ภาพขึ้นตรงจังหวะบทแล้ว ไม่เฉลยก่อน'
open(S+f,'w',encoding='utf8').write(t[:j]+f",'{nw}'"+t[j:])
p=P+'i18n/en.json';E=json.load(open(p,encoding='utf8'));E[nw]='In three short stories (the longest rope in town, the treasure of the twelve pictures, twelve bowls of soup) each picture now comes with its line and gives nothing away';E['มินิบอสแมพใดก็ได้']="Any map's mini-boss";E['เปิดหีบแล้ว']='Opened';json.dump(E,open(p,'w',encoding='utf8'),ensure_ascii=False,indent=1)
subprocess.run([sys.executable,P+'tools/build.py'],check=True)
