"""Compare all three gaps of one selected trimer candidate with straight motion."""
import argparse
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont


def gaps(points,side):
    result=[]
    for i,j in [(0,1),(0,2),(1,2)]:
        d=points[:,i]-points[:,j]
        d-=side*np.rint(d/side)
        result.append(np.linalg.norm(d,axis=-1))
    return np.array(result).T


def render(path, image, ids, count, side, start, end):
    rows=np.loadtxt(path,delimiter=",",skiprows=1,usecols=range(9)).reshape(-1,count,9)
    if not np.all(rows[:,:,1]==np.arange(count)) or np.any(np.diff(rows[:,0,0])<=0):
        raise ValueError("Invalid member or frame order")
    t=rows[:,0,0]
    x=rows[:,ids,3:6];v=rows[0,ids,6:9];q=rows[0,ids,2]
    actual=gaps(x,side);free=gaps(x[:1]+t[:,None,None]*v,side)
    # Display a hand-readable scaling that works for both histories.
    xmax=np.ceil(t[-1]);ymax=np.ceil(max(actual.max(),free.max())*2)/2
    raster=2;pic=Image.new("RGB",(1000*raster,440*raster),"white");draw=ImageDraw.Draw(pic)
    def label(x,y,string,size=17,bold=False,anchor="la"):
        fnt=ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial"+(" Bold" if bold else "")+".ttf",size*raster)
        draw.text((x*raster,y*raster),string,font=fnt,anchor=anchor,fill="#253943")
    def line(coords,colour,w=2):
        draw.line([(round(a*raster),round(b*raster)) for a,b in coords],fill=colour,width=round(w*raster),joint="curve")
    colors=["#216782","#aa592c","#695495"]
    for col,(values,title) in enumerate([(actual,f"All {count:,} members interacting"),(free,"Same launches on straight paths")]):
        left=57+col*500;w=410;top=105;height=180
        pos=lambda time,r: (left+w*time/xmax,top+height*(1-r/ymax))
        label(left,23,title,19,True);label(left,72,"Separation (weakening lengths)",14)
        if col==0:
            xa,ya=pos(start,ymax); xb,yb=pos(end,0)
            draw.rectangle((xa*raster,ya*raster,xb*raster,yb*raster),fill="#e7f1ee")
        for tick in np.arange(0,ymax+.001,.5):
            x0,y0=pos(0,tick);x1,_=pos(xmax,tick)
            line([(x0,y0),(x1,y0)],"#d6dfe2",.7)
            label(x0-8,y0,f"{tick:g}",13,anchor="rm")
        for tick in np.arange(0,xmax+1,1):
            label(pos(tick,0)[0],296,str(int(tick)),13,anchor="ma")
        label(left+w/2,325,"Time since release",14,anchor="ma")
        for j,color in enumerate(colors):line([pos(ti,g) for ti,g in zip(t,values[:,j])],color,2.5)
    for j,(i,k) in enumerate([(0,1),(0,2),(1,2)]):
        loc=58+j*210
        line([(loc,378),(loc+18,378)],colors[j],3)
        signs=lambda m: "+" if q[m]>0 else "−"
        label(loc+24,370,f"{ids[i]} ({signs(i)}) and {ids[k]} ({signs(k)})",14)
    draw.rectangle((703*raster,371*raster,721*raster,385*raster),fill="#e7f1ee")
    label(730,370,"Compact, isolated interval",14)
    pic.resize((1300,572),Image.Resampling.LANCZOS).save(image,optimize=True)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--control",action="store_true")
    p.add_argument("--input",type=Path);p.add_argument("--output",type=Path)
    p.add_argument("--ids",nargs=3,type=int,default=[135,263,278])
    p.add_argument("--population",type=int,default=1025)
    p.add_argument("--side",type=float,default=2*1024**(1/3))
    p.add_argument("--window",nargs=2,type=float,default=[2.875,4.875])
    args=p.parse_args()
    if args.control:
        points=np.array([[[.95,0.,0.],[.05,0.,0.],[.95,.2,0.]]])
        np.testing.assert_allclose(gaps(points,1),[[.1,.2,np.sqrt(.05)]])
        print("Known three cross-face gaps .1, .2 and sqrt(.05) reproduced.")
    else:
        render(args.input,args.output,args.ids,args.population,args.side,*args.window)
