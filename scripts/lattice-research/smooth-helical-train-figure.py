"""Screw-symmetric lattice positions and a member's laboratory trajectory."""
import argparse
import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont
import numpy as np

def positions(j,t,r,a,k,w):
    phase=k*j+w*t
    return 2*t+a*j,r*np.cos(phase),r*np.sin(phase)

def controls():
    x,y,z=positions(1,0,.5,3,np.pi/2,-.5)
    assert np.allclose([x,y,z],[3,0,.5],atol=1e-15)
    T=4*np.pi
    assert np.allclose(positions(0,T,.5,3,np.pi/2,-.5),[2*T,.5,0],atol=1e-14)
    print('Known quarter-turn arrangement and one-turn laboratory advance passed.')

def draw(receipt,out):
    row=json.loads(receipt.read_text())
    a,k,w=row['center'];r=.8;T=2*np.pi/abs(w)
    assert abs(float(row['radius'].split(' ')[0].lstrip('['))-r)<1e-10
    colors=['#ab402c','#096080'];ink='#21343d';muted='#536871';grid='#d9e2e5'
    scale=2
    image=Image.new('RGB',(1260*scale,570*scale),'#ffffff')
    canvas=ImageDraw.Draw(image)
    fontdir=Path('/System/Library/Fonts/Supplemental')
    def text(x,y,msg,size=17,color=ink,bold=False,anchor='la'):
        font=ImageFont.truetype(str(fontdir/('Arial Bold.ttf' if bold else 'Arial.ttf')),size*scale)
        canvas.text((round(x*scale),round(y*scale)),msg,font=font,fill=color,anchor=anchor)
    def line(points,color,width=2):
        canvas.line([(round(x*scale),round(y*scale)) for x,y in points],fill=color,width=width*scale)
    def dot(x,y,rad,color):
        canvas.ellipse([(round((x-rad)*scale),round((y-rad)*scale)),(round((x+rad)*scale),round((y+rad)*scale))],fill=color,outline='white',width=2*scale)
    text(46,26,'A free helical lattice on a cylinder',36,bold=True)
    text(48,83,'Every member translates at speed 2 and winds at the same angular speed. Adjacent polarities alternate.',20)
    text(48,154,'Eleven consecutive sites at one instant',21,bold=True)
    text(735,154,'One member over a full turn',21,bold=True)
    def project(x,y,z):return (345+9.2*x+48*y,304-1.2*x+16*y-63*z)
    angles=np.linspace(0,2*np.pi,201)
    for phi in angles[::25]:
        line([project(x,r*np.cos(phi),r*np.sin(phi)) for x in [-5*a,5*a]],grid,1)
    for x in [-5*a,0,5*a]:
        line([project(x,r*np.cos(phi),r*np.sin(phi)) for phi in angles],grid,2)
    for j in range(-5,6):
        xx,yy,zz=positions(j,0,r,a,k,w)
        dot(*project(xx,yy,zz),9,colors[j%2])
    for i,lbl in enumerate(('Positive','Negative')):
        dot(172+i*140,410,6,colors[i]);text(184+i*140,410,lbl,16,anchor='lm')
    text(48,467,'Transverse dimensions enlarged for visibility.',15,muted)
    X=lambda x:770+405*x/(2*T)
    Y=lambda y:310-91*y/.8
    line([(X(0),Y(-.8)),(X(0),Y(.8))],muted,1)
    for val,lab in [(-.8,'−0.8'),(0,'0'),(.8,'0.8')]:
        line([(X(0),Y(val)),(X(2*T),Y(val))],grid,1)
        text(X(0)-8,Y(val),lab,14,muted,anchor='rm')
    for x in [0,10,20,30,40]:
        text(X(x),417,str(x),15,muted,anchor='ma')
    t=np.linspace(0,T,201);xx,yy,zz=positions(0,t,r,a,k,w)
    line([(X(x),Y(y)) for x,y in zip(xx,yy)],colors[0],3)
    for start in range(0,200,8):
        line([(X(x),Y(z)) for x,z in zip(xx[start:start+6],zz[start:start+6])],colors[1],3)
    text(770,192,'y coordinate',15,colors[0],bold=True)
    text(900,192,'z coordinate (dashed)',15,colors[1],bold=True)
    text(973,447,'Axial travel',16,anchor='ma')
    text(735,480,f'Radius {r:.1f}    ·    Turn time {T:.2f}    ·    Axial travel {2*T:.2f}',16)
    text(48,529,'Smooth short-range reception   ·   Wake speed, coupling and weakening length equal one',15,muted)
    image.resize((1638,741),Image.Resampling.LANCZOS).save(out,optimize=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true');p.add_argument('--receipt',type=Path);p.add_argument('--out',type=Path);args=p.parse_args()
    if args.controls:controls()
    else:draw(args.receipt,args.out)
