import os,random,re,math
from PIL import Image,ImageDraw,ImageFont,ImageFilter
R='/home/user/dagruz-video/Disenos/'
OUT=R+'Catalogo-Semitonos/'; os.makedirs(OUT,exist_ok=True)
F='/usr/share/fonts/opentype/inter/'
def f(w,s): return ImageFont.truetype(F+'Inter-%s.otf'%w,s)
MONO=ImageFont.truetype('/usr/share/fonts/truetype/jetbrains-mono/JetBrainsMono-Bold.ttf',30)
RED=(227,0,15); W,H=1600,2263
SK={3,4,44,45,48,54,90,91,112,113,123}
items=[]
d=R+'Semitonos/mockups/web/'
for n in sorted(os.listdir(d)):
    m=re.match(r'semitonos-(\d+)-(\w+)\.jpg',n)
    if m and int(m[1]) not in SK: items.append((int(m[1]),m[2],d+n,''))
an={'rinoceronte':5,'samurai':6,'gato':7,'lobo':16,'mono':42,'oveja-negra':62,'cuervo':114}
d=R+'Animales Semitonos/mockups/web/'
for n in os.listdir(d):
    m=re.match(r'(.+)-(regular|oversize)\.jpg',n)
    if m and m[1] in an: items.append((an[m[1]],m[2],d+n,m[1].replace('-',' ').title()))
items.sort(); print(len(items))
def bg():
    im=Image.new('RGB',(W,H)); px=ImageDraw.Draw(im)
    for y in range(H):
        t=y/H; c=tuple(int(a+(b-a)*t) for a,b in zip((42,27,61),(9,9,12))); px.line([(0,y),(W,y)],fill=c)
    return im
logo=Image.open(R+'Logo-Draguz-Shop/logo-sin-fondo.png').convert('RGBA'); logo=logo.crop(logo.getbbox())
def put_logo(im,w,xy):
    l=logo.resize((w,int(logo.height*w/logo.width)),Image.LANCZOS); im.paste(l,(xy[0]-w//2 if xy[0]>=0 else 0,xy[1]),l); return l.height
def footer(im,pg):
    d=ImageDraw.Draw(im); d.rectangle([0,H-110,W,H],fill=(9,9,12)); d.rectangle([0,H-110,W,H-104],fill=RED)
    d.text((60,H-70),'WhatsApp 81 2341 2206   ·   draguzshop.com',font=f('SemiBold',34),fill='white',anchor='lm')
    d.text((W-60,H-70),str(pg),font=MONO,fill=(160,160,170),anchor='rm')
pages=[]
# portada
im=Image.open(R+'Logo-Draguz-Shop/foto-de-perfil/foto-perfil-tormenta-1.png').convert('RGB')
s=max(W/im.width,H/im.height); im=im.resize((int(im.width*s),int(im.height*s)),Image.LANCZOS)
im=im.crop(((im.width-W)//2,(im.height-H)//2,(im.width-W)//2+W,(im.height-H)//2+H))
ov=Image.new('RGBA',(W,H),(0,0,0,0)); od=ImageDraw.Draw(ov); od.rectangle([0,H-760,W,H],fill=(9,9,12,215)); im=Image.alpha_composite(im.convert('RGBA'),ov).convert('RGB')
d=ImageDraw.Draw(im)
d.text((W//2,H-650),'CATÁLOGO',font=f('Black',150) if os.path.exists(F+'Inter-Black.otf') else f('ExtraBold',150),fill='white',anchor='mm')
d.rectangle([W//2-140,H-555,W//2+140,H-547],fill=RED)
d.text((W//2,H-480),'COLECCIÓN STREETWEAR SEMITONOS',font=f('Bold',52),fill='white',anchor='mm')
d.text((W//2,H-400),'%d diseños · Playera regular u oversize · DTF textil'%len(items),font=f('Medium',38),fill=(210,210,220),anchor='mm')
d.text((W//2,H-300),'Define your different',font=f('SemiBoldItalic',44),fill=RED,anchor='mm')
footer(im,''); pages.append(im)
# info page? fold into grid pages header
cols,rows=3,4; per=cols*rows; mx,top=60,250; gap=30
cw=(W-2*mx-gap*(cols-1))//cols; ch=(H-top-150-gap*(rows-1))//rows
for p in range(math.ceil(len(items)/per)):
    im=bg(); d=ImageDraw.Draw(im)
    lh=put_logo(im,300,(60+0,55)) if False else 0
    l=logo.resize((280,int(logo.height*280/logo.width)),Image.LANCZOS); im.paste(l,(mx,(200-l.height)//2+20),l)
    d.text((W-mx,95),'STREETWEAR SEMITONOS',font=f('ExtraBold',50),fill='white',anchor='rm')
    d.text((W-mx,155),'Pide tu código por WhatsApp',font=f('Medium',32),fill=(200,200,210),anchor='rm')
    d.rectangle([mx,215,W-mx,220],fill=RED)
    for i,(n,cut,path,name) in enumerate(items[p*per:(p+1)*per]):
        x=mx+(i%cols)*(cw+gap); y=top+(i//cols)*(ch+gap)
        th=ch-80; t=Image.open(path).convert('RGB'); t=t.resize((cw,cw),Image.LANCZOS)
        o=(cw-th)//2; t=t.crop((0,o,cw,o+th))
        im.paste(t,(x,y)); d.rectangle([x,y+th,x+cw,y+ch],fill=(18,16,26))
        d.text((x+20,y+th+40),'ST-%03d'%n,font=f('ExtraBold',36),fill=RED,anchor='lm')
        d.text((x+cw-20,y+th+40),(name+' · ' if name else '')+cut.capitalize(),font=f('Medium',24),fill=(220,220,228),anchor='rm')
    footer(im,p+2); pages.append(im)
# cierre
im=bg(); d=ImageDraw.Draw(im); put_logo(im,700,(W//2,330))
y=1000
for t,c,fn in [('¿Cómo pedir?','white',f('ExtraBold',80)),('',None,None),
 ('1. Elige tu diseño y anota su código (ej. ST-016)',(230,230,236),f('Medium',42)),
 ('2. Escoge corte: regular u oversize, y tu talla',(230,230,236),f('Medium',42)),
 ('3. Mándanos WhatsApp y aparta con 50% de anticipo',(230,230,236),f('Medium',42)),
 ('4. Producción 2 a 3 días · entrega a domicilio o punto medio',(230,230,236),f('Medium',42)),
 ('',None,None),('Playera 100% algodón · Estampado DTF textil',(200,200,210),f('Medium',38)),
 ('Precio de mayoreo desde 8 playeras',RED,f('Bold',44))]:
    if t: d.text((W//2,y),t,font=fn,fill=c,anchor='mm')
    y+=95
d.text((W//2,H-330),'WhatsApp 81 2341 2206',font=f('ExtraBold',64),fill='white',anchor='mm')
d.text((W//2,H-240),'draguzshop.com',font=f('Bold',52),fill=RED,anchor='mm')
pages.append(im)
pages[0].save(OUT+'catalogo-semitonos-draguz-shop.pdf',save_all=True,append_images=pages[1:],resolution=150,quality=88)
os.makedirs(OUT+'paginas',exist_ok=True)
for i,pg in enumerate(pages): pg.save(OUT+'paginas/pagina-%02d.jpg'%(i+1),quality=85)
print(len(pages))
