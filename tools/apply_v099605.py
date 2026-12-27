"""v0.99605 sign: a new version is here, tap to update (src/js/38zzb_update.js); peers tell their version (presence v)."""
import json
def ed(p,S):
    s=open(p).read()
    for a,b in S:
        assert s.count(a)==1,(p,s.count(a),a[:100]);s=s.replace(a,b)
    open(p,'w').write(s)
ed('src/order.txt',[("js/38zza_fan.js\n","js/38zza_fan.js\njs/38zzb_update.js\n")])
ed('src/js/12_net.js',[("const o={ss:me.sts?","const o={v:VER,ss:me.sts?"),("function ingest(peer,o,pr){const s=o.s,p6=peer.slice(0,6);","function ingest(peer,o,pr){const s=o.s,p6=peer.slice(0,6);if(typeof pr.v==='string'&&pr.v!==VER&&vNew(pr.v,VER))updAsk(6e4);")])
p='src/page/styles.html';s=open(p).read();a="#netS{position:fixed";assert s.count(a)==1
s=s.replace(a,"#updS{position:fixed;left:50%;top:200px;transform:translateX(-50%);z-index:60;width:max-content;max-width:94vw;border-radius:16px;padding:8px 8px 8px 12px;color:#fff;display:flex;gap:10px;align-items:center;box-shadow:0 5px 18px rgba(0,0,0,.35);font:14px/1.3 Mitr,'Noto Sans Thai',sans-serif;pointer-events:none;background:rgba(52,56,140,.96)}#updS i{font-style:normal;font-size:19px}#updS b{display:block;font-weight:600;font-size:15px}#updS small{display:block;font-size:12px;opacity:.92}#updS button{pointer-events:auto;background:linear-gradient(#ffe9a0,#f3b73a);border:2px solid #b87a16;border-radius:13px;color:#4a2c05;min-height:44px;padding:0 15px;font:600 15px Mitr,'Noto Sans Thai',sans-serif;white-space:nowrap}#updS button.x{background:none;border:0;color:#fff;width:40px;padding:0;font-size:16px}@media(max-height:430px){#updS{top:64px}}.uzz #updS{zoom:var(--uz);max-width:calc(94vw/var(--uz))}\n"+a);open(p,'w').write(s)
p='src/js/39_start_news.js';s=open(p).read();s=s.replace("VER='0.99604'","VER='0.99605'").replace("NEWSN=241","NEWSN=242")
a="'🐉 บอสโลกล้มได้ชั่วโมงละครั้งต่อห้อง หีบบอสโลกได้ชั่วโมงละครั้ง'";assert s.count(a)==1
n='มีเวอร์ชันใหม่เมื่อไหร่ เกมขึ้นป้ายให้แตะอัปเดตได้เลย';e='When a new version is out, a sign lets you update with one tap'
s=s.replace(a,a+",'✨ "+n+"'");open(p,'w').write(s)
p='i18n/en.json';d=json.load(open(p))
d.update({n:e,'✨ '+n:'✨ '+e,'มีเวอร์ชันใหม่':'A new version is here','เซฟให้ก่อนเสมอ':'your game is saved first','อัปเดต':'Update','ไว้ทีหลัง':'Later','กำลังโหลด…':'Loading…'})
json.dump(d,open(p,'w'),ensure_ascii=False,indent=1)
