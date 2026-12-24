from PIL import Image, ImageDraw
# 下辺の標本2つ(題字の範囲にかかる)を外した配置図
im=Image.open('layout-flip.png').convert('RGB');d=ImageDraw.Draw(im);bg=im.getpixel((640,300))
d.rectangle((253,586,405,669),fill=bg);d.rectangle((866,592,1015,669),fill=bg)
d.line((160,540,215,607),fill=(121,90,60),width=16)
im.save('layout2-flip.png')
base=open('Z1-prompt.txt',encoding='utf-8').read().rstrip()
def rep(s,a,b):
    assert s.count(a)==1,(s.count(a),a[:50]);return s.replace(a,b)
b=rep(base,'BOTTOM EDGE: one specimen beside the lens and one beside the lamp, cut off by the bottom edge; the middle third of the bottom edge stays bare paper.','BOTTOM EDGE: nothing at all between the lens and the lamp; the paper there is bare down to the bottom edge.')
b=rep(b,'layout-flip.png is a crude','layout2-flip.png is a crude')
b=rep(b,'TOP EDGE: five of the specimens','TOP EDGE: seven of the specimens, corner to corner,')
b=rep(b,'LEFT SIDE: two specimens above each other','LEFT SIDE: one specimen between the top corner and the lens,')
b=rep(b,'RIGHT SIDE: two other specimens above each other','RIGHT SIDE: one other specimen between the top corner and the lamp,')
b=rep(b,'ten or eleven variants','nine variants')
old='a dovetail joint in two timbers, slightly pulled apart;'
b=rep(b,old,'a dovetail joint: ONE single fan-shaped tail, wider at its tip, on the end of a flat timber, lying in line with a second flat timber whose end has ONE matching fan-shaped notch of the same size, both seen from above, slightly pulled apart;')
b=rep(b,'a peg-and-hole joint, slightly pulled apart;','a mortise-and-tenon joint: a timber with one square tongue pointing straight at an equally large square hole in an upright post, slightly pulled apart;')
uni=' a universal joint of two forks and a cross;'
corr='''

MOST IMPORTANT CORRECTIONS:
- WORKABLE: the two halves of every joint clearly fit each other in size, shape and direction. The hook simply passes through a closed ring screwed into a small wooden block. The buckle has one strap, one frame and one prong through a hole. The chain has four or five whole links, all visible, not hidden behind the lens.
- THE KNOT under the lens is a plain square (reef) knot: two interlocking loops, two rope ends leaving on the left, two on the right, thick rope, easy to read.
- EMPTY MIDDLE: every specimen, the lens handle and the lamp spout stay close to the edges; nothing but bare paper between 18% and 82% of the width below 15% of the height, right down to the bottom edge.
- NOT A FRAME: hatching only as small separate ragged patches, one beside each specimen, with clear bare paper between neighbouring specimens. The patches never merge into a band. Specimens differ strongly in size, tilt and height.
- LINE: the lamp and the lens are also a fast scratchy sketch, open strokes and bare paper, not smooth tonal modelling.
'''
open('Z2-prompt.txt','w',encoding='utf-8',newline='\n').write(rep(b,uni,'')+corr)
c=rep(b,' a ball-and-socket joint;','')
c=rep(c,uni,' a universal joint: two U-shaped forks turned at a right angle to each other, each fork gripping two opposite ends of one small four-armed cross;')
open('Z3-prompt.txt','w',encoding='utf-8',newline='\n').write(c+corr)
