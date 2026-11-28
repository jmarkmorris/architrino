"""Present-site lattice geometry and EOM/independent free comoving motion."""
from pathlib import Path
import math
import numpy as np
from PIL import Image,ImageDraw,ImageFont

root=Path(__file__).resolve().parents[2]
data=np.load(root/'.local-data/smooth-six-hour/lattice/bilayer-.06-.03125.json.npz')
S=2;im=Image.new('RGB',(2240,1080),'white');g=ImageDraw.Draw(im)
navy='#18323e';muted='#4a606d';teal='#007a72';rust='#a83e25';purple='#685394';gray='#d7e2e6'
def label(x,y,s,size=15,bold=False,color=navy,anchor='la'):
    f=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial'+(' Bold' if bold else '')+'.ttf',S*size)
    g.text((x*S,y*S),s,font=f,fill=color,anchor=anchor)
def line(points,fill,width=1):
    g.line([(round(x*S),round(y*S)) for x,y in points],fill=fill,width=round(width*S),joint='curve')
def dot(x,y,r,col,outline=None):
    g.ellipse([(int((x-r)*S),int((y-r)*S)),(int((x+r)*S),int((y+r)*S))],fill=col,outline=outline,width=2*S)
label(38,25,'Nine leading sites confine one freely moving rear member',27,True)
label(40,68,'Both square layers translate at twice wake speed. Each visible leading site supplies two strictly past receptions.',16,color=muted)
line([(40,105),(1082,105)],gray)
label(40,124,'Which leading sites can reach it?',19,True)
label(556,124,'Motion after a three-direction kick',19,True)
label(40,158,'View along the direction of travel',14,color=muted)
label(556,158,'Displacement from the moving equilibrium',14,color=muted)
cx,cy,m=247,323,33
for a in range(-4,5,2):
    line([(cx-4*m,cy+a*m),(cx+4*m,cy+a*m)],gray)
    line([(cx+a*m,cy-4*m),(cx+a*m,cy+4*m)],gray)
radius=6.578310704133462/math.sqrt(3)*m
g.ellipse([(int((cx-radius)*S),int((cy-radius)*S)),(int((cx+radius)*S),int((cy+radius)*S))],outline=navy,width=2*S)
for y in range(-4,5,2):
    for z in range(-4,5,2):
        col=teal if y*y+z*z<=(radius/m)**2 else '#acb8c1'
        dot(cx+y*m,cy+z*m,5,col)
dot(cx,cy,9,None,rust)
label(40,487,'Front-site spacing 2',14,color=muted)
label(216,487,'Layer separation 6.57831',14,color=muted)
x0,x1=608,1064;y0,y1=210,429;M=.012
xt=lambda t:x0+(x1-x0)*t/32
yt=lambda v:y1-(y1-y0)*(v+M)/(2*M)
for k in [-.01,-.005,0,.005,.01]:
    yy=yt(k);line([(x0,yy),(x1,yy)],gray if k else '#9caeb6')
    label(x0-8,yy,f'{k:.3f}',12,color=muted,anchor='rm')
for k in range(0,33,8):
    xx=xt(k);line([(xx,y1),(xx,y1+5)],muted);label(xx,y1+8,str(k),12,color=muted,anchor='ma')
label(837,464,'Time in normalized wake units',13,color=muted,anchor='ma')
t=data['t']
for j,col in enumerate([rust,teal,purple]):
    line([(xt(at),yt(v)) for at,v in zip(t,data['offset'][:,j])],col,2)
    for i in range(0,len(t),16):dot(xt(t[i]),yt(data['eom'][i,j]),2.5,'white',col)
for xx,name,c in [(593,'Axial lag',rust),(746,'Lateral',teal),(886,'Vertical',purple)]:
    line([(xx,190),(xx+22,190)],c,2);label(xx+28,190,name,13,color=muted,anchor='lm')
label(556,492,'Curves give the direct integration. Circles give EOM samples at step 1/32.',13,color=muted)
out=root/'content/assets/images/codex-generated/smooth-moving-bilayer-confinement.png'
im.save(out,optimize=True)
