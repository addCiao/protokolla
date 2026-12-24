from PIL import Image, ImageOps, ImageFilter, ImageChops
import numpy as np
W,H=1280,670
src=Image.open('C2.png').convert('RGB')
a=np.asarray(src).astype(float); b=np.asarray(src.filter(ImageFilter.GaussianBlur(40))).astype(float)
ink=Image.fromarray((np.clip(a/b*1.03,0,1)*255).astype('uint8'))
page=Image.new('RGB',(W,H),'white')
def put(box,k,at):
    global page
    p=ink.crop(box); p=p.resize((round(p.width*k),round(p.height*k)),Image.LANCZOS)
    t=Image.new('RGB',(W,H),'white'); t.paste(p,at); page=ImageChops.multiply(page,t)
put((0,0,222,240),.92,(0,-18))       # 左上のつぼ形
put((290,40,462,152),.88,(278,4))    # 釣鐘形
put((495,35,612,142),.88,(505,8))    # びん形
put((635,0,885,126),.88,(655,-8))    # 舟形
put((912,30,1066,142),.88,(915,4))   # 角形
put((1095,0,1280,235),.92,(1108,-14))# 右上の鉢形
put((0,350,225,670),1,(0,350))
put((1070,232,1280,670),1,(1070,232))
ImageOps.mirror(ImageChops.multiply(Image.new('RGB',(W,H),(246,220,178)),page)).save('layout4-flip.png')
t=open('C3-prompt.txt',encoding='utf-8').read().replace('layout3-flip.png','layout4-flip.png')
o="ending above 16% of the height."; assert t.count(o)==1
t=t.replace(o,"the lowest point of each of these four lamps is at 15% of the height, and their hatching stops there too.")
open('C4-prompt.txt','w',encoding='utf-8').write(t)
o="LINE: loose freehand quill,"; assert t.count(o)==1
open('C5-prompt.txt','w',encoding='utf-8').write(t.replace(o,"SPEED: the whole page was dashed off in a few minutes; the lamps are recognised from a few searching strokes, with construction lines left standing, bodies mostly bare paper, and no cross-hatching on the bellies. LINE: loose freehand quill,"))
