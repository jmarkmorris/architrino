"""All-phase surface geometry and quadric/torus exclusions for true meridian orbits."""
import argparse
import json
from pathlib import Path
from flint import arb_mat
from meridian_certificate import R,Z,poly,jet,fourier,curve_bounds,length,top,lower,controls
OUT=Path(__file__).resolve().parents[3]/'.local-data/smooth-reception-flight-2026-11-23/surfaces'
def det(x,y):return x[0]*y[1]-x[1]*y[0]
def dets(points):
    # Subtract the first sample before computing determinants. This conditions small loops.
    sq=[(x*x,y*y) for x,y in points]
    L=[(x,y,(x+y)*(x+y)) for x,y in sq]
    E=arb_mat([[a-b for a,b in zip(p,sq[0])] for p in sq[1:3]]).det()
    T=arb_mat([[a-b for a,b in zip(p,L[0])] for p in L[1:4]]).det()
    return E,T
def torusdist(x,z,major):
    return length([x-major,z])
def run(rec,rad,geom,Q):
    C=fourier(rec['c']);pol=poly(C);center=[r[0].real for r in C]
    C0=[[Z(0)]+row[1:] for row in C];B,U,V,_=curve_bounds(C0,R(0));e=R(rad)
    A=[row[1].real for row in C];S=[-row[1].imag for row in C];D=det(A,S)
    sig=abs(D)/length(A+S)
    Ch=[[Z(0),Z(0)]+row[2:] for row in C];rem=curve_bounds(Ch,R(0))[0]+2*e
    assert sig>rem
    winding=1 if D>0 else -1;amin=R('1e20');rmin=R('1e20')
    major=R(geom['major']);tube=R(geom['tube']);tube_err=R(0);ring=1 if geom['proper_torus'] else 0
    points=[];qerr=R(0,2*e)
    for j in range(Q):
        p=Z(0,2*R.pi()*j/Q).exp();X=jet(pol,p,0);U0=jet(pol,p,1)
        if j in [0,Q//4,Q//2,3*Q//4]:points.append((X[0]+qerr,X[1]+qerr))
        dev=[a-b for a,b in zip(X,center)]
        amin=amin.min(winding*det(dev,U0));rmin=rmin.min(X[0])
        tube_err=tube_err.max(abs(torusdist(*X,major)-tube))
    ar=amin-B*V*R.pi()/Q-2*e*(B+U+2*e);rmin=rmin-U*R.pi()/Q-2*e
    assert ar>0 and rmin>0 and center[0]>B+2*e
    de,dt=dets(points);assert not de.contains(0) and not dt.contains(0)
    low=(tube_err-2*e)/tube;high=(tube_err+U*R.pi()/Q+2*e)/tube
    return dict(Q=Q,winding=winding,area_angular_lower=lower(ar),first_ellipse_singular_lower=lower(sig),
                higher_harmonics_upper=top(rem),radius_lower=lower(rmin),sample_ellipsoid_determinant=str(de),
                sample_ring_torus_determinant=str(dt),fit_major=top(major),fit_tube=top(tube),proper=bool(ring),
                maximum_tube_fraction_lower=lower(low),maximum_tube_fraction_upper=top(high))
def main():
    p=argparse.ArgumentParser();p.add_argument('mode',choices=['control','geometry']);p.add_argument('--index',type=int);p.add_argument('--population',action='store_true');p.add_argument('--wave',type=Path);p.add_argument('--radius');p.add_argument('--Q',type=int,default=16384);p.add_argument('--out',type=Path);a=p.parse_args()
    controls()
    pts=[(R(3),R(0)),(R(2),R(1)),(R(1),R(0)),(R(2),R(-1))]
    assert dets(pts)[1].contains(0) and all(torusdist(x,z,R(2)).contains(1) for x,z in pts)
    assert dets([(R(1),R(0)),(R(0),R(2)),(R(3)/5,R(8)/5),(R(-1),R(0))])[0].contains(0)
    print('Controls passed on a translated circle of revolution and an ellipse.',flush=True)
    if a.mode=='geometry':
        rec=json.loads(a.wave.read_text(),parse_float=str);geom=rec.get('registered_torus')
        if geom is None:
            rows=[json.loads(s,parse_float=str) for s in (OUT/('meridian-population-high.jsonl' if a.population else 'choreo-final.jsonl')).open()]
            geom=next(r for r in rows if r['index']==a.index)['refinements'][-1]['geometry']
        res=run(rec,a.radius,geom,a.Q);print(json.dumps(res),flush=True)
        if a.out:a.out.write_text(json.dumps(res,indent=2)+'\n')
if __name__=='__main__':main()
