"""Draw the stationary quartet's measured and enclosed angular response."""
from pathlib import Path
import json
import runpy
import numpy as np
from PIL import Image, ImageDraw, ImageFont

root=Path(__file__).resolve().parents[2]
folder=root/'.local-data/smooth-reception-flight-2026-11-23/axial'
projection=runpy.run_path(str(Path(__file__).with_name('smooth-reception-quartet-winding.py')))['projection']
near=np.loadtxt(folder/'quartet-spatial-4096-a.csv',delimiter=',',skiprows=1)
far=np.loadtxt(folder/'quartet-winding-2048-a.csv',delimiter=',',skiprows=1)
tail=json.loads((folder/'quartet-angular-tail-audited.json').read_text())
if near[-1,0]!=13 or far[-1,0]!=256 or not 9.68<tail['angular_limit_lower']<tail['angular_limit_upper']<18.72:
    raise ValueError('incomplete or changed angular evidence')
scale=2
image=Image.new('RGB',(1300*scale,745*scale),'#ffffff');d=ImageDraw.Draw(image)
ink='#152f3e';soft='#536c77';grid='#d6e1e4';teal='#017575';bright='#d66f3d';rose='#a84945';pale='#e9f3f2'
fonts=Path('/System/Library/Fonts/Supplemental')

def text(x,y,value,size=15,color=ink,bold=False,anchor='la'):
    font=ImageFont.truetype(str(fonts/('Arial Bold.ttf' if bold else 'Arial.ttf')),round(size*scale))
    d.text((x*scale,y*scale),value,font=font,fill=color,anchor=anchor)

def line(points,color=ink,width=1):
    d.line([(round(x*scale),round(y*scale)) for x,y in points],fill=color,width=round(width*scale),joint='curve')

def dot(x,y,r,color,edge=None):
    d.ellipse(((x-r)*scale,(y-r)*scale,(x+r)*scale,(y+r)*scale),fill=color,outline=edge,width=2*scale)

def box(x,y,X,Y,color):
    d.rectangle((x*scale,y*scale,X*scale,Y*scale),fill=color)

def axes(rect,ranges,xticks,yticks):
    l,t,r,b=rect;x0,x1,y0,y1=ranges
    def xy(x,y):return l+(x-x0)*(r-l)/(x1-x0),b-(y-y0)*(b-t)/(y1-y0)
    for y in yticks:
        _,py=xy(x0,y);line([(l,py),(r,py)],grid);text(l-8,py,f'{y:g}',12,soft,anchor='rm')
    for x in xticks:
        px,_=xy(x,y0);line([(px,b),(px,b+5)],soft);text(px,b+8,f'{x:g}',12,soft,anchor='ma')
    line([(l,t),(l,b),(r,b)],soft);return xy

def curve(xy,x,y,color,width=2):line([xy(v,w) for v,w in zip(x,y)],color,width)

text(52,29,'Two breathing pairs inherit one handedness',34,bold=True)
text(53,80,'Four initially stationary members evolve freely under the smooth short-range, sharp-reception variation.  cƒ = K = ℓ = 1',16,soft)
line([(53,115),(1247,115)],grid)
text(54,139,'A slight noncoplanar displacement',21,bold=True)
text(54,174,'The two inner and two outer members have',15,soft)
text(54,194,'opposite polarities. The transverse offsets are enlarged.',15,soft)
pts=np.array([[0.,0.,0.],[2.,0.,0.],[2+.25*np.cos(.001),.25*np.sin(.001),0.],[4.25,-.0003,.0007]])
def project(v):
    x,y,z=v;return 71+81*x+30000*y+21000*z,371-315000*y-305000*z
pp=[project(v) for v in pts]
for i in range(4):
    for j in range(i):line([pp[i],pp[j]],'#b4c7cd',1.5)
for (x,y),symbol in zip(pp,['+','−','−','+']):
    dot(x,y,12,teal if symbol=='+' else rose);text(x,y-1,symbol,19,'white',True,'mm')
for i,(x,y) in enumerate(pp):text(x+12,y+12,f'{i}',12,soft)
text(57,424,'From rest',15,bold=True)
text(57,448,'Both pairs separate from the center.',15,soft)
text(57,480,'After formation',15,bold=True)
text(57,504,'Each trailer winds about its own leader’s direction',15,soft)
text(57,525,'of travel while the separation keeps varying.',15,soft)
text(57,570,'Reflection',15,bold=True)
text(57,594,'Mirroring the initial sites reverses both senses.',15,soft)
line([(458,144),(458,651)],grid)
text(493,139,'Angular projection during formation',21,bold=True)
text(494,173,'Normalized by the signed initial shape amplitude',14,soft)
chart=axes((554,219,1239,383),(0,13,-1,20),[0,2,4,6,8,10,13],[0,5,10,15,20])
shape=.001**2*7/170
x=near[:,0];states=near[:,1:].reshape((-1,4,6))
for arm,(leader,trailer) in enumerate(((2,0),(1,3))):
    angular,_,_=projection(states,leader,trailer);q=angular/shape
    if arm==0:curve(chart,np.r_[0,x],np.r_[0,q],teal,2.7)
    else:
        for tick in (1.,2.,3.,4.,5.,6.,8.,10.,12.):
            k=np.argmin(abs(x-tick));xx,yy=chart(x[k],q[k]);dot(xx,yy,3.9,'white',bright)
xx,y0=chart(13,10.765);_,y1=chart(13,17.638);line([(xx,y0),(xx,y1)],ink,3)
for y in [y0,y1]:line([(xx-7,y),(xx+7,y)],ink,2)
text(1194,207,'Time-13 enclosure',12,ink,anchor='ra')
line([(611,198),(637,198)],teal,3);text(644,198,'Rightward pair',12,soft,anchor='lm')
dot(782,198,3.9,'white',bright);text(793,198,'Leftward pair',12,soft,anchor='lm')
text(494,438,'Winding about the two forward axes',21,bold=True)
text(494,473,'Accumulated turns, measured from time 32',14,soft)
chart=axes((554,512,1239,638),(32,256,-.5,17),[32,64,96,128,160,192,224,256],[0,4,8,12,16])
x=far[:,0];states=far[:,1:].reshape((-1,4,6));mask=x>=32
for arm,(leader,trailer) in enumerate(((2,0),(1,3))):
    _,phase,_=projection(states,leader,trailer);turns=(phase[mask]-phase[mask][0])/(2*np.pi)
    if arm==0:curve(chart,x[mask],turns,teal,2.5)
    else:
        for k in np.arange(0,mask.sum(),56):
            xx,yy=chart(x[mask][k],turns[k]);dot(xx,yy,3.2,'white',bright)
text(1238,662,'Time',13,soft,anchor='ra')
line([(53,682),(1247,682)],grid)
text(53,700,'The independently enclosed limiting angular coefficient is 9.689–18.714. Both simulated pairs give 14.232 at time 256.',15,ink)
image.save(root/'content/assets/images/codex-generated/smooth-reception-four-rest-winding.png',optimize=True)
