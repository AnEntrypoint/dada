
from PIL import Image
import os, json, sys
base="runs/dada-gh-pages-max3"
files=["r6-home-1280.png","r6-home-375.png","r6-range-1280.png","r6-range-375.png","r6-what-1280.png","r6-install-1280.png"]
claimed={"r6-home-1280.png":(51.77,2.16,5.65),"r6-home-375.png":(85.59,1.03,3.32),"r6-range-1280.png":(12.99,0.66,3.82),"r6-range-375.png":(10.12,1.03,4.29),"r6-what-1280.png":(27.82,0.22,66.85),"r6-install-1280.png":(12.48,0.16,81.53)}
out={}
for f in files:
    path=os.path.join(base,f)
    im=Image.open(path).convert("RGB")
    w,h=im.size
    paper=red=dark=0
    total=w*h
    for (r,g,b) in im.getdata():
        s=r+g+b
        if s>690: paper+=1
        if r>150 and g<110 and b<90: red+=1
        if s<240: dark+=1
    vals=(round(100*paper/total,2), round(100*red/total,2), round(100*dark/total,2))
    out[f]={"size":[w,h],"total":total,"paper_n":paper,"red_n":red,"dark_n":dark,"pct":vals,"claimed":claimed[f],"match":list(vals)==list(claimed[f]),"bytes":os.path.getsize(path)}
print(json.dumps(out,indent=2))
