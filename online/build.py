# Build the public (Firebase) version of the game from the Claude build (../dist.html).
#   python3 build.py         -> index.html   (real Firebase SDK from gstatic)
#   python3 build.py test    -> test.html    (fakefb.js test double, for local tests; one file)
#   python3 build.py stest   -> stest/index.html + js/ (the public shape with the test double)
# v0.9.9940: the public page is small and the code is in js/game-VER.js, English in js/en-VER.js (fetched only for English).
#   The browser keeps those files and, after a few visits, their compiled form; a script inside the page is compiled anew each time.
#   ship.sh keeps the files of the last versions for pages opened from an old copy; a missing one reloads the page once.
import sys,re,json
import os;P=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')+'/'
s=open(sys.argv[2] if len(sys.argv)>2 else P+'dist.html').read()
cfg=open(P+'online/firebase-config.js').read()
cfg=cfg[cfg.index('{'):cfg.rindex('}')+1]
shim=open(P+'online/fbshim.js').read()
split=len(sys.argv)<2 or sys.argv[1]!='test'
test=len(sys.argv)>1 and sys.argv[1] in('test','stest')
V='10.14.1'
if test:
    sdk='<script>'+open(P+'online/fakefb.js').read()+'</script>'
else:
    sdk=''.join(f'<script src="https://www.gstatic.com/firebasejs/{V}/firebase-{m}-compat.js"></script>' for m in ('app','auth','database'))
inj=sdk+'<script>window.FBCFG='+cfg+';\n'+shim+'</script>\n'
# after the loading screen, so it shows while the Firebase files come in (v0.9.989)
M='<canvas id="cv">'
assert s.count(M)==1
s=s.replace(M,inj+M,1)
s=s.replace('<title>Lumina Fields Online</title>','<title>Lumina Tale</title>')
import shutil
snd=lambda H:[shutil.copytree(P+'src/'+f,H+f,dirs_exist_ok=True) for f in('snd','map')]  # v0.99612 background sounds, fetched by the game when a place needs them
out=sys.argv[3] if len(sys.argv)>3 else P+'online/'+(('stest/index.html' if split else 'test.html') if test else 'index.html')
if split:
    D=os.path.dirname(os.path.abspath(out))+'/js/';os.makedirs(D,exist_ok=True)
    for f in os.listdir(D):os.remove(D+f)
    i=s.rindex('<script>');j=s.index('</script>',i);code=s[i+8:j];v=re.search(r"\bVER='([\d.]+)'",code)[1]
    m=re.search(r"const L_EN=LANG==='en'\?JSON\.parse\((\".*?[^\\]\")\):\{\};\n",code);assert m,'english'
    en=json.loads(m[1].replace('<\\/','</'));json.loads(en)
    code=code[:m.start()]+"const L_EN=window.L_EN0||{};\n"+code[m.end():]
    open(D+f'game-{v}.js','w').write(code);open(D+f'en-{v}.js','w').write('window.L_EN0='+en.replace('\u2028',' ').replace('\u2029',' ')+';')
    miss="(function(){try{if(sessionStorage.lgR)return;sessionStorage.lgR=1}catch(e){}location.replace(location.pathname+'?r='+Date.now()+location.hash)})()"
    tail=("<script>(function(){var l='';try{l=localStorage.getItem('lumina-lang')||''}catch(e){}if(l!=='th'&&l!=='en')l=/^th/i.test(navigator.language||'')?'th':'en';if(l==='en')document.write('<script src=\"js/en-"+v+".js\"><\\/script>')})()</script>"
      f'<script src="js/game-{v}.js" onerror="{miss}" onload="try{{sessionStorage.removeItem(\'lgR\')}}catch(e){{}}"></script>')
    s=s[:i]+tail+s[j+9:]
    pre=f'<link rel="preload" as="script" href="js/game-{v}.js">'
    if not test:pre+=''.join(f'<link rel="preload" as="script" href="https://www.gstatic.com/firebasejs/{V}/firebase-{x}-compat.js">' for x in ('app','auth','database'))
    # v0.9.9945 installable: manifest, icons, service worker (online/sw.src.js -> sw.js); the browser's offer comes before the game code is there, so it is kept
    pre+=('<link rel="manifest" href="manifest.webmanifest"><link rel="icon" href="icons/wolf-fav-48.png"><link rel="apple-touch-icon" href="icons/wolf-apple-180.png"><meta name="theme-color" content="#1a1c48"><meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-title" content="Lumina Tale"><meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">'
      "<script>window.LUMI_PUB=1;addEventListener('beforeinstallprompt',function(e){e.preventDefault();window.LUMI_BIP=e});if('serviceWorker'in navigator&&(!navigator.webdriver||window.__swT))addEventListener('load',function(){setTimeout(function(){navigator.serviceWorker.register('sw.js').catch(function(){})},window.__swT||5000)})</script>")
    H=os.path.dirname(os.path.abspath(out))+'/'
    open(H+'sw.js','w').write(open(P+'online/sw.src.js').read().replace('@VER@',v))
    snd(H)
    if test:
        shutil.copy(P+'online/manifest.webmanifest',H);shutil.copytree(P+'online/icons',H+'icons',dirs_exist_ok=True)
    # v0.99632 picture and text when the link is shared (tools/share_shot.py)
    H1='https://johsmith-768.github.io/lumina-tale/';DS='เกมผจญภัยออนไลน์บนมือถือ เล่นฟรีในเบราว์เซอร์ ไม่ต้องติดตั้ง ชวนเพื่อนออกตามหาเรื่องราวที่สูญหาย'
    pre+=f'<meta name="description" content="{DS}"><meta property="og:type" content="website"><meta property="og:site_name" content="Lumina Tale"><meta property="og:title" content="Lumina Tale · เรื่องราวที่สูญหาย"><meta property="og:description" content="{DS}"><meta property="og:url" content="{H1}"><meta property="og:locale" content="th_TH"><meta property="og:image" content="{H1}icons/share-1.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">'
    s=s.replace('<title>',pre+'<title>',1)
open(out,'w').write(s);print('wrote',out,len(s))
