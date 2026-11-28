"""Probability of permanent winding on release at different separations."""
import argparse
import json
from pathlib import Path
import runpy

import numpy as np
from PIL import Image, ImageFont, ImageDraw
from flint import ctx

directory=Path(__file__).resolve().parent
fixed=runpy.run_path(str(directory/'smooth-isotropic-fast-pair.py'))
band=runpy.run_path(str(directory/'smooth-isotropic-speed-band.py'))
X=lambda r:105+1040*np.log2(r*16)/10
Y=lambda p:455-347*(np.log10(p)+2)/5
def controls():
    assert X(.0625)==105 and X(64)==1145 and Y(.01)==455 and Y(1000)==108
    assert 557<1e6*float(fixed['exact'](4))<558 and 394<1e6*band['fraction'](4)<396
    print('Known log-scale endpoints and probability values at separation four passed.')

def draw(one,two,out):
    ctx.prec=144;scale=2
    im=Image.new('RGB',(1220*scale,600*scale),'white');c=ImageDraw.Draw(im)
    fontdir=Path('/System/Library/Fonts/Supplemental')
    ink='#20353e';muted='#536973';grid='#d9e2e4';colors=['#006980','#ad482c']
    def txt(x,y,v,size=16,anchor='la',bold=False,color=ink):
        fn='Arial Bold.ttf' if bold else 'Arial.ttf'
        c.text((x*scale,y*scale),v,fill=color,font=ImageFont.truetype(str(fontdir/fn),size*scale),anchor=anchor)
    def line(pts,color,w=1):
        c.line([(round(x*scale),round(y*scale)) for x,y in pts],color,width=w*scale)
    def marker(x,y,color):
        r=4
        c.ellipse(((x-r)*scale,(y-r)*scale,(x+r)*scale,(y+r)*scale),fill='white',outline=color,width=2*scale)
    txt(40,18,'Which release separations favor permanent winding?',31,bold=True)
    txt(41,66,'Qualifying opposite pairs per million releases with independently isotropic directions',19)
    for n in [.01,.1,1,10,100,1000]:
        y=Y(n);line([(105,y),(1145,y)],grid)
        txt(90,y,f'{n:g}',15,anchor='rm',color=muted)
    for r,v in zip([1/16,1/8,1/4,1/2,1,2,4,8,16,32,64],['1/16','1/8','1/4','1/2','1','2','4','8','16','32','64']):
        x=X(r);line([(x,108),(x,455)],grid);txt(x,467,v,15,anchor='ma',color=muted)
    xx=np.geomspace(1/16,64,241)
    yy=[np.array([float(fixed['exact'](r)) for r in xx]),np.array([band['fraction'](r,64) for r in xx])]
    for idx,(cval,rec,growth) in enumerate(zip(colors,(one,two),yy)):
        line([(X(r),Y(1e6*v)) for r,v in zip(xx,growth)],cval,3)
        for r,n in zip(rec['gaps'],rec['counts']):
            if n:marker(X(r),Y(1e6*n/(rec.get('ensemble') or rec['count'])),cval)
    txt(625,497,'Initial separation in weakening lengths',17,anchor='ma')
    for x,color,label in [(96,colors[0],'Equal speeds of 3'),(390,colors[1],'Independent speeds from 2.5 to 3.5')]:
        line([(x,545),(x+28,545)],color,3);txt(x+38,545,label,17,anchor='lm')
    marker(861,545,muted);txt(875,545,'67.1 million draws per gap',17,anchor='lm')
    txt(42,576,'Lines give angular probabilities. A zero-count sample at 1/16 in the variable-speed ensemble has no logarithmic marker.',14,color=muted)
    im.resize((1586,780),Image.Resampling.LANCZOS).save(out,optimize=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true');p.add_argument('--fixed',type=Path);p.add_argument('--band',type=Path);p.add_argument('--out',type=Path);args=p.parse_args()
    if args.controls:controls()
    else:draw(json.loads(args.fixed.read_text()),json.loads(args.band.read_text()),args.out)
