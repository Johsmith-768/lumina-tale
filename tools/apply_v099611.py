"""v0.99611 clear view (38zzf_clear_view.js): see-through trees and props, names and speech in town, calmer floor of the ruined temple."""
import json
def ed(p,L):
    s=open(p).read()
    for a,b in L:
        assert s.count(a)==1,(p,s.count(a),a[:70]);s=s.replace(a,b)
    open(p,'w').write(s)
ed('src/order.txt',[('js/38zze_finale_look.js\n','js/38zze_finale_look.js\njs/38zzf_clear_view.js\n')])
ed('src/js/27_flight_frame.js',[
 ("const Ls=[];for(const d of deco)if(vis(d.x,d.y))Ls.push([d.y,()=>drawDeco(d),1]);","const Ls=[];cvFrame(vis);Ls.push([1e9+.5,()=>cvDraw(t)]);for(const d of deco)if(vis(d.x,d.y)){cvDeco(d);Ls.push([d.y,()=>drawDeco(d),1])}"),
 ("if(!SF)npcTag(n);","if(!SF)cvTag(n);"),
 ("if(!SF){ncMark(n,t);drawNpcBub(n,t)}","if(!SF){ncMark(n,t);cvSay(n,t,n.y)}")])
ed('src/js/38zd_town.js',[("n.y=y0+16;npcTag(n);n.y=y0-34;ncMark(n,t);drawNpcBub(n,t);n.y=y0}","cvTag(n);cvSay(n,t,y0-34);n.y=y0-34;ncMark(n,t);n.y=y0}")])
ed('src/js/09_player_drops_fx.js',[("try{if(!localStorage.getItem('lumina-hint-menu'))","try{if(me.lv<10&&!localStorage.getItem('lumina-hint-menu'))")])
ed('src/js/38x_scene_art2.js',[
 ("[[56,45,112],[50,40,102],[63,51,122]]","[[50,41,104],[47,38,99],[53,43,108]]"),
 ("rgba(240,206,130,.5)","rgba(240,206,130,.2)"),("rgba(250,216,140,.6)","rgba(250,216,140,.24)"),
 ("rgba(190,220,255,.4)","rgba(190,220,255,.2)"),("2.8,'rgba(255,255,255,.8)'","2.4,'rgba(255,255,255,.42)'"),
 ("star:[[24,16,58],[24,16,58],[24,16,58]]","star:[[34,26,76],[34,26,76],[34,26,76]]")])
ed('src/js/38zd_town.js',[("(TSB[n.k].v?66:58)?.42:1","(TSB[n.k].v?66:58)?.28:1")])
