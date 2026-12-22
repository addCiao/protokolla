#!/bin/bash
# usage: gen.sh VERSION [追加の参照画像]
v=$1; x=$2; cd /c/dev/protokolla/header-gen/issue01-davinci
extra=(); note=""
[ -n "$x" ] && extra=(-i "$x") && note=", image 3 = $x (previous version)"
codex exec --skip-git-repo-check -s workspace-write -m gpt-6.3-astra -c model_reasoning_effort=high -i ../brand-davinci/mag-weekly.png -i ../mcp-history/01-final-v3.png "${extra[@]}" -o codex-01-v$v.md \
"Use your built-in image generation tool to generate exactly one image from the prompt in the file prompt-01-v$v.txt (use the file's text verbatim as the image prompt, in wide landscape format), passing the attached images as reference images: image 1 = mag-weekly.png, image 2 = 01-final-v3.png$note. Save the result as 01-v$v.png in the current directory. Do not overwrite any existing file. Do not edit the image afterwards and do not draw or add text yourself. Report the file path and pixel size." < /dev/null > log-01-v$v.txt 2>&1
ls -la 01-v$v.png && python ../brand-davinci/fit.py 01-v$v.png 01-v$v-fit.png wide; cat codex-01-v$v.md
