import subprocess, pathlib
base='https://screenshelf.polychromatic.workers.dev/'
www=pathlib.Path('www'); (www/'assets').mkdir(parents=True,exist_ok=True)
files=['manifest.json']+[f'assets/{n}.webp' for n in ['naruto','gojo','power','rem','mai','chika','lucy','shinchan','saitama','luffy']]
for f in files: subprocess.run(['curl','-sfL',base+f,'-o',str(www/f)],check=True)
html=(www/'index.html').read_text(); bridge=pathlib.Path('scripts/native-bridge.html').read_text()
if 'native-app' not in html: html=html.replace('</body>',bridge+'</body>',1)
(www/'index.html').write_text(html)
from PIL import Image
import base64
logo=base64.b64decode(pathlib.Path('logo/icon.b64').read_text())
(www/'icon-512.png').write_bytes(logo)
src=Image.open(www/'icon-512.png').convert('RGBA')
src.resize((192,192)).save(www/'icon-192.png')
(www/'logo-transparent.png').write_bytes(base64.b64decode(pathlib.Path('logo/logo-transparent.b64').read_text()))
for d,s in {'mdpi':48,'hdpi':72,'xhdpi':96,'xxhdpi':144,'xxxhdpi':192}.items():
    p=pathlib.Path(f'android/app/src/main/res/mipmap-{d}'); p.mkdir(parents=True,exist_ok=True)
    src.resize((s,s)).save(p/'ic_launcher.png'); src.resize((s,s)).save(p/'ic_launcher_round.png')
    fg=int(s*108/48)
    big=src.resize((int(fg*1.25),int(fg*1.25)))
    canvas=Image.new('RGBA',(fg,fg),(255,255,255,255))
    canvas.alpha_composite(big,((fg-big.width)//2,(fg-big.height)//2))
    canvas.save(p/'ic_launcher_foreground.png')
for name,(w,h) in {'drawable':(480,800),'drawable-port-mdpi':(320,480),'drawable-port-hdpi':(480,800),'drawable-port-xhdpi':(720,1280),'drawable-port-xxhdpi':(960,1600),'drawable-port-xxxhdpi':(1280,1920),'drawable-land-mdpi':(480,320),'drawable-land-hdpi':(800,480),'drawable-land-xhdpi':(1280,720),'drawable-land-xxhdpi':(1600,960),'drawable-land-xxxhdpi':(1920,1280)}.items():
    p=pathlib.Path(f'android/app/src/main/res/{name}'); p.mkdir(parents=True,exist_ok=True)
    img=Image.new('RGBA',(w,h),(11,11,18,255)); ic=src.resize((min(w,h)//3,)*2)
    img.alpha_composite(ic,((w-ic.width)//2,(h-ic.height)//2)); img.save(p/'splash.png')
print('prepared')
