#!/bin/bash
# usage: gen-flip.sh NAME   左右を逆に描かせる。手本も反転したもの。生成後に左右反転してから crop.py で切り抜く。
n=$1; cd /c/dev/protokolla/header-gen/zukan-mcp
codex exec --skip-git-repo-check -s workspace-write -m gpt-6.3-astra -c model_reasoning_effort=high -i ../davinci-template/ref1-flip.png -i ../davinci-template/ref2-flip.png -i ../issue02/A1.png -o codex-$n.md \
"Use your built-in image generation tool to generate exactly one image from the prompt in the file $n.txt (use the file's text verbatim as the image prompt, in very wide landscape format, about 1.91:1), passing the three attached images as style reference images only. The third attached image is a reference for ink and paper colour only. Save the result as $n-raw.png in the current directory. Do not overwrite or change any other file. Do not edit the image afterwards and do not draw or add text yourself. Report the file path and pixel size." < /dev/null > log-$n.txt 2>&1
ls -la $n-raw.png && python -c "from PIL import Image,ImageOps; ImageOps.mirror(Image.open('$n-raw.png').convert('RGB')).save('$n-flip.png')" && python crop.py $n-flip.png $n.png; cat codex-$n.md
