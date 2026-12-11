def lin(c):
 c=c/255
 return c/12.92 if c<=0.03928 else ((c+0.055)/1.055)**2.4
def lum(rgb):
 return 0.2126*lin(rgb[0])+0.7152*lin(rgb[1])+0.0722*lin(rgb[2])
def ratio(a,b):
 l1,l2=lum(a),lum(b)
 return (max(l1,l2)+0.05)/(min(l1,l2)+0.05)
print("b83220_on_f2efe6", round(ratio((184,50,32),(242,239,230)),2))
print("b83220_on_white", round(ratio((184,50,32),(255,255,255)),2))
print("old_e94127_on_f2efe6", round(ratio((233,65,39),(242,239,230)),2))
