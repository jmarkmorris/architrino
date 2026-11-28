"""Nine-source moving square bilayer. Arb verifies the well and its trapping radius.

The independent orbit solves the sum of signed vector receptions, while the
certificate differentiates the summed potentials. c_f=K=1, leading speed 2.
"""
import argparse
import json
from pathlib import Path
import runpy
import subprocess
from flint import arb,arb_series,ctx
import numpy as np
from scipy.integrate import solve_ivp

ctx.prec=192
ctx.cap=3
BASE=Path(__file__).resolve().parents[2]
EOM=runpy.run_path(str(BASE/'scripts/braid-program/smooth-collection-eom.py'))
OFFSETS=[(y,z) for y in [-2,0,2] for z in [-2,0,2]]

def potential(coords,axis,offsets):
    D,Y,Z=[arb_series([x,a]) for x,a in zip(coords,axis)]
    total=arb_series([0])
    for y,z in offsets:
        d=D*D-3*((Y-y)*(Y-y)+(Z-z)*(Z-z))
        h=d.sqrt()
        older=(2*D+h)/3;younger=(2*D-h)/3
        total+=1/(1+older*older).sqrt()-1/(1+younger*younger).sqrt()
    return total

def Hessian(q):
    dirs=[[int(i==j) for i in range(3)] for j in range(3)]
    diag=[2*potential(q,e,OFFSETS)[2] for e in dirs]
    H=[[None]*3 for _ in range(3)]
    for i in range(3):
        H[i][i]=diag[i]
        for j in range(i):
            a=[u+v for u,v in zip(dirs[i],dirs[j])]
            mixed=potential(q,a,OFFSETS)[2]-(diag[i]+diag[j])/2
            H[i][j]=H[j][i]=mixed
    return H

def tensor(q,offsets=OFFSETS):
    D,Y,Z=q
    H=[[arb(0) for j in range(3)] for i in range(3)]
    for y,z in offsets:
        v=[D,-3*(Y-y),-3*(Z-z)]
        h=(D*D-3*((Y-y)*(Y-y)+(Z-z)*(Z-z))).sqrt()
        u=[e/h for e in v]
        hessian=[[(arb([1,-3,-3][i])*(i==j)-u[i]*u[j])/h for j in range(3)] for i in range(3)]
        for sign in [-1,1]:
            t=(2*D+sign*h)/3
            g=1/(1+t*t).sqrt()
            g1=-t*g**3;g2=(2*t*t-1)*g**5
            t1=[(2*(i==0)+sign*u[i])/3 for i in range(3)]
            for i in range(3):
                for j in range(i+1):
                    H[i][j]+=sign*g2*t1[i]*t1[j]+g1*hessian[i][j]/3
                    H[j][i]=H[i][j]
    return H

def enclose_cube(q,r,offsets=OFFSETS,threshold='.035'):
    # Fold the box by transverse reflections, which preserve eigenvalues.
    cells=[((-r,r),(arb(0),r),(arb(0),r))]
    low=arb(10);high=arb(0);accepted=0
    while cells:
        bounds=cells.pop()
        p=[a.union(b) for a,b in bounds];p[0]+=q
        H=tensor(p,offsets)
        lower=min((H[i][i]-sum(abs(H[i][j]) for j in range(3) if i!=j)).lower() for i in range(3))
        upper=max((H[i][i]+sum(abs(H[i][j]) for j in range(3) if i!=j)).upper() for i in range(3))
        if lower>arb(threshold) and upper<1:
            low=min(low,lower);high=max(high,upper);accepted+=1
        else:
            k=max(range(3),key=lambda i:float(bounds[i][1]-bounds[i][0]))
            a,b=bounds[k];m=(a+b)/2
            if b-a<arb('.00005'):raise ValueError('interval too small for threshold')
            for t in [(a,m),(m,b)]:cells.append(bounds[:k]+(t,)+bounds[k+1:])
    return low,high,accepted

def equilibrium():
    a,b=arb('6.5'),arb('6.65')
    slope=lambda x:potential([x,0,0],[1,0,0],OFFSETS)[1]
    assert slope(a)<0 and slope(b)>0
    for _ in range(104):
        m=(a+b)/2
        if slope(m)<0:a=m
        elif slope(m)>0:b=m
        else:break
    q=a.union(b)
    assert q.rad()<arb('1e-28')
    return q

def neutral_polygon():
    offsets=[(-2,0),(2,0)]
    a,b=arb('5.72'),arb('5.73')
    slope=lambda d:potential([d,0,0],[1,0,0],offsets)[1]
    assert slope(a)<0 and slope(b)>0
    for _ in range(104):
        m=(a+b)/2
        if slope(m)<0:a=m
        elif slope(m)>0:b=m
        else:break
    q=a.union(b);r=arb('.03')
    # Minimum nonincident vertex distance at any polygon order is 2 sqrt(3).
    assert (q+r)<arb(3).sqrt()*(2*arb(3).sqrt()-r)
    assert (q-r)>arb(3).sqrt()*(2+r)
    lo,hi,cells=enclose_cube(q,r,offsets,'.01')
    return dict(gap=str(q),radius=str(r),stiffness=[str(2*potential([q,0,0],[int(i==j) for i in range(3)],offsets)[2]) for j in range(3)],
                hessian_lower=str(lo),hessian_upper=str(hi),cells=cells,speed_from_center=str(r*lo.sqrt()))

def vector_field(x):
    # Comoving coordinates are lag, lateral position and height.
    D,Y,Z=x
    direct=np.zeros(3)
    for y,z in OFFSETS:
        cross=(Y-y)**2+(Z-z)**2
        h=np.sqrt(D*D-3*cross)
        for age in [(2*D-h)/3,(2*D+h)/3]:
            displacement=np.array([2*age-D,Y-y,Z-z])
            J=abs(1-2*displacement[0]/age)
            direct-=displacement/((1+age*age)**1.5*J)
    return np.array([-direct[0],direct[1],direct[2]])

