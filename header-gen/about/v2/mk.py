p=open("A2-prompt.txt",encoding="utf-8").read()
def r(s,a,b):
    assert s.count(a)==1,a; return s.replace(a,b)
q=r(p,"Its spout points LEFT, its handle is cut off by the right edge; lamp and flame stay within the rightmost 18% of the width and the lowest 46% of the height.",
"Its spout points LEFT and is SHORT. The lamp is cropped hard: the whole handle and the right half of the body lie outside the picture, so only the left half of the lamp, the short spout and the flame are visible. Spout tip and flame stay within the rightmost 19% of the width and the lowest 46% of the height; nothing of the lamp or its flame reaches further towards the middle. No rays or glow around the flame.")
q=r(q,"If it looks like a finished book illustration, it is wrong;",
"No smooth graded shading, no soft pencil tone, no polished volume: only separate, visible pen strokes with bare paper between them. If it looks like a finished book illustration, it is wrong;")
q=r(q,"UNEVEN FINISH: the one part that explains the idea is worked up fully; everything around it fades to a few light outlines and stops unfinished.",
"UNEVEN FINISH (very visible): only the lamp foot and the first stretch of roots are worked up, in dark ink. The stall, book, key and compasses are pale, broken outlines with doubled lines and overshooting corners, some edges simply missing, no shading on them at all. The far roots are just two loose wavering lines that open and stop.")
open("A2-prompt2.txt","w",encoding="utf-8",newline="\n").write(q)
s=r(q,"STYLE: a page from Leonardo da Vinci's notebook.",
"STYLE: a page from Leonardo da Vinci's notebook: a rapid quill sketch of about 1500, exactly the scratchy, dry, broken iron-gall line of line1-flip.png and line2-flip.png. Sharp pen nib on rag paper, blots and restarts, pentimenti. NOT pencil, NOT sepia fantasy illustration, NOT a storybook drawing.")
s=r(s,"it is ONLY","it is ONLY") if "it is ONLY" in s else s
open("A2-prompt3.txt","w",encoding="utf-8",newline="\n").write(s)
