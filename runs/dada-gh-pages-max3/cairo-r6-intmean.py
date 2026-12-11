
from PIL import Image
import os
base="runs/dada-gh-pages-max3"
for f in ["r6-home-1280.png","r6-home-375.png","r6-range-1280.png","r6-range-375.png","r6-what-1280.png","r6-install-1280.png"]:
    im=Image.open(os.path.join(base,f)).convert("RGB"); w,h=im.size; total=w*h
    fl=it=band=0
    for (r,g,b) in im.getdata():
        s=r+g+b
        if s>690: fl+=1
        if s//3>230: it+=1
        if s in (691,692): band+=1
    print(f, im.size, "float_n",fl, round(100*fl/total,2), "int_n",it, round(100*it/total,2), "band691-692",band)
