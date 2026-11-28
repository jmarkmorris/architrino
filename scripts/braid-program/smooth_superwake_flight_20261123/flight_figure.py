"""Plot the two actual incident fronts, relative circular solution, and measured subwake capture."""
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from satellites import circle

root=Path(__file__).resolve().parents[3]
raw=root/'.local-data/smooth-reception-flight-2026-11-23/axial/form6-.000244140625-trace.csv'
data=np.genfromtxt(raw,delimiter=',',names=True)
sel=data['t']<=145
times=np.r_[0.,data['t'][sel]];gaps=np.r_[-6.,data['xleft'][sel]-data['xright'][sel]]
if not (gaps.min()==-6 and 6.9<gaps.max()<7.1 and times[-1]>=144.9):raise ValueError('unexpected formation trace')
out=root/'content/assets/images/codex-generated/smooth-reception-two-wakes-and-free-capture.png'
S=2;img=Image.new('RGB',(1180*S,760*S),'white');pen=ImageDraw.Draw(img)
navy='#19333f';muted='#536a76';teal='#007b78';rust='#aa4c25';grid='#d9e2e4'
fontdir=Path('/System/Library/Fonts/Supplemental')
def label(x,y,s,size=15,fill=navy,bold=False,anchor='la'):
    f=ImageFont.truetype(str(fontdir/('Arial Bold.ttf' if bold else 'Arial.ttf')),round(size*S))
    pen.text((x*S,y*S),s,fill=fill,font=f,anchor=anchor)
def line(points,color=navy,width=1):
    pen.line([(int(x*S),int(y*S)) for x,y in points],fill=color,width=round(width*S),joint='curve')
def dot(x,y,r,c):
    pen.ellipse(((x-r)*S,(y-r)*S,(x+r)*S,(y+r)*S),fill=c)
def ellipse(x,y,rx,ry,fill,edge,width):
    pen.ellipse(((x-rx)*S,(y-ry)*S,(x+rx)*S,(y+ry)*S),fill=fill,outline=edge,width=round(width*S))
def arrow(a,b,c):
    ax,ay=a;bx,by=b;d=np.hypot(bx-ax,by-ay);ux,uy=(bx-ax)/d,(by-ay)/d
    line([a,b],c,2); points=[b,(bx-8*ux+4*uy,by-8*uy-4*ux),(bx-8*ux-4*uy,by-8*uy+4*ux)]
    pen.polygon([(x*S,y*S) for x,y in points],fill=c)
label(56,32,'Two arrivals bind a separated pair',31,bold=True)
label(57,78,'Smooth short-range reception with sharp wake arrivals. Wake speed and interaction length are one.',16,muted)
line([(56,113),(1122,113)],grid)
label(57,137,'One reception, opposite directions',21,bold=True)
label(650,137,'A circular orbit on a moving sphere',21,bold=True)
# In this snapshot the source worldline is x=3+2t. Older (-3,-3) and
# younger (-1,+1) emissions reach the receiver at the same current point.
ox,oy,k=397,280,37
for a,r,col,bg in [(-3,3,teal,'#edf6f4'),(1,1,rust,'#fcf1e9')]:
    ellipse(ox+k*a,oy,k*r,k*r,bg,col,1.9)
    x=ox+k*a
    line([(x-4,oy-4),(x+4,oy+4)],col,1.7);line([(x-4,oy+4),(x+4,oy-4)],col,1.7)
label(203,216,'Older wake',16,teal,True)
label(423,204,'Younger wake',15,rust,True)
line([(445,226),(439,244)],rust)
arrow((ox-41,oy),(ox-3,oy),teal);arrow((ox+32,oy),(ox+3,oy),rust)
dot(ox,oy,4,navy);dot(ox+3*k,oy,4,navy)
line([(ox,oy+5),(ox-6,323)],muted);label(ox-10,328,'Trailer',15,anchor='ma')
label(ox+3*k,300,'Leader',15,anchor='ma')
# Orthographic projection of the relative sphere and its latitude circle.
D,r,w=circle(2.,2.7);c=(D*D+r*r)/(2*D);incl=.46
cx,cy,sc=867,280,70;ox=cx+c*np.cos(incl)*sc
ellipse(cx,cy,c*sc,c*sc,'#f4f7f7','#92a6aa',1.6)
for x in range(752,1089,12):line([(x,cy),(x+6,cy)],'#a1b2b5',1)
theta=np.linspace(0,2*np.pi,361)
xx=ox+sc*(-D*np.cos(incl)+r*np.sin(incl)*np.cos(theta));yy=cy-sc*r*np.sin(theta)
line(list(zip(xx,yy)),teal,2.4);dot(xx[56],yy[56],5,teal);dot(ox,cy,4.5,navy)
label(664,198,'Trailer orbit',15,teal,True);line([(738,214),(xx[95],yy[95])],teal)
label(ox+9,302,'Leader',15);line([(ox+1,cy+5),(ox+15,299)],muted)
arrow((1012,243),(1078,243),navy);label(1044,214,'Travel',14,anchor='ma')
line([(56,412),(1122,412)],grid)
label(57,435,'A released pair starting below wake speed',21,bold=True)
label(57,467,'Signed lead of the member initially behind',14,muted)
x0,y0,sw,sh=88,654,1018,154
def xy(t,d):return x0+sw*t/145,y0-sh*(d+7)/15
for d in [-6,-3,0,3,6]:
    _,y=xy(0,d);line([(x0,y),(x0+sw,y)],'#9eb1b5' if d==0 else grid,1);label(x0-12,y,str(d),12,muted,anchor='rm')
for t in [0,20,40,60,80,100,120,140]:
    x,_=xy(t,0);line([(x,y0),(x,y0+4)],muted);label(x,y0+7,str(t),12,muted,anchor='ma')
line([xy(t,d) for t,d in zip(times[::5],gaps[::5])],teal,2.2)
line([xy(3.906,0),(155,621)],muted);label(161,615,'Members pass at 3.91',13,muted)
line([xy(8.76,6.05),(190,499)],muted);label(193,487,'Both exceed wake speed by 8.76',13,muted)
label(599,690,'Time after release',14,muted,anchor='ma')
label(57,731,'Upper diagrams use an affine leader at speed 2. Lower curve uses two initially coasting members at speed 0.995, separated by 6.',13,muted)
img.save(out,optimize=True)
print(out)
