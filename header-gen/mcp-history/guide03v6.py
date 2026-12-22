# 第3回見出し v6 の配置ガイド: 位置は v5 と同一、線は細い繊維の束 + 合流・分岐
import math, random
src=open("guide03v5.py",encoding="utf8").read()
head,rest=src.split("for n,x0,y0,xs,w,wp,lb in P:\n    # 公表後",1)
exec(head)
random.seed(11)
B={p[0]:p for p in P}
def cy(n,x):
    wp=B[n][5]
    for (xa,ya),(xb,yb) in zip(wp,wp[1:]):
        if x<=xb:
            t=max(0,(x-xa)/(xb-xa)); return ya+(yb-ya)*(1-math.cos(math.pi*t))/2
    return wp[-1][1]
def half(n,x):
    x0=B[n][1]; k=1.35 if n=="MCP" else 1
    return k*(3+21*min(1,(x-x0)/200)**.8+14*max(0,(x-850)/380))*(.78+.3*math.sin(x/61+x0))
def fade(c,t): return tuple(round(a+(b-a)*t) for a,b in zip(c,(243,228,200)))
def fibre(n,route,end,c,w):
    # route: [(x切替開始, x切替終了, 次の帯)] すべて両方の帯が存在する区間
    o=max(-1.5,min(1.5,random.gauss(0,.55))); a=random.uniform(.1,.3); f=random.uniform(55,120); ph=random.uniform(0,6.3)
    x0=B[n][1]; pts=[]
    for x in range(x0+5,end,4):
        off=o+a*math.sin(x/f+ph)
        y=cy(n,x)+half(n,x)*off; cur=n
        for xa,xb,m in route:
            t=max(0,min(1,(x-xa)/(xb-xa))); s=t*t*(3-2*t)
            if t>0: y=y*(1-s)+(cy(m,x)+half(m,x)*off)*s
        pts.append((x,y))
    for i in range(0,len(pts)-1,6):
        t=max(0,(pts[i][0]-1000)/260); line(pts[i:i+7],fade(c,min(.75,t)),w)
EX={"MCP":[(545,665,"A2A",7),(800,900,"ACP",5),(960,1070,"UCP",4)],
    "A2A":[(640,760,"MCP",6),(870,960,"AP2",5)],
    "AP2":[(790,880,"A2A",5),(1010,1110,"MCP",4)],
    "ACP":[(730,820,"MCP",5),(930,1020,"UCP",5)],
    "UCP":[(860,950,"ACP",6),(1040,1140,"A2A",4)]}
for n in B:
    for k in range(52 if n=="MCP" else 40):
        fibre(n,[],random.randint(1060,1245),random.choice((INK,MID,MID)),random.choice((.5,.6,.8)))
    for xa,xb,m,c in EX[n]:
        for k in range(c): j=random.randint(-14,14); fibre(n,[(xa+j,xb+j,m)],random.randint(1080,1240),INK,.6)
for n,x0,y0,xs,w,wp,lb in P:
    for k in range(26):   # 公表前: 薄い霧のような繊維
        s=xs-15+random.randint(0,75); dy=random.gauss(0,24); ph=random.uniform(0,6)
        pts=[(s+(x0-8-s)*i/40, y0+dy*(1-i/40)**1.2+4*math.sin(i/6+ph)*(1-i/40)) for i in range(41)]
        a=random.randint(0,12); line(pts[a:random.randint(26,41)],fade(PALE,random.uniform(.15,.55)),.6)
    for r0,ph2 in((13,0),(11,2.1)):
        line([(x0+r0*(1-i/90)*math.cos(ph2+i/9),y0+r0*(1-i/90)*math.sin(ph2+i/9)) for i in range(88)],INK,1.2)
    text(x0+lb[0],y0+lb[1],n,27)
for x,y in((905,262),(985,545),(1075,250),(1095,520)):
    line([(x+i,y+5*math.sin(i/22)-i*.03) for i in range(0,130,3)],PALE,.7)
text(182,72,"Now and Next",44); line([(74,104),(294,96)],INK,1.2)
im.resize((W,H),Image.LANCZOS).save("guide-03-v6.png")
