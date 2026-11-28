"""Transverse first variation and angular orientation at every coherent axial passage."""
import argparse
import importlib.util
import json
from pathlib import Path
import numpy as np
from numpy.polynomial import polynomial as poly
# The extrema helper has no import-time execution.
p=Path(__file__).with_name('smooth-local-pair-extrema.py');l=importlib.util.spec_from_file_location('events',p);events=importlib.util.module_from_spec(l);l.loader.exec_module(events)


def predict(t,x,v,g,w):
    ref=events.coeff(x[:,None],v[:,None],t)
    response=events.coeff(g,w,t)
    b=np.array([0.,2.,3.])/np.sqrt(13);rows=[];n=0
    for j,(P,U) in enumerate(zip(ref,response)):
        p=P[:,0]
        for z in poly.polyroots(p):
            if abs(z.imag)>1e-7 or not (-1e-12<=z.real<1-1e-12):continue
            u=max(0.,z.real)
            delta=poly.polyval(u,U);dx=poly.polyval(u,poly.polyder(p))/(t[j+1]-t[j]);y=delta@b
            if abs(dx)<1e-10 or y==0:raise ValueError('degenerate crossing')
            orient=1 if -dx/y>0 else -1
            if y>0:n+=orient
            rows.append(dict(t=t[j]+u*(t[j+1]-t[j]),transverseVariation=y,orientation=orient,
                             nominalAxialSpeed=dx,axialTimeVariation=-delta[0]/dx))
    ends=np.where(x[[0,-1]]>0,3*np.pi/2,np.pi/2)
    return dict(crossings=rows,netInfinitesimalPositiveKickTurns=n+(ends[1]-ends[0])/(2*np.pi),end=t[-1],
                largestSampledGapDerivative=max(np.linalg.norm(g,axis=1)))


def main():
    a=argparse.ArgumentParser();a.add_argument('--control',action='store_true');a.add_argument('--input',type=Path);a.add_argument('--output',type=Path,required=True)
    args=a.parse_args()
    if args.control:
        t=np.linspace(.17,4*np.pi+.17,97);b=np.array([0,2,3])/np.sqrt(13)
        r=predict(t,np.cos(t),-np.sin(t),np.sin(t)[:,None]*b,np.cos(t)[:,None]*b)
        assert r['netInfinitesimalPositiveKickTurns']==2 and [v['orientation'] for v in r['crossings']]==[1,1,1,1]
        out=dict(control='known two circuits of a thin ellipse',turns=r['netInfinitesimalPositiveKickTurns'])
    else:
        d=np.genfromtxt(args.input,names=True,delimiter=',')
        g=np.stack([d[k] for k in ('gap_dx','gap_dy','gap_dz')],axis=1);w=np.stack([d[k] for k in ('dvx','dvy','dvz')],axis=1)
        out=predict(d['t'],d['ref_gap'],d['ref_velocity'],g,w)
    args.output.write_text(json.dumps(out,indent=2))
if __name__=='__main__':main()
