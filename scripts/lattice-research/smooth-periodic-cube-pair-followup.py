"""Pair midpoint transport and dates of recurring gap extrema on selected traces."""

import argparse
import json
from pathlib import Path
import runpy

import numpy as np
from numpy.polynomial import polynomial as poly
from scipy.signal import find_peaks

obs = runpy.run_path(str(Path(__file__).with_name('smooth-periodic-cube-observables.py')))


def dense_turn(a, b, va, vb, h, length):
    """Stationary gaps of one cubic Hermite step on an unchanged image branch."""
    if not np.array_equal(np.rint(a/length),np.rint(b/length)):
        return []
    change=b-a
    c=np.array([a-length*np.rint(a/length),h*va,3*change-h*(2*va+vb),-2*change+h*(va+vb)])
    rc=np.zeros(6)
    for axis in c.T:
        term=poly.polymul(axis,poly.polyder(axis));rc[:len(term)]+=term
    out=[]
    for z in poly.polyroots(rc):
        if abs(z.imag)>1e-7 or not -1e-9<=z.real<=1+1e-9:continue
        z=np.clip(z.real,0.,1.);r=poly.polyval(z,c)
        if np.max(np.abs(r))>length/2+1e-10:continue
        out.append((z,float(np.linalg.norm(r)),int(np.sign(poly.polyval(z,poly.polyder(rc))))))
    return out


def extrema(time,r,v,length,prominence,minimum):
    g=np.linalg.norm(r-length*np.rint(r/length),axis=1)
    idx=find_peaks(-g if minimum else g, prominence=prominence)[0]
    out=[]
    for i in idx:
        cand=[]
        for k in (i-1,i):
            h=time[k+1]-time[k]
            for u,gap,kind in dense_turn(r[k],r[k+1],v[k],v[k+1],h,length):
                if kind==(1 if minimum else -1):cand.append((time[k]+h*u,gap))
        if cand:
            tt,gg=min(cand,key=lambda q:abs(q[0]-time[i]));method='Hermite'
        else:
            tt,gg=time[i],g[i];method='sample or periodic-face cusp'
        out.append({'t':float(tt),'gap':float(gg),'at_sample':float(time[i]),'method':method})
    return out


def time_offsets(a,b,end):
    aa=np.array([r['t'] for r in a]);bb=np.array([r['t'] for r in b]);pairs=[]
    if len(aa) and len(bb):
        dist=np.abs(aa[:,None]-bb[None]);ab=dist.argmin(axis=1);ba=dist.argmin(axis=0)
        for i,j in enumerate(ab):
            if ba[j]==i:pairs.append((float(aa[i]),float(bb[j])))
    res=[]
    for left in np.arange(0,end,10):
        right=min(end,left+10);group=[(x,y) for x,y in pairs if left<=(x+y)/2<right]
        delta=[y-x for x,y in group]
        res.append(dict(window=[float(left),float(right)],mutual_closest_pairs=group,
            extrema_count_0=int(np.sum((aa>=left)&(aa<right))),extrema_count_1=int(np.sum((bb>=left)&(bb<right))),
            signed_offset=delta,median_abs_offset=float(np.median(np.abs(delta))) if delta else None,
            max_abs_offset=float(np.max(np.abs(delta))) if delta else None))
    return res


def analyze(file, stop=None):
    status=json.loads(file.with_suffix('.json').read_text());L=status['L']
    time,p,x,v=obs['read_history'](file)
    if stop is not None:
        keep=time<=stop;time,p,x,v=time[keep],p,x[keep],v[keep]
    geom=obs['Geometry'](x,p,L);d=geom.distances();nearest,nn,mu=geom.graph(d)
    pairs=[(0,1)] if len(p)==2 else [(0,3),(1,2)]
    wind=np.floor(x/L).astype(int);out={'ID':file.stem,'length':L,'T':time[-1],'members':[],'pairs':[]};all_centers=[]
    for i in range(len(p)):
        out['members'].append(dict(id=i,path=float(np.linalg.norm(np.diff(x[:,i],axis=0),axis=-1).sum()),
            net=float(np.linalg.norm(x[-1,i]-x[0,i])),wind=(wind[-1,i]-wind[0,i]).tolist(),
            faces=int(np.abs(np.diff(wind[:,i],axis=0)).sum())))
    for i,j in pairs:
        e=np.flatnonzero((geom.left==i)&(geom.right==j))[0];R=x[:,j]-x[:,i];V=v[:,j]-v[:,i]
        # Choose the nearest member image once at launch. This gives a
        # continuous midpoint in the covering space even at a periodic face.
        center=(x[:,i]+x[:,j]-L*np.rint(R[0]/L))/2;all_centers.append(center)
        intervals=obs['periods'](time,(mu[:,e]&(d[:,e]<=.5))[:,None]);net=center[-1]-center[0]
        out['pairs'].append(dict(ids=[i,j],mutual_frames=int(mu[:,e].sum()),frames=len(time),
            min_gap=float(d[:,e].min()),max_gap=float(d[:,e].max()),final_gap=float(d[-1,e]),
            final_relative_speed=float(np.linalg.norm(V[-1])),center_net=net.tolist(),center_distance=float(np.linalg.norm(net)),
            center_path=float(np.linalg.norm(np.diff(center,axis=0),axis=-1).sum()),
            center_winding=(np.floor(center[-1]/L)-np.floor(center[0]/L)).astype(int).tolist(),
            shortest_image_switches=int(np.any(np.diff(np.rint(R/L),axis=0)!=0,axis=-1).sum()),
            close_intervals=[[float(time[a]),float(time[b])] for a,b in zip(*intervals[:2])],
            minima=extrema(time,R,V,L,.03,True),maxima=extrema(time,R,V,L,.03,False)))
    if len(out['pairs'])==2:
        dcenter=all_centers[1]-all_centers[0];gap=np.linalg.norm(dcenter-L*np.rint(dcenter/L),axis=1)
        out['midpoint_distance']=[float(gap.min()),float(gap.max())]
        for kind in ('minima','maxima'):
            out['matched_'+kind]=time_offsets(out['pairs'][0][kind],out['pairs'][1][kind],time[-1])
    return out


def controls():
    # y=1, x=t-0.3 gives minimum radius 1 exactly at t=0.3.
    a=np.array([-.3,1.,0]);b=a+[1,0,0];v=np.array([1.,0,0]);z=dense_turn(a,b,v,v,1.,8)
    assert len(z)==1 and np.allclose(z[0],[.3,1,1])
    a=[{'t':x} for x in (1.,3.,7.)];b=[{'t':x} for x in (1.2,3.1,6.9)]
    q=time_offsets(a,b,10)[0];assert np.isclose(q['median_abs_offset'],.1) and len(q['mutual_closest_pairs'])==3
    print('Exact Cartesian closest approach and known paired timing offsets passed.')


if __name__=='__main__':
    q=argparse.ArgumentParser(description=__doc__);q.add_argument('--controls',action='store_true');q.add_argument('--trace',type=Path,nargs='+');q.add_argument('--out',type=Path);a=q.parse_args()
    if a.controls:controls()
    else:
        results=[analyze(path) for path in a.trace]
        a.out.write_text(json.dumps(results,indent=2)+'\n');print(len(results),'pair traces analyzed')
