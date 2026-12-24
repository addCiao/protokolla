#!/bin/bash
# usage: gen.sh NAME [FORMAT] [4枚目の手本]   反転なし。既にある画像は上書きしない。
n=$1; f=${2:-landscape 3:2}; x=$3
cd /c/dev/protokolla/header-gen/issue02-figs || exit 1
[ -e "$n.png" ] && { echo "$n.png exists"; exit 1; }
c=three; e=; extra=()
if [ -n "$x" ]; then c=four; extra=(-i "$x"); e=" The fourth attached image is the reference for the structure, angle and size of the object."; fi
codex exec --skip-git-repo-check -s workspace-write -m gpt-6.3-astra -c model_reasoning_effort=high -i ../davinci-template/ref1.png -i ../davinci-template/ref2.png -i ../issue02/A1.png "${extra[@]}" -o codex-$n.md \
"Use your built-in image generation tool to generate exactly one image from the prompt in the file $n.txt (use the file's text verbatim as the image prompt, in $f format), passing the $c attached images as style reference images only. The third attached image is a reference for ink and paper colour only.$e Save the result as $n.png in the current directory. Do not overwrite or change any other file. Do not edit the image afterwards and do not draw or add text yourself. Report the file path and pixel size." < /dev/null > log-$n.txt 2>&1
ls -la $n.png; cat codex-$n.md; echo
