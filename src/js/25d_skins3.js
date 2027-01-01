/* ===== v0.9.74 three dark skins: boss drops 1% (MVP 4%). Their looks: 25w_skins6.js ===== */
for(const[nm,id]of[['ราชันย์ศพ','sk_bmoon'],['ลีไวอาธานผู้หลับใหล','sk_void'],['จอมจักรกลอัสตรา','sk_neon']]){const T=MT.find(T=>T.boss&&!T.wb&&T.n===nm);if(T&&IT[id]){T.dr=(T.dr||[]).concat([[id,.01]]);T.mvp=(T.mvp||[]).concat([[id,.04]])}}
