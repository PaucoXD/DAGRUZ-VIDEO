import sys,os
from PIL import Image,ImageDraw,ImageFilter
A='/home/user/dagruz-video/Proyectos/video-draguz-disenos/assets/img/'
def bg(S=1000):
    im=Image.new('RGB',(S,S)); px=im.load()
    import math
    c0,c1,c2=(45,37,66),(21,18,29),(10,10,14)
    for y in range(S):
        for x in range(S):
            d=math.hypot(x-S/2,y-S*0.45)/(S*0.72)
            if d<0.5: t=d/0.5; c=[int(a+(b-a)*t) for a,b in zip(c0,c1)]
            else: t=min(1,(d-0.5)/0.5); c=[int(a+(b-a)*t) for a,b in zip(c1,c2)]
            px[x,y]=tuple(c)
    return im
BG=bg()
def mock(design,cut,out):
    white=cut.endswith('-blanca'); cut=cut.replace('-blanca','')
    tee=Image.open(A+'tee-%s.png'%cut).convert('RGBA')
    if white:
        a=tee.getchannel('A'); g=tee.convert('L').point(lambda v:min(255,int(200+v*1.6)))
        tee=Image.merge('RGBA',(g,g,g,a))
    S=1000; th=int(S*0.92); tee=tee.resize((int(tee.width*th/tee.height),th),Image.LANCZOS)
    im=BG.copy().convert('RGBA'); tx=(S-tee.width)//2; ty=(S-th)//2
    im.alpha_composite(tee,(tx,ty))
    d=Image.open(design).convert('RGBA'); d=d.crop(d.getbbox())
    w=int(tee.width*(0.40 if cut=='regular' else 0.42)); h=int(d.height*w/d.width)
    maxh=int(th*0.48)
    if h>maxh: h=maxh; w=int(d.width*h/d.height)
    d=d.resize((w,h),Image.LANCZOS)
    a=d.getchannel('A').point(lambda v:int(v*0.94)); d.putalpha(a)
    im.alpha_composite(d,(tx+(tee.width-w)//2,ty+int(th*0.20)))
    im.convert('RGB').save(out,quality=90)
for i in range(1,len(sys.argv),3): mock(sys.argv[i],sys.argv[i+1],sys.argv[i+2])
