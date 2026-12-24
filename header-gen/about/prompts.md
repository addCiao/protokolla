# 固定記事の見出し画像 背景イラスト プロンプト

- 採用: A.png = A-v3 / B.png = B-v2
- 生成: gen.sh(Codex CLI、gpt-6.3-astra、high)。参照画像は ../issue02/A1.png、v2以降は前の版のrawも渡した
- 仕上げ: crop.py(中央基準で切り抜き、1280x670に縮小)

## A-v1

```text
One story: a burning lamp puts down roots, and by connecting with books, tools and a market stall the whole picture becomes one living system.
LOWER LEFT FOREGROUND: one large antique oil lamp (Aladdin-type lamp with spout and handle, burning flame at the spout), clearly the biggest single object. It stays within the leftmost 22% of the width and the lowest 40% of the height, its handle partly cut off by the left edge.
ROOTS: thick living roots grow visibly straight out of the lamp's foot, as if the lamp were the stem of a plant, so that the join between lamp and root is obvious at first glance. They are drawn like a botanical study, branching into finer and finer rootlets. The thickest root runs right along the whole bottom edge, climbs the whole right edge, and another climbs the whole left edge from the lamp; the two meet and entwine along the top edge. One continuous root system encircles the picture; its thickness swells and tapers irregularly, it wanders and forks like a real root, and it is cut off here and there by the picture edges, so it never reads as a decorative frame.
The roots embrace exactly three things on their way, each wrapped by and joined to the root:
- LOWER RIGHT CORNER: a large open book with blank pages, held by the roots.
- UPPER RIGHT CORNER: a large old key and a pair of drawing compasses, hanging in the grip of the roots.
- UPPER LEFT CORNER: a small market stall with a cloth awning and a few fruits on its counter, nestled in the roots.
Here and there small young leaves sprout from the roots.
CENTRE: essentially bare paper; only a few hair-thin rootlets fade out towards it.

STYLE: a page from Leonardo da Vinci's notebook. Single brown iron-gall ink on aged cream laid paper with subtle foxing. Quick exploratory pen strokes, visible searching lines and construction lines, light parallel hatching, organic and slightly irregular, never over-tidied. Match the ink colour, paper colour, line quality, open centre and filled corners of the attached reference image; do not copy its objects or scene (no shop interior, no cupboard, no chest, no hanging baskets). Keep the ink a soft mid-brown, delicate rather than heavy or black.

COMPOSITION RULE (most important): this is a background illustration; a huge title will later be laid over the middle. The central area, 60% of the width and 50% of the height, must stay almost bare paper, with at most a few very faint ghostly construction lines. Nothing important is there. The drawing instead occupies all four sides and all four corners, full bleed: objects are drawn large and are cut off by the edges of the picture. No corner is empty and there is no blank paper margin around the drawing. The bare centre must not look like a white box, vignette or cut-out: lines grow gradually thinner, sparser and unfinished towards the middle and dissolve naturally into the same paper colour.

Few objects, drawn clearly and large; not cluttered. STRICTLY NO text, letters, numbers, handwriting, notes, labels, signs, logos, signatures or monograms anywhere; the book pages are blank or carry only plain soft hatching that cannot be read as writing. No people, no hands, no robots, no modern machines. No red, no colour, no decorative frame or border, no illuminated-manuscript ornament. Not a photo, not 3D, not flat vector. Very wide landscape, aspect ratio about 1.91:1. Keep key objects a little away from the very top and bottom edge so a slight crop does not lose them.
```

## A-v2

