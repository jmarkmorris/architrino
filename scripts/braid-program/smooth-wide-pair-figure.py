"""Three projections of the measured fast winding pair, using its saved Cartesian history."""
import argparse
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont


def components(q, axis):
    lag=-np.einsum('ij,j->i',q,axis)
    transverse=q[0]+lag[0]*axis
    transverse/=np.linalg.norm(transverse)
    normal=np.cross(axis,transverse)
    return lag,np.einsum('ij,j->i',q,transverse),np.einsum('ij,j->i',q,normal)


def controls():
    q=np.array([[-1.,1.,0.],[-2.,0.,1.],[-3.,-1.,0.]])
    lag,y,z=components(q,np.array([1.,0.,0.]))
    assert np.array_equal(lag,[1,2,3]) and np.array_equal(y,[1,0,-1]) and np.array_equal(z,[0,1,0])
    assert np.allclose(lag*lag+y*y+z*z,np.sum(q*q,axis=1))
    print('Signed projections, handedness and distance reconstruction passed for known coordinates.')


def draw(data,out):
    q,t=data['relative'],data['time']
    lag,y,z=components(q,data['leader_axis'])
    gap=np.linalg.norm(q,axis=1)
    v1,v2=data['leader'],data['trailer']
    angle=np.degrees(np.arccos(np.dot(v1,v2)/(np.linalg.norm(v1)*np.linalg.norm(v2))))
    assert round(angle,2)==26.92 and round(np.linalg.norm(v1),5)==1.91252
    assert t[0]==0 and t[-1]==32768 and round(gap[0],3)==2.356
    minima=np.flatnonzero((gap[1:-1]<gap[:-2]) & (gap[1:-1]<gap[2:]))+1
    assert len(minima)==7
    first_return=t[minima[0]]

    assert np.max(np.abs(gap**2-lag**2-y**2-z**2))<2e-10
    scale=2
    im=Image.new('RGB',(1280*scale,825*scale),'white')
    c=ImageDraw.Draw(im)
    fonts=Path('/System/Library/Fonts/Supplemental')
    ink='#192f3d'; muted='#485d68'; grid='#d9e4e7'; teal='#16788a'; rust='#ab4929'
    def label(x,y,text,size=17,anchor='la',color=ink,bold=False):
        font=ImageFont.truetype(str(fonts/('Arial Bold.ttf' if bold else 'Arial.ttf')),size*scale)
        c.text((x*scale,y*scale),text,font=font,fill=color,anchor=anchor)
    def line(points,color,width):
        c.line([(round(x*scale),round(y*scale)) for x,y in points],fill=color,width=max(1,round(scale*width)))
    def axes(left,top,w,h,xrange,yrange,xticks,yticks):
        def point(x,y):
            return (left+(x-xrange[0])*w/(xrange[1]-xrange[0]),top+h-(y-yrange[0])*h/(yrange[1]-yrange[0]))
        for x in xticks:
            a,b=point(x,yrange[0]);line([(a,top),(a,b)],grid,1);label(a,b+8,f'{x:,}',14,'ma',muted)
        for y0 in yticks:
            a,b=point(xrange[0],y0);line([(a,b),(left+w,b)],grid,1);label(a-10,b,f'{y0:g}',14,'rm',muted)
        return point
    def trajectory(project,x,y):
        first=t<=first_return
        for mask,color,width in ((~first,teal,1.35),(first,rust,2.4)):
            line((project(xx,yy) for xx,yy in zip(x[mask],y[mask])),color,width)
    label(40,20,'A pair released 26.92° apart keeps returning',34,bold=True)
    label(41,72,'Both members start at 1.91252 wake speeds, separated by 2.356 weakening lengths.',19,color=muted)
    label(83,132,'Side view in the leader’s frame',22,bold=True)
    label(83,166,'Transverse displacement',15,color=muted)
    ax=axes(85,206,680,238,(0,200),(-35,35),[0,50,100,150,200],[-30,0,30])
    trajectory(ax,lag,y)
    label(425,480,'Axial distance behind the leader',16,'ma')
    label(869,132,'View along the flight axis',22,bold=True)
    label(869,166,'Two transverse coordinates',15,color=muted)
    ax=axes(884,193,272,272,(-34,34),(-34,34),[-30,0,30],[-30,0,30])
    trajectory(ax,y,z)
    label(83,530,'Physical separation',22,bold=True)
    ax=axes(85,577,1092,157,(0,32768),(0,200),[0,8192,16384,24576,32768],[0,50,100,150,200])
    trajectory(ax,t,gap)
    label(630,768,'Time in normalized units',16,'ma')
    for x,color,text in ((84,rust,'First close return'),(302,teal,'Following seven excursions')):
        line([(x,798),(x+31,798)],color,3);label(x+39,798,text,15,'lm')
    im.resize((1536,990),Image.Resampling.LANCZOS).save(out,optimize=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--controls',action='store_true')
    parser.add_argument('--samples',type=Path);parser.add_argument('--out',type=Path)
    args=parser.parse_args()
    if args.controls:controls()
    else:draw(np.load(args.samples),args.out)
