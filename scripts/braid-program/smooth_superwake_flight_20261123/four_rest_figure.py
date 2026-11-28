"""Illustrate the freely evolved four-member release using the signed-clock trajectory."""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont

root=Path(__file__).resolve().parents[3]
data=root/'.local-data/smooth-reception-flight-2026-11-23/four-rest/clock-4096.csv'
z=np.genfromtxt(data,delimiter=',',names=True)
x=np.vstack([np.r_[v,z[f'x{i}']] for i,v in enumerate([-17/8,-1/8,1/8,17/8])])
t=np.r_[0.,z['t']]
if np.max(abs(x+x[::-1]))>1e-9 or not 1.73<min((x[2]-x[0])[t>=64])<1.77:
    raise ValueError('reflection or outgoing gap disagrees with measured reference')

scale=2
image=Image.new('RGB',(1200*scale,650*scale),'white');draw=ImageDraw.Draw(image)
navy='#172e3a';gray='#4e626c';light='#d8e1e4';pos='#08786e';neg='#b84c23'
fontdir=Path('/System/Library/Fonts/Supplemental')
def label(x,y,s,sz=16,color=navy,bold=False,anchor='la'):
    font=ImageFont.truetype(str(fontdir/('Arial Bold.ttf' if bold else 'Arial.ttf')),round(sz*scale))
    draw.text((x*scale,y*scale),s,font=font,fill=color,anchor=anchor)
def line(points,color,width=1):
    draw.line([(round(a*scale),round(b*scale)) for a,b in points],fill=color,width=max(1,round(width*scale)),joint='curve')
def dot(x,y,c):
    draw.ellipse([(x*scale-5,y*scale-5),(x*scale+5,y*scale+5)],fill=c)
def plot(left,right,xt,yt,domain,limits):
    top,bottom=224,455
    X=lambda a:left+(right-left)*(a-domain[0])/(domain[1]-domain[0])
    Y=lambda a:bottom-(bottom-top)*(a-limits[0])/(limits[1]-limits[0])
    for n in yt:
        line([(left,Y(n)),(right,Y(n))],light)
        label(left-10,Y(n),f'{n:g}',14,gray,anchor='rm')
    for n in xt:
        label(X(n),bottom+8,f'{n:g}',14,gray,anchor='ma')
    line([(left,bottom),(right,bottom)],light)
    label((left+right)/2,bottom+38,'Time after release',15,gray,anchor='ma')
    return X,Y

label(52,33,'Four stationary architrinos form two traveling breathers',31,bold=True)
label(53,85,'The inner members lead outward. Each outer member crosses the center and follows an inner member.',17,gray)
line([(52,128),(1149,128)],light)
label(53,151,'The four paths at release',20,bold=True)
label(625,151,'Gap inside either departing pair',20,bold=True)
label(87,194,'Position on the line',14,gray);label(654,194,'Separation',14,gray)
X,Y=plot(91,544,[0,2,4,6,8],[-10,-5,0,5,10],(0,9),(-14,14))
sel=np.flatnonzero(t<=9)
for i,c in enumerate([pos,neg,neg,pos]):
    line([(X(t[k]),Y(x[i,k])) for k in sel],c,2.15)
    dot(X(0),Y(x[i,0]),c)
X,Y=plot(664,1147,[16,32,56,80,104,128],[1.75,2,2.25,2.5,2.75],(16,128),(1.53,3.02))
sel=np.flatnonzero((t>=16)&(t<=128))[::4]
line([(X(t[k]),Y(x[2,k]-x[0,k])) for k in sel],navy,2.25)
line([(72,548),(98,548)],pos,2.25);label(105,548,'Outer members (+)',15,gray,anchor='lm')
line([(274,548),(300,548)],neg,2.25);label(307,548,'Inner members (−)',15,gray,anchor='lm')
label(651,548,'Reflection gives the same gap on both sides.',15,gray,anchor='lm')
line([(52,581),(1149,581)],light)
label(53,602,'Late gap about 1.75–2.78',16,bold=True)
label(360,602,'Numerical trajectories under smooth short-range reception. Wake speed and interaction length are one.',14,gray)
out=root/'content/assets/images/codex-generated/smooth-reception-four-rest-breathers.png'
image.save(out,optimize=True)
print(out)
