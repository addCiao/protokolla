import sys
from PIL import Image
src, dst = sys.argv[1], sys.argv[2]
im = Image.open(src).convert("RGB")
W, H = im.size
r = 1280/670
if W/H > r:
    nw = round(H*r); box = ((W-nw)//2, 0, (W-nw)//2+nw, H)
else:
    nh = round(W/r); box = (0, (H-nh)//2, W, (H-nh)//2+nh)
im.crop(box).resize((1280,670), Image.LANCZOS).save(dst)
print(src, (W,H), "->", dst)