```text
Redraw the attached image 2 as a new version of the same scene, with the same objects, ink and paper and the same lamp growing roots from its foot, with these changes only:
1. LAMP: keep it as large, but shift it to the left and down so that its handle and part of its body are cut off by the left edge, and the burning flame at the spout stands within the leftmost 18% of the picture width and within the lowest 45% of the height. The thick roots still visibly grow out of the lamp's foot.
2. BOOK: shift it down and to the right and draw it a little flatter, so that all of it lies within the rightmost 32% of the width and the lowest 24% of the height; its right side may be cut off by the right edge. Pages blank.
3. KEY AND COMPASSES: move both to the right and up, so that both hang within the rightmost 18% of the width and the top 40% of the height, still clearly recognisable, gripped by the root.
4. MARKET STALL: move it to the left and up, within the leftmost 19% of the width and the top 36% of the height, cut off a little by the left edge.
5. ROOTS: less like an even braided garland or frame, more like a wild botanical root study: very uneven thickness, thick at the lamp and thinning with distance, forking, some stretches running out of the picture and coming back, with many fine rootlets. Still one continuous system around the picture, filling all corners.
6. LINE: looser and more searching, like a fast Leonardo study: overlapping trial strokes, unfinished edges, visible construction lines running through the objects; less tidy than image 2.

STYLE: a page from Leonardo da Vinci's notebook. Single brown iron-gall ink on aged cream laid paper with subtle foxing. Quick exploratory pen strokes, visible searching lines and construction lines, light parallel hatching, organic and slightly irregular, never over-tidied. Match the ink colour, paper colour, line quality, open centre and filled corners of attached image 1; do not copy its objects or scene (no shop interior, no cupboard, no chest, no hanging baskets). Keep the ink a soft mid-brown, delicate rather than heavy or black.

COMPOSITION RULE (most important): this is a background illustration; a huge title will later be laid over the middle. The central area, 60% of the width and 50% of the height, must stay almost bare paper, with at most a few very faint ghostly construction lines. Nothing important is there. The drawing instead occupies all four sides and all four corners, full bleed: objects are drawn large and are cut off by the edges of the picture. No corner is empty and there is no blank paper margin around the drawing. The bare centre must not look like a white box, vignette or cut-out: lines grow gradually thinner, sparser and unfinished towards the middle and dissolve naturally into the same paper colour.

Few objects, drawn clearly and large; not cluttered. STRICTLY NO text, letters, numbers, handwriting, notes, labels, signs, logos, signatures or monograms anywhere; the book pages are blank or carry only plain soft hatching that cannot be read as writing. No people, no hands, no robots, no modern machines. No red, no colour, no decorative frame or border, no illuminated-manuscript ornament. Not a photo, not 3D, not flat vector. Very wide landscape, aspect ratio about 1.91:1. Keep key objects a little away from the very top and bottom edge so a slight crop does not lose them.
```

## A-v3

```text
Redraw the attached image 2 as a new version of the same scene, keeping everything as it is: same objects, places, sizes, ink, paper and loose searching line. Make these changes only:
1. TOP EDGE: the root from the upper left corner and the root from the upper right corner must meet: both run on along the top edge at a substantial thickness, and in the middle of the top edge they visibly touch and twine around each other, with a few young leaves there. No gap of bare paper along the top edge. All of this stays within the top 20% of the height.
2. LAMP: make the spout clearly shorter, and move the lamp a little further left, so that the spout tip and the whole flame stand within the leftmost 17% of the picture width. The lamp stays big, its handle cut off by the left edge, its thick roots visibly growing out of its foot.
3. BOTTOM AND RIGHT EDGE: the root from the lamp runs unbroken and clearly visible along the whole bottom edge to the book, wraps over the book's corner, and goes on up the right edge, somewhat thicker than in image 2, to the root holding the key and the compasses.
4. BOOK: a little lower, so its top edge stays within the lowest 25% of the height. Pages blank.

STYLE: a page from Leonardo da Vinci's notebook. Single brown iron-gall ink on aged cream laid paper with subtle foxing. Quick exploratory pen strokes, visible searching lines and construction lines, light parallel hatching, organic and slightly irregular, never over-tidied. Match the ink colour, paper colour, line quality, open centre and filled corners of attached image 1; do not copy its objects or scene (no shop interior, no cupboard, no chest, no hanging baskets). Keep the ink a soft mid-brown, delicate rather than heavy or black.

COMPOSITION RULE (most important): this is a background illustration; a huge title will later be laid over the middle. The central area, 60% of the width and 50% of the height, must stay almost bare paper, with at most a few very faint ghostly construction lines. Nothing important is there. The drawing instead occupies all four sides and all four corners, full bleed: objects are drawn large and are cut off by the edges of the picture. No corner is empty and there is no blank paper margin around the drawing. The bare centre must not look like a white box, vignette or cut-out: lines grow gradually thinner, sparser and unfinished towards the middle and dissolve naturally into the same paper colour.

Few objects, drawn clearly and large; not cluttered. STRICTLY NO text, letters, numbers, handwriting, notes, labels, signs, logos, signatures or monograms anywhere; the book pages are blank or carry only plain soft hatching that cannot be read as writing. No people, no hands, no robots, no modern machines. No red, no colour, no decorative frame or border, no illuminated-manuscript ornament. Not a photo, not 3D, not flat vector. Very wide landscape, aspect ratio about 1.91:1. Keep key objects a little away from the very top and bottom edge so a slight crop does not lose them.
```

## B-v1

