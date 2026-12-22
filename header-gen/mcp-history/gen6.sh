#!/bin/bash
# usage: gen6.sh V  (参照画像3枚つき)
v=$1; cd /c/dev/protokolla/header-gen/mcp-history
codex exec --skip-git-repo-check -s workspace-write -m gpt-6.3-astra -c model_reasoning_effort=high -i guide-03-v6.png -i 03-final-v4.png -i 03-final-v5.png -o codex-03-v$v.md \
"Use your built-in image generation tool to generate exactly one image from the prompt in the file prompt-03-v$v.txt (use the file's text verbatim as the image prompt, in wide landscape format), passing the three attached images as reference images: image 1 = guide-03-v6.png (layout), image 2 = 03-final-v4.png (line quality), image 3 = 03-final-v5.png (previous version). Save the result as 03-v$v.png in the current directory. Do not overwrite any existing file. Do not edit the image afterwards and do not draw or add text yourself. Report the file path and pixel size." < /dev/null > log-03-v$v.txt 2>&1
ls -la 03-v$v.png && python crop.py 03-v$v.png 03-v$v-crop.png; cat codex-03-v$v.md
