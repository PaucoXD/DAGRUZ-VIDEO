# Catalogo PDF de carros Draguz Shop (usa mockups/ y lista.txt)
import os, math
from PIL import Image, ImageDraw, ImageFont
H0 = os.path.dirname(os.path.abspath(__file__)) + '/'
R = H0 + '../'
F = '/usr/share/fonts/opentype/inter/'
def f(w, s): return ImageFont.truetype(F + 'Inter-%s.otf' % w, s)
MONO = ImageFont.truetype('/usr/share/fonts/truetype/jetbrains-mono/JetBrainsMono-Bold.ttf', 30)
RED = (227, 0, 15); W, H = 1600, 2263
items = [l.split('|') for l in open(H0 + 'lista.txt', encoding='utf-8').read().strip().splitlines()]
def bg():
    im = Image.new('RGB', (W, H)); px = ImageDraw.Draw(im)
    for y in range(H):
        t = y / H; px.line([(0, y), (W, y)], fill=tuple(int(a + (b - a) * t) for a, b in zip((42, 27, 61), (9, 9, 12))))
    return im
logo = Image.open(R + 'Logo-Draguz-Shop/logo-sin-fondo.png').convert('RGBA'); logo = logo.crop(logo.getbbox())
def footer(im, pg):
    d = ImageDraw.Draw(im); d.rectangle([0, H - 110, W, H], fill=(9, 9, 12)); d.rectangle([0, H - 110, W, H - 104], fill=RED)
    d.text((60, H - 70), 'WhatsApp 81 2341 2206   ·   draguzshop.com', font=f('SemiBold', 34), fill='white', anchor='lm')
    d.text((W - 60, H - 70), str(pg), font=MONO, fill=(160, 160, 170), anchor='rm')
pages = []
im = Image.open(R + 'Logo-Draguz-Shop/foto-de-perfil/foto-perfil-tormenta-1.png').convert('RGB')
s = max(W / im.width, H / im.height); im = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
im = im.crop(((im.width - W) // 2, (im.height - H) // 2, (im.width - W) // 2 + W, (im.height - H) // 2 + H))
ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(ov).rectangle([0, H - 760, W, H], fill=(9, 9, 12, 215))
im = Image.alpha_composite(im.convert('RGBA'), ov).convert('RGB'); d = ImageDraw.Draw(im)
d.text((W // 2, H - 650), 'CATÁLOGO', font=f('Black', 150), fill='white', anchor='mm')
d.rectangle([W // 2 - 140, H - 555, W // 2 + 140, H - 547], fill=RED)
d.text((W // 2, H - 480), 'AUTOS Y MOTOS', font=f('Bold', 52), fill='white', anchor='mm')
d.text((W // 2, H - 400), '%d diseños · Playera negra o blanca · DTF textil' % len(items), font=f('Medium', 38), fill=(210, 210, 220), anchor='mm')
d.text((W // 2, H - 300), 'Define your different', font=f('SemiBoldItalic', 44), fill=RED, anchor='mm')
footer(im, ''); pages.append(im)
cols, rows = 3, 4; per = cols * rows; mx, top, gap = 60, 250, 30
cw = (W - 2 * mx - gap * (cols - 1)) // cols; ch = (H - top - 150 - gap * (rows - 1)) // rows
for p in range(math.ceil(len(items) / per)):
    im = bg(); d = ImageDraw.Draw(im)
    l = logo.resize((280, int(logo.height * 280 / logo.width)), Image.LANCZOS); im.paste(l, (mx, (200 - l.height) // 2 + 20), l)
    d.text((W - mx, 95), 'AUTOS Y MOTOS', font=f('ExtraBold', 50), fill='white', anchor='rm')
    d.text((W - mx, 155), 'Pide tu código por WhatsApp', font=f('Medium', 32), fill=(200, 200, 210), anchor='rm')
    d.rectangle([mx, 215, W - mx, 220], fill=RED)
    for i, (code, name, cat, fn) in enumerate(items[p * per:(p + 1) * per]):
        x = mx + (i % cols) * (cw + gap); y = top + (i // cols) * (ch + gap)
        th = ch - 90; t = Image.open(H0 + 'mockups/%s.jpg' % code).convert('RGB').resize((cw, cw), Image.LANCZOS)
        o = (cw - th) // 2; im.paste(t.crop((0, o, cw, o + th)), (x, y)); d.rectangle([x, y + th, x + cw, y + ch], fill=(18, 16, 26))
        d.text((x + 20, y + th + 30), code, font=f('ExtraBold', 32), fill=RED, anchor='lm')
        d.text((x + cw - 20, y + th + 30), cat.upper(), font=f('SemiBold', 22), fill=(150, 145, 170), anchor='rm')
        d.text((x + 20, y + th + 66), name, font=f('SemiBold', 27), fill=(230, 230, 236), anchor='lm')
    footer(im, p + 2); pages.append(im)
im = bg(); d = ImageDraw.Draw(im)
l = logo.resize((700, int(logo.height * 700 / logo.width)), Image.LANCZOS); im.paste(l, (W // 2 - 350, 330), l)
y = 1000
for t, c, fn in [('¿Cómo pedir?', 'white', f('ExtraBold', 80)), ('', None, None),
                 ('1. Elige tu diseño y anota su código (ej. CR-07)', (230, 230, 236), f('Medium', 42)),
                 ('2. Escoge playera negra o blanca, corte y talla', (230, 230, 236), f('Medium', 42)),
                 ('3. Mándanos WhatsApp y aparta con 50% de anticipo', (230, 230, 236), f('Medium', 42)),
                 ('4. Producción 2 a 3 días · entrega a domicilio o punto medio', (230, 230, 236), f('Medium', 42)),
                 ('', None, None), ('Playera 100% algodón, regular u oversize · Estampado DTF', (200, 200, 210), f('Medium', 38)),
                 ('Precio de mayoreo desde 8 playeras', RED, f('Bold', 44))]:
    if t: d.text((W // 2, y), t, font=fn, fill=c, anchor='mm')
    y += 95
d.text((W // 2, H - 330), 'WhatsApp 81 2341 2206', font=f('ExtraBold', 64), fill='white', anchor='mm')
d.text((W // 2, H - 240), 'draguzshop.com', font=f('Bold', 52), fill=RED, anchor='mm')
pages.append(im)
pages[0].save(H0 + 'catalogo-autos-motos-draguz-shop.pdf', save_all=True, append_images=pages[1:], resolution=150, quality=85)
os.makedirs(H0 + 'paginas', exist_ok=True)
for i, pg in enumerate(pages): pg.save(H0 + 'paginas/pagina-%02d.jpg' % (i + 1), quality=82)
print(len(pages))
