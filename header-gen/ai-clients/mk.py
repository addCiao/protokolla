from PIL import Image, ImageOps, ImageDraw, ImageFilter, ImageChops
import numpy as np
W,H=1280,670
paper=Image.new('RGB',(W,H),(246,220,178))
# --- layout3: C1の部品を正しい位置と大きさに並べ直した配置図 (最終の向きで組み、最後に反転)
src=Image.open('C1.png').convert('RGB')
a=np.asarray(src).astype(float); b=np.asarray(src.filter(ImageFilter.GaussianBlur(40))).astype(float)
ink=Image.fromarray((np.clip(a/b,0,1)*255).astype('uint8'))
page=Image.new('RGB',(W,H),'white')
def put(box,size,at):
    p=ink.crop(box).resize(size,Image.LANCZOS); t=Image.new('RGB',(W,H),'white'); t.paste(p,at)
    global page; page=ImageChops.multiply(page,t)
put((25,0,215,245),(146,188),(14,0))
put((275,48,418,160),(143,112),(285,-4))
put((497,60,575,175),(74,108),(500,0))
put((645,25,842,131),(197,106),(655,0))
put((903,50,1022,195),(98,119),(925,-10))
put((1072,0,1250,215),(166,200),(1090,0))
put((0,330,390,670),(222,275),(0,395))
put((1085,225,1280,670),(195,445),(1085,225))
ImageOps.mirror(ImageChops.multiply(paper,page)).save('layout3-flip.png')
# --- layout2: 粗い配置図 (反転済みの向き)
im=Image.new('RGB',(W,H),(238,224,200)); d=ImageDraw.Draw(im); O=(122,90,60);F=(215,190,158);G=(180,148,110);D=(110,82,55);P=(232,216,186)
def sock(x,y,r,op):
    if op: d.ellipse((x-r,y-r,x+r,y+r),fill=D); d.ellipse((x+r,y-r,x+r+1.5*r,y+r),fill=P,outline=O,width=3)
    else:  d.ellipse((x-r,y-r,x+r,y+r),fill=P,outline=O,width=4); d.rectangle((x-r-5,y-4,x+r+5,y+4),fill=O)
def b(x,y,x2,y2,c=F): d.rounded_rectangle((x,y,x2,y2),14,fill=c,outline=O,width=4)
b(30,-20,185,185); sock(95,145,24,True)
b(262,-60,365,100); sock(313,64,20,False)
b(425,-60,590,88); sock(495,54,20,True)
b(690,-60,765,106); sock(727,70,20,False)
b(850,-60,985,96); sock(905,60,20,True)
b(1100,-20,1262,180); sock(1180,130,26,False)
b(-40,250,190,700,G); sock(95,560,46,False)
d.ellipse((1062,450,1400,700),fill=G,outline=O,width=5); sock(1165,570,42,True); d.polygon([(1080,460),(1066,400),(1080,360),(1094,400)],fill=F,outline=O)
im.save('layout2-flip.png')
# --- prompts
t=open('C-prompt.txt',encoding='utf-8').read()
def rep(s,o,n):
    assert s.count(o)==1,(s.count(o),o[:50]); return s.replace(o,n)
t=rep(t,"LOWER RIGHT CORNER: one large low round oil lamp of the antique kind with a very short spout and a burning flame, cut off by the right edge, within the rightmost 17% of the width and the lowest 42% of the height.",
"LOWER RIGHT CORNER: one compact, round, POT-SHAPED oil lamp, nearly as tall as it is wide, NOT long or flat, with a very short spout and a burning flame; its right side is cut off by the right edge of the page. The whole lamp with spout, flame and hatching stays within the rightmost 17% of the width and the lowest 42% of the height; nothing of it reaches further towards the middle.")
t=rep(t,"The four in the middle are SMALL and lie entirely above 16% of the height, some cut off by the top edge;",
"The four in the middle hang so high that the TOP EDGE OF THE PAGE CUTS THEM OFF: chains, hooks and upper parts are outside the picture and only the lower body with its socket is visible, ending above 16% of the height. Their sockets are drawn large for the lamp, so that open and shut can be told apart at a glance;")
t=rep(t,"COMPOSITION RULE (most important):","COMPOSITION RULE (most important, checked with a ruler):")
t=rep(t,"No padlock, no key, no keyhole.","The full round edge of the shut disc is visible above and below the crossbar, and the bar is held by a small bracket on the flange at each end. No padlock, no key, no keyhole.")
t2=t
open('C2-prompt.txt','w',encoding='utf-8').write(t2)
o=t[t.index("layout-flip.png is a crude"):t.index("\n",t.index("layout-flip.png is a crude"))]
t3=t.replace(o,"layout3-flip.png is a pasted-up placement sketch: follow it closely for WHERE each lamp stands, how large it is, how it is cut off by the page edges, and which sockets are open or shut. Do not copy its distortions, cut-off patches or line quality: redraw everything freshly as one single sketch by one hand, with true round sockets.")
open('C3-prompt.txt','w',encoding='utf-8').write(t3)
open('C2-prompt.txt','w',encoding='utf-8').write(t2.replace("layout-flip.png","layout2-flip.png"))
