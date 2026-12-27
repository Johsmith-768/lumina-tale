"""v0.99607 mountain top in new pictures, day and night (src/js/22f_peak.js written new; drawing from handoff/drafts/peak3_draft.js)."""
import json
# src/js/22f_peak.js was replaced as a whole (generator: handoff/drafts/peak3_draft.js + the rules in its head comment)
def ed(p,S):
    s=open(p).read()
    for a,b in S:
        assert s.count(a)==1,(p,s.count(a),a[:100]);s=s.replace(a,b)
    open(p,'w').write(s)
ed('src/js/16_hud_dialog_draw.js',[("{if(PKM.stop)PKM.stop();z(PKM,'O');z(PKM,'PV');if(PKM.T){for(const c of PKM.T.values())c.width=0;PKM.T.clear()}}","PKM.free()")])
ed('src/js/27_flight_frame.js',[("if(MAP&&MAP.garden)bfgPush(Ls,t,vis);","if(MAP&&MAP.peak)pkPush(Ls,t);if(MAP&&MAP.garden)bfgPush(Ls,t,vis);")])
p='src/js/39_start_news.js';s=open(p).read();s=s.replace("VER='0.99606'","VER='0.99607'").replace("NEWSN=244","NEWSN=246")
a="'🌱 ช่วง Lv 6–49 เลเวลขึ้นช้าลง มีเวลาเล่นแต่ละแมปนานขึ้น เลเวลเดิมไม่ลด'";assert s.count(a)==1
N=[('⛰️','ยอดเขาสายลมโฉมใหม่ ทะเลเมฆ เทือกเขาหิมะ น้ำตก และต้นซากุระใหญ่','The windy mountain top looks all new: a sea of clouds, snowy peaks, a waterfall and a big cherry tree'),('🌙','ยอดเขาสายลมมีกลางคืนแล้ว ขึ้นไปดูดาว พระจันทร์ และหิ่งห้อยได้','Night has come to the mountain top: stars, the moon and fireflies')]
s=s.replace(a,a+''.join(",'%s %s'"%(i,t) for i,t,_ in N));open(p,'w').write(s)
p='i18n/en.json';d=json.load(open(p))
for i,t,e in N:d[t]=e;d[i+' '+t]=i+' '+e
open(p,'w').write(json.dumps(d,ensure_ascii=False,indent=1))
