#!/bin/bash
# usage: gen.sh NAME V [PREV_RAW]
n=$1; v=$2; p=$3; cd /c/dev/protokolla/header-gen/about
a=(-i ../issue02/A1.png); d="passing the attached image as a style and layout reference only"
if [ -n "$p" ]; then a+=(-i "$p"); d="passing the two attached images as reference images: image 1 is a style and layout reference only, image 2 = $p is the previous version to redraw"; fi
codex exec --skip-git-repo-check -s workspace-write -m gpt-6.3-astra -c model_reasoning_effort=high "${a[@]}" -o codex-$n-v$v.md \
"Use your built-in image generation tool to generate exactly one image from the prompt in the file prompt-$n-v$v.txt (use the file's text verbatim as the image prompt, in wide landscape format), $d. Save the result as $n-v$v-raw.png in the current directory. Do not overwrite or change any other file. Do not edit the image afterwards and do not draw or add text yourself. Report the file path and pixel size." < /dev/null > log-$n-v$v.txt 2>&1
ls -la $n-v$v-raw.png && python crop.py $n-v$v-raw.png $n-v$v.png; cat codex-$n-v$v.md
