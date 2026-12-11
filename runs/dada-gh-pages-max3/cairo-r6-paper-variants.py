
from PIL import Image
import os, json
base="runs/dada-gh-pages-max3"
files=["r6-home-1280.png","r6-home-375.png","r6-range-1280.png","r6-range-375.png","r6-what-1280.png","r6-install-1280.png"]
claimed={"r6-home-1280.png":51.77,"r6-home-375.png":85.59,"r6-range-1280.png":12.99,"r6-range-375.png":10.12,"r6-what-1280.png":27.82,"r6-install-1280.png":12.48}
for f in files:
    im=Image.open(os.path.join(base,f)).convert("RGB")
    w,h=im.size; total=w*h
    cand={"mean>230":0,"min>230":0,"mean>230_intdiv":0,"mean>=230":0,"mean>240":0,"mean>230&min>200":0,"all>230":0,"mean>230&max-min<20":0,"mean>230&max-min<30":0,"r>230&g>230&b>230":0}
    for (r,g,b) in im.getdata():
        s=r+g+b; m=s/3; mn=min(r,g,b); mx=max(r,g,b)
        if m>230: cand["mean>230"]+=1
        if mn>230: cand["min>230"]+=1
        if s//3>230: cand["mean>230_intdiv"]+=1
        if m>=230: cand["mean>=230"]+=1
        if m>240: cand["mean>240"]+=1
        if m>230 and mn>200: cand["mean>230&min>200"]+=1
        if r>230 and g>230 and b>230: cand["r>230&g>230&b>230"]+=1
        if m>230 and mx-mn<20: cand["mean>230&max-min<20"]+=1
        if m>230 and mx-mn<30: cand["mean>230&max-min<30"]+=1
    print(f, "claimed", claimed[f], {k: round(100*v/total,2) for k,v in cand.items()})
