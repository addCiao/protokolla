# 点検用: 四辺を拡大して1枚に並べる
import sys
from PIL import Image, ImageOps
im=ImageOps.mirror(Image.open(sys.argv[1]).convert("RGB"));W,H=im.size
c=[(0,0,W//2,H//4),(W//2,0,W,H//4),(0,H//5,W//4,H*7//10),(W*3//4,H//5,W,H*7//10),(0,H*3//5,W//2,H),(W//2,H*3//5,W,H)]
s=Image.new("RGB",(1800,2150),"white")
def put(i,x,y,w):
    p=im.crop(c[i]);h=p.height*w//p.width;s.paste(p.resize((w,h),Image.LANCZOS),(x,y));return h
y=put(0,0,0,895);put(1,905,0,895);y+=10
h=put(2,0,y,895);put(3,905,y,895);y+=h+10
h=put(4,0,y,895);put(5,905,y,895)
s.crop((0,0,1800,y+h)).save(sys.argv[2])
