base=open('S-prompt.txt',encoding='utf-8').read().rstrip()
def rep(s,a,b):
    assert a in s,a[:40]; return s.replace(a,b)
m8=base[base.index('[M8 STRUCTURE]'):base.index('ATTACHED IMAGES:')]
b=rep(base,m8,'')   # 梁の骨組みが上辺の枠になるため外す
b=rep(b,'The row is not evenly spaced and fades','No beam, lintel, rail or long horizontal line joins the doors: they hang separately on bare paper at clearly different heights and sizes, with irregular gaps, and one is cut off by the top edge. The row fades')
s2=b+'''

MOST IMPORTANT CORRECTIONS:
- SPEED: this is a rapid thinking sketch, done in minutes with a scratchy quill. Every straight edge wobbles and is restated two or three times with visible gaps between the strokes; corners overshoot; many lines break off. No clean closed outlines, no ruler-straight planks, no even line weight, no stone texture.
- NOT A FRAME: no beams, posts or brackets, no continuous wall, no hatching that runs all round the centre. Hatching exists only as four or five separate, ragged patches of different size, with plain bare paper between them. The bare paper of the centre runs out to the picture edge in at least two places.
- The ring knocker stays large and clear. Exactly two doors of the top row are ajar.
'''
s3=b+'''

MOST IMPORTANT CORRECTIONS:
- UNFINISHED: only the lamp, its flame and the dark opening behind it are worked up in dark ink. Everything else is markedly paler and sketchier: the big shut door is a handful of quick strokes with a darker ring knocker, and its lower part dissolves into loose lines; the top doors are thumbnail scribbles of 10 to 20 strokes each, the ones nearest the middle only three or four strokes.
- LINE: loose freehand quill, doubled and tripled searching contours, overshooting corners, wobbling edges, open gaps. If any outline looks clean and closed, it is wrong. No careful stone blocks, no tidy leaves: the ivy is quick looping scribble with a few leaf shapes.
- NOT A FRAME: no beams, posts or brackets, no continuous wall or band. Shade only with a few separate ragged hatching patches directly beside objects, all strokes "/" and parallel; elsewhere plain paper. The paving is five or six broken lines that do not reach across the whole width.
- Exactly two doors of the top row are ajar, showing a dark gap; the others are plainly shut.
'''
open('S2-prompt.txt','w',encoding='utf-8',newline='\n').write(s2)
open('S3-prompt.txt','w',encoding='utf-8',newline='\n').write(s3)
