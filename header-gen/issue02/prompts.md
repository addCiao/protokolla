# 週刊Protokolla第2号 見出し画像の背景：プロンプト

- 採用: A1.png = A1-v2 / A2.png = A2-v2 / B1.png = B1-v1（*-raw.png は生成したままの元画像）
- 参照画像: ../mcp-history/01-final-v3.png、02-final-v3.png（調子のみ）。A1-v2 と A2-v2 は、それぞれの v1-raw も参照
- 実行: gen.sh（新規）、gen-edit.sh（前の版からの描き直し）。切り抜き: crop.py
- v1からの変更理由: 棚の右扉とランプの炎が題字の範囲に入っていたため、外側へ寄せた

## A1-v2

```text
Redraw the attached image 3 as a new version of the same scene, same viewpoint, same ink and paper, same objects, with these changes only:
1. LEFT SIDE: make the open goods cupboard narrower and push it outwards, so that the whole cupboard including BOTH wide-open doors lies within the leftmost 20% of the picture width; its outer door may be cut off by the left edge. Shelves still clearly show cloth, jars, fruit and plain books.
2. LAMP: keep it as large, but shift it down and to the left, so the handle is partly cut off by the left edge, and the burning flame at the spout stands within the leftmost 20% of the width and entirely in the lowest quarter of the picture. The flame still clearly lights the shelves.
3. CHEST: keep it large and padlocked, but shift it down and to the right so that all of it lies within the rightmost 23% of the width and the lowest 30% of the height; its right side may be cut off by the right edge. The padlock stays fully visible.
4. HANGING GOODS: they stay within the top 22% of the height.
5. LINE: looser and more searching, like a fast Leonardo study: overlapping trial strokes, unfinished edges, visible construction lines running through the objects; less tidy than image 3.

The full description of the scene follows.

A Renaissance shopfront seen straight on, so that the shop itself fills the picture and forms its four sides. The story: the shop welcomes the lamp in and shows it the goods, but does not hand over the cash chest.
TOP EDGE: a cloth awning running unbroken from the left edge to the right edge, with a wooden beam below it from which baskets, herbs and goods hang, in both top corners too.
LEFT SIDE, from top to bottom: a tall goods cupboard with its doors swung wide open, shelves full of folded cloth, jars, fruit and plain-covered books.
LOWER LEFT FOREGROUND: one large antique oil lamp (Aladdin-type terracotta or bronze lamp with spout and handle, burning flame at the spout), clearly the biggest single object on the left, crossing over the shop's threshold into the shop, its light rays falling on the open shelves.
BOTTOM EDGE: a wooden counter running unbroken from the left edge to the right edge.
LOWER RIGHT, on the counter: one large, sturdy iron-banded cash chest, lid firmly shut, with a big heavy padlock on its front, in quiet shadow hatching; the lamp's light does not reach it.
RIGHT SIDE, from top to bottom: a closed wooden and iron lattice door, shut.
CENTRE: the hazy, nearly undrawn depth of the shop, essentially bare paper.

STYLE: a page from Leonardo da Vinci's notebook. Single brown iron-gall ink on aged cream laid paper with subtle foxing. Quick exploratory pen strokes, visible searching lines and construction lines, light parallel hatching, organic and slightly irregular, never over-tidied. Match ONLY the ink, paper and line quality of the attached reference images; do not copy their composition, their objects or their handwriting. Keep the ink a soft mid-brown, delicate rather than heavy or black.

COMPOSITION RULE (most important): this is a background illustration; a huge title will later be laid over the middle. The central area, 60% of the width and 50% of the height, must stay almost bare paper, with at most a few very faint ghostly construction lines. Nothing important is there. The drawing instead occupies all four sides and all four corners, full bleed: objects are drawn large and are cut off by the edges of the picture. No corner is empty and there is no blank paper margin around the drawing. The bare centre must not look like a white box, vignette or cut-out: lines grow gradually thinner, sparser and unfinished towards the middle and dissolve naturally into the same paper colour.

STRICTLY NO text, letters, numbers, handwriting, notes, labels, signs, logos, signatures or monograms anywhere, including on books, jars and chest. No people, no hands, no robots, no modern machines. No red, no colour, no decorative frame or border, no illuminated-manuscript ornament. Not a photo, not 3D, not flat vector. Very wide landscape, aspect ratio about 1.91:1. Keep key objects a little away from the very top and bottom edge so a slight crop does not lose them.
```

