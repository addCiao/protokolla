#!/bin/bash
# usage: gen.sh <prompt.txt> <out.png>
L=${3:-layout-flip.png}
{ echo "Use your built-in image generation tool to generate exactly ONE image. Use the text between the markers below verbatim as the image prompt, and pass the four attached images as reference images, in this order: line1-flip.png, line2-flip.png, paper.png, $L (all in the current folder). Save the generated image, unmodified, as $2 in the current folder. Do not draw or edit anything afterwards, add no text, do not substitute code-drawn graphics, and do not change any other file. If image generation is unavailable, say so and stop. Report the saved path and pixel size."
echo "=====PROMPT START====="; cat "$1"; echo; echo "=====PROMPT END====="; } | codex exec --skip-git-repo-check -s workspace-write -m gpt-6.3-astra -c model_reasoning_effort=high -i line1-flip.png -i line2-flip.png -i paper.png -i $L -
