"""v0.99609 a small story after chapter 8 (38zzd_side_story.js) and a new hair colour for Lumi."""
import json,re
def ed(p,S):
    s=open(p).read()
    for a,b in S:
        assert s.count(a)==1,(p,s.count(a),a[:100]);s=s.replace(a,b)
    open(p,'w').write(s)
J='src/js/'
for f in('05_state_maps_save.js','25k_char_v2.js'):
    s=open(J+f).read();assert '#8e2f42' in s;open(J+f,'w').write(s.replace('#8e2f42','#8a4232'))
ed(J+'05_state_maps_save.js',[('wbh:me.wbh|0,','wbh:me.wbh|0,sx:me.sx|0,sg:me.sg|0,'),('stSane(s);sqSane(s);','stSane(s);sqSane(s);s.sx=cl(s.sx|0,0,5);s.sg=(s.sg|0)&7;'),('b+=sqLumiBox();','b+=sqLumiBox()+ssBox();')])
ed(J+'22_scenery.js',[('n._b=L[i];','n._b=ssSay(n)||L[i];'),("'|'+(GFX>0)+'|'+S.toFixed(3)","'|'+(GFX>0)+'|'+S.toFixed(3)+(n.skn==='lumi'&&ssRoot()?'r':'')"),('mo:n.mo},i<NPCF?NPCT[i]:4220)}catch(err){}finally{g=og}const tc',"mo:n.mo},i<NPCF?NPCT[i]:4220)}catch(err){}finally{g=og}if(n.skn==='lumi'&&ssRoot())ssRootFr(n,i<NPCF?NPCT[i]:4220,S,q);const tc")])
ed(J+'24_xmas.js',[("MVS.push('sb','rn')","MVS.push('sb','rn','lm')")])
ed(J+'27_flight_frame.js',[("if(!SF){ncMark(n,t);","if(ssHas(n.k))emote(n.k==='stor'&&!ssX()?'!':'?',n.x+20,n.y-80+Math.sin(t/260)*2,1);if(!SF){ncMark(n,t);"),
 (" else if(m==='bg'){const r="," else if(m==='lm'){g.beginPath();g.moveTo(2.4,-35.8);g.bezierCurveTo(.6,-37.6,-2.4,-37,-3.6,-34.8);g.bezierCurveTo(-4.4,-33.4,-6.4,-34,-5.8,-35.6);g.bezierCurveTo(-7.4,-33.6,-4.8,-31.8,-2.8,-33);g.bezierCurveTo(-1,-34,.8,-33.4,2.4,-34.4);g.bezierCurveTo(4,-33.4,5.8,-34,7.4,-33);g.bezierCurveTo(9.4,-31.8,11.6,-33.8,10.2,-35.6);g.bezierCurveTo(10.6,-34,8.8,-33.4,8,-34.8);g.bezierCurveTo(7,-37,4.2,-37.6,2.4,-35.8);g.closePath();g.fillStyle='#5f3a22';g.fill();g.lineWidth=.6;g.strokeStyle=OL;g.stroke();g.strokeStyle='#a8744a';g.lineWidth=.5;g.beginPath();g.moveTo(1.4,-36);g.quadraticCurveTo(-1.4,-36.6,-2.8,-34.6);g.moveTo(3.4,-36);g.quadraticCurveTo(6,-36.6,7.2,-34.8);g.stroke()}\n else if(m==='bg'){const r=")])
