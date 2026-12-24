#!/bin/bash
# usage: gen.sh VERSION
v=$1; cd "$(dirname "$0")" || exit 1
[ -e raw-v$v.png ] && { echo "raw-v$v.png exists"; exit 1; }
codex exec --skip-git-repo-check -s workspace-write -m gpt-6.3-astra -c model_reasoning_effort=high -i ../brand-davinci/mag-weekly.png -i ../mcp-history/01-final-v3.png -o codex-v$v.md \
"Use your built-in image generation tool to generate exactly one image from the prompt in the file prompt-v$v.txt (use the file's text verbatim as the image prompt, in the widest landscape format available, ideally 3:1), passing the attached images as reference images: image 1 = mag-weekly.png, image 2 = 01-final-v3.png. Save the result as raw-v$v.png in the current directory. Do not write anywhere else, do not overwrite any existing file. Do not edit, crop or resize the image afterwards and do not draw or add text yourself. Report the file path and pixel size." < /dev/null > log-v$v.txt 2>&1
cat codex-v$v.md
