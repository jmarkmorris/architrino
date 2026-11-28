"""Plot the exact fixed torus section and measured returns and escapes."""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont

from search import OUT

ROOT=Path(__file__).resolve().parents[3]
SCALE=2
canvas=Image.new('RGB',(1200*SCALE,590*SCALE),'white')
draw=ImageDraw.Draw(canvas)
ink='#1b343d'; muted='#526970'; grid='#dce4e3'
teal='#006f66'; orange='#ad512d'; slate='#687b89'


def font(size,bold=False):
    folder=Path('/System/Library/Fonts/Supplemental')
    return ImageFont.truetype(str(folder/('Arial Bold.ttf' if bold else 'Arial.ttf')),size*SCALE)


def label(x,y,text,size=15,color=ink,bold=False,anchor='la'):
    draw.text((x*SCALE,y*SCALE),text,font=font(size,bold),fill=color,anchor=anchor)


def line(points,color,width=1):
    draw.line([(round(SCALE*x),round(SCALE*y)) for x,y in points],fill=color,
              width=round(SCALE*width),joint='curve')


def dot(point,color):
    x,y=point
    draw.ellipse(((x-8)*SCALE,(y-8)*SCALE,(x+8)*SCALE,(y+8)*SCALE),
                 fill=color,outline='white',width=2*SCALE)


def torus_geometry():
    R=1.;tube=.5
    az=-.47;el=.46
    camera=np.array([[np.cos(az),-np.sin(az),0.],
                     [np.sin(az)*np.sin(el),np.cos(az)*np.sin(el),np.cos(el)]])
    def project(xyz):
        q=np.asarray(xyz)@camera.T
        return q*np.array([147.,-147.])+np.array([290.,328.])
    angle=np.linspace(0,2*np.pi,321)
    def trace(xx,yy,zz,color,width):
        line(project(np.column_stack(np.broadcast_arrays(xx,yy,zz))),color,width)
    for meridian in np.arange(0,2*np.pi,2*np.pi/20):
        rho=R+tube*np.cos(angle)
        trace(rho*np.cos(meridian),rho*np.sin(meridian),tube*np.sin(angle),'#d4e2e0',.8)
    for theta in np.arange(0,2*np.pi,2*np.pi/8):
        rho=R+tube*np.cos(theta)
        trace(rho*np.cos(angle),rho*np.sin(angle),tube*np.sin(theta),'#c3d4d0',1)
    for sign,color in [(-1,orange),(1,teal)]:
        u=R*np.cos(angle);v=sign*tube+R*np.sin(angle)
        trace(u*np.sqrt(3)/2,v,.5*u,color,2.5)
    phi=.85
    u=np.array([-np.cos(phi),0.,np.cos(phi)])
    v=tube+np.array([-np.sin(phi),0.,np.sin(phi)])
    pts=project(np.column_stack((u*np.sqrt(3)/2,v,.5*u)))
    line(pts,ink,1.2)
    for idx,point in enumerate(pts):
        dot(point,ink if idx!=1 else '#863b4f')
        label(point[0],point[1],('−' if idx==1 else '+'),11,'white',True,'mm')


def release_plot():
    files=[('mirror-torus-planar-0.03-0.0-0.008-0.0.npz','Planar, antipodal',teal),
           ('mirror-torus-spatial-0.03-0.0-0.008-0.0.npz','Spatial, antipodal',slate),
           ('mirror-torus-planar-0.03-1e-08-0.008-0.0.npz','Middle history shifted by 1e-8 × spacing',orange)]
    x0,x1=657,1141;y0,y1=428,239
    def xy(t,y):
        return(x0+t/340*(x1-x0),y0-(np.log10(max(y,1e-10))+8.6)/9.1*(y0-y1))
    for exponent in [0,-2,-4,-6,-8]:
        _,y=xy(0,10.**exponent)
        line([(x0,y),(x1,y)],grid)
        label(x0-10,y,{0:'1',-2:'0.01',-4:'1e-4',-6:'1e-6',-8:'1e-8'}[exponent],12,muted,anchor='rm')
    for time in [0,80,160,240,320]:
        x,_=xy(time,1)
        line([(x,y0),(x,y0+4)],muted)
        label(x,y0+9,str(time),12,muted,anchor='ma')
    for j,(filename,name,color) in enumerate(files):
        data=np.load(OUT/filename);t,y=data['t'],data['torus']
        assert np.all(np.diff(t)>0) and min(y)>=0
        coordinates=[]
        for start in np.arange(0.,t[-1]+.001,5.):
            choose=(t>=start-1e-8)&(t<start+5.-1e-8)
            if choose.any():
                coordinates.append(xy(t[choose].mean(),float(max(y[choose]))))
        line(coordinates,color,2.4)
        yy=183+j*18
        line([(657,yy+6),(681,yy+6)],color,2.3)
        label(690,yy,name,13)
    label((x0+x1)/2,459,'Time after free release',14,muted,anchor='ma')


label(45,29,'Three free members can settle onto a fixed torus',31,ink,True)
label(46,75,'A stationary family under smooth sharp-root reception with unit coupling, wake speed and interaction length',16,muted)
line([(45,110),(1152,110)],grid)
label(47,131,'A tilted section of a ring torus',20,ink,True)
label(615,131,'Distance from the fixed torus',20,ink,True)
label(615,158,'Largest member distance divided by tube radius',14,muted)
torus_geometry();release_plot()
label(47,485,'The centre member lies on the orange circle. The two outer',14,muted)
label(47,506,'members sit on the teal circle, at opposite ends of a diameter.',14,muted)
label(615,485,'Five-time-unit maxima for 3% outer-history perturbations.',14,muted)
label(615,506,'Planar inversion symmetry admits return to this torus.',14,muted)
line([(45,540),(1152,540)],grid)
label(47,556,'The torus is a fixed measurement surface. Each member evolves using only its received acceleration.',14,muted)
target=ROOT/'content/assets/images/codex-generated/smooth-reception-fixed-torus-triple.png'
canvas.save(target,optimize=True)
print(target)
