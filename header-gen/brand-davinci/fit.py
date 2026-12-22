import sys
from PIL import Image
src, dst, f = sys.argv[1:4]
tw, th = (1024, 1024) if f == "square" else (1280, 670)
im = Image.open(src).convert("RGB")
W, H = im.size
r = tw/th
if W/H > r:
    nw = round(H*r); box = ((W-nw)//2, 0, (W-nw)//2+nw, H)
else:
    nh = round(W/r); box = (0, (H-nh)//2, W, (H-nh)//2+nh)
im.crop(box).resize((tw, th), Image.LANCZOS).save(dst)
print(src, (W, H), "->", dst)
