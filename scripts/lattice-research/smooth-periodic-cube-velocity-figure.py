"""Render the common-time, matched 128-member periodic cube observations."""

import argparse
import json
from runpy import run_path
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont


def full_sample(rows, cap, field):
    group=rows[(rows["N"]==128)&(rows["vmax"]==cap)&(rows["h"]==1/32)]
    curve=[]
    for t in np.unique(group["t"]):
        samples=group[group["t"]==t]
        if len(np.unique(samples["seed"]))==16 and len(samples)==16:
            curve.append((t,np.median(samples[field])))
    return curve


def render(directory,output):
    def load(label):
        return np.genfromtxt(directory/f"{label}.csv",delimiter=",",names=True,dtype=None,encoding="utf8")
    coast, kick, rest, threshold = (load(label) for label in ("coast","kick","rest","threshold"))
    scale=2
    im=Image.new("RGB",(1200*scale,456*scale),"white")
    pen=ImageDraw.Draw(im)
    ink="#233640"
    def text(x,y,words,size=16,bold=False,anchor="la",colour=ink):
        font=ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial"+(" Bold" if bold else "")+".ttf",size*scale)
        pen.text((x*scale,y*scale),words,font=font,fill=colour,anchor=anchor)
    def line(points,colour,width):
        pen.line([(round(x*scale),round(y*scale)) for x,y in points],fill=colour,width=round(width*scale),joint="curve")
    def panel(left,title):
        text(left,24,title,23,True)
        text(left,74,"Polarity contrast relative to release")
        xy=lambda t,p: (left+t/1.25*480,325-p/3.2*218)
        for y in [0,1,2,3]:
            line([xy(0,y),xy(1.25,y)],"#afbec3" if y==1 else "#e0e7e8",1)
            tx,ty=xy(0,y)
            text(tx-10,ty,str(y),14,anchor="rm")
        for t in [0,.25,.5,.75,1,1.25]:
            text(xy(t,0)[0],335,f"{t:g}",14,anchor="ma")
        text(left+240,363,"Time since release",15,anchor="ma")
        return xy
    def series(axis,rows,cap,key,col):
        curve=full_sample(rows,cap,key)
        if len(curve)<2:
            raise ValueError("Incomplete time series")
        points=[axis(t,p) for t,p in curve]
        line(points,col,2.8)
        x,y=points[-1]
        pen.ellipse(((x-3)*scale,(y-3)*scale,(x+3)*scale,(y+3)*scale),fill=col)
    def legend(x,caption,col,y=407):
        line([(x,y+8),(x+18,y+8)],col,3)
        text(x+23,y,caption,14)
    ax=panel(60,"Random speeds change the rebound")
    for i,(data,cap,caption,col) in enumerate([
        (rest,0,"Rest","#758187"),(coast,.05,"5%","#27679a"),(threshold,.1,"10%","#278375"),
        (coast,.2,"20%","#b05b2f"),(coast,.4,"40%","#87438e")]):
        series(ax,data,cap,"projection",col)
        legend(60+i*89,caption,col)
    ax=panel(655,"Two release histories at the 20% speed cap")
    for i,(data,title,col) in enumerate([(coast,"Coasted first","#b05b2f"),(kick,"Set at release","#27679a")]):
        series(ax,data,.2,"projection",col)
        legend(655+i*153,title,col)
    runs=directory.parent/"main"
    manifest=json.loads((runs/"manifest-velocity.json").read_text())["runs"]
    metrics=run_path(str(Path(__file__).with_name("smooth-periodic-cube-velocity-observables.py")))["frame_measures"]
    times=np.arange(21)/16
    free=[]
    for run in manifest:
        if run["vmax"]!=.2 or run["N"]!=128:
            continue
        initial=np.genfromtxt(runs/run["initial"],names=True,delimiter=",")
        x=np.column_stack([initial[k] for k in "xyz"])
        velocity=np.column_stack([initial["v"+k] for k in "xyz"])
        paths=x[None]+times[:,None,None]*velocity[None]
        free.append(metrics(paths,initial["p"],run["L"])["projection"])
    if len(free)!=16:
        raise ValueError("Expected 16 matched free paths")
    line([ax(t,y) for t,y in zip(times,np.median(free,axis=0))],"#758187",2.8)
    legend(961,"Straight-line replay","#758187")
    im.resize((1440,547),Image.Resampling.LANCZOS).save(output,optimize=True)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("analysis",type=Path,nargs="?")
    p.add_argument("output",type=Path,nargs="?")
    p.add_argument("--control",action="store_true")
    args=p.parse_args()
    if args.control:
        data=np.array([(128,.2,1/32,i,0.,1.) for i in range(16)]+[(128,.2,1/32,i,1.,2.) for i in range(15)],
                      dtype=[("N","i4"),("vmax","f8"),("h","f8"),("seed","i4"),("t","f8"),("p","f8")])
        assert full_sample(data,.2,"p")==[(0.,1.)]
        print("Known 16-seed frame retained, later 15-seed frame excluded.")
    else:
        render(args.analysis,args.output)
