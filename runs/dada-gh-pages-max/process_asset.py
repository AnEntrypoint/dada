
from PIL import Image, ImageFilter, ImageEnhance
import numpy as np
src='web/assets/make-break-remake-v2.png'
im=Image.open(src).convert('RGBA')
a=np.asarray(im).astype(np.float32)
rgb=a[:,:,:3]; alpha=a[:,:,3]
lum=0.2126*rgb[:,:,0]+0.7152*rgb[:,:,1]+0.0722*rgb[:,:,2]
sat=rgb.max(axis=2)-rgb.min(axis=2)
opaque=alpha>128
cream=opaque&(lum>200)&(sat<45)
def rel_lum(c):
    c=np.asarray(c)/255.0
    c=np.where(c<=0.03928,c/12.92,((c+0.055)/1.055)**2.4)
    return 0.2126*c[0]+0.7152*c[1]+0.0722*c[2]
ground=[242,239,230]
Lg=rel_lum(ground)
cream_mean_before=rgb[cream].mean(axis=0)
Lb=rel_lum(cream_mean_before)
# 1) darken interior cream fronts (value separation from ground)
rgb2=rgb.copy()
rgb2[cream]*=np.array([0.84,0.83,0.81])
# 2) ink interior edges: gradient of luminance inside opaque region
blur=np.asarray(Image.fromarray(lum.astype(np.uint8)).filter(ImageFilter.BoxBlur(2))).astype(np.float32)
grad=np.abs(lum-blur)
edge=opaque&(grad>18)&(lum<235)
blend=np.clip((grad-18)/60,0,0.55)
for ch in range(3):
    rgb2[:,:,ch]=np.where(edge, rgb2[:,:,ch]*(1-blend)+38*blend, rgb2[:,:,ch])
# 3) saturation lift on chromatic (red plane) pixels
mx=rgb2.max(axis=2,keepdims=True); mn=rgb2.min(axis=2,keepdims=True)
chrom=opaque&(sat>70)
rgb2[chrom]=np.clip(mn[chrom]+(rgb2[chrom]-mn[chrom])*1.18,0,255)
out=np.dstack([rgb2,alpha]).astype(np.uint8)
proc=Image.fromarray(out,'RGBA')
cream_mean_after=rgb2[cream].mean(axis=0)
La=rel_lum(cream_mean_after)
print('cream mean before',cream_mean_before.round(1),'after',cream_mean_after.round(1))
print(f'ground relL {Lg:.4f} cream-before {Lb:.4f} ratio {Lg/Lb:.2f}:1  cream-after {La:.4f} ratio {Lg/La:.2f}:1')
print('cream px',int(cream.sum()),'edge-inked px',int(edge.sum()))
# baked paper shadow behind silhouette
shadow=Image.fromarray((alpha*0.42).astype(np.uint8)).filter(ImageFilter.GaussianBlur(10))
canvas=Image.new('RGBA',im.size,(0,0,0,0))
sh=Image.new('RGBA',im.size,(52,42,30,0)); sh.putalpha(shadow)
canvas.alpha_composite(sh,(10,14))
canvas.alpha_composite(proc,(0,0))
proc=canvas
proc.save('runs/dada-gh-pages-max/make-break-remake-v3-phone-master.png')
for w in (720,1080):
    r=proc.resize((w,round(w*1024/1536)), Image.LANCZOS)
    r.save(f'web/assets/make-break-remake-v3-phone-{w}.webp',quality=82,method=6)
    try:
        r.save(f'web/assets/make-break-remake-v3-phone-{w}.avif',quality=58)
        print(w,'avif ok')
    except Exception as e:
        print(w,'avif FAIL',e)
print('done')