def controls():
    D=arb(3)
    p=potential([D,0,0],[1,0,0],[(0,0)])
    # On this ray the two ages are 1 and 3; use the vector row directly.
    ax=-3/(10*arb(10).sqrt())+1/(6*arb(2).sqrt())
    assert p[0].overlaps(1/arb(10).sqrt()-1/arb(2).sqrt()) and p[1].overlaps(ax)
    cc=arb('6.6')
    v=vector_field([6.6,.01,0])
    for i in range(3):
        e=[int(k==i) for k in range(3)]
        f=potential([cc,arb('.01'),0],e,OFFSETS)
        assert abs(float(f[1])+v[i])<2e-15
    oracle=Hessian([cc,arb('.01'),arb('-.02')]);result=tensor([cc,arb('.01'),arb('-.02')])
    assert all(oracle[i][j].overlaps(result[i][j]) for i in range(3) for j in range(3))
    print('Two closed-form affine arrivals and independent tilted nine-source vector sum passed.')

def certificate(q,wide=None):
    h=Hessian([q,0,0])
    if wide:
        r=arb(wide)
        # A point in the cube has transverse deviation at most sqrt(2)*r.
        assert (q-r)**2>3*(2*arb(2).sqrt()+arb(2).sqrt()*r)**2
        assert (q+r)**2<3*(4-arb(2).sqrt()*r)**2
        m,M,cells=enclose_cube(q,r)
        return dict(gap=str(q),stiffness=[str(h[i][i]) for i in range(3)],radius=wide,
                    min_hessian=str(m),max_hessian=str(M),cells=cells,speed_from_center=str(r*m.sqrt()))
    for scale in ['.02','.01','.005','.002','.001','.0005','.0002','.0001','.00005']:
        r=arb(scale);box=arb(0,r);X=[q+box,box,box]
        assert (q-r)**2>3*(2*arb(2).sqrt()+r)**2 and (q+r)**2<3*(4-r)**2
        whole=Hessian(X)
        m=min((whole[i][i]-sum(abs(whole[i][j]) for j in range(3) if i!=j)).lower() for i in range(3))
        if m>0:
            M=max((whole[i][i]+sum(abs(whole[i][j]) for j in range(3) if i!=j)).upper() for i in range(3))
            return dict(gap=str(q),stiffness=[str(h[i][i]) for i in range(3)],radius=scale,
                       min_hessian=str(m),max_hessian=str(M),speed_from_center=str(r*m.sqrt()))
    raise RuntimeError('no validated trapping sphere')

def evolve(args,q,cert):
    t=np.linspace(0,args.end,8*int(args.end)+1)
    vel=np.array([.3,-.7,.5]);vel*=float(arb(cert['speed_from_center']))*.45/np.linalg.norm(vel)
    initial=np.r_[float(q),[0.,0.],vel]
    rhs=lambda _,u:np.r_[u[3:],vector_field(u[:3])]
    reference=solve_ivp(rhs,[0,args.end],initial,t_eval=t,method='DOP853',rtol=2e-11,atol=1e-14,max_step=.3)
    assert reference.success
    ref=reference.y[:3].T
    record=dict(max_displacement=float(np.linalg.norm(ref-ref[0],axis=-1).max()),relative_velocity=vel.tolist())
    if args.step:
        n=10;p=np.array([[0,y,z] for y,z in OFFSETS]+[[-float(q),0,0]])
        v=np.zeros((n,3));v[:,0]=2;v[-1]+=np.array([-vel[0],vel[1],vel[2]])
        request=EOM['make_request'](p,v,np.array([1]*9+[-1]),32,args.end,args.step,1e-10)
        process=subprocess.run([args.binary,'eom-v2'],input=json.dumps(dict(operation='evolve',request=request)),capture_output=True,text=True,check=True,timeout=3600)
        result=json.loads(process.stdout)
        if result.get('status') not in ('completed','halted'):raise ValueError(str(result)[:400])
        tt,x,w=EOM['read_states'](result,p,v)
        step_indices=np.searchsorted(tt,t[t<=tt[-1]])
        assert np.max(np.abs(tt[step_indices]-t[:len(step_indices)]))<1e-10
        direct=x[step_indices,-1].copy()
        direct[:,0]=2*tt[step_indices]-direct[:,0]
        record.update(eom_status=result['status'],eom_end=float(tt[-1]),max_curve_error=float(np.max(np.linalg.norm(direct-ref[:len(direct)],axis=1))),
                      leader_drift=float(np.abs(x[:,:-1]-(p[None,:-1]+tt[:,None,None]*v[None,:-1])).max()),model=result['modelDigest'])
        np.savez_compressed(str(args.out)+'.npz',t=t,offset=ref-ref[0],eom=direct-ref[0])
    return record

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--controls',action='store_true')
    parser.add_argument('--out',type=Path);parser.add_argument('--end',type=float,default=0.)
    parser.add_argument('--wide',help='certify a larger cube by subdivision')
    parser.add_argument('--polygon',action='store_true')
    parser.add_argument('--step',type=float);parser.add_argument('--binary',type=Path,default=EOM['BIN'])
    a=parser.parse_args()
    if a.controls:controls()
    elif a.polygon:
        c=neutral_polygon();a.out.write_text(json.dumps(c,indent=2)+'\n');print(json.dumps(c))
    else:
        q=equilibrium();c=certificate(q,a.wide)
        if a.end:c['orbit']=evolve(a,q,c)
        print(json.dumps(c),flush=True);a.out.write_text(json.dumps(c,indent=2)+'\n')
