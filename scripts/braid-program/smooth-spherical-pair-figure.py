"""Plot the exact spherical release and three measured leader-frame trajectories."""
import argparse
import json
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont


COLORS = ['#006f69', '#ab4426', '#6f51a0']
INK = '#1b303b'
MUTED = '#536670'
GRID = '#dce4e7'
SCALE = 2


def make_figure(launch, path_data, output):
    witness = json.loads(launch.read_text())['witness']
    data = np.load(path_data)
    positions, time = data['x'], data['t']
    starts, velocities = np.array(witness['x']), np.array(witness['v'])
    assert len(witness['pairs']) == 3 and np.allclose(positions[0], starts)
    canvas = Image.new('RGB', (1200*SCALE, 596*SCALE), 'white')
    pen = ImageDraw.Draw(canvas)

    def label(x, y, message, size, color=INK, bold=False, anchor='la'):
        font = ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial' + (' Bold' if bold else '') + '.ttf', size*SCALE)
        pen.text((x*SCALE,y*SCALE), message, font=font, fill=color, anchor=anchor)

    def line(points, color, width=1):
        pen.line([(round(x*SCALE),round(y*SCALE)) for x,y in points], fill=color, width=width*SCALE, joint='curve')

    def circle(x, y, r, color, fill=None):
        pen.ellipse([(int((x-r)*SCALE),int((y-r)*SCALE)),(int((x+r)*SCALE),int((y+r)*SCALE))],fill=fill,outline=color,width=SCALE)

    label(32,24,'Three winding pairs from one spherical release',32,bold=True)
    label(32,72,'Six tangent velocities at release. All six members subsequently move freely under smooth short-range reception.',17,MUTED)
    for index,(title,note) in enumerate([('Release on the sphere','Orthographic projection, radius 24'),('Winding around each leader','Transverse position in each leader’s frame'),('Separation within each pair','First 128 normalized time units')]):
        x=[32,393,788][index]
        label(x,136,title,21,bold=True)
        label(x,168,note,14,MUTED)

    a,b = np.array([1.,0.,0.]),np.array([0.,1.,0.])
    circle(181,330,120,GRID)
    line([(61,330),(301,330)],GRID)
    for angle in [0,np.pi/3,2*np.pi/3]:
        grid=np.linspace(0,2*np.pi,160)
        u=120*np.cos(grid); w=32*np.sin(grid)
        line(np.column_stack([181+np.cos(angle)*u-np.sin(angle)*w,330+np.sin(angle)*u+np.cos(angle)*w]),GRID)
    for d in [-2,-1,0,1,2]:
        shade = '#9dadb5' if d==0 else GRID
        line([(411,330-53*d),(755,330-53*d)],shade)
        line([(583+53*d,197),(583+53*d,463)],shade)
        if d and d%2==0:
            label(583+53*d,470,str(d),12,MUTED,anchor='ma')
        label(402,330-53*d,str(d),11,MUTED,anchor='rm')
    for d in range(0,11,2):
        y=454-d*25
        line([(817,y),(1165,y)],GRID)
        label(809,y,str(d),12,MUTED,anchor='rm')
    for tick in [0,32,64,96,128]:
        x=817+348*tick/128
        label(x,470,str(tick),12,MUTED,anchor='ma')
    for index, pair in enumerate(witness['pairs']):
        i,j=pair['leader'],pair['trailer']
        color=COLORS[index]
        for k in [i,j]:
            x,y=181+5*(starts[k]@a),330-5*(starts[k]@b)
            dx,dy=11*(velocities[k]@a),-11*(velocities[k]@b)
            line([(x,y),(x+dx,y+dy)],color,2)
            unit=np.array([dx,dy])/np.hypot(dx,dy);normal=unit[::-1]*[-1,1]
            end=np.array([x+dx,y+dy])
            line([end-6*unit+3*normal,end,end-6*unit-3*normal],color,2)
            circle(x,y,3,color,color if k==i else 'white')
        axis=velocities[i]/np.linalg.norm(velocities[i])
        first=np.eye(3)[np.argmin(abs(axis))];first-=axis*(first@axis);first/=np.linalg.norm(first)
        second=np.cross(axis,first)
        mask=time<=128
        relative=positions[mask,j]-positions[mask,i]
        x=583+53*((relative*first).sum(axis=1));y=330-53*((relative*second).sum(axis=1))
        assert min(x)>410 and max(x)<756 and min(y)>190 and max(y)<465
        line(np.column_stack([x,y]),color,1)
        circle(x[0],y[0],3,color,color)
        gap=np.linalg.norm(relative,axis=1)
        line(np.column_stack([817+348*time[mask]/128,454-25*gap]),color,2)
        line([(370+156*index,524),(393+156*index,524)],color,3)
        label(401+156*index,524,f'Pair {index+1}',15,color,anchor='lm')
    label(32,565,'Curves show calculated trajectories. All-time binding follows separately from negative relative energies and the exclusion of signals between pairs.',15,MUTED)
    canvas.save(output)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    for name in ['launch','paths','out']:
        parser.add_argument('--'+name,required=True,type=Path)
    args=parser.parse_args()
    make_figure(args.launch,args.paths,args.out)
