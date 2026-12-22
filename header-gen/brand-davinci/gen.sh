#!/bin/bash
# usage: gen.sh NAME VERSION square|wide [追加の参照画像]
n=$1; v=$2; f=$3; x=$4; cd /c/dev/protokolla/header-gen/brand-davinci
R=../mcp-history
extra=(); note=""
[ -n "$x" ] && extra=(-i "$x") && note=", image 4 = $x (previous version)"
codex exec --skip-git-repo-check -s workspace-write -m gpt-6.3-astra -c model_reasoning_effort=high -i $R/01-final-v3.png -i $R/02-final-v3.png -i $R/03-final-v6.png "${extra[@]}" -o codex-$n-v$v.md \
"Use your built-in image generation tool to generate exactly one image from the prompt in the file prompt-$n-v$v.txt (use the file's text verbatim as the image prompt, in $f format), passing the attached images as reference images: image 1 = 01-final-v3.png, image 2 = 02-final-v3.png, image 3 = 03-final-v6.png$note. Save the result as $n-v$v.png in the current directory. Do not overwrite any existing file. Do not edit the image afterwards and do not draw or add text yourself. Report the file path and pixel size." < /dev/null > log-$n-v$v.txt 2>&1
ls -la $n-v$v.png && python fit.py $n-v$v.png $n-v$v-fit.png $f; cat codex-$n-v$v.md
