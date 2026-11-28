"""Summarize matched periodic launches and plot the robust early coasting window."""
import argparse
import json
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont


def magnitude(x):
    return np.linalg.norm(x, axis=-1)


def state_change(frame, first):
    velocity = frame[:, 6:9]
    initial = first[:, 6:9]
    change = magnitude(velocity - initial)
    delta_speed = magnitude(velocity) - magnitude(initial)
    deviation = magnitude(frame[:, 3:6] - first[:, 3:6] - frame[0, 0]*initial)
    angle = np.degrees(np.arctan2(magnitude(np.cross(velocity, initial)), (velocity*initial).sum(axis=1)))
    return dict(t=float(frame[0, 0]), median=float(np.median(change)), p95=float(np.quantile(change,.95)),
                maximum=float(change.max()), rms=float(np.sqrt(np.mean(change**2))),
                speeding=int((delta_speed>0).sum()), min_speed=float(magnitude(velocity).min()),
                max_displacement=float(deviation.max()), max_turn=float(angle.max()))


def read_trace(path):
    trace = np.loadtxt(path, delimiter=',', skiprows=1).reshape(-1,1024,9)
    if not np.all(trace[:,:,1] == np.arange(1024)) or np.any(np.diff(trace[:,0,0])<=0):
        raise ValueError(f"Invalid member order or frame times in {path}")
    return trace


def mesh_difference(fine, coarse):
    common=[]
    for row in coarse:
        where=np.flatnonzero(np.isclose(fine[:,0,0], row[0,0], rtol=0, atol=1e-14))
        if len(where)!=1: continue
        diff=fine[where[0]]-row
        dx=magnitude(diff[:,3:6]); dv=magnitude(diff[:,6:9])
        common.append(dict(t=float(row[0,0]),position_max=float(dx.max()),velocity_max=float(dv.max()),
                           velocity_rms=float(np.sqrt(np.mean(dv**2)))))
    return common


def collect(base):
    report={'field':{},'coast':{},'mesh':{}}
    curves={}
    for label,prefix in [('side_0.15','field'),('side_1.5','reference')]:
        accelerations=[]
        for seed in range(201,205):
            z=np.genfromtxt(base/'coast'/f'{prefix}{seed}.csv',names=True,delimiter=',')
            a=magnitude(np.column_stack([z[name] for name in ['ax','ay','az']]))
            accelerations.extend(a)
            report['field'][f'{label}_seed_{seed}']=dict(roots=int(z['roots'].sum()),
                reversed=int(z['negativeJ'].sum()),winding_self=int(z['selfMoving'].sum()),
                median=float(np.median(a)),q95=float(np.quantile(a,.95)),maximum=float(a.max()))
        curves[label]=np.sort(accelerations)
    traces={}
    for path in sorted((base/'weak').glob('coast*.csv')):
        trace=read_trace(path)
        if len(trace)>1:
            traces[path.stem]=trace
            report['coast'][path.stem]=[state_change(row,trace[0]) for row in trace]
    for fine,coarse in [('coast201-refined','coast201-extended'),('coast201-h625e8','coast201-h125e7')]:
        if fine in traces and coarse in traces:
            report['mesh'][fine+'_vs_'+coarse]=mesh_difference(traces[fine],traces[coarse])
    return report,curves


def figure(path, report, curves):
    factor=2
    pic=Image.new('RGB',(1120*factor,440*factor),'white')
    d=ImageDraw.Draw(pic)
    def line(points,color,width=2):
        d.line([(round(factor*x),round(factor*y)) for x,y in points], fill=color,width=round(factor*width))
    def label(x,y,s,size=15,bold=False,anchor='la'):
        font=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial'+(' Bold' if bold else '')+'.ttf',size*factor)
        d.text((x*factor,y*factor),s,font=font,fill='#1c3440',anchor=anchor)
    blue,orange='#23617c','#ac572f'
    left,right,w,top,h=69,640,402,96,210
    label(left,20,'Acceleration at release',22,True)
    label(right,20,'Change in velocity after release',22,True)
    label(left,61,'Share of members at or below each magnitude',15)
    label(right,61,'Velocity change in units of field speed',15)
    for y in np.linspace(0,1,5):
        for x in [left,right]:line([(x,top+h*(1-y)),(x+w,top+h*(1-y))],'#dae1e4',1)
        label(left-8,top+h*(1-y),f'{y:.0%}',13,anchor='rm')
        label(right-8,top+h*(1-y),f'{.04*y:.2f}',13,anchor='rm')
    for decade in range(5):
        label(left+decade/4*w,top+h+9,f'{10**decade:,}',13,anchor='ma')
    for key,color in [('side_1.5',orange),('side_0.15',blue)]:
        a=curves[key]
        idx=np.linspace(0,len(a)-1,1000,dtype=int)
        line([(left+np.clip(np.log10(a[i]),0,4)/4*w,top+h*(1-(i+1)/len(a))) for i in idx],color,2.8)
    label(left+w/2,350,'Acceleration magnitude (log scale)',16,anchor='ma')
    for num in range(6):label(right+w*num/5,top+h+9,str(num),13,anchor='ma')
    history=report['coast']['coast201-h625e8']
    for key,color in [('median',blue),('p95',orange)]:
        line([(right+r['t']/5e-5*w,top+h*(1-r[key]/.04)) for r in history],color,2.8)
    label(right+w/2,350,'Time since release (units of 0.00001)',16,anchor='ma')
    for x,s,color in [(left,'Side 1.5',orange),(left+145,'Side 0.15',blue),
                      (right,'Median',blue),(right+145,'95th percentile',orange)]:
        line([(x,403),(x+24,403)],color,3)
        label(x+34,392,s,15)
    pic.resize((1344,528),Image.Resampling.LANCZOS).save(path,optimize=True)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--base',type=Path,default=Path('.local-data/smooth-fast-cube'))
    p.add_argument('--control',action='store_true')
    p.add_argument('--figure',type=Path)
    args=p.parse_args()
    if args.control:
        row=np.array([[0.,0,1,0,0,0,3,0,0]])
        t=row.copy();t[0,0]=1;t[0,3]=3;t[0,7]=4
        got=state_change(t,row)
        assert got['median']==4 and got['min_speed']==5 and got['max_displacement']==0
        assert abs(got['max_turn']-53.13010235415598)<1e-10
        print("Known 3-4-5 velocity turn, norm change and zero position deviation passed.")
    else:
        result,curves=collect(args.base)
        (args.base/'summary.json').write_text(json.dumps(result,indent=2)+'\n')
        if args.figure:figure(args.figure,result,curves)