## A2-v2

```text
Redraw the attached image 3 as a new version of the same scene, same viewpoint, same ink and paper, same objects, with these changes only:
1. LEFT SIDE: make the open goods cupboard narrower and push it outwards, so that the whole cupboard including BOTH wide-open doors lies within the leftmost 20% of the picture width; its outer door may be cut off by the left edge. Shelves still clearly show cloth, jars, fruit and plain books.
2. LAMP: keep it as large, but shift it down and to the left, so the handle is partly cut off by the left edge, and the burning flame at the spout stands within the leftmost 20% of the width and entirely in the lowest quarter of the picture. The flame still clearly lights the shelves.
3. CHEST: keep it large and padlocked, but shift it down and to the right so that all of it lies within the rightmost 23% of the width and the lowest 30% of the height; its right side may be cut off by the right edge. The padlock stays fully visible.
4. HANGING GOODS: they stay within the top 22% of the height.
5. LINE: looser and more searching, like a fast Leonardo study: overlapping trial strokes, unfinished edges, visible construction lines running through the objects; less tidy than image 3.

The full description of the scene follows.

A Renaissance shopfront seen at a strong oblique angle in dramatic, dynamic perspective (awning, beam, shelves and counter all rush diagonally along steep converging construction lines towards a vanishing point; the near objects loom very large), yet the shop itself fills the picture and forms its four sides. The story: the shop welcomes the lamp in and shows it the goods, but does not hand over the cash chest.
TOP EDGE: a cloth awning running unbroken from the left edge to the right edge, with a wooden beam below it from which baskets, herbs and goods hang, in both top corners too.
LEFT SIDE, from top to bottom: a tall goods cupboard with its doors swung wide open, shelves full of folded cloth, jars, fruit and plain-covered books.
LOWER LEFT FOREGROUND: one large antique oil lamp (Aladdin-type terracotta or bronze lamp with spout and handle, burning flame at the spout), clearly the biggest single object on the left, crossing over the shop's threshold into the shop, its light rays falling on the open shelves.
BOTTOM EDGE: a wooden counter running unbroken from the left edge to the right edge.
LOWER RIGHT, on the counter: one large, sturdy iron-banded cash chest, lid firmly shut, with a big heavy padlock on its front, in quiet shadow hatching; the lamp's light does not reach it.
RIGHT SIDE, from top to bottom: a closed wooden and iron lattice door, shut.
CENTRE: the hazy, nearly undrawn depth of the shop, essentially bare paper.

STYLE: a page from Leonardo da Vinci's notebook. Single brown iron-gall ink on aged cream laid paper with subtle foxing. Quick exploratory pen strokes, visible searching lines and construction lines, light parallel hatching, organic and slightly irregular, never over-tidied. Match ONLY the ink, paper and line quality of the attached reference images; do not copy their composition, their objects or their handwriting. Keep the ink a soft mid-brown, delicate rather than heavy or black.

COMPOSITION RULE (most important): this is a background illustration; a huge title will later be laid over the middle. The central area, 60% of the width and 50% of the height, must stay almost bare paper, with at most a few very faint ghostly construction lines. Nothing important is there. The drawing instead occupies all four sides and all four corners, full bleed: objects are drawn large and are cut off by the edges of the picture. No corner is empty and there is no blank paper margin around the drawing. The bare centre must not look like a white box, vignette or cut-out: lines grow gradually thinner, sparser and unfinished towards the middle and dissolve naturally into the same paper colour.

STRICTLY NO text, letters, numbers, handwriting, notes, labels, signs, logos, signatures or monograms anywhere, including on books, jars and chest. No people, no hands, no robots, no modern machines. No red, no colour, no decorative frame or border, no illuminated-manuscript ornament. Not a photo, not 3D, not flat vector. Very wide landscape, aspect ratio about 1.91:1. Keep key objects a little away from the very top and bottom edge so a slight crop does not lose them.
```

