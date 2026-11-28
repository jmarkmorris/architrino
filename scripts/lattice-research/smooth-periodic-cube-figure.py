"""Plot measured histories of the smooth neutral periodic cube campaign."""

import argparse
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont
import numpy as np


def trajectory(path, n):
    a = np.genfromtxt(path, names=True, delimiter=",")
    if len(a) % n or not np.array_equal(a["site"].reshape(-1,n)[0], np.arange(n)):
        raise ValueError(f"Unexpected member layout in {path}")
    positions = np.stack([a[k] for k in ("x","y","z")], axis=-1).reshape(-1,n,3)
    return a["t"][::n], positions


def pair_distance(x, length):
    d = x[:,1] - x[:,0]
    return np.linalg.norm(d - length*np.round(d/length),axis=1)


def main(data, output):
    image = Image.new("RGB", (1230, 1020), "white")
    draw = ImageDraw.Draw(image)
    ink, grid = "#20333e", "#dbe4e7"
    blue, orange, green = "#315b84", "#a95128", "#217768"
    font_dir = Path("/System/Library/Fonts/Supplemental")
    def label(x,y,text,size=19,bold=False,color=ink,anchor="la"):
        font = ImageFont.truetype(str(font_dir / ("Arial Bold.ttf" if bold else "Arial.ttf")),size)
        draw.text((x,y),text,font=font,fill=color,anchor=anchor)
    def panel(left,title,ylabel,xlabel,xmax,ymax,xticks,yticks,xmin=0,top=0):
        w=485
        xpos=lambda x: left+(x-xmin)/(xmax-xmin)*w
        ypos=lambda y: 403+top-y/ymax*230
        label(left,62+top,title,26,True)
        label(left,124+top,ylabel)
        for y in yticks:
            py=ypos(y)
            draw.line((left,py,left+w,py),fill=grid,width=1)
            label(left-10,py,f"{y:g}",17,anchor="rm")
        for x,tick in xticks:
            label(xpos(x),414+top,str(tick),17,anchor="ma")
        label(left+w/2,455+top,xlabel,19,anchor="ma")
        return lambda x,y: (xpos(x),ypos(y))
    def trace(axis,x,y,color):
        points=[axis(xi,yi) for xi,yi in zip(x,y) if np.isfinite(yi)]
        draw.line(points,fill=color,width=4,joint="curve")
    def point(xy,color,r=4):
        x,y=xy
        draw.ellipse((x-r,y-r,x+r,y+r),fill=color)
    def legend(left,top,color,title):
        draw.line((left,top+9,left+22,top+9),fill=color,width=4)
        label(left+29,top,title,17)
    first=panel(64,"Two members meet repeatedly","Shortest separation","Time",40,2.5,[(x,x) for x in [0,10,20,30,40]],[0,.5,1,1.5,2,2.5])
    t,x = trajectory(data/"main/long4-N2-s102.csv",2)
    separation = pair_distance(x,4)
    trace(first,t,separation,green)
    crossing = np.where(np.any(np.diff(np.floor(x/4),axis=0)!=0,axis=(1,2)))[0]+1
    for i in crossing:
        point(first(t[i],separation[i]),orange,5)
    point((71,503),orange,5)
    label(88,492,"Member crossed a face (first stored frame after crossing)",15)
    double=panel(663,"Four members keep two partners","Shortest separation within each pair","Time",40,1,[(i,i) for i in [0,10,20,30,40]],[0,.25,.5,.75,1])
    t,x=trajectory(data/"main/extend2fine-N4-s106.csv",4)
    for i,(a,b,color) in enumerate([(0,3,blue),(1,2,orange)]):
        trace(double,t,pair_distance(x[:,[a,b]],2),color)
        legend(665+190*i,492,color,f"Members {a} and {b}")
    second=panel(64,"A polarity pattern weakens, then grows","Box-scale polarity contrast relative to release","Wake circuits across a cube of side 0.75",1.69,3.2,
                 [(n,n) for n in [0,.5,1,1.5]],[0,1,2,3],top=477)
    modes=np.genfromtxt(data/"ensemble/heldout.csv",names=True,delimiter=",",dtype=None,encoding="utf8")
    for j,(n,col,light) in enumerate([(64,blue,"#c6d8e5"),(128,orange,"#f2c8b3")]):
        group=modes[modes["N"]==n]
        times=np.unique(group["t"])
        values=[group["projection"][group["t"]==t] for t in times]
        if any(len(v)!=16 for v in values):
            raise ValueError("Held-out panel requires all 16 seeds at common times")
        low=[second(t/.75,min(v)) for t,v in zip(times,values)]
        high=[second(t/.75,max(v)) for t,v in zip(times,values)]
        draw.polygon(low+high[::-1],fill=light)
        trace(second,times/.75,[np.median(v) for v in values],col)
        legend(66+175*j,969,col,f"{n} members")
    label(414,969,"16 starts · full range",16)
    third=panel(663,"A disturbed checkerboard","RMS offset (% of lattice spacing)","Time",8,30,[(x,x) for x in [0,2,4,6,8]],[0,5,10,15,20,25,30],top=477)
    for cells,color in [(2,"#315b84"),(4,"#aa5324")]:
        n=cells**3
        pre=data/"lattice"/f"grid{cells}-j0.01-h0.015625"
        t,x=trajectory(Path(str(pre)+".csv"),n)
        grid=np.array(list(np.ndindex((cells,cells,cells))))
        ideal=(grid+.5)*4/cells
        d=x-ideal
        d-=d.mean(axis=1,keepdims=True)
        rms=np.sqrt(np.mean(np.sum(d*d,axis=-1),axis=1))/(4/cells)
        trace(third,t,100*rms,color)
        legend(665+170*(cells//2-1),969,color,f"{n} members")
    image.save(output,optimize=True)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("data",type=Path,nargs="?")
    p.add_argument("output",type=Path,nargs="?")
    p.add_argument("--control",action="store_true")
    a=p.parse_args()
    if a.control:
        x=np.array([[[3.9,0,0],[.1,0,0]],[[4.1,0,0],[.1,0,0]]])
        assert np.allclose(pair_distance(x,4),[.2,0])
        print("Cross-face distances in the two-frame reference are 0.2 and zero.")
    else:
        main(a.data,a.output)