ed(J+'31_dialogs_quests_trade.js',[("function openNpc(n){","function openNpc(n){if(n.k!=='stor'&&ssTalk(n))return;")])
ed(J+'35_templar.js',[("if(!QN&&(QNV||!q.nv||!q.s)||me.dead)return;const T=QN||sqTarget()","SN=QN||me.dead?null:ssAt();if(!QN&&!SN&&(QNV||!q.nv||!q.s)||me.dead)return;const T=QN||SN||sqTarget()".replace('SN=','const SN=',1)),("</div></div>`).join('')}</div>${rows}","</div></div>`).join('')}</div>${rows}")][:1])
ed(J+'35_templar.js',[("${rows}${cur}","${rows}${cur}${ssPage()}")])
ed(J+'38h_npc_cards.js',[("dlgKind!=='ncq'&&dlgKind!=='nc'","dlgKind!=='ncq'&&dlgKind!=='ss'&&dlgKind!=='nc'")])
ed(J+'30_hotkey_exp.js',[("tutLine()+sqLine()+","tutLine()+sqLine()+ssLine()+")])
s=open('src/order.txt').read();s=s.replace('js/38zzc_mini_moves.js\n','js/38zzc_mini_moves.js\njs/38zzd_side_story.js\n');open('src/order.txt','w').write(s)
s=open('src/data/items.json').read();a='"nt":1,"uq":1,"d":"ยาวิเศษสำหรับทดสอบ · อาชีพขั้น 3: Lv 120 · Job 50 เต็ม · เฉพาะ GM และเจ้าของเกม"}\n }\n}';assert s.count(a)==1
s=s.replace(a,a[:-2]+''',
 "side_story": {
  "lumi_stache": {"n":"หนวดปลอมของลูมิ","k":"eq","sl":"mouth","ic":"mustache","mv":"lm","c":"#8a5a36","cs":0,"w":1,"s":1,"nt":1,"uq":1,"d":"หน้าตาอย่างเดียว ไม่มีสเตตัส ยังมีกลิ่นซุปจางๆ อยู่เลย · ผูกกับตัวละคร"}
 }
}''');json.loads(s);open('src/data/items.json','w').write(s)
p='src/page/styles.html';s=open(p).read().rstrip();assert s.endswith('</style>');s=s[:-8]+'''/* v0.99609 the scenes of the side story */
.ssw .ssp{display:block;width:min(100%,290px);aspect-ratio:800/880;margin:0 auto 8px;border-radius:14px;border:2px solid #1b2233;background:#dbe6f5}
.ssw .ssl{display:flex;gap:9px;align-items:flex-start;background:#fff;border:1px solid #e1e7f5;border-radius:14px;padding:8px 10px}
.ssw .ssl img{width:52px;height:52px;border-radius:50%;border:2px solid #e8b830;flex:none}
.ssw .ssl b{color:#8a5a10;font-size:13px}.ssw .ssl p{margin:2px 0 0;font-size:15px;line-height:1.55;color:#2a3350}
.ssw .ssn{margin:0;padding:10px 12px;border-radius:14px;background:#eef2fb;font-size:14.5px;line-height:1.6;color:#46517a}
.ssw .ssb{display:flex;flex-direction:column;gap:7px;margin-top:10px}.ssw .ssb button{min-height:46px;font-size:15px}
.ssr{display:flex;flex-direction:column;gap:6px;margin-top:6px}.ssr button{min-height:40px;text-align:left}
@media(max-height:430px){.ssw{display:grid;grid-template-columns:auto 1fr;gap:6px 12px;align-items:start}.ssw .ssp{width:170px;grid-row:1/3;margin:0}.ssw>:not(.ssp){grid-column:2}}
</style>
''';open(p,'w').write(s)
p=J+'39_start_news.js';s=open(p).read();s=s.replace("VER='0.99608'","VER='0.99609'").replace("NEWSN=247","NEWSN=249")
a="'🖼️ ปรับภาพวาดโบราณในเนื้อเรื่องหลักให้ตรงกับเรื่องราวยิ่งขึ้น'";assert s.count(a)==1
N=[('🌙','เรื่องเสริมใหม่หลังจบบทที่ 8 เริ่มได้ที่ลูมิ คลังของในทุ่งลูมินา มีของที่ระลึกให้ด้วย','New side story after chapter 8: start with Lumi at the storage in Lumina Field. There is a keepsake, too'),('🎨','ลูมิผมสีน้ำตาลแดงแล้ว','Lumi now has reddish brown hair')]
s=s.replace(a,a+''.join(",'%s %s'"%(i,t) for i,t,_ in N));open(p,'w').write(s)
p='i18n/en.json';d=json.load(open(p));E=json.load(open('/tmp/en609.json'))
for k,v in E.items():
    d.setdefault(k,v);d.setdefault('🌙 '+k,'🌙 '+v)
for i,t,e in N:d[t]=e;d[i+' '+t]=i+' '+e
open(p,'w').write(json.dumps(d,ensure_ascii=False,indent=1))