```text
One story: two old trees joined above and below are a single living creature, a forest ecosystem that carries burning lamps as its fruit.
LEFT EDGE and RIGHT EDGE: one massive ancient tree trunk at each side, so thick that it runs out of the picture, with gnarled bark; each trunk stays within the outermost 17% of the width.
TOP EDGE: the branches and foliage of both trees reach towards each other and grow into one continuous canopy from corner to corner, filling both top corners. The canopy stays within the top 23% of the height.
LAMPS: four or five antique oil lamps (Aladdin-type lamps with spout and handle), each with a clearly burning flame, hang from the branches like fruit on stems, large enough to be recognised at once, near the top and the sides, never in the central area.
BOTTOM EDGE: a cross-section of the soil, within the lowest 24% of the height, from corner to corner. In it the roots of both trees run towards each other and interweave into one single net, filling both bottom corners. The soil is only light hatching and a few stones, not dark.
The roots hold exactly three things in the soil, each clearly embraced by roots and spaced apart: a large closed or open plain book on the left, an old key in the middle, a small clay jar on the right.
The curve of trunk, canopy, trunk and root net must read as one continuous organism, with the same flowing lines running through all of it, so it never reads as a decorative frame.
CENTRE: essentially bare paper between the trees; only a few ghostly unfinished twigs and lines fade out towards it.

STYLE: a page from Leonardo da Vinci's notebook. Single brown iron-gall ink on aged cream laid paper with subtle foxing. Quick exploratory pen strokes, visible searching lines and construction lines, light parallel hatching, organic and slightly irregular, never over-tidied. Match the ink colour, paper colour, line quality, open centre and filled corners of the attached reference image; do not copy its objects or scene (no shop interior, no cupboard, no chest, no hanging baskets). Keep the ink a soft mid-brown, delicate rather than heavy or black.

COMPOSITION RULE (most important): this is a background illustration; a huge title will later be laid over the middle. The central area, 60% of the width and 50% of the height, must stay almost bare paper, with at most a few very faint ghostly construction lines. Nothing important is there. The drawing instead occupies all four sides and all four corners, full bleed: objects are drawn large and are cut off by the edges of the picture. No corner is empty and there is no blank paper margin around the drawing. The bare centre must not look like a white box, vignette or cut-out: lines grow gradually thinner, sparser and unfinished towards the middle and dissolve naturally into the same paper colour.

Few objects, drawn clearly and large; not cluttered. STRICTLY NO text, letters, numbers, handwriting, notes, labels, signs, logos, signatures or monograms anywhere; the book pages are blank or carry only plain soft hatching that cannot be read as writing. No people, no hands, no robots, no modern machines. No red, no colour, no decorative frame or border, no illuminated-manuscript ornament. Not a photo, not 3D, not flat vector. Very wide landscape, aspect ratio about 1.91:1. Keep key objects a little away from the very top and bottom edge so a slight crop does not lose them.
```

## B-v2

```text
Redraw the attached image 2 as a new version of the same scene, with the same two trees, canopy, hanging burning lamps and root net, the same ink and paper, with these changes only:
1. BOOK: its two pages are completely blank bare paper, with no horizontal lines at all, nothing that could look like rows of writing; only a little soft shading in the fold.
2. LAMPS: each lamp clearly hangs from a branch by a short twig stem, like a fruit, and stays outside the central 62% of the width, or within the top 18% of the height.
3. ROOT NET: keep it within the lowest 23% of the height; fewer, clearer roots, so that the book, the key and the jar are easy to see and one can see that the roots of the left tree and the right tree join.
4. CENTRE: the edge of the open middle is irregular, not a neat oval; branches, twigs and rootlets reach inwards at different lengths, growing thinner and fainter until they vanish.
5. LINE: looser and more searching, like a fast Leonardo study: overlapping trial strokes, unfinished edges, visible construction lines running through trunks and lamps; lighter and with less dense shading than image 2.

STYLE: a page from Leonardo da Vinci's notebook. Single brown iron-gall ink on aged cream laid paper with subtle foxing. Quick exploratory pen strokes, visible searching lines and construction lines, light parallel hatching, organic and slightly irregular, never over-tidied. Match the ink colour, paper colour, line quality, open centre and filled corners of attached image 1; do not copy its objects or scene (no shop interior, no cupboard, no chest, no hanging baskets). Keep the ink a soft mid-brown, delicate rather than heavy or black.

COMPOSITION RULE (most important): this is a background illustration; a huge title will later be laid over the middle. The central area, 60% of the width and 50% of the height, must stay almost bare paper, with at most a few very faint ghostly construction lines. Nothing important is there. The drawing instead occupies all four sides and all four corners, full bleed: objects are drawn large and are cut off by the edges of the picture. No corner is empty and there is no blank paper margin around the drawing. The bare centre must not look like a white box, vignette or cut-out: lines grow gradually thinner, sparser and unfinished towards the middle and dissolve naturally into the same paper colour.

Few objects, drawn clearly and large; not cluttered. STRICTLY NO text, letters, numbers, handwriting, notes, labels, signs, logos, signatures or monograms anywhere; the book pages are blank or carry only plain soft hatching that cannot be read as writing. No people, no hands, no robots, no modern machines. No red, no colour, no decorative frame or border, no illuminated-manuscript ornament. Not a photo, not 3D, not flat vector. Very wide landscape, aspect ratio about 1.91:1. Keep key objects a little away from the very top and bottom edge so a slight crop does not lose them.
```
