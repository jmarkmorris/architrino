"""Draw the measured five-member waveform, with positions shown in identical length units."""
import json
from pathlib import Path

import numpy as np
from PIL import Image,ImageDraw,ImageFont

root=Path(__file__).resolve().parents[3]
record=root/'scripts/braid-program/smooth_surface_flight_20261123/standing_five_waveform.json'
wave=json.loads(record.read_text())
c=np.array(wave['c']);w=wave['w'];period=2*np.pi/w
def paths(t):
    theta=np.outer(np.atleast_1d(t)*w,np.arange(1,(c.shape[1]+1)//2))
    v=c[:,0,None]+c[:,1::2]@np.cos(theta).T+c[:,2::2]@np.sin(theta).T
    return np.array([-v[1],-v[0],v[0]*0,v[0],v[1]])

t=np.linspace(0,2*period,1501)
x=paths(t)
if not (np.min(np.diff(x,axis=0))>.03 and np.max(np.abs(x+x[::-1]))<1e-14):raise ValueError('ordering or midpoint')
S=2;image=Image.new('RGB',(1200*S,650*S),'white');draw=ImageDraw.Draw(image)
navy='#18323e';muted='#506775';jade='#087d78';rust='#ad4b26';grid='#d6e1e4';mist='#f1f6f6'
fontdir=Path('/System/Library/Fonts/Supplemental')
def text(x,y,s,sz=16,color=navy,bold=False,anchor='la'):
    font=ImageFont.truetype(str(fontdir/('Arial Bold.ttf' if bold else 'Arial.ttf')),round(sz*S))
    draw.text((x*S,y*S),s,font=font,fill=color,anchor=anchor)
def line(points,col,width=1):
    draw.line([(round(a*S),round(b*S)) for a,b in points],fill=col,width=max(1,round(width*S)),joint='curve')
def dot(x,y,r,col):
    draw.ellipse([round((x-r)*S),round((y-r)*S),round((x+r)*S),round((y+r)*S)],fill=col)
def charge(x,y,col,sign,r=6):
    dot(x,y,r,col);line([(x-r*.55,y),(x+r*.55,y)],'white',1.2)
    if sign=='+':line([(x,y-r*.55),(x,y+r*.55)],'white',1.2)
text(53,32,'Five architrinos breathing about a fixed midpoint',32,bold=True)
text(54,81,'Periodic solution under smooth short-range reception. All five positions are free to evolve.',17,muted)
line([(54,120),(1146,120)],grid)
text(56,146,'Position over two periods',19,bold=True)
text(747,146,'Five instants in one cycle',19,bold=True)
left,right,top,bottom=96,661,223,495
limit=np.ceil(max(abs(x).ravel())*10)/10
X=lambda a:left+(right-left)*a/(2*period)
Y=lambda v:(top+bottom)/2-(bottom-top)*v/(2*limit)
text(left-2,198,'Position',14,muted)
for y in np.linspace(-limit,limit,5):
    line([(left,Y(y)),(right,Y(y))],grid)
    text(left-12,Y(y),f'{y:.2f}'.rstrip('0').rstrip('.') if y!=0 else '0',14,muted,anchor='rm')
for a in [0,.5,1,1.5,2]:
    px=X(a*period);line([(px,top),(px,bottom)],grid)
    text(px,bottom+11,f'{a:g}',14,muted,anchor='ma')
text((left+right)/2,bottom+38,'Elapsed periods',15,muted,anchor='ma')
for i in range(5):
    col=rust if i%2 else jade
    line(list(zip([X(v) for v in t],[Y(v) for v in x[i]])),col,2.4 if i!=2 else 1.8)
rx,rr=810,1145
for frac,y in zip([0,.125,.25,.375,.5],[232,288,344,400,456]):
    text(783,y,f'{frac:g} P',14,muted,anchor='rm')
    line([(rx,y),(rr,y)],grid)
    line([((rx+rr)/2,y-15),((rx+rr)/2,y+15)],'#b9c8cd')
    for i,v in enumerate(paths([frac*period])[:,0]):
        xx=(rx+rr)/2+v/limit*(rr-rx)/2
        charge(xx,y,jade if i%2==0 else rust,'+' if i%2==0 else '-',5.6)
text((rx+rr)/2,497,'Fixed center',14,muted,anchor='ma')
charge(777,541,jade,'+',7);text(792,541,'Positive',15,anchor='lm')
charge(908,541,rust,'-',7);text(923,541,'Negative',15,anchor='lm')
line([(54,581),(1146,581)],grid)
text(55,601,'Period 6.17095',16,bold=True)
text(252,601,'Minimum neighboring gap ≈ 0.038',16,bold=True)
text(630,601,'Wake speed and interaction length are one.',15,muted)
out=root/'content/assets/images/codex-generated/smooth-reception-standing-five.png'
image.save(out,optimize=True)
print(out,x.min(),x.max(),np.min(np.diff(x,axis=0)))