## B1-v1

```text
A design sketch of a Renaissance market building seen from almost directly above, slightly tilted (steep bird's-eye axonometric view, like an architect's study with construction lines). The story: the market welcomes the lamps in and shows them the goods, but the cash chest stays locked away.
CENTRE: a wide, completely empty courtyard, essentially bare paper.
ALL FOUR SIDES: around the courtyard runs a continuous ring of stalls and open shelves loaded with cloth, jars, baskets, fruit and plain-covered books, drawn large and cut off by the picture's edges, also filling the top right corner.
TOP LEFT CORNER and BOTTOM LEFT CORNER: two arched gates standing wide open; through each, large antique oil lamps (Aladdin-type lamp with spout and handle, burning flame at the spout) are coming in, three or four in total, standing right beside the shelves and lighting them. The lamps are oversized compared with the building so that they are recognised at once.
BOTTOM RIGHT CORNER only: a small strongroom enclosed by very thick stone walls, its heavy door shut with a big padlock, seen from above without a roof, and inside it one large iron-banded cash chest, shut. No lamp is near it.

STYLE: a page from Leonardo da Vinci's notebook. Single brown iron-gall ink on aged cream laid paper with subtle foxing. Quick exploratory pen strokes, visible searching lines and construction lines, light parallel hatching, organic and slightly irregular, never over-tidied. Match ONLY the ink, paper and line quality of the attached reference images; do not copy their composition, their objects or their handwriting. Keep the ink a soft mid-brown, delicate rather than heavy or black.

COMPOSITION RULE (most important): this is a background illustration; a huge title will later be laid over the middle. The central area, 60% of the width and 50% of the height, must stay almost bare paper, with at most a few very faint ghostly construction lines. Nothing important is there. The drawing instead occupies all four sides and all four corners, full bleed: objects are drawn large and are cut off by the edges of the picture. No corner is empty and there is no blank paper margin around the drawing. The bare centre must not look like a white box, vignette or cut-out: lines grow gradually thinner, sparser and unfinished towards the middle and dissolve naturally into the same paper colour.

STRICTLY NO text, letters, numbers, handwriting, notes, labels, signs, logos, signatures or monograms anywhere, including on books, jars and chest. No people, no hands, no robots, no modern machines. No red, no colour, no decorative frame or border, no illuminated-manuscript ornament. Not a photo, not 3D, not flat vector. Very wide landscape, aspect ratio about 1.91:1. Keep key objects a little away from the very top and bottom edge so a slight crop does not lose them.
```

## A1-v1

```text
A Renaissance shopfront seen straight on, so that the shop itself fills the picture and forms its four sides. The story: the shop welcomes the lamp in and shows it the goods, but does not hand over the cash chest.
TOP EDGE: a cloth awning running unbroken from the left edge to the right edge, with a wooden beam below it from which baskets, herbs and goods hang, in both top corners too.
LEFT SIDE, from top to bottom: a tall goods cupboard with its doors swung wide open, shelves full of folded cloth, jars, fruit and plain-covered books.
LOWER LEFT FOREGROUND: one large antique oil lamp (Aladdin-type terracotta or bronze lamp with spout and handle, burning flame at the spout), clearly the biggest single object on the left, crossing over the shop's threshold into the shop, its light rays falling on the open shelves.
BOTTOM EDGE: a wooden counter running unbroken from the left edge to the right edge.
LOWER RIGHT, on the counter: one large, sturdy iron-banded cash chest, lid firmly shut, with a big heavy padlock on its front, in quiet shadow hatching; the lamp's light does not reach it.
RIGHT SIDE, from top to bottom: a closed wooden and iron lattice door, shut.
CENTRE: the hazy, nearly undrawn depth of the shop, essentially bare paper.

STYLE: a page from Leonardo da Vinci's notebook. Single brown iron-gall ink on aged cream laid paper with subtle foxing. Quick exploratory pen strokes, visible searching lines and construction lines, light parallel hatching, organic and slightly irregular, never over-tidied. Match ONLY the ink, paper and line quality of the attached reference images; do not copy their composition, their objects or their handwriting. Keep the ink a soft mid-brown, delicate rather than heavy or black.

COMPOSITION RULE (most important): this is a background illustration; a huge title will later be laid over the middle. The central area, 60% of the width and 50% of the height, must stay almost bare paper, with at most a few very faint ghostly construction lines. Nothing important is there. The drawing instead occupies all four sides and all four corners, full bleed: objects are drawn large and are cut off by the edges of the picture. No corner is empty and there is no blank paper margin around the drawing. The bare centre must not look like a white box, vignette or cut-out: lines grow gradually thinner, sparser and unfinished towards the middle and dissolve naturally into the same paper colour.

STRICTLY NO text, letters, numbers, handwriting, notes, labels, signs, logos, signatures or monograms anywhere, including on books, jars and chest. No people, no hands, no robots, no modern machines. No red, no colour, no decorative frame or border, no illuminated-manuscript ornament. Not a photo, not 3D, not flat vector. Very wide landscape, aspect ratio about 1.91:1. Keep key objects a little away from the very top and bottom edge so a slight crop does not lose them.
```

