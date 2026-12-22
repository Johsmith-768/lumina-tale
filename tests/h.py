import asyncio,json
from playwright.async_api import async_playwright
U='http://localhost:8765/dbg.html'
def sv(n,c,lv,code,inv,z,jlv=50,sk=None,st=None):return json.dumps({'slots':[{'n':n,'c':c,'lv':lv,'exp':0,'jlv':jlv,'jexp':0,'skp':0,'sk':sk or {'basic':9,'aid':1},'hot':[],'hr':2,'st':st or {'str':60,'agi':40,'vit':40,'int':60,'dex':50,'luk':5},'free':0,'z':z,'inv':inv,'eq':{},'code':code,'ts':9},None,None],'sel':0})
async def page(ctx,errs,tag,data):
    P=await ctx.new_page();P.on('pageerror',lambda e:errs.append(tag+' '+str(e)+' @@ '+(e.stack or '')[:300]))
    await P.add_init_script("if(!sessionStorage.getItem('__ld')){sessionStorage.setItem('__ld','1');localStorage.setItem('lumina-online-v2',"+json.dumps(data)+");localStorage.removeItem('lumina-storage');}")
    await P.goto(U);await P.wait_for_timeout(400);await P.click('#sxTitle');await P.click('#bEnter');await P.click('[data-sx=lcode]');await P.fill('#lbCode',[x for x in json.loads(data)['slots'] if x][0].get('code') or 'main');await P.click('[data-sx=lcodego]');await P.wait_for_timeout(600);return P
def npc(k):return "()=>{const n=__g.NPC.find(n=>n.k==='%s');__g.me.x=n.x;__g.me.y=n.y+40;__g.me.tx=__g.me.x;__g.me.ty=__g.me.y;__g.openNpc(n)}"%k
