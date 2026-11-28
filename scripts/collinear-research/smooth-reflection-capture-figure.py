"""Scientific projection of the fully Cartesian, spatial, separated capture trajectory."""
import argparse
import csv
import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

W,H,S=1470,780,2
INK='#172d42';MID='#465d6a';GRID='#d5dfdf';BG='#f8faf8';TEAL='#007c80';GOLD='#aa5a16';GRAY='#899394';BLUE='#345d88'
F='/System/Library/Fonts/Supplemental/Arial.ttf';FB='/System/Library/Fonts/Supplemental/Arial Bold.ttf'
def chart_data(path):
    with path.open() as f:records=sorted(({k:float(v) for k,v in row.items()} for row in csv.DictReader(f)),key=lambda v:v['time'])
    return records

def render(rows,path):
    im=Image.new('RGB',(W*S,H*S),BG);p=ImageDraw.Draw(im)
    def txt(x,y,s,size=16,color=INK,bold=False,anchor='la'):
        p.text((round(S*x),round(S*y)),s,font=ImageFont.truetype(FB if bold else F,round(S*size)),fill=color,anchor=anchor)
    def line(coords,c,w=1):p.line([(round(S*x),round(S*y)) for x,y in coords],fill=c,width=round(S*w),joint='curve')
    def dot(x,y,r,c):p.ellipse(((x-r)*S,(y-r)*S,(x+r)*S,(y+r)*S),fill=c)
    def drawframe(rect,limits,xt,yt,xlabel,ylabel):
        l,t,r,b=rect;x0,x1,y0,y1=limits
        def pos(x,y):return l+(r-l)*(x-x0)/(x1-x0),b-(b-t)*(y-y0)/(y1-y0)
        for x in xt:
            X,_=pos(x,y0);line([(X,t),(X,b)],GRID);txt(X,b+7,f'{x:g}',14,MID,anchor='ma')
        for y in yt:
            _,Y=pos(x0,y);line([(l,Y),(r,Y)],GRID);txt(l-8,Y,f'{y:g}',14,MID,anchor='rm')
        line([(l,t),(l,b),(r,b)],MID,1.25)
        txt((l+r)/2,b+29,xlabel,16,MID,anchor='ma')
        txt(l,t-22,ylabel,16,MID)
        def trace(items,X,Y,c,w=2):
            seg=[]
            for a in items:
                x,y=X(a),Y(a)
                if x0<=x<=x1 and y0<=y<=y1:seg.append(pos(x,y))
                else:
                    if len(seg)>1:line(seg,c,w)
                    seg=[]
            if len(seg)>1:line(seg,c,w)
        return pos,trace
    txt(50,30,'Three separated paths form a winding pair',39,INK,True)
    txt(52,85,'Positions are shown relative to the middle member B. The leading pair A and B reach their smallest separation at time zero.',19,MID)
    txt(78,141,'The incoming path and its subsequent turns',23,INK,True)
    txt(1010,141,'Looking along the axis',23,INK,True)
    pos,tr=drawframe((77,204,870,452),(-5,40,-6.5,6.5),[0,10,20,30,40],[-6,-3,0,3,6],'Axial lag behind B','Transverse position y')
    axis_y=pos(0,0)[1];line([(77,axis_y),(870,axis_y)],GRAY,1)
    past=[a for a in rows if -125<=a['time']<=0];after=[a for a in rows if 0<=a['time']<=180]
    tr(past,lambda v:v['D'],lambda v:v['y'],TEAL,2.5);tr(after,lambda v:v['D'],lambda v:v['y'],GOLD,2)
    for d,loc,color,s in [(-3.75,axis_y-28,BLUE,'A'),(0,axis_y+9,INK,'B')]:
        x,y=pos(d,0);dot(x,y,5,color);txt(x,loc,'A at t = 0' if s=='A' else s,15,color,True,'ma')
    left=min(past,key=lambda a:abs(a['time']+83));right=min(past,key=lambda a:abs(a['time']+84))
    x,y=pos(left['D'],left['y']);xo,yo=pos(right['D'],right['y'])
    theta=math.atan2(y-yo,x-xo)
    line([(x-9*math.cos(theta-.4),y-9*math.sin(theta-.4)),(x,y),(x-9*math.cos(theta+.4),y-9*math.sin(theta+.4))],TEAL,2.2)
    x,y=pos(7,2.25);dot(x,y,4.4,INK)
    txt(53,533,'Separation during and after the encounter',23,INK,True)
    pos2,tr2=drawframe((77,597,872,697),(-125,300,0,40),[-100,0,100,200,300],[0,20,40],'Time','Axial gap B–C')
    tr2([a for a in rows if -125<=a['time']<=0],lambda v:v['time'],lambda v:v['D'],TEAL,2.5)
    tr2([a for a in rows if 0<=a['time']<=300],lambda v:v['time'],lambda v:v['D'],GOLD,2.5)
    p3,tr3=drawframe((1052,204,1370,522),(-6,6,-6,6),[-6,-3,0,3,6],[-6,-3,0,3,6],'Transverse position y','Transverse position z')
    tr3([a for a in rows if -60<=a['time']<=0],lambda v:v['y'],lambda v:v['z'],TEAL,2)
    tr3(after,lambda v:v['y'],lambda v:v['z'],GOLD,2)
    x,y=p3(0,0);dot(x,y,4,INK);txt(x-8,y+6,'B',14,INK,True,'ra');x,y=p3(2.25,0);dot(x,y,4.4,INK)
    for y,c,s in [(604,TEAL,'C before the front pair turns'),(642,GOLD,'C after the front pair turns')]:
        line([(1018,y),(1052,y)],c,3);txt(1064,y,s,18,INK,anchor='lm')
    dot(1035,681,4.3,INK);txt(1064,681,'C at time zero',18,INK,anchor='lm')
    im.resize((W,H),Image.Resampling.LANCZOS).save(path)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--data',type=Path);p.add_argument('--out',type=Path);a=p.parse_args()
    render(chart_data(a.data),a.out)
