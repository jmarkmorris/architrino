"""Draw the four standing trajectories from the certified center waveform."""
import json
from pathlib import Path
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont

from crossing_quartet_enclosure import Periodic, R

root=Path(__file__).resolve().parents[3]
wavefile=Path(__file__).with_name('crossing_quartet_waveform.json')
fontpath=Path('/System/Library/Fonts/Supplemental')
scale=2
im=Image.new('RGB',(2160,1200),'#ffffff')
draw=ImageDraw.Draw(im)
ink='#182e3b'; muted='#4d626d'; grid='#d6e1e3'; pos='#007a72'; neg='#aa4826'


def label(x,y,value,size,fill=ink,bold=False,anchor='la'):
    font=ImageFont.truetype(str(fontpath/('Arial Bold.ttf' if bold else 'Arial.ttf')),size*scale)
    draw.text((x*scale,y*scale),value,font=font,fill=fill,anchor=anchor)


def line(points,color,width):
    draw.line([(round(scale*x),round(scale*y)) for x,y in points],fill=color,width=round(scale*width),joint='curve')


def positions(model,t):
    x=float(model.at(R(t),0).mid());y=float(model.at(R(t)+R('.5'),0).mid())
    return np.array([x,y,-x,-y])


def controls():
    model=Periodic(dict(scale=1,period=4,mean=-2,bernstein=[[3,3,3]]*4))
    assert np.array_equal(positions(model,.375),[-2,-2,2,2])
    print('Known two coincident pairs recovered in the labeled plotting order.')


def plot():
    model=Periodic(json.loads(wavefile.read_text()))
    ts=np.linspace(0,1.5,901)
    paths=np.array([positions(model,t) for t in ts])
    label(46,27,'A standing breather with four architrinos',30,bold=True)
    label(47,73,'Two opposite pairs cross twice per cycle. The midpoint stays fixed.',17,muted)
    line([(46,116),(1033,116)],grid,1)
    yaxis=183
    line([(90,yaxis),(985,yaxis)],grid,2)
    for c in (-1.4,0,1.4):
        x=537.5+c*305
        line([(x,yaxis-8),(x,yaxis+8)],muted,1)
        label(x,yaxis+11,f'{c:g}',14,muted,anchor='ma')
    label(48,134,'Positions on the laboratory line',16,bold=True)
    for j,x in enumerate(positions(model,.25)):
        xx=537.5+x*305
        col=(pos,neg,neg,pos)[j]
        draw.ellipse(((xx-7)*scale,(yaxis-7)*scale,(xx+7)*scale,(yaxis+7)*scale),fill=col)
        line([(xx-4,yaxis),(xx+4,yaxis)],'white',1.2)
        if col==pos:line([(xx,yaxis-4),(xx,yaxis+4)],'white',1.2)
    label(48,243,'Each side, enlarged',20,bold=True)
    for panel,(left,right,low,high,ids) in enumerate(((104,515,-1.36,-1.22,(0,1)),(626,1032,1.22,1.36,(2,3)))):
        top,bot=305,461
        X=lambda t:left+(right-left)*t/1.5
        Y=lambda v:bot-(v-low)*(bot-top)/(high-low)
        label(left,277,'Left pair' if panel==0 else 'Right pair',15,muted)
        for val in np.linspace(low,high,3):
            line([(left,Y(val)),(right,Y(val))],grid,1)
            label(left-9,Y(val),f'{val:.2f}',14,muted,anchor='rm')
        for a in (0,.5,1,1.5):
            line([(X(a),top),(X(a),bot)],grid,1)
            label(X(a),bot+8,f'{a:g}',14,muted,anchor='ma')
        for i in ids:
            col=(pos,neg,neg,pos)[i]
            line(list(zip(map(X,ts),map(Y,paths[:,i]))),col,2.5)
        label((left+right)/2,495,'Elapsed periods',14,muted,anchor='ma')
    line([(46,528),(1033,528)],grid,1)
    label(47,546,'Period 4.14306308',17,bold=True)
    label(300,547,'Positive',16,pos,bold=True);label(397,547,'Negative',16,neg,bold=True)
    label(550,547,'Normalized wake speed and weakening length are one.',15,muted)
    out=root/'content/assets/images/codex-generated/smooth-reception-standing-four.png'
    im.save(out,optimize=True);print(out)


if __name__=='__main__':
    if '--controls' in sys.argv:controls()
    else:plot()
