# usage: fit.py SRC DST CHECK  : 3:1で切り出し→1500x500、確認用画像も作る
import sys, os
from PIL import Image, ImageOps, ImageFilter
import statistics
src, dst, chk = sys.argv[1:4]
assert not os.path.exists(dst) and not os.path.exists(chk)
im = Image.open(src).convert("RGB"); W, H = im.size
if W/H > 3: w=H*3; x=W-w; box=(x,0,W,H)
else: h=round(W/3); y=(H-h)//2; box=(0,y,W,y+h)
im = im.crop(box).resize((1500,500), Image.LANCZOS); im.save(dst)
print(src,(W,H),box,"->",Image.open(dst).size)
# 局所コントラスト: 線があると大きく落ち込む
g = im.convert("L"); d = [max(0,b-a) for a,b in zip(g.tobytes(), g.filter(ImageFilter.GaussianBlur(12)).tobytes())]
ink = lambda x,y: d[y*1500+x] > 28
cols=[sum(ink(x,y) for y in range(500)) for x in range(1500)]
rows=[sum(ink(x,y) for x in range(570,1500)) for y in range(500)]
print("ink px, left 38%:", sum(cols[:570]), " right:", sum(cols[570:]))
c=[x for x in range(1500) if cols[x]>2]; r=[y for y in range(500) if rows[y]>2]
print("ink x %.1f-%.1f%%, y %.1f-%.1f%%"%(c[0]/15,c[-1]/15,r[0]/5,r[-1]/5))
# 左側はコントラストを強調して薄い線も見る
ImageOps.autocontrast(im.crop((0,0,640,500)).convert("L").filter(ImageFilter.GaussianBlur(1)),cutoff=1).save(chk)
