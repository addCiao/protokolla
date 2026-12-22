# 節目の円印と短い垂線の x を測る
import sys, numpy as np
from PIL import Image, ImageFilter
g=Image.open(sys.argv[1]).convert("L"); a=np.asarray(g).astype(float)
bg=np.asarray(g.filter(ImageFilter.MedianFilter(31))).astype(float); ink=np.clip(bg-a,0,None)
ay=410+int(ink[410:450,100:1000].mean(1).argmax()); print("axis y",ay)
for m in (149,305,495,606,884,1026,1179):
    # 円印: 軸線を除いた上下帯の重心 / 垂線: 軸の12-22px上の列ピーク
    x0=m-22; r=np.r_[ay-8:ay-2,ay+3:ay+9]; p=ink[r,x0:m+23].sum(0); w=np.convolve(p,np.ones(13),"same"); c=x0+int(w.argmax())
    s=ink[r,c-8:c+9].sum(0); cx=c-8+(s*np.arange(17)).sum()/s.sum()
    q=ink[ay-20:ay-11,x0:m+23].mean(0); print(m,"ring x %.1f (%+.1f)"%(cx,cx-m),"stroke x",x0+int(q.argmax()),"strength %.0f"%q.max())
if len(sys.argv)>2: Image.open(sys.argv[1]).crop((80,220,1280,470)).resize((2400,500),3).save(sys.argv[2])
