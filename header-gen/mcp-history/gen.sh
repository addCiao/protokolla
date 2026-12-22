#!/bin/bash
# usage: gen.sh NN V
n=$1; v=$2
cd /c/dev/protokolla/header-gen/mcp-history
codex exec --skip-git-repo-check -s workspace-write -m gpt-6.3-astra -c model_reasoning_effort=high -o codex-$n-v$v.md \
"Use your built-in image generation tool to generate exactly one image from the prompt in the file prompt-$n-v$v.txt (use the file's text verbatim as the image prompt, in wide landscape format). Save the result as $n-v$v.png in the current directory. Do not edit the image afterwards and do not draw or add text yourself. Report the file path and pixel size." < /dev/null > log-$n-v$v.txt 2>&1
ls -la $n-v$v.png
