# 軸目盛り・垂線・渦の中心を画像から測る (numpy + PIL のみ)
import sys, numpy as np
from PIL import Image, ImageFilter
g=Image.open(sys.argv[1]).convert("L")
a=np.asarray(g).astype(float); bg=np.asarray(g.filter(ImageFilter.MedianFilter(31))).astype(float)
ink=np.clip(bg-a,0,None)
row=ink[540:620,60:980].mean(1); ay=540+int(row.argmax()); print("axis y",ay)
def peaks(y0,y1,th):
    p=(ink[y0:y1]>25).mean(0); out=[]; r=[]
    for x in range(len(p)+1):
        if x<len(p) and p[x]>th: r.append(x)
        elif r: out.append((round(float((np.array(r)*p[r]).sum()/p[r].sum()),1),round(float(p[r].max()),2))); r=[]
    return out
print("ticks above",peaks(ay-9,ay-2,.4)); print("ticks below",peaks(ay+3,ay+10,.4)); print("dashes",peaks(ay-32,ay-10,.3))
b=np.asarray(Image.fromarray(np.clip(ink,0,255).astype("uint8")).filter(ImageFilter.GaussianBlur(4))).astype(float)
for n,x,y in (("MCP",342,400),("A2A",459,318),("AP2",595,248),("ACP",606,458),("UCP",696,530)):
    w=b[y-30:y+31,x-30:x+31]; j=np.unravel_index(w.argmax(),w.shape)
    print(n,"guide",(x,y),"dark peak",(x-30+int(j[1]),y-30+int(j[0])))
im=Image.open(sys.argv[1])
o=Image.new("RGB",(1500,1000))
for i,(x,y) in enumerate(((342,400),(459,318),(595,248),(606,458),(696,530))):
    c=im.crop((x-30,y-30,x+31,y+31)).resize((488,488),3)
    for k in range(488): c.putpixel((244,k),(255,0,0))
    o.paste(c,((i%3)*500,(i//3)*500))
o.save(sys.argv[2])
