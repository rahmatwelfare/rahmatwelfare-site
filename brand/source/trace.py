import sys, numpy as np, potrace
from PIL import Image
im=Image.open('/home/claude/site/rahmatwelfare/assets/leaf-art.png').convert('RGBA')
a=np.array(im.split()[3])
# upscale for smoother trace
big=Image.fromarray(a).resize((a.shape[1]*2,a.shape[0]*2),Image.LANCZOS)
m=np.array(big)>128; m[:24]=0; m[-24:]=0; m[:,:24]=0; m[:,-24:]=0
bm=potrace.Bitmap(m)
plist=bm.trace(turdsize=20,alphamax=1.0,opticurve=True,opttolerance=0.2)
d=[]
for c in plist:
    s=c.start_point; d.append(f"M{s.x:.1f},{s.y:.1f}")
    for seg in c.segments:
        if seg.is_corner: d.append(f"L{seg.c.x:.1f},{seg.c.y:.1f}L{seg.end_point.x:.1f},{seg.end_point.y:.1f}")
        else: d.append(f"C{seg.c1.x:.1f},{seg.c1.y:.1f} {seg.c2.x:.1f},{seg.c2.y:.1f} {seg.end_point.x:.1f},{seg.end_point.y:.1f}")
    d.append("Z")
W,H=big.size
ys,xs=np.nonzero(m); x0,y0,x1,y1=xs.min(),ys.min(),xs.max(),ys.max()
open('leaf.d','w').write(" ".join(d)); open('leaf.box','w').write(f"{x0} {y0} {x1} {y1}")
print(len(plist), W,H, x0,y0,x1,y1)