## A2-v1

```text
A Renaissance shopfront seen at a strong oblique angle in dramatic, dynamic perspective (awning, beam, shelves and counter all rush diagonally along steep converging construction lines towards a vanishing point; the near objects loom very large), yet the shop itself fills the picture and forms its four sides. The story: the shop welcomes the lamp in and shows it the goods, but does not hand over the cash chest.
TOP EDGE: a cloth awning running unbroken from the left edge to the right edge, with a wooden beam below it from which baskets, herbs and goods hang, in both top corners too.
LEFT SIDE, from top to bottom: a tall goods cupboard with its doors swung wide open, shelves full of folded cloth, jars, fruit and plain-covered books.
LOWER LEFT FOREGROUND: one large antique oil lamp (Aladdin-type terracotta or bronze lamp with spout and handle, burning flame at the spout), clearly the biggest single object on the left, crossing over the shop's threshold into the shop, its light rays falling on the open shelves.
BOTTOM EDGE: a wooden counter running unbroken from the left edge to the right edge.
LOWER RIGHT, on the counter: one large, sturdy iron-banded cash chest, lid firmly shut, with a big heavy padlock on its front, in quiet shadow hatching; the lamp's light does not reach it.
RIGHT SIDE, from top to bottom: a closed wooden and iron lattice door, shut.
CENTRE: the hazy, nearly undrawn depth of the shop, essentially bare paper.

STYLE: a page from Leonardo da Vinci's notebook. Single brown iron-gall ink on aged cream laid paper with subtle foxing. Quick exploratory pen strokes, visible searching lines and construction lines, light parallel hatching, organic and slightly irregular, never over-tidied. Match ONLY the ink, paper and line quality of the attached reference images; do not copy their composition, their objects or their handwriting. Keep the ink a soft mid-brown, delicate rather than heavy or black.

COMPOSITION RULE (most important): this is a background illustration; a huge title will later be laid over the middle. The central area, 60% of the width and 50% of the height, must stay almost bare paper, with at most a few very faint ghostly construction lines. Nothing important is there. The drawing instead occupies all four sides and all four corners, full bleed: objects are drawn large and are cut off by the edges of the picture. No corner is empty and there is no blank paper margin around the drawing. The bare centre must not look like a white box, vignette or cut-out: lines grow gradually thinner, sparser and unfinished towards the middle and dissolve naturally into the same paper colour.

STRICTLY NO text, letters, numbers, handwriting, notes, labels, signs, logos, signatures or monograms anywhere, including on books, jars and chest. No people, no hands, no robots, no modern machines. No red, no colour, no decorative frame or border, no illuminated-manuscript ornament. Not a photo, not 3D, not flat vector. Very wide landscape, aspect ratio about 1.91:1. Keep key objects a little away from the very top and bottom edge so a slight crop does not lose them.
```
