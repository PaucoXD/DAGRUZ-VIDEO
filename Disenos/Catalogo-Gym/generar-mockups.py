# Mockups cuadrados para el catalogo de gym (tinta clara -> playera negra, tinta oscura -> playera blanca)
import os, sys
from PIL import Image as _I; _I.MAX_IMAGE_PIXELS = None
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
R = os.path.dirname(os.path.abspath(__file__)) + '/../../'
SRC = sys.argv[1]  # carpeta con PNGs del pack
OUT = R + 'Disenos/Catalogo-Gym/mockups/'; os.makedirs(OUT, exist_ok=True)
tee = Image.open(R + 'Proyectos/video-draguz-autos/assets/img/tee-oversize.png').convert('RGBA')
a = np.array(tee); L = a[..., :3].astype(np.float32).mean(2); mean = L[a[..., 3] > 0].mean()
wt = a.copy(); w = np.clip(205 + (L - mean) * 2.2, 120, 250).astype(np.uint8); wt[..., 0] = wt[..., 1] = wt[..., 2] = w
white = Image.fromarray(wt)
S = 1000
yy, xx = np.mgrid[0:S, 0:S]; r = np.sqrt((xx - S / 2) ** 2 + (yy - S / 2) ** 2) / (S * 0.7)
t = np.clip(r, 0, 1)[..., None]
BG = Image.fromarray((np.array([58, 36, 92]) * (1 - t) + np.array([9, 9, 12]) * t).astype(np.uint8))
NEGRA = {'GY-04','GY-13','GY-14','GY-19','GY-20','GY-25','GY-26','GY-27','GY-34','GY-36','GY-47'}
BLANCA = {'GY-73','GY-74'}
ITEMS = [l.split('|') for l in open(os.path.dirname(os.path.abspath(__file__)) + '/lista.txt', encoding='utf-8').read().strip().splitlines()]
for code, name, cat, fn in ITEMS:
    d = Image.open(os.path.join(SRC, fn)); d.thumbnail((1800, 1800)); d = d.convert('RGBA')
    x = np.array(d); op = x[..., 3] > 200
    if op.mean() > 0.95:  # fondo negro opaco: quitarlo
        mx = x[..., :3].max(2).astype(np.int32); x[..., 3] = np.clip((mx - 12) * 6, 0, 255); d = Image.fromarray(x); op = x[..., 3] > 200
    px = x[..., :3][op].astype(int); mx = px.max(1); mn = px.min(1)
    wf = (mn > 200).mean(); bf = (mx < 60).mean()
    lum = 255 if wf >= bf else 0  # mas blanco que negro en el diseno -> playera negra
    if code in NEGRA: lum = 255  # revisado a ojo: lleva letras blancas
    if code in BLANCA: lum = 0  # revisado a ojo: letras oscuras
    base = tee if lum > 128 else white
    d = d.crop(d.getbbox()); tt = base.copy(); W = int(tt.width * 0.36); H = int(d.height * W / d.width)
    if H > tt.height * 0.62: H = int(tt.height * 0.62); W = int(d.width * H / d.height)
    d = d.resize((W, H), Image.LANCZOS); tt.alpha_composite(d, ((tt.width - W) // 2, int(tt.height * 0.15)))
    os.makedirs(OUT + '../tees', exist_ok=True); t2 = tt.copy(); t2.thumbnail((1100, 1100)); t2.save(OUT + '../tees/%s.png' % code)
    tt.thumbnail((900, 900)); im = BG.copy().convert('RGBA')
    sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).ellipse([200, 900, 800, 960], fill=(0, 0, 0, 160)); sh = sh.filter(ImageFilter.GaussianBlur(20))
    im.alpha_composite(sh); im.alpha_composite(tt, ((S - tt.width) // 2, (S - tt.height) // 2 + 10))
    im.convert('RGB').save(OUT + f'{code}.jpg', quality=88)
    print(code, name, 'negra' if lum > 128 else 'blanca')
