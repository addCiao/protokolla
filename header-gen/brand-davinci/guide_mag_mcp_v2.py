# mag-mcp v2 (年表) の配置ガイド。軸の描画関数は補正にも使う
import math, random
from PIL import Image, ImageDraw
W,H,S=1280,670,4
X0,M,AY,XE=120,36.55,430,1180
DOT=X0+25*M            # 2026年12月1日 = 1033.75
MARKS=[149,305,495,606,884,1026,1179]
INK=(84,52,28)
def draw_axis(d,s=S,ink=INK,seed=3):
    r=random.Random(seed)
    def ln(p,w): d.line([(x*s,y*s) for x,y in p],fill=ink,width=max(1,round(w*s)),joint="curve")
    y=lambda x: AY+.5*math.sin(x/47)+.3*math.sin(x/13)
    gaps=lambda x: any(abs(x-m)<6 for m in MARKS)
    seg=[]
    x=96
    while x<=DOT:
        if gaps(x):
            if len(seg)>1: ln(seg,1.3)
            seg=[]
        else: seg.append((x,y(x)))
        x+=1
    ln(seg,1.3)
    x=DOT+7
    while x<XE-8:
        if not gaps(x): d.ellipse([(x-.95)*s,(y(x)-.95)*s,(x+.95)*s,(y(x)+.95)*s],fill=ink)
        x+=7
    for i in range(30):
        x=X0+i*M
        if any(abs(x-m)<9 for m in MARKS): continue
        ln([(x+r.uniform(-.3,.3),AY-4.5+r.uniform(-.6,.6)),(x+r.uniform(-.3,.3),AY+4.5+r.uniform(-.6,.6))],1)
    for m in MARKS[:-1]:
        p=[(m+(5.6+.25*math.sin(3*a+m))*math.cos(a),AY+(5.6+.25*math.cos(2*a+m))*math.sin(a)) for a in [k*math.pi/20 for k in range(42)]]
        ln(p,1.4); d.ellipse([(m-1.7)*s,(AY-1.7)*s,(m+1.7)*s,(AY+1.7)*s],fill=ink)
        ln([(m,AY-6),(m+.3,AY-24)],1.1)
    m=MARKS[-1]
    for k in range(8):
        a=k*math.pi/4; ln([(m+5.8*math.cos(a+t),AY+5.8*math.sin(a+t)) for t in (0,.15,.3,.45)],1.2)
    for k in range(3): ln([(m,AY-9-k*6),(m,AY-12-k*6)],1.1)
if __name__=="__main__":
    im=Image.new("RGB",(W*S,H*S),(245,226,194)); d=ImageDraw.Draw(im)
    draw_axis(d)
    def L(p,w=1.5): d.line([(x*S,y*S) for x,y in p],fill=INK,width=round(w*S),joint="curve")
    def E(x,y,a,b=None,w=1.5):
        b=b or a; d.ellipse([(x-a)*S,(y-b)*S,(x+a)*S,(y+b)*S],outline=INK,width=round(w*S))
    def joint(x,y,r):
        E(x,y,r,w=2); E(x,y,r-5,w=1.2)
        for o in (-3,3): L([(x-r+4,y+o),(x+r-4,y+o)]); L([(x+o,y-r+4),(x+o,y+r-4)])
    # 1 ランプ+継ぎ手
    E(122,350,24,12); L([(108,362),(136,362)]); L([(122,338),(116,322),(122,306),(127,322),(122,338)]); L([(146,350),(160,350)]); joint(180,350,20)
    # 2 三つの手が一つの輪を握る
    joint(305,330,24)
    for a in (150,30,270):
        t=math.radians(a); c,s_=math.cos(t),-math.sin(t)
        if a==270: c,s_=0,1
        for o in (-8,8): L([(305+c*30-s_*o,330+s_*30+c*o),(305+c*58-s_*o,330+s_*58+c*o)])
        E(305+c*27,330+s_*27,11)
    # 3 開いた台帳
    L([(495,325),(470,316),(446,322),(446,376),(470,370),(495,379),(520,370),(544,376),(544,322),(520,316),(495,325),(495,379)])
    for k in range(4): L([(454,334+k*9),(486,336+k*9)],.7); L([(504,336+k*9),(536,334+k*9)],.7)
    # 4 小さなアーチ
    d.arc([(570)*S,280*S,642*S,352*S],180,360,fill=INK,width=6); d.arc([584*S,294*S,628*S,338*S],180,360,fill=INK,width=6)
    for a,b in ((570,584),(628,642)): L([(a,316),(a,386),(b,386),(b,316)])
    L([(600,296),(597,274),(615,274),(612,296),(600,296)])
    # 5 歯車つきの継ぎ手(最大)
    p=[]
    for k in range(24):
        for da,r in ((-.09,50),(-.06,58),(.06,58),(.09,50)):
            a=k*math.pi/12+da; p.append((884+r*math.cos(a),320+r*math.sin(a)))
    L(p+p[:1]); joint(884,320,36)
    # 6 線が集まる継ぎ手
    joint(1026,330,19)
    for k in range(18):
        a=k*2*math.pi/18+.1; L([(1026+(20+t*34)*math.cos(a+.2*math.sin(t*3+k)),330+(20+t*34)*math.sin(a+.2*math.sin(t*3+k))) for t in [i/8 for i in range(9)]],.8)
    # 7 点線の空の円
    for k in range(20):
        a=k*math.pi/10; L([(1179+26*math.cos(a+t),335+26*math.sin(a+t)) for t in (0,.08,.16)],1.2)
    im.resize((W,H),Image.LANCZOS).save("guide-mag-mcp-v2.png")
