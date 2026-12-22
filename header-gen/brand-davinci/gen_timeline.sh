#!/bin/bash
# usage: gen_timeline.sh a|b
v=$1; cd /c/dev/protokolla/header-gen/brand-davinci; R=../mcp-history; n=mag-mcp-timeline-$v
codex exec --skip-git-repo-check -s workspace-write -m gpt-6.3-astra -c model_reasoning_effort=high -i guide-mag-mcp-v2.png -i $R/01-final-v3.png -i $R/02-final-v3.png -i $R/03-final-v6.png -o codex-$n.md \
"Use your built-in image generation tool to generate exactly one image from the prompt in the file prompt-$n.txt (use the file's text verbatim as the image prompt, in wide landscape format), passing the four attached images as reference images: image 1 = guide-mag-mcp-v2.png (layout), image 2 = 01-final-v3.png, image 3 = 02-final-v3.png, image 4 = 03-final-v6.png (style). Save the result as $n.png in the current directory. Do not overwrite any existing file. Do not edit the image afterwards and do not draw or add text yourself. Report the file path and pixel size." < /dev/null > log-$n.txt 2>&1
ls -la $n.png && python fit.py $n.png $n-fit.png wide; cat codex-$n.md
