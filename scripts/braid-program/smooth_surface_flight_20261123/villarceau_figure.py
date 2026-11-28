"""Fixed torus cross section and measured number of free three-dimensional windings."""
import json
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw,ImageFont

root=Path(__file__).resolve().parents[3]
P=root/'.local-data/smooth-reception-flight-2026-11-23/surfaces'
rows=[r for name in ('villarceau-true-windings','villarceau-long-windings')
      for r in map(json.loads,(P/(name+'.jsonl')).read_text().splitlines()) if r['steps_per_period']==1024]
data={r['radius']:r['departure_period'] for r in rows}
im=Image.new('RGB',(2200,1080),'white');g=ImageDraw.Draw(im);S=2
navy='#18323e';gray='#506775';teal='#087d78';orange='#b25025';grid='#d3dfe2'
def label(x,y,s,sz=15,b=False,fill=navy,anchor='la'):
    font=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial'+(' Bold' if b else '')+'.ttf',sz*S)
    g.text((x*S,y*S),s,font=font,fill=fill,anchor=anchor)
def line(pts,color,width):
    g.line([(int(x*S),int(y*S)) for x,y in pts],fill=color,width=round(width*S),joint='curve')
def dot(x,y,r,col):
    g.ellipse(((x-r)*S,(y-r)*S,(x+r)*S,(y+r)*S),fill=col)
label(42,23,'Two free architrinos wind around a fixed torus',29,True)
label(44,65,'Each revolution takes both members around the hole and around the tube.',17,fill=gray)
line([(44,101),(1056,101)],grid,1)
label(44,123,'The launch circle',19,True)
label(555,123,'Turns before a 1% tube departure',19,True)
camera=np.array([1.9,3.7,2.15]);camera/=np.linalg.norm(camera)
right=np.cross([0,0,1],camera);right/=np.linalg.norm(right);up=np.cross(camera,right)
def project(p):
    return (265+143*(p@right),294-143*(p@up))
def tor(u,v):
    return np.array([(1+.5*np.cos(v))*np.cos(u),(1+.5*np.cos(v))*np.sin(u),.5*np.sin(v)])
def circle(t):
    return np.array([np.sqrt(.75)*np.cos(t),.5+np.sin(t),.5*np.cos(t)])
elements=[]
U,V=112,52
for i in range(U):
    for j in range(V):
        u,v=2*np.pi*(i+.5)/U,2*np.pi*(j+.5)/V
        n=np.array([np.cos(u)*np.cos(v),np.sin(u)*np.cos(v),np.sin(v)])
        shade=.45+.55*max(0,n@np.array([-.25,-.48,.838]))
        color=tuple(int(a+shade*(b-a)) for a,b in zip((114,153,161),(226,239,238)))
        xyz=[tor(2*np.pi*a/U,2*np.pi*b/V) for a,b in ((i,j),(i+1,j),(i+1,j+1),(i,j+1))]
        elements.append((tor(u,v)@camera,'poly',xyz,color))
for _,_,xyz,col in sorted(elements,key=lambda x:x[0]):
    pts=[project(p) for p in xyz]
    g.polygon([(int(x*S),int(y*S)) for x,y in pts],fill=col)
def occluded(p):
    ray=p+np.linspace(.002,3.5,513)[:,None]*camera
    return np.min(np.hypot(np.hypot(ray[:,0],ray[:,1])-1,ray[:,2]))<.49999
for j in range(720):
    a,b=2*np.pi*j/720,2*np.pi*(j+1)/720
    hidden=occluded(circle((a+b)/2))
    if not hidden or j%15<6:
        line([project(circle(a)),project(circle(b))],'#8ca1a5' if hidden else '#a34524',1.5 if hidden else 3)
for t,col in [(1.07,teal),(1.07+np.pi,orange)]:
    x,y=project(circle(t));dot(x,y,7,'white');dot(x,y,5,col)
label(44,437,'The members start half a turn apart on a Villarceau circle.',14,fill=gray)
X=lambda r:624+410*(-np.log10(r)-3)/5
Y=lambda n:405-216*np.log10(n)/5.17
for k in range(6):
    y=Y(10**k);line([(621,y),(1036,y)],grid,1)
    label(610,y,f'{10**k:,}',13,fill=gray,anchor='rm')
for k,t in [(k,f'1e-{k}') for k in range(3,9)]:
    x=X(10**-k);line([(x,180),(x,406)],grid,1);label(x,414,t,14,fill=gray,anchor='ma')
line([(X(r),Y(.001119796413/r)) for r in np.geomspace(1e-3,1e-8,120)],orange,2)
for r,n in data.items():dot(X(r),Y(n),3.5,teal)
label(825,448,'Major radius / weakening length',14,fill=gray,anchor='ma')
dot(625,487,4,teal);label(637,487,'Free Cartesian evolution',14,anchor='lm')
line([(825,487),(852,487)],orange,2);label(860,487,'Small-radius prediction',14,anchor='lm')
out=root/'content/assets/images/codex-generated/smooth-reception-villarceau-winding.png'
im.save(out,optimize=True);print(out)
