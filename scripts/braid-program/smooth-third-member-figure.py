"""Plot the energy transfer during the third-member encounter and the captured pair's gap."""
import argparse
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont

def render(paths,out):
    data=np.load(paths);t=data['t'];e=data['E'];r=data['radius']
    assert np.all(np.diff(t)>0) and abs(e[0]-.02392386176)<1e-8 and abs(e[-1]+.002)<1e-8
    s=2;im=Image.new('RGB',(1152*s,564*s),'white');g=ImageDraw.Draw(im)
    dark='#1b303b';muted='#4f626d';teal='#006c68';rust='#a64229';grid='#dce4e7'
    def label(x,y,text,size,color=dark,bold=False,anchor='la'):
        font=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial'+(' Bold' if bold else '')+'.ttf',size*s)
        g.text((x*s,y*s),text,font=font,fill=color,anchor=anchor)
    def line(pts,c,w=1):
        g.line([(round(x*s),round(y*s)) for x,y in pts],fill=c,width=w*s,joint='curve')
    label(32,24,'A third member captures a scattering pair',30,bold=True)
    label(32,72,'The same two incoming paths separate forever when the passing member is removed.',17,muted)
    label(42,129,'Energy relative to the first leader',20,bold=True)
    label(615,129,'Separation after capture',20,bold=True)
    label(42,162,'Two additional receptions act during the shaded interval.',14,muted)
    label(615,162,'Five wide excursions over 250,000 time units.',14,muted)
    def xl(v):return 96+(v+1)*421/1.2
    def yl(v):return 433-(v+.005)*225/.065
    def xr(v):return 678+v*425/250000
    def yr(v):return 433-v*225/1000
    g.rectangle([(xl(-.678138031891)*s,yl(.06)*s),(xl(0)*s,yl(-.005)*s)],fill='#eef7f6')
    for val in [0,.01,.02,.03,.04,.05,.06]:
        y=yl(val);line([(96,y),(517,y)],muted if val==0 else grid)
        label(86,y,format(val,'.3f'),12,muted,anchor='rm')
    for val in [-1,-.8,-.6,-.4,-.2,0,.2]:
        x=xl(val);label(x,447,format(val,'.1f'),12,muted,anchor='ma')
    for val in [0,250,500,750,1000]:
        y=yr(val);line([(678,y),(1103,y)],grid);label(666,y,str(val),12,muted,anchor='rm')
    for val in [0,50000,100000,150000,200000,250000]:
        x=xr(val);label(x,447,str(val//1000)+'k' if val else '0',12,muted,anchor='ma')
    pick=(t>-1)&(t<.2)
    tt=np.r_[-1,t[pick],.2];ee=np.interp(tt,t,e)
    line(np.column_stack((xl(tt),yl(ee))),teal,3)
    pick=t>=0
    line(np.column_stack((xr(t[pick]),yr(r[pick]))),rust,2)
    label(302,481,'Time relative to last reception',14,muted,anchor='ma')
    label(889,481,'Time since last reception',14,muted,anchor='ma')
    label(32,528,'Calculated trajectories under Smooth short-range reception. The all-time result follows independently from interval bounds on the encounter and both tails.',14,muted)
    im.save(out)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--paths',type=Path,required=True);p.add_argument('--out',type=Path,required=True)
    a=p.parse_args();render(a.paths,a.out)
