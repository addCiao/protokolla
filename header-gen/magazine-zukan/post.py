import sys
from PIL import Image, ImageOps
im=ImageOps.mirror(Image.open(sys.argv[1]).convert("RGB"));print("raw",im.size)
ImageOps.fit(im,(1280,670),Image.LANCZOS,centering=(.5,.5)).save(sys.argv[2])
