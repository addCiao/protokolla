b=open('Z2-prompt.txt',encoding='utf-8').read().rstrip()
def rep(s,a,b):
    assert s.count(a)==1,(s.count(a),a[:50]);return s.replace(a,b)
b=rep(b,'a hook in an eye;','a simple J-shaped iron hook hanging in a closed ring;')
b=rep(b,'The hook simply passes through a closed ring screwed into a small wooden block. The buckle has one strap, one frame and one prong through a hole.','The hook is one plain J with a straight shank, its curve passing through a single closed ring; no S-bends. The buckle is fastened: the strap runs through a square frame, and one long prong is hinged on one bar, passes up through a hole in the strap and its tip RESTS ON THE OPPOSITE BAR of the frame; two more empty holes follow in the strap. The dovetail tail is a clear trapezium, NARROW at its root and WIDE at its free tip, and the notch is the same trapezium, narrow at its mouth and wide inside.')
b+='''
- LAMP SMALLER: the whole lamp including spout and flame fits inside the rightmost 17% of the width, its loop handle and part of its body cut off by the right edge; very short spout, flame directly at the lamp. The lens with its handle fits inside the leftmost 17% of the width, handle nearly upright. The timbers on the right side break off before 17% from the edge.
'''
v4=b+'''- UNEVEN ROW: the top specimens are not a tidy row. Two are cut off by the top edge, two are clearly smaller, two hang lower, the gaps are irregular.
'''
v5=b+'''- UNEVEN ROW: the top specimens hang at different heights and tilts, one or two cut off by the top edge, with irregular gaps. The three in the middle of the row are the palest and quickest, only a few open strokes each; the corner ones are darker and larger.
'''
for n,t in((4,v4),(5,v5)):open(f'Z{n}-prompt.txt','w',encoding='utf-8',newline='\n').write(t)
