"""Render the direct trajectory and verified Floquet survey for the translating family."""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont

root=Path(__file__).resolve().parents[2]
raw=root/".local-data/smooth-reception-flight-2026-11-23/axial"
destination=root/"content/assets/images/codex-generated/smooth-reception-translating-axial-breather.png"
wave=np.genfromtxt(raw/"example-wave.csv",delimiter=",",names=True)
coarse=np.genfromtxt(raw/"transverse-grid-n1024.csv",delimiter=",",names=True)
fine=np.genfromtxt(raw/"transverse-grid-n4096.csv",delimiter=",",names=True)
if len(fine)!=78684 or not np.array_equal(coarse["U"],fine["U"]) or not np.array_equal(coarse["beta"],fine["beta"]):
    raise ValueError("incomplete or mismatched transverse grids")
excess=np.abs(fine["trace"])-2
marked=(excess>1e-4)&(np.abs(coarse["trace"]-fine["trace"])<.05*excess)&(np.abs(fine["half_determinant_defect"])<1e-7)
growth=np.arccosh(np.abs(fine["trace"][marked])/2)
if marked.sum()!=177: raise ValueError("review changed resonance count before rendering")
scale=2
img=Image.new("RGB",(1200*scale,720*scale),"white")
draw=ImageDraw.Draw(img)
dark="#183342"; muted="#546b77"; grid="#dce4e6"; teal="#007f7d"; red="#b65026"; pale="#f2f6f6"
fontdir=Path("/System/Library/Fonts/Supplemental")
def text(x,y,s,size=14,fill=dark,bold=False,anchor="la"):
    face=ImageFont.truetype(str(fontdir/("Arial Bold.ttf" if bold else "Arial.ttf")),round(size*scale))
    draw.text((x*scale,y*scale),s,font=face,fill=fill,anchor=anchor)
def line(points,color,width=1):
    draw.line([(round(x*scale),round(y*scale)) for x,y in points],fill=color,width=max(1,round(width*scale)),joint="curve")
def rect(x0,y0,x1,y1,color):
    draw.rectangle((x0*scale,y0*scale,x1*scale,y1*scale),fill=color)
def dot(x,y,r,color,outline=None):
    draw.ellipse(((x-r)*scale,(y-r)*scale,(x+r)*scale,(y+r)*scale),fill=color,outline=outline,width=3 if outline else 1)
class Axis:
    def __init__(self,box,xlim,ylim):
        self.left,self.top,self.right,self.bottom=box;self.xlo,self.xhi=xlim;self.ylo,self.yhi=ylim
    def xy(self,x,y):
        return (self.left+(x-self.xlo)*(self.right-self.left)/(self.xhi-self.xlo),
                self.bottom-(y-self.ylo)*(self.bottom-self.top)/(self.yhi-self.ylo))
    def frame(self,xticks,yticks,xlabel,ylabel,bg=None):
        if bg: rect(self.left,self.top,self.right,self.bottom,bg)
        for v in yticks:
            _,y=self.xy(0,v);line([(self.left,y),(self.right,y)],grid,1)
            text(self.left-9,y,f"{v:g}",12,muted,anchor="rm")
        for v in xticks:
            x,_=self.xy(v,0);line([(x,self.bottom),(x,self.bottom+5)],muted)
            text(x,self.bottom+9,f"{v:g}",12,muted,anchor="ma")
        line([(self.left,self.top),(self.left,self.bottom),(self.right,self.bottom)],"#9daeb5")
        text((self.right+self.left)/2,self.bottom+29,xlabel,13,anchor="ma")
        text(self.left,self.top-22,ylabel,12,muted)
    def series(self,x,y,color,w):
        line([self.xy(a,b) for a,b in zip(x,y)],color,w)
text(60,35,"A separated axial breather",32,bold=True)
text(61,85,"Opposite polarities with a freely coasting leader   ·   smooth spatial reception, sharp wake arrivals   ·   cƒ = K = ℓ = 1",16,muted)
line([(60,121),(1140,121)],grid)
text(78,145,"Two wake hits select a gap",20,bold=True)
ax=Axis((86,215,536,352),(0,6),(-.16,.43))
ax.frame([0,1,2,3,4,5,6],[-.1,0,.1,.2,.3,.4],"Gap D","Gap acceleration")
d=np.linspace(.02,6,500); old=d/(1+d*d)**1.5;young=-3*d/(9+d*d)**1.5
ax.series(d,old,red,2);ax.series(d,young,teal,2);ax.series(d,old+young,dark,2.8)
for x,color,label in [(238,red,"Older hit"),(341,teal,"Younger hit"),(460,dark,"Sum")]:
    line([(x,188),(x+16,188)],color,2.5);text(x+20,188,label,11.5,muted,anchor="lm")
ds=np.sqrt(3**(2/3)*(1+3**(2/3)))
x,y=ax.xy(ds,0);dot(x,y,3.7,dark);line([(x+3,y-3),(x+43,y-34)],muted)
text(x+46,y-44,"D* = 2.531",12,dark)
text(78,429,"Two cycles measured from individual hits",20,bold=True)
tr=Axis((86,497,536,610),(0,55),(1.35,4.25))
tr.frame([0,10,20,30,40,50],[1.5,2,2.5,3,3.5,4],"Time","Gap D")
_,yy=tr.xy(0,ds)
for xx in range(87,534,10):line([(xx,yy),(xx+5,yy)],"#a5b9bd")
tr.series(wave["t"],wave["D"],teal,2.6)
text(534,464,"U = 2, β = 0.10, period 27.4770",12,muted,anchor="ra")
text(650,145,"Sampled transverse resonances",20,bold=True)
sp=Axis((674,215,1135,534),(1.025,2.65),(0,1.03))
sp.frame([1.1,1.4,1.7,2,2.3,2.6],[0,.2,.4,.6,.8,1],"Leader speed U","Available well energy fraction β",pale)
colors=np.array([[242,174,75],[202,83,44],[119,24,57]])
def color(g):
    q=np.clip(g/.07,0,1)*2;k=min(1,int(q));t=q-k
    return tuple(np.round((1-t)*colors[k]+t*colors[k+1]).astype(int))
for u,f,g in zip(fine["U"][marked],fine["beta"][marked],growth):
    x,y=sp.xy(u,f);rect(x-1.6,y-1.6,x+1.6,y+1.6,color(g))
x,y=sp.xy(2,.1);dot(x,y,4.5,"white",teal)
line([(x+3,y-4),(x+20,y-22)],teal);text(x+24,y-24,"Measured orbit",12,teal,anchor="lm")
for j in range(260):rect(757+j,596,758+j,606,color(.07*j/259))
text(752,601,"0",11,muted,anchor="rm");text(1022,601,"0.07",11,muted,anchor="lm")
text(887,615,"Logarithmic growth per cycle",12,muted,anchor="ma")
line([(60,667),(1140,667)],grid)
text(60,683,"Markers show 177 of 78,684 sampled orbits with a resolved transverse Floquet trace excess above 0.0001. The full speed survey extends to U = 6.",12.4,muted)
img.save(destination,optimize=True)
