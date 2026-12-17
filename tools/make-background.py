# Makes static/images/oscv-background.webp (the site background).
# Run from the repo folder: python3 tools/make-background.py  (needs numpy and Pillow)
# Change the seed or the blob() lines to get a different layout.
import numpy as np, random
from PIL import Image, ImageDraw, ImageFilter
W,H=2400,1600
random.seed(7); rng=np.random.default_rng(7)
navy=(1,33,96); blue=(0,115,186); green=(1,133,56); white=(248,251,253)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
img=np.zeros((H,W,3),np.float32); img[:]=white
def blob(cx,cy,r,col,a):
    d=((xx-cx)**2+(yy-cy)**2)/(r*r)
    w=(np.exp(-d*2.2)*a)[...,None]
    global img
    img=img*(1-w)+np.array(col,np.float32)*w
blob(2150,150,900,blue,0.30)
blob(1900,-100,600,navy,0.22)
blob(150,1500,850,green,0.22)
blob(-100,1100,550,blue,0.14)
blob(1300,1750,500,navy,0.10)
base=Image.fromarray(img.clip(0,255).astype(np.uint8))
# faint network of nodes and links, echoing the connected circles in the logo
ov=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(ov)
pts=[(random.uniform(0,W),random.uniform(0,H)) for _ in range(70)]
for i,(x,y) in enumerate(pts):
    near=sorted(pts,key=lambda p:(p[0]-x)**2+(p[1]-y)**2)[1:3]
    for (u,v) in near:
        if (u-x)**2+(v-y)**2<380**2:
            d.line([(x,y),(u,v)],fill=navy+(22,),width=3)
for i,(x,y) in enumerate(pts):
    col=[navy,blue,green][i%3]; r=random.choice([6,8,10,14])
    d.ellipse([x-r,y-r,x+r,y+r],fill=col+(40,))
ov=ov.filter(ImageFilter.GaussianBlur(0.8))
out=Image.alpha_composite(base.convert('RGBA'),ov).convert('RGB')
out.save('static/images/oscv-background.webp','WEBP',quality=80,method=6)

