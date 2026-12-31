# v0.99627: a tale from the salon's old picture book (src/js/38zzd2_tale.js, data/tale1.json, new)
import os,glob,re
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
def ed(f,L):
    p=D+'src/'+f;s=open(p,encoding='utf8',newline='').read()
    for a,b in L:
        assert s.count(a)==1,(f,s.count(a),a[:90]);s=s.replace(a,b)
    open(p,'w',encoding='utf8',newline='').write(s)
o=open(D+'src/order.txt').read();assert 'zzd2_' not in o;open(D+'src/order.txt','w').write(o.replace('js/38zzd_side_story.js\n','js/38zzd_side_story.js\njs/38zzd2_tale.js\n',1))
ed('js/05_state_maps_save.js',[('sg:me.sg|0,','sg:me.sg|0,tal:me.tal|0,'),('s.sg=(s.sg|0)&7;','s.sg=(s.sg|0)&7;s.tal=(s.tal|0)&1;')])
ed('js/35_templar.js',[('${ssPage()}','${ssPage()}${tlPage()}')])
ed('js/33_gfx_salon_guide.js',[("เพราะเราเป็นเพื่อนกัน':'ครั้งละ 3,000 z'}\"</p>","เพราะเราเป็นเพื่อนกัน':'ครั้งละ 3,000 z'}\"</p>${tlBox()}")])
ed('js/27_flight_frame.js',[("if(!SF){ncMark(n,t);","if(n.k==='hair'&&tlNew()&&!ssHas('hair'))emote('?',n.x+18,n.y-80+Math.sin(t/260)*2,1);if(!SF){ncMark(n,t);")])
ed('js/23_item_icons.js',[(" case'gem':case'fang':iconEtc(I,V,col);break;"," case'gem':case'fang':iconEtc(I,V,col);break;\n case'thread':{for(const[w,k]of[[4.6,'#3a4a78'],[2.8,'#dfe8ff'],[1,'#fff']]){g.beginPath();g.moveTo(-14,9);g.bezierCurveTo(-6,16,4,12,3,3);g.bezierCurveTo(2,-7,-11,-5,-8,3);g.bezierCurveTo(-5,11,10,5,14,-11);g.lineWidth=w;g.strokeStyle=k;g.stroke()}g.fillStyle='#fff';for(const[x,y,r]of[[8,-13,4.4],[-12,-7,3]]){g.beginPath();g.moveTo(x,y-r);g.quadraticCurveTo(x,y,x+r,y);g.quadraticCurveTo(x,y,x,y+r);g.quadraticCurveTo(x,y,x-r,y);g.quadraticCurveTo(x,y,x,y-r);g.fill()}break}")])
p=D+'src/data/items.json';s=open(p,encoding='utf8').read();a='ยังมีกลิ่นซุปจางๆ อยู่เลย · ผูกกับตัวละคร"}';assert s.count(a)==1
open(p,'w',encoding='utf8').write(s.replace(a,a+',\n  "tale_thread": {"n":"ด้ายสีเงินหนึ่งเส้น","k":"etc","ic":"thread","c":"#dfe8ff","w":0,"s":0,"nt":1,"d":"ของที่ระลึก ไม่มีสเตตัส · อุ่นเหมือนเพิ่งมีคนถือ"}'))
CSS=""".tlb{display:grid;grid-template-columns:1fr auto;gap:2px 10px;align-items:center;border:1.5px solid #a8c0f4;border-radius:14px;background:#f1f5ff;padding:8px 12px;margin:8px 0;text-align:left}.tlb b{color:#2c468e;font-size:14px;font-weight:600}.tlb span{grid-column:1;color:#5f6b87;font-size:12.5px;line-height:1.4}.tlb button{grid-column:2;grid-row:1/3;min-height:44px;padding:0 14px}
"""
ed('page/styles.html',[(".nwck{display:grid;gap:5px;font-size:12.5px;",CSS+".nwck{display:grid;gap:5px;font-size:12.5px;")])
NEW=['📖 นิทานเรื่องแรก: ช่างทำผมในเมืองมีสมุดภาพเก่าอยู่เล่มหนึ่ง เลเวล 20 ขึ้นไปแวะไปนั่งฟังได้']
p=D+'src/js/39_start_news.js';s=open(p,encoding='utf8').read();i=s.find('const NEWS=[');j=s.find("'];",i);open(p,'w',encoding='utf8').write(s[:j]+''.join("','"+n for n in NEW)+s[j:])
v=c=0
for f in glob.glob(D+'src/**/*.*',recursive=True):
    if not f.endswith(('.js','.html','.json')):continue
    s=open(f,encoding='utf8',newline='').read();t=s.replace("VER='0.99626'","VER='0.99627'").replace('NEWSN=280','NEWSN=281')
    if t!=s:v+=s.count("VER='0.99626'");c+=s.count('NEWSN=280');open(f,'w',encoding='utf8',newline='').write(t)
print('ver',v,'news',c)
