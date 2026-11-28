"""Plot the independent Cartesian trajectory at contact transverse speed 1/32."""
import argparse
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont


def draw(trace, out):
    data=np.genfromtxt(trace,delimiter=',',names=True);t=data['time']
    assert min(t)<=-24 and max(t)>=403 and np.all(np.diff(t)>0)
    xs={k:data[k+'x']-3.75*t for k in 'abc'}
    at0=np.flatnonzero(t==0)[0];at3=np.flatnonzero(t==3)[0]
    assert abs(xs['a'][at0]-xs['b'][at0])<1e-10 and abs(xs['a'][at3]-xs['c'][at3])<1e-9
    assert abs(data['cy'][at3])<1e-9
    scale=2; im=Image.new('RGB',(1300*scale,660*scale),'white');pen=ImageDraw.Draw(im)
    ink='#20343c';muted='#4d636b';grid='#d8e2df';palette=dict(a='#a04734',b='#426d91',c='#087c72')
    fonts='/System/Library/Fonts/Supplemental/'
    def text(x,y,label,size=15,fill=ink,bold=False,anchor='la'):
        font=ImageFont.truetype(fonts+('Arial Bold.ttf' if bold else 'Arial.ttf'),round(size*scale))
        pen.text((x*scale,y*scale),str(label),font=font,fill=fill,anchor=anchor)
    def line(p,c,w=1):
        pen.line([(round(x*scale),round(y*scale))for x,y in p],fill=c,width=max(1,round(w*scale)),joint='curve')
    def ellipse(x,y,c):
        pen.ellipse(tuple(round(v*scale)for v in (x-4,y-4,x+4,y+4)),fill='white',outline=c,width=2*scale)
    def axis(x0,y0,width,height,xr,yr,xt,yt):
        fx=lambda x:x0+width*(x-xr[0])/(xr[1]-xr[0])
        fy=lambda y:y0+height*(yr[1]-y)/(yr[1]-yr[0])
        pen.rectangle(tuple(round(v*scale) for v in (x0,y0,x0+width,y0+height)),fill='#f7faf9')
        for x in xt:
            line([(fx(x),y0),(fx(x),y0+height)],grid,.8)
            text(fx(x),y0+height+9,x,14,muted,anchor='ma')
        for y in yt:
            line([(x0,fy(y)),(x0+width,fy(y))],grid,.8)
            text(x0-9,fy(y),f'{y:g}',14,muted,anchor='rm')
        line([(x0,y0),(x0,y0+height),(x0+width,y0+height)],'#9cada7')
        text(x0,y0-28,'Transverse coordinate y',15,muted)
        text(x0+width/2,y0+height+38,'Longitudinal coordinate  x − (15/4)t',15,muted,anchor='ma')
        return fx,fy
    text(58,36,'Oblique capture through two passages',36,bold=True)
    text(60,91,'C arrives from infinity at 0.0081–0.0084° to the axis. After C passes A, C remains bound to B.',19,muted)
    text(83,151,'Encounter in the coasting frame',22,bold=True)
    text(714,151,'The captured member over 400 time units',22,bold=True)
    x,y=axis(84,228,521,274,(-20,4),(-1.16,.7),[-20,-16,-12,-8,-4,0,4],[-1,-.5,0,.5])
    mask=(t>=-24)&(t<=16)
    for k in 'abc':
        selected=mask&(xs[k]>=-20)&(xs[k]<=4)
        line(list(zip(x(xs[k][selected]),y(data[k+'y'][selected]))),palette[k],2.25)
    def arrow(k,t1,t2):
        i,j=np.argmin(abs(t-t1)),np.argmin(abs(t-t2))
        a=np.array([x(xs[k][i]),y(data[k+'y'][i])]);b=np.array([x(xs[k][j]),y(data[k+'y'][j])])
        d=b-a;d=d/np.linalg.norm(d);n=np.array([-d[1],d[0]])
        pen.polygon([tuple(np.rint(v*scale).astype(int))for v in (b,b-12*d+4*n,b-12*d-4*n)],fill=palette[k])
    arrow('c',-21,-20);arrow('a',13,13.6)
    for px,label,tx,ty in [(0,'B passes A,  t = 0',434,442),(xs['a'][at3],'C passes A,  t = 3',425,247)]:
        line([(x(px),y(0)),(tx,ty+15)],muted,.9);ellipse(x(px),y(0),ink);text(tx,ty,label,15,ink)
    for i,k in enumerate('abc'):
        line([(97+i*55,483),(117+i*55,483)],palette[k],2.3);text(122+i*55,483,k.upper(),14,ink,anchor='lm')
    x,y=axis(716,228,510,274,(-8,-3.35),(-.13,.13),[-8,-7,-6,-5,-4],[-.10,-.05,0,.05,.10])
    selected=(t>=3)&(t<=403);xx=xs['c'][selected];yy=data['cy'][selected];tt=t[selected]-3
    stops=np.array([[129,187,174],[34,146,133],[32,100,120],[57,43,96]])
    def color(phase):
        d=np.clip(phase,0,1)*(len(stops)-1);j=min(int(d),len(stops)-2)
        return tuple(np.rint((1-d+j)*stops[j]+(d-j)*stops[j+1]).astype(int))
    pts=list(zip(x(xx),y(yy)))
    for j in range(0,len(pts)-1,5):
        line(pts[j:j+6],color(tt[j]/400),1.8)
    ellipse(*pts[0],ink)
    text(86,596,'The horizontal and vertical axes use different scales.',15,muted)
    for i in range(240):line([(718+i,595),(718+i,604)],color(i/239),1.1)
    for j in [0,100,200,300,400]:text(718+j*.6,611,j,13,muted,anchor='ma')
    text(980,600,'Time since passage',15,muted,anchor='lm')
    im.resize((1560,792),Image.Resampling.LANCZOS).save(out,optimize=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('trace',type=Path);p.add_argument('out',type=Path)
    args=p.parse_args();draw(args.trace,args.out)
