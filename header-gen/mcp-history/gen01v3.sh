#!/bin/bash
# usage: gen01v3.sh V  (参照画像: 01-final-v2.png)
v=$1; cd /c/dev/protokolla/header-gen/mcp-history
codex exec --skip-git-repo-check -s workspace-write -m gpt-6.3-astra -c model_reasoning_effort=high -i 01-final-v2.png -o codex-01-v$v.md \
"Use your built-in image generation tool to generate exactly one image from the prompt in the file prompt-01-v$v.txt (use the file's text verbatim as the image prompt, in wide landscape format), passing the attached image 01-final-v2.png as the reference image to edit. Save the result as 01-v$v.png in the current directory. Do not overwrite any existing file. Do not edit the image afterwards and do not draw or add text yourself. Report the file path and pixel size." < /dev/null > log-01-v$v.txt 2>&1
ls -la 01-v$v.png && python crop.py 01-v$v.png 01-v$v-crop.png; cat codex-01-v$v.md
