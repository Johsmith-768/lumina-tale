# one-time: cut index.html (v0.9.49) into src/ parts at section comments. Concatenating the parts in src/order.txt gives the same file byte for byte.
P=[(1,'page/head.html'),(7,'page/styles.html'),(624,'page/body.html'),
(689,'js/00_core.js'),(701,'js/01_world.js'),(727,'js/02_data.js'),(1205,'js/03_data_extra.js'),(1379,'js/04_inventory.js'),
(1522,'js/05_state_maps_save.js'),(1745,'js/06_gm_bots.js'),(1811,'js/07_audio_ui.js'),(1924,'js/08_vfx.js'),
(2168,'js/09_player_drops_fx.js'),(2313,'js/10_combat.js'),(2515,'js/11_host_tower.js'),(2574,'js/12_net.js'),
(2644,'js/13_draw_chars.js'),(3033,'js/14_draw_robots.js'),(3122,'js/15_lunar_frames.js'),(3526,'js/16_hud_dialog_draw.js'),
(3635,'js/17_outfits.js'),(3881,'js/18_draw_gear.js'),(4087,'js/19_mob_art.js'),(4551,'js/20_dragon_wings_rainbow.js'),
(4912,'js/21_tower_daily_gm.js'),(5092,'js/22_scenery.js'),(5308,'js/23_item_icons.js'),(5529,'js/24_xmas.js'),
(5734,'js/25_boss_framework.js'),(5969,'js/26_mail_newyear.js'),(6067,'js/27_flight_frame.js'),(6236,'js/28_hotbar_hud.js'),
(6307,'js/29_side_chapter.js'),(6371,'js/30_hotkey_exp.js'),(6422,'js/31_dialogs_quests_trade.js'),(6972,'js/32_input_pets_vending.js'),
(7084,'js/33_gfx_salon_guide.js'),(7128,'js/34_story.js'),(7207,'js/35_templar.js'),(7329,'js/36_ach_album_worldboss.js'),
(7388,'js/37_lobby_friends.js'),(7492,'js/38_anticheat_shop.js'),(7571,'js/39_start_news.js'),(7669,'page/tail.html')]
L=open('index.html',newline='').read().splitlines(keepends=True)
for i,(a,f) in enumerate(P):
    b=P[i+1][0] if i+1<len(P) else len(L)+1
    open('src/'+f,'w',newline='').write(''.join(L[a-1:b-1]))
open('src/order.txt','w').write('\n'.join(f for _,f in P)+'\n')
print(len(P),'parts')
