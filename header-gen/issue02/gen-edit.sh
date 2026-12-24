#!/bin/bash
# usage: gen-edit.sh NAME V PREV_RAW
n=$1; v=$2; p=$3; cd /c/dev/protokolla/header-gen/issue02
codex exec --skip-git-repo-check -s workspace-write -m gpt-6.3-astra -c model_reasoning_effort=high -i ../mcp-history/01-final-v3.png -i ../mcp-history/02-final-v3.png -i $p -o codex-$n-v$v.md \
"Use your built-in image generation tool to generate exactly one image from the prompt in the file prompt-$n-v$v.txt (use the file's text verbatim as the image prompt, in wide landscape format), passing the attached images as reference images: images 1 and 2 are style references only, image 3 = $p is the previous version to redraw. Save the result as $n-v$v-raw.png in the current directory. Do not overwrite or change any other file. Do not edit the image afterwards and do not draw or add text yourself. Report the file path and pixel size." < /dev/null > log-$n-v$v.txt 2>&1
ls -la $n-v$v-raw.png && python crop.py $n-v$v-raw.png $n-v$v.png; cat codex-$n-v$v.md
