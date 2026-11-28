"""Continuous closest/farthest approaches on saved position-and-velocity Hermite spans."""
import argparse
import json
from pathlib import Path
import numpy as np
from numpy.polynomial import polynomial as poly


def coeff(x,v,t):
    h=np.diff(t)[:,None]
    return np.stack([x[:-1],h*v[:-1],3*np.diff(x,axis=0)-h*(2*v[:-1]+v[1:]),
                     -2*np.diff(x,axis=0)+h*(v[:-1]+v[1:])],axis=1)


def points(x,v,t):
    spans=coeff(x,v,t);ans=[]
    for i,P in enumerate(spans):
        D=P[1:]*np.arange(1,4)[:,None]
        g=sum(np.convolve(P[:,k],D[:,k]) for k in range(P.shape[1]))
        if np.max(abs(g))<1e-26:continue
        for z in poly.polyroots(g):
            if abs(z.imag)>1e-8 or not (-1e-11<=z.real<1-1e-11):continue
            u=max(0.,z.real);p=poly.polyval(u,P)
            kind='min' if poly.polyval(u,poly.polyder(g))>0 else 'max'
            ans.append(dict(t=float(t[i]+u*(t[i+1]-t[i])),d=float(np.linalg.norm(p)),kind=kind,gap=p.tolist()))
    return ans



def signed_turns(t,x,v):
    # The positive transverse ray is the branch cut; slopes distinguish winding
    # from alternating passages even when closest approaches occupy substeps.
    cross=[];n=0;direction=np.array([0,2,3])/np.sqrt(13)
    for i,P in enumerate(coeff(x,v,t)):
        for root in poly.polyroots(P[:,0]):
            if abs(root.imag)>1e-9 or not (-1e-12<=root.real<1-1e-12):continue
            u=max(0.,root.real);dx=poly.polyval(u,poly.polyder(P[:,0]))/(t[i+1]-t[i])
            y=poly.polyval(u,P)@direction
            if abs(dx)<1e-14 or abs(y)<1e-14:continue
            sign=1 if -dx/y>0 else -1
            if y>0:n+=sign
            cross.append(dict(t=float(t[i]+u*(t[i+1]-t[i])),transverse=float(y),orientation=sign))
    a=np.remainder(np.arctan2(x[[0,-1]]@direction,x[[0,-1],0])-np.pi/2,2*np.pi)
    return float(n+(a[1]-a[0])/(2*np.pi)),cross

def main():
    p=argparse.ArgumentParser();p.add_argument('--control',action='store_true');p.add_argument('--input',type=Path)
    p.add_argument('--output',type=Path,required=True);args=p.parse_args()
    if args.control:
        t=np.linspace(0,2,8);x=np.stack((t-.97,np.full_like(t,.3),np.full_like(t,-.4)),axis=1)
        v=np.zeros_like(x);v[:,0]=1;ext=points(x,v,t)
        assert len(ext)==1 and abs(ext[0]['t']-.97)<1e-13 and abs(ext[0]['d']-.5)<1e-13
        theta=np.linspace(.17,4*np.pi+.17,81);b=np.array([0,2,3])/np.sqrt(13)
        xx=np.cos(theta)[:,None]*[1,0,0]+np.sin(theta)[:,None]*b
        vv=-np.sin(theta)[:,None]*[1,0,0]+np.cos(theta)[:,None]*b
        turns,hits=signed_turns(theta,xx,vv);assert abs(turns-2)<1e-12 and len(hits)==4
        out=dict(control='manufactured oblique flyby and two directed turns',observed=ext[0],turns=turns)
    else:
        with args.input.open('rb') as inp:lines=inp.readlines()
        if lines and not lines[-1].endswith(b'\n'):lines.pop()
        data=np.genfromtxt(lines,names=True,delimiter=',');t=data['t']
        x=np.array([data[k] for k in ('gap_x','gap_y','gap_z')]).T
        v=np.array([data[k] for k in ('vx','vy','vz')]).T
        turns,cross=signed_turns(t,x,v)
        out=dict(end=t[-1],projectedTurns=turns,axialCrossings=cross,pair=points(x,v,t),baseline=points(data['ref_gap'][:,None],data['ref_velocity'][:,None],t),
                 maximumOutOfInputPlane=float(max(abs(3*x[:,1]-2*x[:,2]))/np.sqrt(13)),
                 maximumCenterShift=float(max(np.linalg.norm(np.array([data[k] for k in ('center_x','center_y','center_z')]),axis=0))))
    args.output.write_text(json.dumps(out,indent=2))
if __name__=='__main__':main()
