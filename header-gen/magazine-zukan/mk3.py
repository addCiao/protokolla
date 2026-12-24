s=open('Z4-prompt.txt',encoding='utf-8').read().rstrip()
a='- UNEVEN ROW: the top specimens are not a tidy row. Two are cut off by the top edge, two are clearly smaller, two hang lower, the gaps are irregular.'
assert s.count(a)==1
s=s.replace(a,'''- SHALLOW, UNEVEN TOP ROW: between the two corners the top specimens and their hatching are SMALL and lie close to the top edge, entirely above 15% of the height; three of them are cut off by the top edge, at different depths; sizes, tilts and gaps are irregular. Only the two corner specimens are larger and hang lower.
- BUCKLE: the long prong crosses the whole opening of the frame and its tip lies on top of the far bar.
- KNOT: exactly two U-shaped rope loops hooked through each other, one opening left, one opening right, with a clear gap of paper between the two parallel ropes on each side. No braid.
- DOVETAIL: the notch is cut in the middle of the timber's end, with an equal cheek of wood above and below it.''')
open('Z6-prompt.txt','w',encoding='utf-8',newline='\n').write(s+'\n')
