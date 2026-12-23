# v0.9.961 17 monsters redrawn (src/js/38t_rest1.js): mushwood, volcano, canyon, candle ghost, boss helpers, tower keeper, giant snowman.
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from rest_lib import *
M=(('มนุษย์หิมะยักษ์','rsnowm',.98,264,8),('อัศวินผู้คุมหอคอย','rskeep',.82,108,4),('ผีดวงเทียน','rscndl',.8,62,2),('วิญญาณไล่ล่า','rschase',.85,52,8),('กองกระดูกราชา','rsbones',.85,52,0),('ไข่มังกรอัคนี','rsegg',.95,56,0),
 ('เห็ดกระโดด','rshop',.84,50,2),('ผีเสื้อสปอร์','rssmoth',.82,60,6),('ทากเรืองแสง','rsslug',.85,42,4),('หมีเห็ด','rscub',.9,60,6),('ผีเสื้อแสงจันทร์','rsmmoth',.86,62,4),('ซาลาแมนเดอร์','rssalam',.82,50,4),('มังกรเพลิงน้อย','rsdrake',.92,90,6),
 ('แพะหินผา','rsram',.9,54,4),('ภูตลมพ่นใบมีด','rsblade',.85,58,6),('ตัวนิ่มหินกลิ้ง','rsdillo',.88,48,6),('อินทรีพายุ','rseagle',.84,74,10))
write('38t_rest1.js','RS1','v0.9.961 seventeen monsters redrawn (owner 23 ธ.ค. "ทำเลย" after "ขอภาพทั้งหมด"). T.dv rs…, set by name; drafts handoff/drafts/rest/ a b e; helpers MK (38s_mob_kit.js).',('e','a','b'),M,
 dict(rshop='[1,-36,16,-.05]',rssmoth='[8,-40,11,.1]',rsmmoth='[0,-49,10,0]',rsdrake='[17,-72,13,.1]',rsram='[23,-41,12,.15]',rsdillo='[23,-23,11,.1]'),kit())
order('38r_ice5.js','38s_mob_kit.js','38t_rest1.js')
from srcpatch import rep,done
rep("const VER='0.9.960',NEWSD='23 ธ.ค.',NEWSN=115;","const VER='0.9.961',NEWSD='23 ธ.ค.',NEWSN=116;")
rep("เกล็ดน้ำแข็ง และราชินีหิมะ'];","เกล็ดน้ำแข็ง และราชินีหิมะ','⛄ มอนวาดใหม่อีก 17 ตัว: มนุษย์หิมะยักษ์ อัศวินผู้คุมหอคอย ป่าเห็ดเรืองแสง ภูเขาไฟอัคนี หุบผาวายุ ผีดวงเทียน และลูกน้องของบอส'];")
rep("sfox:{c:10,pk:1,b:{atkP:7,agi:3}}});","sfox:{c:10,pk:1,b:{atkP:7,agi:3}}});delete PETS.mmoth.flt;/* own silver-blue art since 0.9.961 */")
done()
