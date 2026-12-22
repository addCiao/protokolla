# 第3回見出し v5 の配置ガイド (1280x670)
import math, random
from PIL import Image, ImageDraw, ImageFont
S=3; W,H=1280,670
random.seed(4)
INK=(74,48,28); MID=(120,90,62); PALE=(168,138,104)
im=Image.new("RGB",(W*S,H*S),(243,228,200)); d=ImageDraw.Draw(im)
def line(p,c,w): d.line([(x*S,y*S) for x,y in p],fill=c,width=max(1,round(w*S)),joint="curve")
def dash(p,c,w,on,off):
    acc=0; seg=[p[0]]; pen=True
    for a,b in zip(p,p[1:]):
        acc+=math.dist(a,b); seg.append(b)
        if acc>=(on if pen else off):
            if pen: line(seg,c,w)
            seg=[b]; acc=0; pen=not pen
    if pen and len(seg)>1: line(seg,c,w)
def F(s): return ImageFont.truetype("C:/Windows/Fonts/Gabriola.ttf",s*S)
def text(x,y,t,s): d.text((x*S,y*S),t,font=F(s),fill=INK,anchor="mm")
AX=580; X0=60; M=26.1
line([(40,AX),(1000,AX)],INK,1.6)
for x in range(1008,1236,9): d.ellipse([(x-1)*S,(AX-1)*S,(x+1)*S,(AX+1)*S],fill=INK)
for m in range(0,37):
    x=X0+M*m; big=m in(0,12,24)
    line([(x,AX-(11 if big else 4)),(x,AX+(11 if big else 4))],INK,1.8 if big else 1)
for m,t in((0,"2024"),(12,"2025"),(24,"2026")): text(X0+M*m,AX+32,t,30)
# 名前, 始点x, y, 公表前の開始x, 帯の太さ, 通過点, 名前の位置
P=[("MCP",342,400,217,25,[(342,400),(430,424),(560,372),(700,425),(850,345),(1000,425),(1230,365)],(-10,-32)),
   ("A2A",459,318,335,18,[(459,318),(540,340),(655,312),(790,405),(935,325),(1080,400),(1230,420)],(-10,-32)),
   ("AP2",595,248,470,16,[(595,248),(690,272),(780,258),(915,385),(1060,290),(1230,310)],(-8,-31)),
   ("ACP",606,458,478,16,[(606,458),(700,472),(835,385),(970,480),(1110,350),(1230,335)],(-38,-30)),
   ("UCP",696,530,575,16,[(696,530),(765,534),(900,435),(1030,510),(1140,455),(1230,470)],(-22,-27))]
for n,x0,y0,xs,w,wp,lb in P:
    dash([(x0,y) for y in range(y0+14,AX)],MID,1,5,5)
for n,x0,y0,xs,w,wp,lb in P:
    # 公表後: 濃い帯
    def cy(x):
        for (xa,ya),(xb,yb) in zip(wp,wp[1:]):
            if x<=xb:
                t=max(0,(x-xa)/(xb-xa)); return ya+(yb-ya)*(1-math.cos(math.pi*t))/2
        return wp[-1][1]
    N=7
    for k in range(N):
        o=(k/(N-1)-.5)
        pts=[]
        for x in range(x0+6,1226,3):
            g=min(1,(x-x0)/70)*(1-.45*max(0,(x-900)/325))
            pts.append((x,cy(x)+o*w*g*(.75+.25*math.cos((x-x0)/45))))
        c=INK
        line([p for p in pts if p[0]<1110],c,1.2); dash([p for p in pts if p[0]>=1107],PALE,1,16,5)
    # 公表前: 薄い途切れがちな探り線
    for k in range(5):
        s=xs+random.randint(0,45)+(0 if k else -0); dy=(k-2)*15+random.randint(-4,4)
        pts=[]
        for i in range(0,121):
            t=i/120; x=s+(x0-9-s)*t
            pts.append((x,y0+dy*(1-t)**1.3*1.2+5*math.sin(t*7+k*1.7)*(1-t)))
        dash(pts,PALE if k%2 else MID,.9,3+k*2,4+k)
    # 渦
    for r0,ph2 in((13,0),(11,2.1)):
        line([(x0+r0*(1-i/90)*math.cos(ph2+i/9),y0+r0*(1-i/90)*math.sin(ph2+i/9)) for i in range(88)],INK,1.2)
    text(x0+lb[0],y0+lb[1],n,27)
for x,y in((905,262),(985,545),(1075,250),(1095,520)):
    line([(x+i,y+5*math.sin(i/22)-i*.03) for i in range(0,130,3)],PALE,.8)
    d.ellipse([(x-3)*S,(y-3)*S,(x+3)*S,(y+3)*S],outline=MID,width=2)
text(182,72,"Now and Next",44); line([(74,104),(294,96)],INK,1.2)
im.resize((W,H),Image.LANCZOS).save("guide-03-v5.png")
