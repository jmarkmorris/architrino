"""Draw the relative trajectory and its two clocks for the enclosed 7:4 release."""
import argparse
import importlib.util
from pathlib import Path

import numpy as np
from PIL import Image,ImageDraw,ImageFont

path=Path(__file__).with_name('smooth-skew-fast-pair.py')
spec=importlib.util.spec_from_file_location('integrator',path)
m=importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

BG='#faf9f5';INK='#20323c';SOFT='#526775';GRID='#d6deda'
PALETTE=['#285485','#257a70','#bb6547','#80528e']


def project(y,z,lag):
    return np.asarray(y)*.77+np.asarray(z)*.64, np.asarray(lag)*.88-np.asarray(y)*.27+np.asarray(z)*.325


def controls():
    x0,y0=project(0,0,1);x1,y1=project(0,0,2)
    assert x0==x1==0 and y1-y0==.88
    x,y=project(1,0,0);assert x==.77 and y<0
    print('Axial lag projects vertically; positive transverse y projects right and up.')


def draw(destination):
    D,r,U,w,H=105/32,.75,1.8413840946942566,.25563016989201315,13.356122339873957
    T=8*H
    case=dict(id='seven-four',X=[[0,0,0],[-D,r,0]],v0=[U,0,0],v1=[U,0,w])
    trace,rec=m.run(case,T,T/8192,5e-13)
    t=trace[:,0];q=trace[:,7:10]-trace[:,1:4];lag=-q[:,0]
    angle=np.unwrap(np.arctan2(q[:,2],q[:,1]))/(2*np.pi);distance=np.linalg.norm(q,axis=1)
    if abs(angle[-1]-7)>1e-8 or np.linalg.norm(q[-1]-q[0])>1e-8:raise ValueError('period mismatch')
    scale=2;im=Image.new('RGB',(1260*scale,650*scale),BG);draw=ImageDraw.Draw(im)
    fonts=Path('/System/Library/Fonts/Supplemental')
    def text(x,y,s,size=16,color=INK,bold=False,anchor='la'):
        font=ImageFont.truetype(str(fonts/('Arial Bold.ttf' if bold else 'Arial.ttf')),round(scale*size))
        draw.text((scale*x,scale*y),s,font=font,fill=color,anchor=anchor)
    def lines(x,y,c,width=1):
        draw.line([(round(a*scale),round(b*scale)) for a,b in zip(x,y)],fill=c,width=width*scale,joint='curve')
    def mark(x,y,rad=4):
        draw.ellipse([(x-rad)*scale,(y-rad)*scale,(x+rad)*scale,(y+rad)*scale],fill=INK)
    text(40,23,'Seven turns in four breaths',35,bold=True)
    text(40,74,'Two opposite members moving freely under the smooth short-range equation',18,SOFT)
    text(65,136,'RELATIVE TO THE STRAIGHT LEADER',13,SOFT,True)
    text(655,136,'PAIR SEPARATION',13,SOFT,True)
    text(655,367,'AXIAL LAG',13,SOFT,True)
    x,yp=project(q[:,1],q[:,2],lag)
    X=310+243*x;Y=370+243*(yp-.5*(yp.min()+yp.max()))
    # Circular guides at the two true meridional turns frame the projection.
    for i in [0,1024]:
        ph=np.linspace(0,2*np.pi,256)
        rad=np.linalg.norm(q[i,1:]);cx,cy=project(rad*np.cos(ph),rad*np.sin(ph),lag[i])
        lines(310+243*cx,370+243*(cy-.5*(yp.min()+yp.max())),GRID)
    for k in range(4):
        sl=slice(2048*k,2048*(k+1)+1);lines(X[sl],Y[sl],PALETTE[k],2)
    mark(X[0],Y[0])
    text(65,589,'Each color follows one full breathing cycle.',15,SOFT)
    def graph(horizontal,vertical,left,top,argmax,xticks,caption):
        width,height=534,128
        ymin,ymax=2.1,3.5
        xx=lambda z:left+width*z/argmax
        yy=lambda z:top+height*(ymax-z)/(ymax-ymin)
        for vv in [2.25,2.75,3.25]:
            lines([left,left+width],[yy(vv),yy(vv)],GRID)
            text(left-8,yy(vv),f'{vv:.2f}',13,SOFT,anchor='rm')
        for val,label in xticks:
            lines([xx(val),xx(val)],[top+height,top+height+4],SOFT)
            text(xx(val),top+height+9,label,13,SOFT,anchor='ma')
        lines([left,left+width],[top+height,top+height],SOFT)
        for k in range(4):
            sl=slice(2048*k,2048*(k+1)+1)
            lines(xx(horizontal[sl]),yy(vertical[sl]),PALETTE[k],2)
        text(left+width/2,top+height+34,caption,15,SOFT,anchor='ma')
    graph(t,distance,666,167,T,[(z,str(z)) for z in (0,25,50,75,100)],'normalized time')
    graph(angle,lag,666,398,7,[(z,str(z)) for z in range(8)],'completed turns about the flight axis')
    text(655,589,'The relative position and velocity repeat after the seventh turn.',15,SOFT)
    im.resize((1575,813),Image.Resampling.LANCZOS).save(destination)
    print('maximum relative position return error',np.linalg.norm(q[0]-q[-1]),'winding',angle[-1], 'gap range',rec['gap_range'])


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--out',type=Path);p.add_argument('--controls',action='store_true');a=p.parse_args()
    if a.controls:controls()
    else:draw(a.out)
